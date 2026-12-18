"""Line-based commitment tracking with verbatim evidence."""

import json, re, os
from datetime import date, timedelta
from workspace import queue, ref, record, now, ZONE, URL, check, suggest

WATCH = {".txt"}


def today():
    return now().astimezone(ZONE).date()


def status(due):
    days = (date.fromisoformat(due) - today()).days
    return (
        "Overdue"
        if days < 0
        else ("Due soon" if days <= int(os.getenv("WARN_DAYS", "3")) else "Open")
    )


def accept(text, quote, due):
    check(
        isinstance(quote, str)
        and quote
        and quote in text.splitlines()
        and due in quote,
        "Unsupported evidence.",
    )
    check(
        re.search(
            r"(?i)\b(will|shall|promise to|agreed to|commit to|must|owe)\b(?!\s+(not|never)\b)",
            quote,
        ),
        "No explicit commitment.",
    )
    check(
        re.findall(r"\b\d{4}-\d\d-\d\d\b", quote) == [due],
        "One explicit deadline required.",
    )
    date.fromisoformat(due)


def add(c, b, name):
    check(
        name.lower().endswith(".txt") and len(b) < 100000,
        "Choose a UTF-8 text file below 100 KB.",
    )
    text = b.decode()
    suggestions = suggest(
        "Return JSON with lines, an array of complete verbatim lines containing commitments with ISO dates. Never add a fact or alter a line.",
        text,
    ).get("lines", [])
    lines = text.splitlines()
    selected = (
        {q for q in suggestions if isinstance(q, str) and q in lines}
        if isinstance(suggestions, list)
        else set()
    )
    found = 0
    for q in dict.fromkeys(lines):
        m = re.search(r"\b\d{4}-\d\d-\d\d\b", q)
        if not m:
            continue
        try:
            accept(text, q, m[0])
        except ValueError:
            continue
        if c.execute("select 1 from items where body=?", (q,)).fetchone():
            continue
        check(found < 50, "Split into smaller files.")
        c.execute(
            "insert into items values(?,?,?,?,?,?,?,?)",
            (
                ref(),
                q.split(m[0])[0].strip(" .—-")[:140],
                status(m[0]),
                m[0],
                q,
                b,
                "txt",
                json.dumps(
                    dict(
                        file=name[:100],
                        line=text.splitlines().index(q) + 1,
                        model_confirmed=q in selected,
                    )
                ),
            ),
        )
        found += 1
    check(
        found,
        "No new supported commitment. Include a promise and one ISO date on the same line.",
    )
    tick(c)


def tick(c):
    for r in c.execute("select * from items where state!='Resolved'"):
        state = status(r["due"])
        c.execute("update items set state=? where id=?", (state, r["id"]))
        if state != "Open":
            queue(
                c,
                state + "-" + r["id"],
                state,
                r["body"] + "\n" + URL + "/item/" + r["id"],
            )


def action(c, op, f):
    check(op in ("resolve", "reopen"), "Unknown action.")
    i = f["id"]
    r = record(c, i)
    if op == "resolve":
        c.execute(
            "delete from mail where instr(id,?)>0 and state in ('waiting','inspect')",
            (i,),
        )
    c.execute(
        "update items set state=? where id=?",
        ("Resolved" if op == "resolve" else status(r["due"]), i),
    )
    return "Review saved."


def demo(c):
    for days, t in [
        (0, "Morgan will confirm the venue"),
        (8, "Ada agreed to review the drawing"),
        (-2, "Sam will send the estimate"),
        (2, "Rowan will deliver the sample"),
    ]:
        add(
            c,
            (t + " by " + str(today() + timedelta(days=days)) + ".").encode(),
            "notes.txt",
        )
        if not days:
            c.execute("update items set state='Resolved'")


def metrics(rows):
    return [
        (s, sum(r["state"] == s for r in rows))
        for s in ("Due soon", "Overdue", "Resolved")
    ]


def routes(app):
    pass
