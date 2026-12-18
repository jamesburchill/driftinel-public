# Driftinel

Catch commitments that are nearly due and trace every alert back to the original words.

A self-hosted, single-owner edition for people who want to run the software themselves. The app uses Python and SQLite. No hosted account, subscription or model is required for the sample workflow.

![Commitment review with four synthetic records](website/desktop.png)

## 1.0.0-rc.4 · Resuming the original AI logic

This release resumes the preliminary logic developed for Driftinel before the public editions. The first public releases emphasized a model-free demonstration. In a normal workspace, AI once again performs the interpretation. The model reads correspondence for promises, conditions and changes. It compares new evidence with tracked work, including commitments without a date, and preserves source quotes for review.

Local inference is the default. You can select a compatible cloud model without changing the code or choose a limited manual mode. The synthetic demo remains model-free.

**[Start local AI or configure cloud inference](AI.md)** · [Cloud setup prompt](AI-CLOUD-ENABLEMENT-PROMPT.md)

## Check your installation and choose email options

Mail starts in local preview. No model, account, public endpoint or mail token is needed for the demo. Postmark can deliver alerts. Intake supports pasted text or a trusted folder of text and JSON files.

[Acceptance test](ACCEPTANCE-TEST.md) · [Postmark setup](POSTMARK-SETUP.md) · [Mail setup prompt](AI-POSTMARK-ENABLEMENT-PROMPT.md)

Your installation assistant is separate from the running app. A hosted assistant may receive what you share with it. Use synthetic records and keep real data and keys outside its workspace. Optional email delivery is a separate choice.

## Install with your AI assistant

Open this folder in your coding assistant. Give it [the setup prompt](AI-SETUP-PROMPT.md) and review its plan. Keep the generated key out of chat.

## Local installation and offline demo

Use Python 3.13, pip, an IANA time-zone database and a current browser on macOS or Linux. Python packages require internet access on first installation or a prepared wheel directory. Use a new folder outside any live service. Run these commands from the repository root in a new terminal with no integration settings.

```sh
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest -q
export DATA_DIR="$HOME/.local/share/driftinel-demo"
.venv/bin/python app.py init
.venv/bin/python app.py demo
.venv/bin/python app.py serve
```

Save the generated workspace key in a password manager. Keep the terminal private. Open http://127.0.0.1:28373/ and unlock with that key. Expect four synthetic records. Stop with Ctrl+C. To resume, export the same DATA_DIR and run serve only. Use a new empty DATA_DIR for real work and omit demo. Set up the owner key yourself in a trusted terminal. An assistant must never capture that output for your real account. The app refuses external mail from demo databases. Do not reuse a commercial database.

### Verify the workflow

Open the estimate marked Overdue. Read the exact quote and line number, mark it resolved, then reopen it. Paste a new promise with a future ISO date. A note with no promise should be rejected.

## Your first input

Paste natural correspondence or import a text file. Use JSON when sender, recipient, attachments or chronology matter.

```text
Morgan will send the revised estimate by 2031-02-08.
```

Paste an update, import UTF-8 .txt notes or use a .json message with sender, recipient, timestamp and attachment names. The most recent 50 records provide context for matching. Source quotes must match the current text, allowing whitespace and typographic quotation differences. Older updates cannot supersede a newer timestamp. Confirmed meetings, proposed arrangements, completion claims, cancellations and delivery evidence receive distinct treatment. Closed records stay closed until manually reopened. Use a message per file and a timestamp with offset for reliable ordering.

WARN_DAYS sets the approaching window in calendar days, default 3. Check source evidence before acting. See [message history and reply review](AI.md#message-history-and-reply-review).

## Operating costs and limits

Use your own machine and storage. Optional costs include cloud inference, hosting, backups, mail routing, Postmark messages and model hardware or electricity. The local preview sends nothing. The app runs only while the process and computer are awake. It has no public network hardening or multi-user administration. Keep separate users in isolated operating-system accounts and separate workspaces.

## Operator guide

- [Install and Docker](INSTALL.md) · [Configuration](CONFIGURATION.md) · [Architecture](ARCHITECTURE.md)
- [Privacy](PRIVACY.md) · [Security](SECURITY.md) · [Known limits](LIMITATIONS.md)
- [Backup and recovery](BACKUP-RESTORE.md) · [Troubleshooting](TROUBLESHOOTING.md) · [Support](SUPPORT.md)
- [Customize with an agent](AI-CUSTOMIZATION-PROMPT.md) · [Upgrade with an agent](AI-UPGRADE-PROMPT.md)
- [Contributing](CONTRIBUTING.md) · [Change log](CHANGELOG.md) · [Notices](NOTICE.md)

Original software is provided under [Apache 2.0](LICENSE). Third-party components retain their own terms. The project name identifies the original distribution. Use your own branding for forks.
