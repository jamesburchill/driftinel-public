# Privacy and deletion

The SQLite file stores records, inputs, import digests, outbox contents and any generated attachments. There is no automatic expiry. Remove individual records from their detail page. Previously delivered mail, calendar copies, exported files, related records, history in aggregate mail, deduplication hashes and backups may survive. Review processed files and backup retention separately.

For complete retirement stop the service, revoke integration keys, remove inbox access, export anything required and confirm the exact workspace, volume, exports and backups before deleting them. This is a local workspace with no hosted account to close. The operator is responsible for lawful access, retention and notice. Optional integrations may disclose data to DNS resolvers, mail providers and model servers.

## Inference data

Local inference uses a loopback request. Cloud processing can disclose the current message, supplied metadata, attachment names and a summary of up to 50 prior records. Reply review includes the supplied outgoing text. Selecting a provider also affects unattended imports. No automatic failover occurs. Stop the scanner before changing provider. Mail delivery and inference have independent settings. See [AI.md](AI.md).
