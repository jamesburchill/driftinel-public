# Driftinel architecture

The command line initializes a private SQLite file. Waitress serves a Flask UI on loopback. A session cookie and per-session form token guard edits. The web form and optional directory scanner feed the same intake function. SHA-256 digests suppress identical imports. Product-specific processing writes source bytes and structured fields transactionally. A background thread updates the heartbeat, evaluates time-based work and drains the outbox. Delivery is independent of the database transaction. Ambiguous provider outcomes require operator review.

Paste an update, import UTF-8 .txt notes or use a .json message with sender, recipient, timestamp and attachment names. The most recent 50 records provide context for matching. Source quotes must match the current text, allowing whitespace and typographic quotation differences. Older updates cannot supersede a newer timestamp. Confirmed meetings, proposed arrangements, completion claims, cancellations and delivery evidence receive distinct treatment. Closed records stay closed until manually reopened. Use a message per file and a timestamp with offset for reliable ordering.

WARN_DAYS sets the approaching window in calendar days, default 3. Check source evidence before acting. See [message history and reply review](AI.md#message-history-and-reply-review).

## Interpretation

The model reads correspondence for promises, conditions and changes. It compares new evidence with tracked work, including commitments without a date, and preserves source quotes for review. The provider adapter in intelligence.py validates structured response shapes. Local requests use Ollama and cloud requests require explicit consent. The database layout is unchanged. AI metadata lives in each record’s extra JSON. Review [provider boundaries](AI.md) before changing hosts.
