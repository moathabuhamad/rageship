# Synthetic preview evidence

Run this from the repository root:

```sh
python3 rageship/scripts/check_evidence.py examples/preview-evidence.json
```

The example intentionally returns exit status 1: the record is valid but its required journey has not been run. In your own project, record a result only when you have evidence from the candidate revision. Exit status 0 means the record is internally complete, not that tests actually ran or that publishing is approved. Exit status 2 means invalid input. See [preview evidence](../rageship/references/preview-evidence.md) for the fields and workflow.
