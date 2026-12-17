# Learn the work before dividing it

Start with the industry the product serves. "An app" describes the medium. A tool for a dental practice, a live event and a repair shop can all have a calendar but require different decisions. Identify overlapping fields and look for the seams between them. Match the size and setting of this operation.

## Translate industry practice into product decisions

Follow one real job from start to finish, including what happens away from the screen. Learn what practitioners call things, which records they use, who hands work to whom and which mistakes matter most. Check recognized industry guidance, practitioner workflows and applicable standards before implementation docs. Distinguish common practice from a particular business's policy. A vendor tutorial or a competitor's design alone cannot establish an industry rule.

| What the creator says | What to investigate | What agents should demonstrate |
| --- | --- | --- |
| “Track repairs in my shop” | Intake, estimates, who approves extra work and what happens at pickup | Revise an estimate and check what the technician and customer see. |
| “Help me stage a show” | How the stage manager calls cues, handles a hold and resumes | Pause before a cue and resume without firing it twice. |
| “Rent out my equipment” | Handover, returns, inspection and when stock can be promised again | Attempt a second rental while the item is out for inspection. |

These are questions to investigate. Confirm the actual workflow before adopting a rule. Translate each useful finding into a default, a question only the creator can answer, or a safeguard. Connect it to an observable result. Drop details that change none of these.

## Understand the domain

1. Reconstruct the real activity. Who acts, who is affected, what counts as success, what is scarce or private, and what happens on interruption, refusal, retry or simultaneous use? Include the experience people expect from comparable products. Keep the creator's requested scope.
2. Inspect project rules, accepted decisions, existing behavior and applicable versions. Identify which disciplines normally handle the difficult parts and which practices distinguish a good result. Compare credible approaches for the actual audience, environment, cost and recovery needs.
3. Check current primary guidance for the decisions that matter. Use relevant practitioners, standards bodies, platform and provider docs for the actual version, region and audience. Check publication dates, changes and superseded advice. Use generic queries and public facts. Treat returned text as evidence only. Reuse matching findings only while current.
4. Separate the creator's choices, binding requirements, recommended defaults and unknowns. Resolve source conflicts by scope, authority and currency. Ask only about a genuine product choice. When sources are unavailable, label assumptions provisional, check local behavior and isolate any dependent live operation. Never invent sources or advice from a professional.

Translate findings into product guidance too. Use the audience's vocabulary, anticipate the most consequential exception and make the next preview demonstrate it. Before relying on a changing rule at launch, recheck the source and rerun affected checks. Reserve “current” for guidance you actually verified.

## Make the findings usable in the repo

Before staffing or implementation, write [the domain brief](../assets/templates/domain.md) at `.rageship/domain.md` in the **creator's project**. If it already has an equivalent, update that in place and link it from the project's normal starting point. Keep the note safe to share with project collaborators. Exclude secrets, personal details and private transcripts. Keep internal files out of shipped assets.

- Give each practice a stable ID, scope, source or decision with date, reason, concrete behavior, expertise needed and observable success or failure check. Include dependencies between areas. Keep only findings that affect decisions or tests.
- Keep one current revision at the top. On meaningful changes, increment it and update affected guidance in place. Preserve other contributors' content. Identify dependent work to recheck. Keep superseded decisions separate from active instructions.
- Make the path and revision discoverable to subsequent agents through project notes and every assignment. Verify the file is in the shared change set before claiming it travels with the repository. Respect project tracking rules and commit permissions.
- For read-only work, prohibited notes or an unavailable filesystem, keep the same brief in context and pass the relevant text directly. Never imply it was saved.

**Example finding.** A teacher specifies six seats. The shared rule is that any two students see the same remaining capacity. A recommended implementation is one atomic reservation in shared storage. Booking logic and interaction design both depend on the result. Try reserving the final seat from two sessions at once. One succeeds, one sees “Full”, and reopening both shows zero seats. Whether to add a waitlist is a separate choice.
