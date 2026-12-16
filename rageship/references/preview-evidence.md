# Attach feedback to the exact preview

1. **Anchor** an intentional feedback turn to the preview ID and revision, the named screen/scene or variant, and the observed starting state. Paraphrase the relevant feedback without retaining a raw recording. If the creator is already looking at a different version, confirm the target only when the difference could change the work.
2. **Trace** the request to a short acceptance journey: start state, user action, expected result. Record nearby behaviors that must remain unchanged. Preserve originals and create a new revision. Unrelated requests remain separate, not silently scoped into the patch.
3. **Replay** through the creator's actual entry point on the resulting revision, in comparable conditions. Capture observable evidence from the environment, e.g. browser or engine test output, screenshots for layout, measured metrics, or a dated human test record. Pair appearance evidence with behavior evidence when both matter. A passing build, landing-page screenshot, or successful deployment cannot stand in for the journey. Run pertinent failure and recovery cases, too.
4. **Report** a small evidence card: **Works**, **Mocked**, and **Not verified**. Link the preview and evidence only where authorized. No terminal output unless requested. Re-check after a change invalidates prior evidence. Separate requirements-fit review from code-quality review and evaluate the final integrated revision.
5. **Decide separately:** private preview, public release and optional marketing are different actions. Follow [release checks](quality-and-release.md). If asked for go-to-market help, draft a small beta plan, release notes, or a launch message from proven capabilities; do not post, contact people, or release without authorization.

## Optional local consistency check

Use `python3 scripts/check_evidence.py path/to/evidence.json` before presenting claims for a versioned preview. If Python is unavailable, apply the same checks manually. The checker validates the record, not the underlying artifact, product, or approval. Keep the record in existing project docs or local storage.

Minimum example:

```json
{
  "source_preview": {"id": "garden-preview", "revision": "draft-12"},
  "candidate_revision": "draft-13",
  "feedback": "Keep the pottery signup button visible on mobile.",
  "journeys": [{
    "id": "phone-signup",
    "scenario": "At 390px, open the signup and recover from an invalid email.",
    "required": true,
    "status": "verified",
    "revision": "draft-13",
    "evidence": "Local browser test output: phone signup"
  }]
}
```

Allowed statuses: verified, mocked, not_run, failed. An incomplete required check blocks the evidence gate, not the ability to share an explicitly private preview.
