# Data handling

Each verification sends one email address, an opaque event ID, the deep-check flag and the workspace API credential over HTTPS to EmailValidly at www.emailvalidly.com/v1/verify. The service uses these to verify the address, authenticate the workspace, deduplicate retries and apply usage limits. Deep checks can expose the address to the destination mail server during a mailbox probe.

The plugin has no local database, analytics, logging or additional recipients. Dify stores the provider key and may retain workflow inputs and results, including the email address. Review workspace logging and retention before processing personal data. The response includes verification results and can include the original address. Only process addresses you have permission to verify. Use opaque event identifiers without personal details.

See [EmailValidly’s privacy policy](https://www.emailvalidly.com/privacy) for service details. Contact hello@emailvalidly.com for data questions.
