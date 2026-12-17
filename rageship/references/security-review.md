# Defensive review

Scope the review to the authorized candidate and relevant source. Review local code and synthetic tests. Avoid live probing, real credentials or production samples.

1. Identify changed entry points, identities, trust boundaries, data flows and recovery paths. Trace a permitted operation and a denied one through server-side enforcement. Check session, input, storage, output and logging controls against the applicable engineering defaults.
2. Inspect dependency and secret scan results, deployment configuration, failure behavior, retention and rollback. For exports, verify the actual packet, linked records, audience, inherited permissions and history. Redact findings. If a credential is exposed, alert the authorized owner privately and arrange containment and rotation.
3. For an independent check, use a reviewer outside implementation with scoped read-only tools. With the Claude plugin, select the RageShip reviewer for the exact changed files and sanitized evidence. Supply the intended rules and base and candidate IDs. Never treat model agreement as proof. High-risk live use requires the qualified human decision specified in the release tiers.
4. Record severity, revision, location, boundary, expected policy, observed effect, confidence, defensive fix and a safe regression check. Have the builder remediate the issue. Recheck the new revision. For missing access, prepare the minimal sanitized diff, outstanding decision and repeatable test for the responsible reviewer. Keep unrelated safe work moving.
