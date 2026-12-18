# Limits

Paste an update, import UTF-8 .txt notes or use a .json message with sender, recipient, timestamp and attachment names. The most recent 50 records provide context for matching. Source quotes must match the current text, allowing whitespace and typographic quotation differences. Older updates cannot supersede a newer timestamp. Confirmed meetings, proposed arrangements, completion claims, cancellations and delivery evidence receive distinct treatment. Closed records stay closed until manually reopened. Use a message per file and a timestamp with offset for reliable ordering.

WARN_DAYS sets the approaching window in calendar days, default 3. Check source evidence before acting. See [message history and reply review](AI.md#message-history-and-reply-review).

One operator per instance. The dashboard shows the latest 500 entries and 25 outbox items. This is a local tool without high availability, a managed mailbox, automatic migrations or guaranteed delivery. Large batches, hostile inputs and public internet deployment are outside the tested scope.

An attachment name can support evidence of delivery. It cannot verify a file’s contents. Check names, dates, scope and recipients. Uncertain or unmatched cases can need manual reconciliation. No direct mailbox login, automatic reply, hosted supervision or account management is included. Manual mode uses a narrower English rule with an explicit promise and ISO date on the same line. It accepts .txt only. Model results can vary or contain confident mistakes. Validate important details with the source. For context and provider limits see [AI.md](AI.md).
