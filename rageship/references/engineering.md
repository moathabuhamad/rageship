# Engineering defaults

Choose a design that fits the domain brief and supported stack. For other product types, derive equivalent choices and tests from the industry's workflow and target platform. [Create missing foundations](bootstrap.md) for a new build.

| Product | Starting design | Acceptance check |
| --- | --- | --- |
| Static site or browser toy | Semantic HTML, CSS and native controls. Add a small module for interaction. Use a static build with no server secret, database, tracker or account by default. | Open on a narrow screen, use the keyboard, reload, check missing assets and inspect the shipped files. |
| App, API or workflow | One supported framework with migrations and server validation. For an unconstrained CRUD app, start with Django, server-rendered forms and PostgreSQL. SQLite fits a local prototype. Shared users need a common authoritative service. Enforce capacity and uniqueness atomically there. | Run a clean migration, reopen a record, exercise a denied request, race two sessions for the last item and recover from a failed write where applicable. |
| Store or subscription | Use hosted checkout in test mode. Store order state and prices on the server. Verify the signed webhook over the original request body. Record provider event IDs and enforce a unique business operation per order in a transaction. | Repeat a valid test event, abandon checkout and simulate out-of-order delivery. No duplicate fulfillment, no benefit from a return URL alone. |
| Game | Prefer the existing engine. For a small browser game start with Canvas and a fixed simulation step. In multiplayer keep inventory, rewards and score authoritative on the server. Validate ownership, bounds and frequency of client requests. | Replay spawn, movement, failure, reset and reconnect. Check duplicate rewards and measure a representative route. |

## Protect the boundary

- Use the framework's password handling and session controls or managed login. Enforce access on the server for every record, including lists, exports and background jobs. Scope queries to the signed-in owner. Deny missing identity. For client-accessible Postgres APIs enable row-level security (RLS) and test policies with real restricted roles. Test two synthetic accounts and a signed-out user.
- Require HTTPS. Use Secure, HttpOnly cookies with appropriate SameSite policy. Keep CSRF protection on cookie-authenticated writes. Default to same-origin access. Limit CORS to intended origins, methods and credentials.
- Validate shapes, sizes and ranges. Prevent SQL injection with parameters and allowlisted identifiers. Keep contextual escaping on to prevent XSS, render text safely and sanitize intentionally supported rich HTML.
- Rate limit login, costly endpoints and write paths by relevant identity and source. Bound uploads, request time and worker concurrency. Test rejection and recovery.
- Keep secrets out of client builds, Git, logs and fixtures. Ignore local .env files, ship placeholders only and use the host's secret store. Disable debug in production. Minimize personal data (PII), restrict retention, encrypt sensitive storage and backups, and test deletion. For children or sensitive audiences keep collection off pending qualified review.
- Lock dependencies. Configure missing [scans and audits](bootstrap.md) and check the source and release bundle. Obtain permission before disclosing private dependency metadata. Keep unverified checks explicit.

## Bound work and recover

- Cap page size on the server. Filter, order consistently with a unique tie breaker and paginate before materializing rows. Use a cursor for deep mutable feeds. Index the access path and inspect query counts as the fixture grows.
- Use atomic constraints for idempotency. Handle only the expected duplicate, propagate other errors and preserve the caller's transaction. Bound retries to transient failures with backoff and an overall deadline. Reconcile unknown outcomes before retrying external writes.
- Set a target workload from expected traffic, peak concurrency and data size. Check latency, errors, memory and connection pool pressure against a baseline with synthetic data. Keep expensive jobs bounded. Add queues or caches only for observed bottlenecks.
- For durable data, schedule backups, assign restore access and rehearse a restore on an isolated copy. Prefer backward-compatible migrations. Define how much change can be lost and how long recovery can take.
