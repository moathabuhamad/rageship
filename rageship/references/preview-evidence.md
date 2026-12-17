# Replay the exact preview

1. Tie feedback to the source ID, revision and starting state. For a first build use a null source. Identify the action, expected change and invariant. Agree on stable required IDs before testing.
2. Exercise the real entry point, including a failure and recovery case when relevant. Compare appearance under the same conditions. A build or screenshot alone cannot verify behavior.
3. Report **Works**, **Failed**, **Mocked** and **Not verified** as applicable. Keep incomplete previews private. Fix and replay invalidated checks.

## Run checks locally

Set `SKILL_DIR` to the absolute directory containing the loaded SKILL.md, `PROJECT` to the project root and `OUT` to a private scratch directory outside that tree. Use the project's approved commands. These examples assume a Python project with an existing journey test. Substitute the actual test runner and acceptance IDs.

```sh
python3 -B "$SKILL_DIR/scripts/verify.py" --project "$PROJECT" --secrets \
  --test "python3 -B -m unittest discover" \
  --journey J1 "python3 -B -m unittest test_checkout.Checkout.test_retry" > "$OUT/run.json"
```

Check exit status and the JSON. Inspect the tests and underlying output separately. A process can exit successfully without exercising the journey. The runner executes trusted commands as arguments without a shell. It does not sandbox them. Review scripts first, use isolated credentials and enforce permissions in the host. Keep commands free of secrets. Child output is discarded. The timeout defaults to 120 seconds per command.

The offline scan flags selected token patterns, private keys, literal credentials and included environment files. Also scan the release bundle and use the project's full secret scanner for history. For a reviewed npm lockfile or fully pinned Python requirements run the corresponding audit only after the owner has authorized sending dependency metadata to the configured registry or advisory service.

```sh
python3 -B "$SKILL_DIR/scripts/verify.py" --project "$PROJECT" --audit npm --allow-network
python3 -B "$SKILL_DIR/scripts/verify.py" --project "$PROJECT" --audit python --allow-network
```

These use installed npm or pip-audit. Missing tools, unsupported locks and unavailable registries leave gaps. Use existing trusted CI results or a supported offline audit if available.

## Bind results to the agreed scope

Copy the [required IDs](../assets/templates/requirements.json) from the accepted brief into a separately controlled file before running checks. Fill the [record](../assets/templates/evidence.json) in scratch storage. Verified rows need the snapshot ID in `revision`, a relative report name such as `run.json` in `evidence` and the report's SHA-256 hex digest in `sha256`. Use `verified`, `mocked`, `not_run` or `failed`.

```sh
REV=$(python3 -B "$SKILL_DIR/scripts/verify.py" --project "$PROJECT" --identify) || exit 2
python3 -B "$SKILL_DIR/scripts/check_evidence.py" "$OUT/evidence.json" \
  --revision "$REV" --requirements "$OUT/requirements.json" --artifacts "$OUT"
```

Repeat identification on the actual candidate. Git snapshots include tracked and non-ignored untracked files. Outside Git the runner omits .git, .venv, node_modules and Python caches. Use an isolated regular-file tree. Capture a separate immutable build digest when ignored inputs or build settings affect the delivered artifact.

Without all three options the checker can validate declarations but cannot report complete required evidence. Exit 0 means the selected checks passed, 1 means incomplete or failed, 2 means invalid input. Digests detect mismatches. Authenticity, relevance and authorization still require trusted sources. If Python is absent, apply the same comparisons manually.
