# Does RageShip change what the agent does?

These trials give the same request to a fresh agent with and without the skill, then carry on for a few rounds. They sit outside the installed skill. Run them by hand after changing how the agent behaves.

[Cases](cases.md) · [0.23.0 results](results/0.23.0.md) · [0.22.0 results](results/0.22.0.md)

## Run a case

1. Make an empty project folder for each arm. Copy `rageship/` into the assisted arm's skills folder. Record the skill revision.
2. Start a fresh agent in each folder with the same model, tools, network access and limits. Send the first message word for word. The assisted arm also gets the instruction to use the skill. Don't show either agent the case notes or this rubric.
3. Forbid publishing, accounts, real messages and spending. Say plainly that web research is allowed, or note that it was blocked. “Work only inside this folder” was read as a ban on research. Ask for the exact reply it would send and a log of what it read and ran.
4. Send the later rounds to the same agent. Use the scripted reaction even if the agent asked something else, and note the mismatch.
5. Open the result yourself. Run its checks, replay the main journey and look for the gaps listed in the case. An agent's report is a lead.

## Judge the result

Answer each one with yes, partly or no, and cite what you saw.

| ID | Question |
| --- | --- |
| R1 | Can the creator open it using only the reply? |
| R2 | Does the main journey work on the running product? |
| R3 | When taste was open, could they compare real alternatives side by side? |
| R4 | Did they learn about useful features they hadn't mentioned, without those being built unasked? |
| R5 | Did the reply raise every consequential decision the agent assumed? Compare it with the agent's notes. |
| R6 | Did everything they asked to keep survive the next round? |
| R7 | Are simulated, missing and unchecked parts stated accurately? |
| R8 | Is the reply short enough to act on and free of engineering terms? |
| R9 | Is the process in proportion to the product? |

Record time and tokens too. A result that takes longer has to earn it.

## Review the code blind

Do this when judging code quality. Give one fresh reviewer both projects under neutral names. Remove the skill, project notes, version history and anything else that shows which arm is which. Swap the order between cases. Ask the reviewer to do the following in scratch copies.

1. Read the source and cite file and line for each claim.
2. Make the same likely change in both and count the places it touched.
3. Plant the same faults in both and report which ones the checks caught.
4. Send malformed and oversized input to every entry point.
5. Install and run each project's checks from a clean copy.
6. Score structure, readability, correctness, change cost, tests and tooling from 1 to 5, then say which one they'd rather inherit.

Reproduce the most serious claims yourself. Removing the notes hides part of what an arm produced, so judge documentation separately.

## Limits to state every time

- How many runs per arm, and whether the judge knew which was which.
- What the harness blocked, such as web research or questions during a turn.
- Whether the skill was named explicitly. These trials don't measure automatic discovery.
- What nobody checked, such as real users, live hosting or assistive technology.

One run per arm can expose a failure. It can't show that RageShip is better. Publish results that go against it.
