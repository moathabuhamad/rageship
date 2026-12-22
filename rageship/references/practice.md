# Choose a foundation that fits the product

## Choose the target before the tools

Start with what people will receive, how they launch or install it and what they must be able to do. Include any editable project the creator needs. Check existing files and decisions. Keep working choices unless evidence shows a gap. Resolve conflicts with the creator before changing a requirement.

When the choice is open, compare the strongest plausible ways to deliver the whole product, including a purpose-built platform or engine where relevant. Consider distribution, offline use, input, fidelity, performance, data and integration with other tools. Rule out options that miss a requirement before weighing convenience. A browser needs a product reason, just like an installed app.

For a consequential choice, briefly tell the creator what they'll open, why it fits and the main trade-off. Wire one real action through that project's entry point first. A mock screen, loose snippets or an experiment in another runtime can't stand in for the product.

## Find what already works

Before building substantial behavior from scratch, check what the project, target platform and mature engines, frameworks or libraries already provide. Look for an established mechanism that enforces the rule by default and makes mistakes hard to express. Build only the missing part when the alternatives fall short or cost more to adapt and maintain.

Use current project evidence first. Open relevant primary material for the riskiest implementation decision and unfamiliar constraints. Check versions, standards, security guidance, licenses and distribution rules where applicable. Read beyond summaries. Look at failure behavior, especially where components meet. Record what the evidence changed. When access fails, label assumptions provisional, try a safe local check and name what remains open.

Compare candidates against the same needs. Focus on differences that could change the choice.

- Can people start and use it as intended on the target device, with the required input, accessibility, quality and performance?
- How reliable and secure are the defaults? Can you reproduce, inspect, test and recover the real behavior?
- How mature and maintained are the tools and ecosystem? Can this project extend, upgrade and integrate them without carrying a private framework?
- What do the license, ownership, operating effort and cost allow? Can the creator take the product and data elsewhere?

Choose once you can explain the fit, the strongest alternative and how to detect the costliest mistake. Favor fewer moving parts among good fits. If still uncertain, run the smallest trial on the target that could change the decision. Record its limits.

## Keep the evidence where it's useful

Use a [decision](../assets/workspace/decisions/000-template.md) for a costly commitment. For consequential or dedicated work use the [aspect folder](../assets/workspace/aspects/_aspect/CONTEXT.md) in `.rageship/aspects/<aspect>/`. Link each practice ID in `guide.md` to the outcome or rule, source with version and date in `sources.md`, mechanism, failure and check. Reuse shared evidence by reference. Refresh it when the version, constraint or evidence changes. Give the creator the practical consequences.

## Outcomes every build must reach

Apply these outcomes wherever the relevant boundary exists. Record the reason when setting aside a significant risk.

- **Trust.** Each decision that matters is enforced where the user cannot alter it. Identity is established by a maintained mechanism, never an improvised one. Every read and write is limited to what that identity may touch, including lists, exports and background work. Prove it with two synthetic identities and an anonymous one.
- **Input and output.** Everything crossing a boundary is checked for shape, size and range. Nothing received is displayed or executed in a form that can be reinterpreted as instructions.
- **Secrets and private data.** Secrets stay out of shipped artifacts, history, logs and fixtures. Collect the least personal data, bound its retention, protect it stored and in transit, and test deletion. For children or sensitive audiences keep collection off pending qualified review.
- **Accountability.** Where a decision could be questioned later, the product records who did what, when and on which version. Nobody can alter that record through the product. Nobody approves their own consequential request unless the owner has chosen that rule. Test an attempt at each.
- **Shared state.** One authoritative source. A scarce thing is claimed atomically. Race two actors for the last one.
- **Outside effects.** An action that moves money, sends a message or calls a provider is verified at its source and safe to repeat. Reconcile an unknown outcome before retrying. Test against a stand-in built from the provider's documented behavior, including its failures, and label the result simulated.
- **Bounded work.** Cap what one request, participant or job can consume. Limit entry points open to abuse. Test rejection and recovery.
- **Recovery.** Durable data has a backup, a rehearsed restore and a stated tolerance for loss and downtime. Changes to stored data can roll forward or back.
- **Supply chain.** Dependencies are pinned, audited and few.
- **Reproducibility.** A clean machine can build, test and start the product from recorded steps.
