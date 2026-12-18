# Configure Driftinel

Set environment variables in the launching shell. No .env loader is used. Restart the service after changes.

| Variable | Behaviour |
|---|---|
| DATA_DIR | Defaults to ~/.local/share/driftinel. Contains desk.db. Choose an isolated, private directory. |
| PORT | 28373 by default. Keep loopback binding. |
| TIME_ZONE | America/Toronto by default. Supply an IANA name before creating records. |
| INBOX | Optional absolute path to a dedicated local folder. Never use your general downloads directory. |
| AI_PROVIDER | local by default, cloud by explicit choice, off for manual mode |
| OLLAMA_MODEL | Installed local weights, default qwen3.5:latest |
| OLLAMA_THINK | no requests think=false, yes uses the model default |
| AI_CHAT_URL and AI_MODEL | Full compatible HTTPS chat endpoint and model ID |
| AI_API_KEY and AI_ALLOW_UPLOAD | Private bearer credential and explicit yes for cloud access |
| SEND_MAIL | Only yes enables external delivery to the configured owner. |
| POSTMARK_TOKEN | Your own Postmark server token injected by a secret manager. |
| MAIL_FROM and MAIL_TO | A verified sender and a single owner recipient. |

## Intake

The inbox accepts .txt and, in AI mode, .json messages. Treat writers as trusted. Remove folder access and unset INBOX to disconnect.

The scanner moves inputs into processed or review below the selected folder. A failed file can be inspected and resubmitted after correction. Keep each file below 6 MiB. Repeated identical inputs are suppressed. Offline form imports require no watched folder.

## Optional services

The outbox defaults to local preview. Configure a fresh non-demo database and use synthetic records to verify settings before connecting any real source. Enable external delivery only with consent. Delivery uses the Postmark HTTPS API. Links point to this computer and require unlock. Use the same computer to open them. External mail is not required. Inspect uncertain outcomes at the provider before retrying. Only enable live mail for a trusted input directory. The app polls every 30 seconds and attempts one delivery per cycle. Failed connections and rate limits back off. A stopped worker cannot deliver.

For provider setup and sample inputs see [AI.md](AI.md). Demo workspaces remain manual.

Paste an update, import UTF-8 .txt notes or use a .json message with sender, recipient, timestamp and attachment names. The most recent 50 records provide context for matching. Source quotes must match the current text, allowing whitespace and typographic quotation differences. Older updates cannot supersede a newer timestamp. Confirmed meetings, proposed arrangements, completion claims, cancellations and delivery evidence receive distinct treatment. Closed records stay closed until manually reopened. Use a message per file and a timestamp with offset for reliable ordering.

WARN_DAYS sets the approaching window in calendar days, default 3. Check source evidence before acting. See [message history and reply review](AI.md#message-history-and-reply-review).

## Guided setup

Mail starts in local preview. No model, account, public endpoint or mail token is needed for the demo. Postmark can deliver alerts. Intake supports pasted text or a trusted folder of text and JSON files.

[Acceptance test](ACCEPTANCE-TEST.md) · [Postmark setup](POSTMARK-SETUP.md) · [Mail setup prompt](AI-POSTMARK-ENABLEMENT-PROMPT.md)
