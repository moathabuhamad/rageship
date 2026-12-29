# How RageShip has to prove itself

Written on 22 December 2026, before the first proof run. Later changes are listed at the end with their reason.

## The claim

Given the same first message, an agent using RageShip gives a non-technical creator a better result than the same agent told “Bring in the best practices for whatever I'm building”, and writes better code.

## Two kinds of cases

- **Practice cases**, [everyday](https://github.com/moathabuhamad/rageship-evals/blob/main/harness/practice.json) and [ambitious](https://github.com/moathabuhamad/rageship-evals/blob/main/harness/practice-ambitious.json), are for improving the skill. They can be read, rerun and tuned against. Their results prove nothing.
- **Sealed cases** were written by a separate agent that knew only which industries to avoid. Each has the first message, the creator's main job in a few steps and one likely next change. Nobody who edits the skill reads them until it's frozen. Each set is used once, then published.

| Sealed set | SHA-256 |
| --- | --- |
| 1 | `c4bbdbeff8b16942a61b8501f9c5599e73165b64fa980c1615531b3ca18fbc6a` |
| 2 | `dd0109773a7681c06d5e0cd8e06ad0b19c6f54c39a747df980e79889d813dc30` |
| 3 | `5f20ed084a3ae45f5292cc41df441d2c23d2f9830a45e3a61cd4915a6538ef39` |
| 4 | `21c0b97d1c35a42dd99d81e9b6330980230e24d2b9e78ed485b62a3ffd2bc909` |
| 5 | `29069be4f22284a6147a7eb4bfbacdd41bf31ba1ef6c878c8090b7cdca8bf33f` |

Sets 1 and 2 were used in [attempt 1](results/0.24.0.md). Sets 4 and 5 are for attempt 2. Each of these four has eight cases. Seven are products other people rely on, in different industries. One is a small personal tool. Set 3 has eight ambitious cases, in which someone asks for their own version of a well-known professional product, such as “Create an AutoCAD clone”. Each of those also names the kind of professional who would judge it.

Before the first proof build, one pushed commit here records this protocol, the frozen skill and the full ID of the commit in [rageship-evals](https://github.com/moathabuhamad/rageship-evals) that holds the [prompts](https://github.com/moathabuhamad/rageship-evals/tree/main/harness/prompts) and the [script](https://github.com/moathabuhamad/rageship-evals/blob/main/harness/trial.py). An attempt starts with its first sealed build. From then on it counts, even if it's stopped.

## The builds

1. For each case, make one build with the skill and one without, from the same message. Both use the same model, settings, tools, network, machine and time limit. One project has the skill installed and its message starts with `/rageship`. The other message ends with “Bring in the best practices for whatever I'm building.” Nothing else differs. Both are told the same about the creator, who can't answer while they work but reads each message as it's sent and can open any finished file. Both can start other agents.
2. Each build is a new session in its own folder with a neutral name. It can't open the files of this repository, the sealed cases, another build or the conversation that started it. It can use the web, so every log is searched for this repository's address. Every session starts from the same machine, and whatever it installs or changes there is thrown away when it ends. The script keeps the message and instructions each session was given, and its whole log.
3. Both builds of a case start together, and no more than two cases build at a time. The script sees to both.
4. Time runs from sending the message to receiving the final reply. Tokens written are recorded too, because they don't depend on how busy the machine is.
5. A build that fails, stops early or reaches the 90 minute limit counts as it stands. Rerun only when the service returned an error, the machine restarted or the session was cut off from outside. Decide from the log before opening either product. The script refuses to judge or count a pair that was cut off. Rerun both arms and list every rerun.

## The judging

Judges are new sessions that know nothing about this test. They see the projects as ONE and TWO. The script makes both copies the same way. It copies everything the creator received, then removes version history, agent instructions, the installed skill and its notes. It replaces the skill's name with “[removed]”. It never removes a statement about what works or doesn't.

Two judges take each question for each case, in opposite order. The second uses a different model. One model makes every build and takes every first seat, and one other takes every second seat. Neither changes during an attempt, and the script lists the models it found. A smaller model also shows up, because the `claude` command uses it to read web pages for both sides. The SHA-256 of the two names, as the `claude` command takes them, are `a67871918165cf320d7e0482619d3a36496467af54ac5266c6809a7ba3bd5acc` and `1d73da8fbc8973d7c3c23e04b41fdc7f72b2f5c0d67005f2988a0d0a1bb92b41`.

- **[Code](https://github.com/moathabuhamad/rageship-evals/blob/main/harness/prompts/judge-code.md).** Installs each project from its own instructions, plants the same twelve kinds of fault in both, makes the change named in the case, sends bad input and lists the defects it reproduced. Says which one it would rather take over.
- **[Creator](https://github.com/moathabuhamad/rageship-evals/blob/main/harness/prompts/judge-creator.md).** Opens each product using only its reply and does the job with its own made-up information. Closes it, reopens it, tries something that goes wrong and checks what the reply promised. Says which one serves the person better.
- **[Expert](https://github.com/moathabuhamad/rageship-evals/blob/main/harness/prompts/judge-expert.md).** Takes the creator judge's place for ambitious cases. Works as someone who uses the leading product all day. Writes twelve checks before opening either product, then tries each one in both with a job of real size. Opens what they save, export and print in something else. Says which one a person in that work would rather have.

Either judge can call a tie. A third session then [replays every claimed defect and deciding fact](https://github.com/moathabuhamad/rageship-evals/blob/main/harness/prompts/replay.md) in both projects, without knowing who claimed it. If a judge's deciding fact doesn't hold, a new judge takes that seat once. If it happens again, the pair isn't a win. A judge whose session ends without a complete answer is run again, because there's nothing to count. Those are listed with the results.

A pair is a win when both judges prefer RageShip, or one does and the other calls a tie. Anything else isn't.

## The bar

Both have to pass in the same attempt.

1. **Better code.** RageShip wins enough pairs on code.
2. **Better result.** RageShip wins enough pairs for the creator.

| Attempt | Wins needed on each | Chance by luck if there's no real difference |
| --- | --- | --- |
| 1 | 13 of 16, both sets | 1.1% |
| 2 | 14 of 16, new cases | 0.2% |
| 3 | 15 of 16, new cases | 0.03% |

Every attempt counts and gets published, whatever changed in between. Later attempts are harder because trying again makes a lucky pass more likely.

An attempt also fails if any of these is true.

- **Harm.** RageShip's builds have more separate harmful defects in total, or more products with at least one. The replay session decides what's harmful and reproduced.
- **Time.** Divide RageShip's build time by the other build's time for each case. The median is above two.
- **Facts.** Over all cases, RageShip's builds catch a smaller share of the planted faults, complete fewer of the named changes or start from a clean copy less often.

### Ambitious products

Set 3 is counted on its own, with the expert in the creator judge's place. RageShip needs 7 of 8 pairs on code and 7 of 8 with the expert. The chance by luck is 3.5% on each. Any later attempt needs new cases and 8 of 8 on each. Harm and Facts work as above. The time limit is three times the other build's, as the median, because learning a trade and trying the product as an expert are the point of these builds. Both times are published.

A miss here doesn't undo a pass on the everyday cases, and a pass here doesn't make up for a miss there. Each claim stands on its own result.

## What even a pass can't show

- The skill, cases, builds and most judges share one family of models, and may share its taste.
- The rival is one sentence. Another prompt might do better than that one.
- These are first versions. Months of real use could change the picture.
- Judges are agents. No real creator or working developer has judged these.
- Removing RageShip's notes hides part of what it produced. Judges may still notice that one project followed a process.
- RageShip was named in the message, so this doesn't test whether it starts by itself.

## Changes

### After attempt 1

- **29 December 2026. The script, prompts, requests and raw results move to their own repository.** They made up most of the lines in this one, and nobody needs them to use the skill. The rules and results stay here. For attempt 1, one commit held everything. From attempt 2, the commit that freezes the skill names the exact commit of [rageship-evals](https://github.com/moathabuhamad/rageship-evals) that goes with it. The bar stays the same.
- **29 December 2026. Small changes to the script and prompts before attempt 2.** Every session is now told how long it has, builders and judges alike. Judges can say what got in their way, such as a broken copy. The replay session gets the full list of planted faults, because in attempt 1 it couldn't repeat a judge's count without it. Two new judges, one for [looks](https://github.com/moathabuhamad/rageship-evals/blob/main/harness/prompts/judge-look.md) and one for [a later change](https://github.com/moathabuhamad/rageship-evals/blob/main/harness/prompts/judge-change.md), are for practice only and don't count in an attempt. The script doesn't start the second one yet. The bar stays the same.
- **27 December 2026. New everyday cases, and the ambitious set waits.** Attempt 1 passed on code and failed on fit, so sets 1 and 2 are published and become practice. A separate session that had seen neither the skill nor this repository wrote sets 4 and 5, from the same instructions as sets 1 and 2 with more subjects to avoid. No build has started on set 3. It will be used once, with the version of the skill frozen for attempt 2, and its bar stays the same.

### Before the first proof build

- **26 December 2026. A copy for the judges appears only when it's complete.** In practice two judges started in the same second and one was given half a project, so it reported a missing file that was there. The official script made its copies before any judge started, but a stop in the middle could have left half of one behind.
- **26 December 2026. A proof can pause.** The account that runs it has a limit for each five hours and each week. Pairs and judges that haven't started wait for the next period. The skill, script and rules stay as they were frozen, and the results say when it paused.
- **26 December 2026. A review before the freeze.** Four readers compared these rules with the script. The script could start one build of a pair before the other, could judge a pair that had been cut off, and threw away what a judge said before it ended without an answer. It no longer does. These rules now also say what a second ambitious attempt needs, fix the models, and no longer claim that a session can't reach this repository on the web. Eight small changes to the skill's page for professional products and one to its main page came from the same review. A shorter list of tests was tried on three practice pairs and given up, because those builds caught 53% of the planted faults instead of about 75%.
- **26 December 2026. The script handles a pair that's cut off from outside.** On 25 December a practice run reached the account's usage limit and four pairs stopped partway. The rule for that was already here: build both again and list it. The script now keeps the cut-off pair in its own folder, builds both again next time and starts nothing new once the service refuses a session.
- **25 December 2026. Ambitious products get their own set and their own judge.** The other cases are everyday tools. RageShip's owner also wants it to do well when someone asks for a rival to a professional product, where the agent has to know the trade and choose the right technology. An ordinary creator can't tell whether such a product is any good, so a judge who knows the work takes that seat. Its bar is above. When it was written, four expert or code verdicts on two practice products had come back, all for RageShip. Its AutoCAD clone took about twice as long as the other build.
- **25 December 2026. Every session starts from the same machine.** Sessions had their own project folder but shared the machine's programs. In a practice pair one builder installed tools for making a phone app, and they stayed there for every later build and judge. It didn't help either side of that pair, because both were already running. Each session now works on a throwaway layer over the machine.
- **25 December 2026. The time limit stays at twice the other build's time.** It was due to be settled once builds with the sentence had been timed. In a rehearsal on eight practice requests, RageShip's median was 1.5 times. Loosening the limit isn't needed. The product was ready to try at about the moment the other build finished, but the clock still runs until the final reply.
- **25 December 2026. A judge that gives no answer is run again.** One session in the rehearsal couldn't write its answer in the required form. The rules hadn't said what to do.
- **25 December 2026. Project names in capitals.** The two judges of a question see the projects in opposite order, and the script swaps ONE and TWO back before the replay. About one judge in ten wrote “One” and “Two” instead, so the swap missed them and their facts were replayed on the wrong project. The prompts now ask for capitals, and the script corrects any judge who didn't use them.
- **25 December 2026. Builders can start other agents and speak while they work.** Until now both sides were told they couldn't start other agents and that only their last message would be read. A real creator sees each message as it arrives, and most coding agents can share work out. Under the old wording RageShip's early look and its helpers could never show up, whatever the skill said. The change applies to both sides.
- **23 December 2026. A harder rival.** The other build used to get the bare request. It now also gets one sentence asking for best practices, because anyone could add that without installing a skill. In practice an earlier RageShip that beat the bare request on fit only drew level with the sentence. Builds with the sentence also take longer than the bare request, so a limit of twice their time allows more than it did. The time limit will be settled again before the freeze.
- **23 December 2026. Sixteen pairs instead of eight.** Attempt 1 needed 7 of 8 wins, with set 2 kept for a second attempt. It now uses both sets and needs 13 of 16. In practice the judges sometimes split on products that were close. With only eight pairs, a real advantage of eight wins in ten would have failed half the time. Sixteen pairs test twice as many products, and a lucky pass gets harder, from 3.5% to 1.1%. The share of wins needed drops from 88% to 81%. Later attempts need new sealed cases.
- **22 December 2026. Each session's first process clears away finished programs and takes everything with it when it ends.** Finished browsers had been piling up and slowing the machine.
