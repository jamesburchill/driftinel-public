# Check your Driftinel installation

Follow [Install](INSTALL.md) in a new terminal and an empty demo workspace. Keep all integration settings unset. Run the native tests before starting the server. Expect OK. Open the local link, unlock privately and check that four records appear and the scheduler is active.

1. Open the overdue estimate. Confirm the original quote and line number. Mark it resolved and reopen it.
2. Paste “Morgan will send the revised estimate by 2031-02-08.” Use a later future ISO date if necessary. Expect a fifth record.
3. Paste “Just a note.” Expect a rejection and still five records. Check the outbox for local alert previews.

Stop with Ctrl+C and run `.venv/bin/python app.py serve` again with the same DATA_DIR. Unlock and check that the change survived. Do not run init or demo again. Check that no external message was sent. A preview is local.

If anything differs, record the release, Python version, failed step and sanitized error. See [Troubleshooting](TROUBLESHOOTING.md). Do not share a key, email, database or document.

## Optional integration checks

Use the [Postmark guide](POSTMARK-SETUP.md) for this separate trial in a fresh non-demo workspace.

Import “Sam will send the test estimate by YYYY-MM-DD.” Replace the date with tomorrow in your time zone. Expect a Due soon alert with the original line. A different line creates a new record. The same alert is suppressed on repeated checks.

The unit tests mock outbound calls. A successful API response does not prove inbox delivery.

## Verify resumed AI behaviour

Use [AI.md](AI.md) to create a separate local workspace. Import “Once the permit arrives, I’ll take care of the roof repairs.” Expect a tracked condition without a fabricated deadline. Try “Would Thursday at noon work?” in a fresh workspace. Expect no confirmed meeting. Change the due date of a known report, then check that a sender merely saying they sent it does not count as proof. Repeat with a different model only if approved. Compare the decisions and evidence. Wording may vary. Record the provider, model and any discrepancy.
