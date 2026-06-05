# Security

This template intentionally contains no real secrets and no production data.
Values in `.env.example` are placeholders only.

## Secrets

- Store real secrets in `.env`, a deployment secret store, or the hosting
  platform configuration.
- Never commit `.env`, API keys, database passwords, access tokens, private
  prompts, customer exports, or KI provider credentials.
- Rotate credentials if they are accidentally exposed in logs or commits.

## Data Handling

- Treat prompts, completions, embeddings, files, and generated outputs as
  application data.
- Keep production data out of local fixtures unless it is explicitly approved
  and anonymized.
- Add retention rules before storing KI interaction history.

## Application Controls

- Add authentication and authorization before exposing product APIs beyond
  health checks.
- Validate all external input at API boundaries.
- Keep server-only configuration out of `NEXT_PUBLIC_*` variables.
- Prefer scoped service accounts for KI providers, databases, and deployment
  integrations.

## Operations

- Do not delete Docker volumes unless a deliberate data reset is approved.
- Review dependency updates before promoting them to production.
- Keep deployment logs free of secrets and customer data.
