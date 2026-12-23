# Expert: code review

Review the code before offering a first version, and after a change to a rule, saved data or access. Passing checks only cover what the builder thought of.

## Who reviews

Prefer someone who didn't write it. When helpers are allowed and others will rely on the product, give one of them this playbook, the code, the product's rules, the action list and how to run it. Leave out the builder's opinion. The reviewer does steps 1 to 5 on a scratch copy and returns findings. The builder fixes them and does step 6.

Working alone, finish building first and start again from the files, not from memory. Say it was self-reviewed.

## The pass

Go through it once, in this order. A personal product needs only steps 1, 2 and 6.

1. **Read it and shrink it.** Open every file as the next developer. Fix any name or function you had to read twice. Name what the creator can do because of each file. Remove any without an answer, along with unused options, dead code and layers that only pass a call along. Search for the condition behind each main rule. If two places decide it, keep one. Never shrink by dropping a safeguard, a test of a rule or something they asked for, or by crowding lines.
2. **Press what changes something.** Go through every action that changes something. Press each one no walk covers, in a script you throw away, reopen and look for the effect. Press the main saving button twice, fast. Do the same to any button that records a payment. Fill forms in an unusual order. Look once at moving around, filters and printing.
3. **Spoil a save.** Open the same thing twice, change a different part in each and save both. The second is refused. Refuse a save. If saves travel to another computer, lose an answer too. Nothing vanishes without a word, the screen never says it's saved when it isn't, and what was typed stays.
4. **Follow each rule past its first use.** Change, extend, copy, repeat, import, undo, restore and doing something early must obey it too. When a shared time or setting changes, plans that nobody has been told about follow it. The past and anything already agreed stay as they were. Anything else already sent shows that it's out of date. When an action would break a promise to someone else, say so before it's saved, not afterwards. An approval at one price says nothing about a higher one. A person who booked or approved something may leave.
5. **Break it on purpose.** In one scripted pass on a scratch copy, plant six faults, one at a time, in the actions you gave least thought to. Break one action's own behavior, never a shared safeguard, because any other check would notice that. Run only the quickest checks that should notice. Start it in the background before you write the README, and let it replay a single fault by number. Strengthen what missed and replay only those.
6. **Start clean, once.** Finish every edit first, including wording and looks. Then start this in the background and draft the reply. Copy only what the project would share, leaving out saved data and anything the steps recreate. Install it from the written steps and run the check command. A check that fails only now and then usually didn't wait for what a person would see. Fix the wait or write a simpler check. Don't spend minutes hunting.

After a later change, keep each step to what it touches and do 6 only if setup changed.

## Act on the findings

Reproduce a finding before fixing it. Fix the cause and rerun the checks it affects. Removing a check or loosening a rule only hides it.

- **Harm.** Someone could lose work, see or do what they shouldn't, or trust a wrong answer. Fix it before anyone tries the version. If you can't, take out the part that causes it and say so. Never offer a version with a known harm, however many rounds it has taken.
- **Risky to change.** Fix it now too. After two rounds, record what's left in the project's notes and move on.
- **Tidiness.** Leave it to the formatter and linter.

Tell the creator only what still affects them. “I took out copying a week, because it could book someone twice.”
