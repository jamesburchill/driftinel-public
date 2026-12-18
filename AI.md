# Driftinel inference guide

## 1.0.0-rc.4 · Resuming the original AI logic

This release resumes the preliminary logic developed for Driftinel before the public editions. The first public releases emphasized a model-free demonstration. In a normal workspace, AI once again performs the interpretation. The model reads correspondence for promises, conditions and changes. It compares new evidence with tracked work, including commitments without a date, and preserves source quotes for review.

Local inference is the default. You can select a compatible cloud model without changing the code or choose a limited manual mode. The synthetic demo remains model-free.

## First local run

Use the [native installation](INSTALL.md) and complete the offline demo separately. Install [Ollama](https://ollama.com/) on the same computer and start it. Select local weights that fit your machine and licence requirements. The example model supports structured JSON. Downloading weights needs internet access and disk space.

```sh
ollama pull qwen3.5:latest
ollama list
```

In a clean terminal, from the project root with dependencies installed, choose an unused directory. Keep the workspace key private.

```sh
export DATA_DIR="$HOME/.local/share/driftinel-ai"
export AI_PROVIDER=local
export OLLAMA_MODEL=qwen3.5:latest
.venv/bin/python app.py init
.venv/bin/python app.py serve
```

Open the printed loopback address. Unlock and look for “AI · local”. To restart, repeat the exports and serve command only. The model runs when you import material. The app uses Ollama on 127.0.0.1:11434. Verify the daemon uses local weights and disable remote inference in the daemon if required. The application rejects model names containing cloud. OLLAMA_THINK defaults to no, which requests think=false. Set OLLAMA_THINK=yes to omit the override for models that need their own default.

Paste an update, import UTF-8 .txt notes or use a .json message with sender, recipient, timestamp and attachment names. The most recent 50 records provide context for matching. Source quotes must match the current text, allowing whitespace and typographic quotation differences. Older updates cannot supersede a newer timestamp. Confirmed meetings, proposed arrangements, completion claims, cancellations and delivery evidence receive distinct treatment. Closed records stay closed until manually reopened. Use a message per file and a timestamp with offset for reliable ordering.

## Check with synthetic data

Import “Once the permit arrives, I’ll take care of the roof repairs.” Expect a tracked condition without a fabricated deadline. Try “Would Thursday at noon work?” in a fresh workspace. Expect no confirmed meeting. Change the due date of a known report, then check that a sender merely saying they sent it does not count as proof.

## Choose a cloud provider

For an AI request the serialized text limit is 32,000 characters. Actual context limits depend on the model. Use a trusted HTTPS endpoint implementing [Chat Completions](https://platform.openai.com/docs/api-reference/chat/create), bearer authentication and strict JSON Schema responses. Providers with a different API need a compatible gateway. Check retention, jurisdiction, authorization and cost before enabling uploads. The provider can receive the current message, supplied metadata, attachment names and a summary of up to 50 prior records. Reply review includes the supplied outgoing text. The service can process watched files automatically. Disconnect INBOX during trials.

Stop the app, use a separate non-demo workspace, and inject AI_API_KEY into the process environment with your secret manager. Never paste a credential into a prompt, tracked file or command history. Replace the placeholders before starting.

```sh
unset INBOX SEND_MAIL
export AI_PROVIDER=cloud
export AI_CHAT_URL='https://provider.example/v1/chat/completions'
export AI_MODEL='your-compatible-model'
export AI_ALLOW_UPLOAD=yes
.venv/bin/python app.py serve
```

Confirm “AI · cloud” and repeat the synthetic check. A cloud account can incur charges. The endpoint is supplied by you. Redirects are disabled. The app never falls back to another provider. An invalid or incomplete response can stop an import. Check the review folder before retrying. A provider may silently truncate input. Split large sources and check every result.

## Switch back or work manually

Stop the service. Remove any persistent cloud injection and restart in the same workspace after running

```sh
unset AI_API_KEY AI_CHAT_URL AI_MODEL AI_ALLOW_UPLOAD
export AI_PROVIDER=local
```

Set AI_PROVIDER=off for manual mode. The supplied Compose demo sets off because its loopback belongs to the container. Use the native path for inference. A database initialized with demo stays in manual mode and refuses cloud operation. Create a separate workspace for AI. Switching providers affects future imports. It does not reprocess existing records or erase provider copies.

An attachment name can support evidence of delivery. It cannot verify a file’s contents. Check names, dates, scope and recipients. Uncertain or unmatched cases can need manual reconciliation. No direct mailbox login, automatic reply, hosted supervision or account management is included. Manual mode uses a narrower English rule with an explicit promise and ISO date on the same line. It accepts .txt only.

## Message history and reply review

Import this shape as a .json file. Only text is mandatory. Filenames are evidence of presence only.

```json
{"text":"Leave the estimate with me. You’ll have it by March 12, 2031.","from":"Sam","to":"Jo","sent_at":"2031-03-01T10:00:00-05:00","subject":"Estimate","attachment_filenames":[]}
```

Optional fields include mailbox_address and reply_message_ids. A risk assessment can queue an owner alert. WARN_DAYS controls the approaching window, three days by default. Due-state checks use calendar dates. A message with no supported claim returns a review notice. If there is existing work, an empty extraction can trigger a second check for cancellations.

To review a reply, run `.venv/bin/python reply.py examples/reply.json` in your AI environment. A reply request produces a proposed draft for manual review. An answered request requires a matching ID and exact quote from later_sent. Add entries such as `{"id":"reply1","body":"I approve the revised contract."}` to that array to test the distinction. The command reads one JSON file and writes to your terminal. It neither sends nor saves replies. It uses the shell’s provider settings independently of the demo database.
