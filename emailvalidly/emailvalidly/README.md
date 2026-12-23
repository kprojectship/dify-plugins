# EmailValidly for Dify

Use [EmailValidly](https://www.emailvalidly.com/) to check an email before a signup or CRM import. Each new verification can use your daily allowance or a paid credit. The plugin does not send marketing email or change your list.

## Setup

1. Create a workspace API key following the [API guide](https://www.emailvalidly.com/email-verification-api). Store the key in the provider credential field. Setup only checks the format. Your first verification authenticates with the service.
2. Allow outbound HTTPS to www.emailvalidly.com on port 443. Add Verify Email Address to your workflow.
3. Map one authorized address and its unique form submission ID, for example `form_928319`. Use 8–100 ASCII letters, digits, underscores or hyphens. Leave deep checks off unless you have an eligible plan and need SMTP and catch-all signals.
4. Route the returned text status or inspect the JSON response. For example, ask for a correction on `invalid`, review `risky`, and keep `unknown` separate for later retry. A `likely_valid` address passed basic routing checks. Even `valid` does not establish consent or guarantee delivery.

For a timeout, retry the same event ID and inputs. A new ID may consume another credit. Use a separate ID for a changed address or mode. The plugin does not follow redirects or automatically retry.

[Source](https://github.com/kprojectship/dify-plugins/tree/add-emailvalidly-0.0.1/emailvalidly/emailvalidly) · [Pricing](https://www.emailvalidly.com/pricing) · [Data handling](PRIVACY.md)

Support: hello@emailvalidly.com
