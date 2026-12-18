# Security

Use the application on localhost. It is not hardened for unrestricted public hosting. Keep debug disabled; never commit .env, credentials or private uploads. Uploads are processed in memory and the app does not intentionally persist them. A decoded pixel-size check and request-size limit reduce but do not eliminate resource-exhaustion risk; do not expose the development server publicly.

For vulnerabilities in a published repository, use GitHub private vulnerability reporting if enabled or contact maintainers privately. Do not post secrets or exploit details in public issues. No security response SLA is promised.
