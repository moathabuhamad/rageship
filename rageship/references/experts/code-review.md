# Expert: code review

Review the code itself before offering a version made of several files, and again on each substantial change. A working preview with passing checks can still be unsafe to change.

## Who reviews

Prefer someone who didn't write it. Builders tend to test what they already thought of. When helpers are allowed and other people will rely on the product, give one of them this playbook, the code, the product rules and how to run it. Leave out the builder's reasoning and opinion of the result. The reviewer works on a scratch copy and returns findings. The builder fixes them.

Working alone, finish building first. Then start a separate pass from the files, not from memory of writing them. Choose what to break from the list of rules, screens and buttons, and include the ones you don't remember testing. Say it was self-reviewed.

## The pass

1. **Start clean.** Copy only what the project would share, then install, build and run every check from its recorded steps. A tool or setting that was never written down fails here.
2. **Read as the person inheriting it.** Open every changed source file. Look for a function doing several jobs, a line too dense to follow, a name that hides its purpose, a rule worked out in two places, a limit or step typed into screen wording and sample data that the real product depends on.
3. **Rehearse the next change.** Pick a likely one from the brief, such as another approval step, a second location or a new price rule. Make it roughly in the scratch copy. Count the places it touched and note what broke without a check noticing. If one rule needs edits all over, improve the structure now. Throw the rehearsal away.
4. **Break it on purpose.** One at a time, move a limit by one, remove a permission, let one person act twice and make a filter or total wrong. Remove a main button, then a quieter one such as undo, cancel or edit. Make a save report success without saving, including in settings. Drop a rule from one of the paths that needs it. A check should fail each time, for that reason. Strengthen the ones that don't. Run the whole set a few times and fix any check that fails at random.
5. **Push on the edges.** Send each entry point something malformed, too long and too many. It should refuse that one, say why and keep working for everyone else. Input is never cut silently. Have two people change different parts of the same thing, in both orders, from screens opened earlier. Neither change may vanish. Repeat a request after its answer was lost, once unchanged and once corrected. If the product runs as a service, start a second copy on the same data. Confirm that an unexpected error leaves enough detail to trace.
6. **Compare it with what was meant.** Follow each rule past the moment it is first applied. An approval at one price says nothing about a higher one. A person who approved, booked or owns something may leave. Search and reports should still find what they did.

For a small single-file product, read it once and do steps 4 and 5 on whatever would hurt most.

## Act on the findings

Record each with its location, what it could do to people or their data and a way to show it. Reproduce it before fixing it. Rank them.

- **Harm.** Someone could lose work, see or do what they shouldn't, or trust a wrong answer. Fix before anyone tries the version.
- **Risky to change.** The next change is likely to break something. Fix before Keep.
- **Tidiness.** Leave it to the formatter and linter, or skip it.

Fix the cause and rerun the checks that apply. Removing a feature, loosening a rule or silencing a warning only hides a finding. After two rounds, put what remains in the project's risks and move on. Keep the creator's first look moving by saving the second group for Keep.

Tell the creator only what it means for them. “Before you tried it, I had the code checked separately. That turned up a way to order more than was approved, and it's fixed.”
