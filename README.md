# Driftinel

Catch commitments that are nearly due and trace every alert back to the original words.

A self-hosted, single-owner edition for people who want to run the software themselves. The app uses Python and SQLite. No hosted account, subscription or model is required for the sample workflow.

![Commitment review with four synthetic records](website/desktop.png)

## How it works without AI

The detector checks each line for promise wording and an ISO deadline. Calendar comparisons assign due states. You decide whether an obligation was fulfilled. Implicit promises and vague dates can be missed.

## Check your installation and choose email options

Mail starts in local preview. No model, account, public endpoint or mail token is needed for the demo. Postmark can deliver alerts. Intake remains pasted text or a trusted folder of .txt files.

[Acceptance test](ACCEPTANCE-TEST.md) · [Postmark setup](POSTMARK-SETUP.md) · [Mail setup prompt](AI-POSTMARK-ENABLEMENT-PROMPT.md)

## Choose how AI is used

- **Default · no model.** Detect dated commitments in text, inspect source evidence and track approaching or overdue work. Leave `OLLAMA_MODEL` unset. No cloud AI account or key is needed.
- **Optional local AI.** A local model can corroborate a line. The original source and the local detector determine which commitments qualify. After the demo, follow [Configuration](CONFIGURATION.md) to select a compatible, locally installed Ollama model. Check that it runs on your machine without remote inference. Unset `OLLAMA_MODEL` and restart to switch AI off.
- **Optional cloud customization.** The supplied app has no cloud AI switch. Use the [cloud AI enablement prompt](AI-CLOUD-ENABLEMENT-PROMPT.md) with a coding assistant to adapt your own copy. Review what would leave your machine and what it would cost before enabling anything.

Your installation assistant is separate from the running app. A hosted assistant may receive what you share with it. Use synthetic records and keep real data and keys outside its workspace. Optional email delivery is a separate choice.

## Install with your AI assistant

Open this folder in your coding assistant. Give it [the setup prompt](AI-SETUP-PROMPT.md) and review its plan. Keep the generated key out of chat.

## Local installation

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

Paste notes or import a UTF-8 text file. Include an explicit promise and one ISO date per line. Review the quoted evidence before acting.

```text
Morgan will send the revised estimate by 2031-02-08.
```

Import UTF-8 text or watch a folder of .txt notes. Each line needs one YYYY-MM-DD deadline and a phrase such as “will”, “must” or “agreed to”. The detector stores an exact source line, filename and line number. It does not infer task completion. Review the source before acting. Resolved commitments stay closed until reopened. The same quote is suppressed across sources. A revised line creates a new record. Resolve obsolete entries yourself.

The default warning window includes today through three days ahead. Set WARN_DAYS to an integer such as 7 before launch. A state change can queue a near-due or overdue alert once per record and state. The optional local model can corroborate a source line but cannot invent a deadline. This independent English rule set can miss promises and mistake reported speech for commitments. No managed mailbox connection, semantic index, portfolio scoring or commercial detector pack is included.

## Operating costs and limits

Use your own machine and storage. Optional costs include hosting, backups, mail routing, Postmark messages and model hardware or electricity. The local preview sends nothing. The app runs only while the process and computer are awake. It has no public network hardening or multi-user administration. Keep separate users in isolated operating-system accounts and separate workspaces.

## Operator guide

- [Install and Docker](INSTALL.md) · [Configuration](CONFIGURATION.md) · [Architecture](ARCHITECTURE.md)
- [Privacy](PRIVACY.md) · [Security](SECURITY.md) · [Known limits](LIMITATIONS.md)
- [Backup and recovery](BACKUP-RESTORE.md) · [Troubleshooting](TROUBLESHOOTING.md) · [Support](SUPPORT.md)
- [Customize with an agent](AI-CUSTOMIZATION-PROMPT.md) · [Upgrade with an agent](AI-UPGRADE-PROMPT.md)
- [Contributing](CONTRIBUTING.md) · [Change log](CHANGELOG.md) · [Notices](NOTICE.md)

Original software is provided under [Apache 2.0](LICENSE). Third-party components retain their own terms. The project name identifies the original distribution. Use your own branding for forks.
