# Driftinel mail setup prompt

Copy the following into your coding assistant.

> Help me configure Driftinel in my own installation. Read AGENTS.md and the referenced guides, POSTMARK-SETUP.md, ACCEPTANCE-TEST.md and PRIVACY.md. Start in local preview. Offer outbound alerts only. Keep .txt intake local. Show me the plan, what leaves my machine, costs and rollback before making changes.
>
> Use a fresh synthetic workspace. Never display, collect or commit mail credentials, webhook URLs with credentials, workspace keys or private records. Let me enter secrets privately. Obtain approval before changes to external services, DNS, network exposure, paid actions or submitting anything to Postmark, including test requests. Keep AI off. Run the offline tests first.
>
> For an approved outbound trial use the provider test token with synthetic data only. Import “Sam will send the test estimate by YYYY-MM-DD.” Replace the date with tomorrow in your time zone. Expect a Due soon alert with the original line. A different line creates a new record. The same alert is suppressed on repeated checks. Distinguish API acceptance, delivery and receipt. Report what you verified and what remains untested. Leave external access disabled unless I explicitly ask to keep it.

For an isolated mail test set AI_PROVIDER=off. To process new mail with inference, review [AI.md](AI.md) and restart the relevant processes with matching provider settings. A cloud model may receive imported content independently of SEND_MAIL.
