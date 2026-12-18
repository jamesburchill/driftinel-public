# Configure Driftinel

Set environment variables in the launching shell. No .env loader is used. Restart the service after changes.

| Variable | Behaviour |
|---|---|
| DATA_DIR | Defaults to ~/.local/share/driftinel. Contains desk.db. Choose an isolated, private directory. |
| PORT | 28373 by default. Keep loopback binding. |
| TIME_ZONE | America/Toronto by default. Supply an IANA name before creating records. |
| INBOX | Optional absolute path to a dedicated local folder. Never use your general downloads directory. |
| OLLAMA_MODEL | Optional installed model name. Requests go to loopback port 11434. Leave unset for deterministic processing. |
| SEND_MAIL | Only yes enables external delivery to the configured owner. |
| POSTMARK_TOKEN | Your own Postmark server token injected by a secret manager. |
| MAIL_FROM and MAIL_TO | A verified sender and a single owner recipient. |

## Intake

The inbox accepts .txt only. Treat writers as trusted. Remove folder access and unset INBOX to disconnect.

The scanner moves inputs into processed or review below the selected folder. A failed file can be inspected and resubmitted after correction. Keep each file below 6 MiB. Repeated identical inputs are suppressed. Offline form imports require no watched folder.

## Optional services

The outbox defaults to local preview. Configure a fresh non-demo database and use synthetic records to verify settings before connecting any real source. Enable external delivery only with consent. Delivery uses the Postmark HTTPS API. Links point to this computer and require unlock. Use the same computer to open them. External mail is not required. Inspect uncertain outcomes at the provider before retrying. Only enable live mail for a trusted input directory. Use a local model that accepts the Ollama think=false setting. The app polls every 30 seconds and attempts one delivery per cycle. Failed connections and rate limits back off. A stopped worker cannot deliver.

Ollama is optional. Use locally installed weights whose licence and data handling you have checked. Use a local-only model. Confirm provider settings before passing documents to it. Model failures can block imports. Unset the variable to return to manual processing.

Import UTF-8 text or watch a folder of .txt notes. Each line needs one YYYY-MM-DD deadline and a phrase such as “will”, “must” or “agreed to”. The detector stores an exact source line, filename and line number. It does not infer task completion. Review the source before acting. Resolved commitments stay closed until reopened. The same quote is suppressed across sources. A revised line creates a new record. Resolve obsolete entries yourself.

The default warning window includes today through three days ahead. Set WARN_DAYS to an integer such as 7 before launch. A state change can queue a near-due or overdue alert once per record and state. The optional local model can corroborate a source line but cannot invent a deadline. This independent English rule set can miss promises and mistake reported speech for commitments. No managed mailbox connection, semantic index, portfolio scoring or commercial detector pack is included.

## Guided setup

Mail starts in local preview. No model, account, public endpoint or mail token is needed for the demo. Postmark can deliver alerts. Intake remains pasted text or a trusted folder of .txt files.

[Acceptance test](ACCEPTANCE-TEST.md) · [Postmark setup](POSTMARK-SETUP.md) · [Mail setup prompt](AI-POSTMARK-ENABLEMENT-PROMPT.md)
