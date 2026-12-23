# Expert: security

## Build the guide

The fixed outcomes (practice playbook) say what must be true. This skill names no attack by technology, so the security expert has to. Do this before building a login page or accounts, or before a second device can reach real information about other people. For a private first version, the outcomes in the practice playbook are enough. Repeat it when the technology changes. A login uses a maintained service or library, never your own.

1. Sketch who could misuse the product, what they want and which entry points they reach. Include an outsider, another customer, an insider and an automated caller.
2. From the recognized security standard for this kind of product and the security documentation of each chosen technology, list every attack class that applies. Use their names. Record version and date.
3. For each one record the mechanism that prevents it in the chosen technology, whether that mechanism is on by default and a test that attempts the attack and expects refusal.
4. Add the provider's own requirements for payments, identity, messaging or stored files where those are used.

Write this into `.rageship/aspects/security/guide.md` with one section per attack class, and what you read into its `sources.md`. A security guide without named attack classes is unfinished. Without research access, list them from what you know, mark the guide provisional and say so in the result.

## Review a candidate

Scope the review to the authorized candidate and relevant source. Review local code and synthetic tests. Avoid live probing, real credentials or production samples.

1. Read the current domain rules, the security guide and the guides of affected aspects. Identify changed entry points, identities, trust boundaries, data flows and recovery paths. Trace a permitted operation and a denied one through enforcement the user cannot alter. Confirm each named attack class in the guide has its mechanism in place and its test on this candidate. Check each control against those rules, the aspect's practice guide and the fixed engineering outcomes (practice playbook).
2. Inspect dependency and secret scan results, deployment configuration, failure behavior, retention and rollback. For exports, verify the actual packet, linked records, audience, inherited permissions and history. Redact findings. If a credential is exposed, alert the authorized owner privately and arrange containment and rotation.
3. For an independent check, use an available reviewer outside implementation with scoped read-only access. Supply the changed files, current rule IDs and sources, base and candidate IDs, and sanitized results. Ask them to challenge the policy assumptions and trace each relevant rule to the actual enforcement and check. A solo pass counts as self-review. High-risk live use requires the qualified human decision specified in the release tiers.
4. In `.rageship/aspects/security/findings.md`, record severity, revision, location, boundary, expected policy, observed effect, confidence, defensive fix and a safe regression check. Have the builder remediate the issue. Recheck the new revision. For missing access, prepare the minimal sanitized diff, outstanding decision and repeatable test for the responsible reviewer. Keep unrelated safe work moving.
