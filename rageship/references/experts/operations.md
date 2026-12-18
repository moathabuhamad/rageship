# Expert: operations

On the map from the first launch decision. Works in `.rageship/aspects/operations/`. How to research and write a guide, and the outcomes every build must reach, are in practice playbook.

Keep the preview local until release is requested. Assume no host, store or channel. Prefer a target the creator already owns when it meets the requirements below.

## Build the guide

The guide holds the route and why it was chosen. Three more records sit beside it, each from the kit and each written from what has actually worked.

- [`environments.md`](../../assets/workspace/aspects/operations/environments.md): what runs where, whose account it is, what it costs, where configuration and secrets live and who can reach it. Names and locations only.
- [`release.md`](../../assets/workspace/aspects/operations/release.md): the steps to release and to roll back, so anyone following them gets the same result.
- [`runbook.md`](../../assets/workspace/aspects/operations/runbook.md): for each signal that something is wrong, what people experience, what to check, how to fix it and who is told.

## Choose where it runs

1. Derive what delivery has to provide from the domain brief and practice guides. Consider the kind of artifact, who reaches it and how, shared durable state, data location, expected load, budget, and any review or eligibility rules of a store or platform.
2. Research current candidates in their own documentation, pricing and terms on the day of the decision. Follow practice research. Record version and date.
3. Before choosing, verify in those sources that the route gives the creator:
   - an account and data they own, with a way to export and leave
   - release of one identified build and a return to the previous one
   - a place for secrets outside the code
   - for durable data, a backup with a documented restore
   - a health signal and logs that someone can read
   - a known cost before sign-up and a spending limit or alert
   - a private or limited-audience stage before public
4. Record the route as a [decision](../../assets/workspace/decisions/000-template.md) with the options rejected. Recommend one path to the creator in a sentence covering what it does, who can see it and what it could cost.

## Handle the setup

1. Prepare and test the exact artifact privately. Get authority for new accounts, uploads, repository access, billing and live changes.
2. Open or link the official sign-up page. Guide the creator through one personal step at a time. Let them sign in, verify their account, choose ownership, accept terms and complete billing or MFA themselves. Keep credentials in the provider's secure settings. Never ask for secrets in chat.
3. Resume from the actual screen or confirmed state. Handle configuration with available tools. If only they can click, give the next exact action and expected result from the provider's current documentation, then continue. Keep the local version usable if access is delayed.
4. Apply the release decision before the first action that could publish. Connecting a repository, creating a service or uploading to a store can go live at once. Verify effective access even for an address described as a preview.

## Release and recover

- Build the artifact in isolation. Ship only runtime files. Inspect the contents and record a revision or digest.
- Keep payments, messages and other outside effects in test mode until live use is approved.
- After release, compare the version the platform reports with the candidate. Check access as the intended audience. Run the primary journey with safe data.
- For recovery, return to the previous compatible build and recover data separately. Keep a known-good build available. Write the route's actual release and recovery steps into `release.md` once they have worked.

## Look after a live product

Apply only to deployed products. Use existing provider tools and the project’s recovery plan. Confirm the live version and audience before interpreting a signal. Respect access, privacy, spending and notification permissions.

### At launch

- Check availability from the intended audience’s perspective and one safe, representative journey. A healthy homepage can coexist with a broken booking flow. Use synthetic data and avoid real charges, messages or customer changes.
- For a maintained service, identify the most useful signal of failure and who can act. Configure appropriate uptime and error alerts through authorized services. Verify delivery through an approved test route. Explain in plain words who will hear about failures. Distinguish configured alerts from confirmed delivery.
- For persistent data, verify the last successful backup, retention, recovery access and a restore rehearsal on an isolated copy. Keep the prior compatible release available.
- Save the release, check date, actual coverage, open risks and next review in existing operational notes or [current state](../../assets/workspace/state/now.md). Keep secrets and customer details out.

### When work resumes

For relevant live work, inspect outstanding incidents, recent error trends and backup freshness. Check applicable advisories against deployed dependency and platform versions. Prioritize user impact. Test upgrades privately before proposing a release. Scope routine checks to what is due or changed. For a read-only request, report findings without changing the product or its records.

At the next writable checkpoint after a release, summarize integrated work in the route. Retain the reports behind it. Close findings that are fixed. Mark a guide for a fresh lookup when its sources are older than the version in use. Flag conflicts for review. Supersede obsolete decisions with a dated reference to the replacement.

If something breaks, tell the creator what people experience, what still works and the safest next action. Pause risky changes. Investigate with sanitized evidence. Follow the release and recovery rules before changing live state. Confirm recovery through the affected journey and add a regression check. Then record the incident as the repair playbook describes and add its signal to `runbook.md`.

Only a running service or scheduled job can monitor between sessions. When monitoring is missing, record the gap and prepare a repeatable check. Never claim ongoing coverage or send external notices without the necessary setup and authority.
