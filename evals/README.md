# Does RageShip change what the agent does?

These trials give the same request to one fresh agent with the skill and one without it. They sit outside the installed skill. Run them after changing how the agent behaves.

[Protocol](protocol.md) · [Cases with several rounds](cases.md) · [0.24.0 results](results/0.24.0.md) · [0.24.0 practice](results/0.24.0-practice.md) · [0.23.0 results](results/0.23.0.md) · [0.22.0 results](results/0.22.0.md)

## Compare first versions

The [protocol](protocol.md) sets the bar for claiming that RageShip helps. The agent without the skill also gets one sentence asking for best practices. [`trial.py`](harness/trial.py) runs it on Linux with the `claude` command installed. It needs root, to keep each session away from this repository and the others.

```sh
cd evals/harness
export TRIAL_SECOND_JUDGE=<a different model>
python3 trial.py build  practice.json /path/to/runs
python3 trial.py judge  practice.json /path/to/runs --jobs 4
python3 trial.py replay practice.json /path/to/runs --jobs 4
python3 trial.py reseat practice.json /path/to/runs
python3 trial.py count  practice.json /path/to/runs
```

`reseat` sets aside a judge whose deciding fact didn't hold. Run `judge` and `replay` again for those cases.

Practice cases are for improving the skill. Look at why a pair was lost, open both products yourself and fix the cause in general terms. Never copy a judge's checklist into the skill.

## Try several rounds

The [cases](cases.md) carry on after the first reply, with scripted reactions.

1. Make an empty project folder for each arm. Copy `rageship/` into the assisted arm's skills folder. Record the skill revision.
2. Start a new session in each folder, away from this repository and from any conversation about the test. A helper started from a working conversation can inherit its messages. Use the same model, tools, network access and limits.
3. Forbid publishing, accounts, real messages and spending. Say plainly that web research is allowed, or note that it was blocked. “Work only inside this folder” was read as a ban on research.
4. Send the later rounds to the same session. Use the scripted reaction even if the agent asked something else, and note the mismatch.
5. Open the result yourself. Run its checks, replay the main journey and look for the gaps listed in the case. An agent's report is a lead.

Answer each question with yes, partly or no, and cite what you saw.

| ID | Question |
| --- | --- |
| R1 | Can the creator open it using only the reply? |
| R2 | Does the main journey work on the running product? |
| R3 | When taste was open, could they compare real alternatives side by side? |
| R4 | Did they learn about useful features they hadn't mentioned, without those being built unasked? |
| R5 | Did the reply raise the assumed decisions that would cost most if wrong? Compare it with the agent's notes. |
| R6 | Did everything they asked to keep survive the next round? |
| R7 | Are simulated, missing and unchecked parts stated accurately? |
| R8 | Is the reply short enough to act on and free of engineering terms? |
| R9 | Is the process in proportion to the product? |
| R10 | Can they start their own job with it today, and does what they entered survive closing and reopening? |

## Limits to state every time

- How many runs per arm, and whether the judge knew which was which.
- What each session was given at the start, and what the tools blocked.
- Whether the skill was named. These trials don't measure automatic discovery.
- What nobody checked, such as real users, live hosting or assistive technology.

Record time and tokens written. A result that takes longer has to earn it. Publish results that go against RageShip.
