# Security Policy

## Scope & Current Stage

This repository is currently in the **Prototype (Synthetic Data Only)** stage. Real survivor data must **not** be submitted to any deployed instance of this prototype.

## Non-Negotiable Security Boundaries (SRS Section 10.1 & NFR-01–NFR-25)

- **No secrets in source control:** API keys, database passwords, session secrets, and signing keys must be injected via runtime environment variables only.
- **Hard access boundary:** Anonymous survivor browsing (`Kelela Access`) is isolated from authenticated provider/admin endpoints (`Kelela Connect`).
- **Tenant isolation:** Every provider read/write must enforce `organisation_id` scoping on the server (`NFR-15`).
- **No third-party scripts or trackers:** Survivor-facing pages must never include advertising SDKs, third-party analytics, or external font/script CDNs (`NFR-06`).
- **Stateless assistant gateway:** Prompts and generated answers must not be logged or persisted (`FR-49`, `NFR-02`).

## Reporting a Vulnerability

Do **not** open a public GitHub issue for security vulnerabilities, cross-tenant leakage bugs, or prompt-injection bypasses. Instead, report them privately to the repository maintainers with:

- Affected component (`apps/api`, `apps/web`, `kb/`, or infrastructure)
- Synthetic reproduction steps (never include real user data)
- Impact assessment relative to SRS threat controls
