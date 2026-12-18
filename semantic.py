"""Evidence-based local commitment updates and optional reply analysis."""

import json
import re
from datetime import datetime

from intelligence import TEXT, FLAG, choices, many, obj, suggest
from workspace import check, ref, now, ZONE, queue, URL

CLAIM = obj(
    prior_id=TEXT,
    description=TEXT,
    responsible=TEXT,
    prerequisite=TEXT,
    delivery_file=TEXT,
    inline_delivery=TEXT,
    state=choices(
        "open",
        "proposed",
        "updated",
        "completion_claimed",
        "fulfilled",
        "cancelled",
        "concern",
    ),
    meeting=choices("none", "tentative", "confirmed"),
    due=TEXT,
    quote=TEXT,
    uncertainty=TEXT,
    notify=FLAG,
)
TASK = """Read correspondence for commitments and changes. Each claim needs a short verbatim quote from
the NEW text. Read for meaning across sentences, including indirect acceptance, conditions and promises
without dates. Extract independently promised milestones separately. Do not turn offers, ads, incidental
dates, unaccepted requests or proposed meeting times into tasks. Return an empty claims array for noise.
Only mark a meeting confirmed when explicitly agreed. Separate a promise to arrange it from the event.
Attribute quoted words to their speaker. Reconcile the same people and deliverable with the supplied
prior tasks: copy prior_id exactly for a match, otherwise use an empty string. Do not resurrect closed work.
Use dates YYYY-MM-DD or ISO timestamps for agreed deadlines only, empty for unknown.
In prerequisite quote the condition verbatim for conditional promises only, otherwise leave empty.
Use open for accepted responsibilities, including a firm conditional promise. A pending
prerequisite or missing deadline NEVER makes a definite undertaking proposed. Use proposed for uncertain specific assignments, updated for
changed dates or scope, cancelled for cancellations. Reporting that work was done is completion_claimed.
Fulfilled requires a matching tracked deliverable actually supplied to the right recipient now,
When a final deliverable is explicitly supplied to the right recipient, identify the exact matching
filename as delivery_file or copy a substantive delivered answer as inline_delivery. Use fulfilled for
this case. Keep these fields empty for reports of past actions, incomplete drafts or unrelated files. Flag material risks as concern with notify true.
A status-only report about known work MUST produce a claim with its prior_id. For example,
"I sent it" about an identified task means completion_claimed even without proof.
Keep every quote verbatim, including punctuation and apostrophes. Never rewrite "I" as a name in quote.
Uncertainty should say what the operator should verify. Ignore quoted history as a new undertaking."""


def clean(text):
    return re.sub(
        r"(?i)\b(?:bearer\s+|(?:password|api[_-]?key|token)\s*[:=]\s*)\S+|\bsk-[\w-]{12,}",
        "[redacted]",
        text,
    )


def evidence(quote, body):
    check(0 < len(quote.strip()) <= 2000, "Missing source quote.")
    # Map typographic quotes one-to-one and return only original source characters.
    table = str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"'})
    match = re.search(
        r"\s+".join(re.escape(word) for word in quote.translate(table).split()),
        body.translate(table),
    )
    check(match, "AI quote did not match its source.")
    return body[match.start() : match.end()]


def read_message(data, name):
    if name.lower().endswith(".json"):
        try:
            msg = json.loads(data)
        except ValueError:
            raise ValueError("Invalid message JSON.") from None
        check(isinstance(msg, dict), "Expected one message.")
    else:
        msg = {"text": data.decode()}
    message = {
        k: clean(msg[k])
        for k in ("text", "from", "to", "subject", "sent_at", "mailbox_address")
        if isinstance(msg.get(k), str)
    }
    check(message.get("text", "").strip(), "Provide message text.")
    for k in ("attachment_filenames", "reply_message_ids"):
        fields = msg.get(k, [])
        check(
            isinstance(fields, list) and all(isinstance(x, str) for x in fields),
            "Check message metadata.",
        )
        message[k] = [clean(x) for x in fields]
    return message


