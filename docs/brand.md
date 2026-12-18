# RageShip brand kit

![RageShip. Born from rageprompting. Built for shipping. A fierce paper boat with a lightning bolt sail faces three calm robots working on a racing game, a print shop and a project board.](assets/rageship-hero.svg)

[Logo](#the-mark) · [Avatar](assets/rageship-avatar.png) · [Banner](assets/rageship-hero.svg) · [Social card](assets/rageship-social.png) · [One-page overview](assets/rageship-overview.pdf)

## Where the name comes from

Rageprompting is typing at your coding agent in capitals because it broke the thing you told it to keep. RageShip started with a question. What should the agent have done on the first try? Understand what you meant, protect what worked, show you a version you can try and wait for your say before it ships.

**Born from rageprompting. Built for shipping.**

The name holds both halves. The creator is allowed to be loud, vague and to change their mind. The engineering underneath stays calm and disciplined. Every piece of copy and artwork should show both.

## The promise

**Your idea. The right team behind it.**

Describe what you want to build. RageShip figures out what it takes, assembles the right expertise, researches the best way to build it, and manages delivery while you remain in creative control.

**You don't need to know what it's called. You just need to know what you want.**

Use this supporting line alongside an example. A creator can describe how a corner should feel or point out what changed between previews. Show how that observation shapes the next version.

### Who we're talking to

People with a software product in their head and no engineering background: a first-time founder, a designer with a game idea, an agency owner who wants to sell the tool they wish they had. They know the people the product is for, often because they are one of them. They can tell when a car handles wrong or a checkout feels untrustworthy. They cannot name the engineering specialties that fix it, and they shouldn't have to.

Write for someone who has already tried a coding agent and hit the wall. They don't need convincing that AI can write code. They need to believe the third prompt will go better than it did last time.

### What "team" means

One conversation with a product partner. Behind it, the coding agent researches the field, decides which expertise the product needs, coordinates whatever workers the host provides and checks the combined result. On a host with no separate workers, one agent covers those responsibilities in sequence. Review by someone who didn't write the code needs a separate reviewer, and the agent says which kind of review it did.

Never describe the team as people, and never imply a fixed roster.

## How to sound

The creator's lines can be messy. RageShip's lines are short, specific and unbothered. It never matches the creator's volume, never apologizes at length and never explains its own process unless asked.

| Moment | Creator | RageShip |
| --- | --- | --- |
| A vague request | "Make the cars feel heavier." | "Try the harbor lap. A is yesterday's car. B leans more into corners. I checked the speed and drift timing against A." |
| A request in capitals | "WHY ARE THE CARS SLOWER?!" | "Top speed is unchanged. The new lean makes corners feel slower. I shortened it. Try the hairpin again." |
| A decision only they can make | "Just make checkout work." | "Should we set the last print aside when someone opens checkout, or let the first person who pays have it?" |
| Something broke in testing | | "Two clients could approve different versions of the same file. I'm fixing that and checking both screens." |
| Asking to go live | "Ship it." | "Publish this version to your studio's site? Anyone with the link will be able to buy." |

Rules for all copy:

- Use the creator's words for their product. "Drift", "edition", "round of feedback". Keep engineering terms for the technical docs.
- State what was checked and what wasn't. "Tested with pretend payments" is a selling point.
- One exclamation mark per piece at most, and only in the creator's voice.
- Capitals belong to the creator. RageShip never shouts.

## Claims

Say what the skill does: it guides a coding agent. The agent, the model behind it and the host's tools do the work.

| Say | Don't say |
| --- | --- |
| "Guides your coding agent to research your field" | "Knows every industry" |
| "Checks access, secrets and failure cases before launch" | "Secure", "compliant", "production-ready" as guarantees |
| "Calls for independent review and qualified sign-off on high-risk features" | "Build anything" |
| "Covers the work in sequence when the host has one agent" | "A full engineering team" without the qualifier |
| "You approve the exact version that goes live" | "Ships automatically" |

### Choosing examples

Lead with products the skill can take all the way to launch under its own [release tiers](../rageship/references/release.md): a game, a store with hosted checkout, a subscription tool with ordinary sign-in. Show ambition in how good one slice feels. A bigger category proves nothing.

Avoid headline examples the skill itself would hold back from live use or could only start: banking, health records, products for children, an ERP, an open-world game the size of a studio release. A reader who tries the headline example first should get the experience the page promised.

Present stories as examples. Keep customer quotes for real customers who agreed to be quoted.

## Copy for sharing

### GitHub About

One Agent Skill for Codex and Claude Code that helps non-technical creators build and ship software. Describe your idea, try a private version and decide what goes live.

Suggested [repository topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics) include `agent-skills`, `codex`, `claude-code`, `ai-agents` and `product-development`.

Use the [social card](assets/rageship-social.png) in GitHub's [Social preview setting](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview). The README banner and the preview shown when someone shares a link are set separately.

### GitHub releases

Open with a change a creator can try. Give one prompt, what to look for, and any upgrade step for an existing project. Link the [changelog](../CHANGELOG.md) for implementation details. In the published release, use full GitHub links to the tagged version of each file. Label examples and use real sessions for recordings.

For example, a release about adapting to new requirements could open with the print shop.

> Tell your agent, “I also sell at art fairs.” If online and in-person sales share the same prints, ask to try selling the last copy from both places. You should see one sale and one sold-out message. Use pretend payments.
>
> [Try the shop from scratch](../README.md#try-it-in-an-empty-folder) · [See the check behind it](technical-reference.md#worked-example-from-the-print-shop)

### Short post

> "Make the cars feel heavier."
>
> "WHY DID YOU MAKE THEM SLOWER?"
>
> If you've typed the second line, RageShip is for you. It's one skill for your coding agent. Try the same corner twice, with the original car and a version that leans more. Decide which feels better. You choose what goes live.
>
> [Install it in your coding agent](https://github.com/moathabuhamad/rageship#install)

### Product introduction

> You have the product in your head. RageShip helps your coding agent learn how your users work, find the expertise the product needs, check the risky parts and show you a version you can try. Change your mind as often as you like. You decide what ships. RageShip works as one skill in Codex, Claude Code and other compatible coding agents.

### A short demo

1. **Start with the rage.** Show the three prompts from the README on screen, ending in capitals.
2. **Same request, with RageShip.** "Make the cars feel heavier." Two versions on the same lap. Drive both.
3. **Mix and keep.** "Keep B’s lean and A’s steady camera." Drive the result. Show that yesterday's version is still there.
4. **Change the product.** Switch to the print shop. Two browser windows race for the last print in an edition. One wins, the other sees "sold out".
5. **Return control.** "Keep this version. I'll publish next week." Nothing goes live.

Record a real session for a public demo. Label simulated payments on screen.

## Visual identity

### The banner

The banner shows the brand's two halves in one frame. Top right, the creator's prompts as speech bubbles, tilted, in capitals. Below them, three product windows that are tidy and working: a racing game, a print shop with one item sold, a project board with one card approved. Three small robots work on the windows and none of them looks worried.

Keep these when making new artwork:

- The creator's energy is always present, as a person or as their words. The products are always calm.
- Show software products on screens. No physical trades, storefronts or workshops as the subject.
- More than one product in view, so the reader sees that the expertise changes with the idea.
- Robots are helpers and stay smaller than the creator's presence. Give each one a tool that hints at its job: a magnifier for checking, a pencil for design.
- Thick Ink outlines, flat fills, slight tilts. Nothing glossy, no gradients, no circuit-board patterns.

### Brief for an illustrated version

Draw an animated creator pointing at a floating screen. Around them, three or four screens show software taking shape. Small round-headed robots sit on the screens holding a book, a pencil and a magnifier, unhurried. Use a Paper background, Ink outlines, Punch and lilac fills, amber accents and visible print texture. Leave room on the left for the supplied logo and the line "Born from rageprompting. Built for shipping."

### The mark

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/rageship-logo-dark.svg">
  <img src="assets/rageship-logo.svg" alt="RageShip" width="480">
</picture>

The little paper boat carries both halves of the name. Its narrowed eyes catch the frustration behind a rageprompt. The folded hull and lightning bolt sail turn that energy into a ship. The dot on the “i” picks up the sail's coral.

| Artwork | Light background | Dark background |
| --- | --- | --- |
| Logo with custom lettering | [SVG](assets/rageship-logo.svg) · [Transparent PNG](assets/rageship-logo.png) | [SVG](assets/rageship-logo-dark.svg) |
| Boat alone | [SVG](assets/rageship-mark.svg) | [SVG](assets/rageship-mark-dark.svg) |

Use the full logo when there's room for the name. The lettering is drawn into the SVG and needs no font. For small spaces, use the boat alone at 16 px or larger. Keep the eyes clear against a solid background. For a profile picture, the [square avatar](assets/rageship-avatar.png) includes room for a circular crop. Use “RageShip” as the accessible name.

### Color

| Color | Use |
| --- | --- |
| Ink `#24122C` | Headlines, body text and outlines |
| Paper `#FFF1DB` | Backgrounds and light lettering on Ink |
| Punch `#FF728E` | The creator's voice, highlights, primary buttons |
| Coral `#FF4769` | Lightning bolt sail and dot on the “i” |
| Deep rose `#AB3655` | Section labels and rules in print |
| Lilac `#CDBBE8` | Window bars, robot bodies, secondary fills |
| Amber `#F5B83D` | Small accents only: antennae, a sun, a pencil |

Ink on Paper and Paper on Ink both pass 4.5:1 for body text. Punch on Paper does not, so use Punch for fills and large shapes and set text on it in Ink.

### Files

| File | Use |
| --- | --- |
| `assets/rageship-hero.svg` | README and docs banner, 2:1. Scales to any width. |
| `assets/rageship-social.png` | 1280 × 640 social preview for the repository and link cards. |
| `assets/rageship-overview.pdf` | One-page overview for sharing outside GitHub. |
| `assets/rageship-avatar.png` | 1024 × 1024 profile picture. |

Suggested banner alt text

> RageShip. Born from rageprompting. Built for shipping. A fierce paper boat with a lightning bolt sail faces three calm robots working on a racing game, a print shop and a project board.
