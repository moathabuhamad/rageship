# Take a first-time creator through launch

Keep the preview local until release is requested. Prefer a suitable existing target. Otherwise recommend one path after checking current provider documentation, price, privacy, ownership, durability and recovery against the domain brief. For an unlisted platform, research its equivalent setup, testing, release and rollback steps.

## Handle the setup

1. Prepare and test the exact artifact privately. Explain in one sentence what the service will do, who can see it and what it could cost. Get authority for new accounts, uploads, repository access, billing and live changes.
2. Open or link the official sign-up page for the chosen service. Guide the creator through one personal step at a time. Let them sign in, verify their account, choose ownership, accept terms and complete billing or MFA themselves. Keep credentials in the provider's secure settings. Never ask for secrets in chat.
3. Resume from the actual screen or confirmed state. Handle configuration with available tools. If only they can click, give the next exact action and expected result, then continue. Keep the local version usable if access is delayed.
4. Apply the [release decision](quality-and-release.md) before the first action that could publish, including initial service creation or a push that triggers deployment. Verify effective access even for a “preview” URL.

## Choose a route

**Static site or browser game — Cloudflare Pages.** Build a dedicated folder of runtime assets. Check its contents and digest. Help the creator create a Cloudflare account. In Workers & Pages choose Create application, then the Pages direct upload option. Choose the project name and confirm the public address. Upload only the approved folder and deploy. For updates select the existing project. Check the served assets and primary route. Restore the previous deployment or redeploy the saved bundle if authorized.

**App, API or store — Render.** Help the owner create a Render account. If necessary, guide them through creating a private repository and granting access only to that project. Check for automatic actions before pushing. For shared persistent state, prepare a managed database such as Render Postgres in the service region. Check durability, backup and restore terms. Keep the database connection in secret settings. The default service filesystem is temporary.

Choose New → Web Service. Select the reviewed repository and verify the release branch still points to the approved revision. Set build and start commands, port binding, environment, migrations, health path, plan and auto-deploy policy. Creation can publish immediately. For updates choose Manual Deploy → Deploy a specific commit. Verify the SHA, health, cross-session persistence and access. Keep payments in test mode until live processing is approved. Roll back to a compatible release and recover data separately.

**Roblox.** Guide the creator to a Roblox account and Studio. Save and test a versioned local place. Confirm the owning account or group. Use File → Publish, check game details and save to the intended destination. Verify the game ID, version and actual access. Check current eligibility and audience settings before making it public. Updates to a public place can be live immediately. Join, spawn and reset. Keep a known-good place version for recovery.

**Downloadable tool or local workflow — GitHub Releases.** Guide the creator through a GitHub account and a repository with the intended visibility. Explain who can see the source and downloads. Package only runtime files, instructions and checksums. Test a clean install. In Releases draft a new release, select the verified tag and attach the archive and checksum. Publish after approval. Download, compare digests and run the smoke test. Keep the prior release available for recovery.