def analyze(c, b, name, status):
    message = read_message(b, name)
    body = message["text"]
    prior = {}
    for row in c.execute("select * from items order by rowid desc limit 50"):
        meta = json.loads(row["extra"])
        prior[row["id"]] = dict(
            prior_id=row["id"],
            description=clean(row["title"]),
            responsible=meta.get("responsible", ""),
            state=row["state"],
            due=row["due"],
            evidence_at=meta.get("at", ""),
            quote=clean(row["body"])[:200],
        )
    payload = json.dumps(
        dict(current=message, prior=list(prior.values())), ensure_ascii=False
    )
    result = suggest(
        TASK + f" Today is {now().astimezone(ZONE).date()} in {ZONE}.",
        payload,
        schema=obj(claims=many(CLAIM)),
    )
    if prior and not result["claims"]:
        # Messages that end obligations may contain no new work.
        review = suggest(
            """Check if the new text explicitly withdraws or cancels any specific existing
task by agreement or clear instruction. Return its exact prior_id and a verbatim source quote.
If ambiguous, hypothetical, unrelated or merely postponed, return empty strings.""",
            payload,
            schema=obj(prior_id=TEXT, quote=TEXT),
        )
        key = review["prior_id"]
        if key in prior and review["quote"].strip():
            result["claims"].append(
                dict(
                    prior_id=key,
                    description=prior[key]["description"],
                    quote=review["quote"],
                    state="cancelled",
                    meeting="none",
                    responsible=prior[key]["responsible"],
                    uncertainty="",
                    notify=False,
                    prerequisite="",
                    due="",
                )
            )
    check(len(result["claims"]) <= 20, "Split the thread.")
    seen = set()
    for claim in result["claims"]:
        quote = evidence(claim["quote"], body)
        key = claim["prior_id"]
        check(not key or key in prior, "Unrecognized prior commitment.")
        previous = prior.get(key)
        key = key or ref()
        if key in seen:
            continue
        seen.add(key)
        row = c.execute("select * from items where id=?", (key,)).fetchone()
        old = json.loads(row["extra"]) if row else {}
        at = message.get("sent_at") or now().isoformat()
        stamp = datetime.fromisoformat(at)
        check(stamp.tzinfo is not None, "Include an offset in sent_at.")
        if row and (
            row["state"] in ("Resolved", "Cancelled", "Fulfilled")
            or (old.get("at") and stamp < datetime.fromisoformat(old["at"]))
        ):
            continue
        state = claim["state"]
        if claim["meeting"] == "tentative" and state != "cancelled":
            if row and old.get("meeting") == "confirmed":
                continue
            state = "proposed"
        if (
            claim["prerequisite"]
            and state in ("open", "proposed")
            and claim["meeting"] == "none"
        ):
            evidence(claim["prerequisite"], body)
            state = "open"
        if state in ("fulfilled", "completion_claimed"):
            supplied = (
                claim["delivery_file"]
                and claim["delivery_file"] in message["attachment_filenames"]
            )
            inline = claim["inline_delivery"].strip()
            if inline:
                inline = evidence(inline, body)
                # A claim cannot serve as its own proof. Require a second substantive passage.
                remainder = body.replace(inline, "", 1).strip()
                if (
                    not re.search(r"[.!?]\s+\S|\n\S", body)
                    or len(remainder.split()) < 2
                ):
                    inline = ""
            state = (
                "fulfilled"
                if previous and (supplied or inline)
                else "completion_claimed"
            )
        # Keep an evidence-backed title if a provider leaves the summary empty.
        if not claim["description"].strip():
            claim["description"] = quote[:180]
        check(
            len(claim["description"]) <= 1000,
            "Check the task description.",
        )
        due = claim["due"] or (row["due"] if row else "")
        if row and state in ("completion_claimed", "fulfilled", "cancelled"):
            due = row["due"]
        if due:
            datetime.fromisoformat(due)
        display = {
            "proposed": "Proposed",
            "completion_claimed": "Completion claimed",
            "fulfilled": "Fulfilled",
            "cancelled": "Cancelled",
            "concern": "Concern",
        }.get(state) or status(due)
        history = old.get("history", [])
        if row:
            history.append(
                dict(
                    quote=row["body"],
                    title=row["title"],
                    due=row["due"],
                    state=row["state"],
                    at=old.get("at", ""),
                )
            )
            if row["due"] != due or display not in ("Open", "Overdue", "Due soon"):
                c.execute(
                    "delete from mail where instr(id,?)>0 and state in ('waiting','preview')",
                    (key,),
                )
        meta = dict(
            file=name[:100],
            line=body[: body.index(quote)].count("\n") + 1,
            at=at,
            history=history,
            prerequisite=claim["prerequisite"],
            responsible=claim["responsible"],
            meeting=claim["meeting"],
            uncertainty=claim["uncertainty"],
            decision=state,
            attachments=message["attachment_filenames"],
        )
        c.execute(
            "insert or replace into items values(?,?,?,?,?,?,?,?)",
            (
                key,
                claim["description"],
                display,
                due,
                quote,
                b,
                "json" if name.lower().endswith(".json") else "txt",
                json.dumps(meta),
            ),
        )
        if state == "concern" and claim["notify"] and (not row or row["body"] != quote):
            queue(
                c,
                "risk-" + key + "-" + ref(),
                "Delivery risk",
                quote + "\n" + URL + "/item/" + key,
            )
    check(seen, "No new commitment supported by this message.")


def reply_review(message):
    supplied = message.get("later_sent", [])
    check(
        isinstance(supplied, list)
        and all(
            isinstance(m, dict)
            and isinstance(m.get("body"), str)
            and isinstance(m.get("id"), str)
            for m in supplied
        ),
        "Check sent evidence.",
    )
    body = clean(message["text"])
    sent = {m["id"]: clean(m["body"]) for m in supplied}
    result = suggest(
        """Does the new message directly ask the owner for an answer? Exclude FYIs, bulk notices,
quoted history and acknowledgements. Quote the exact request if present. If a later outgoing message
fully answers it return handled and cite that sent ID and exact answer quote. A partial reply is insufficient.
For needs_reply provide a neutral draft for human review. Do not invent facts, decisions, promises or approvals.
Use bracketed placeholders for unknown decisions. Never say I will reply later or suggest that work is underway. No automatic action.""",
        json.dumps(dict(body=body, later_sent=sent)),
        schema=obj(
            outcome=choices("needs_reply", "no_reply_needed", "unclear", "handled"),
            reason=TEXT,
            quote=TEXT,
            draft=TEXT,
            answer_id=TEXT,
            answer_quote=TEXT,
        ),
    )
    if result["outcome"] == "handled":
        result["quote"] = ""
    elif result["quote"]:
        result["quote"] = evidence(result["quote"], body)
    if result["outcome"] == "needs_reply":
        result["quote"] = evidence(result["quote"], body)
        check(result["draft"].strip(), "Missing draft.")
        if re.search(
            r"(?i)\b(?:I|we)(?:[’']ll| (?:will|am reviewing|approve|agree|confirm|accept|promise))\b",
            result["draft"],
        ):
            result["draft"] = (
                "Thank you for your message. [Add your decision or confirmed next step here.]"
            )
    else:
        result["draft"] = ""
    if result["outcome"] == "handled":
        result["answer_quote"] = evidence(
            result["answer_quote"], sent.get(result["answer_id"], "")
        )
    return result
