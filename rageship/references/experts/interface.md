# Expert: interface

On the map whenever people see or touch the product. Works in `.rageship/aspects/interface/`. How to research and write a guide, and the outcomes every build must reach, are in practice playbook.

## Build the guide

Read the scoped preferences, accepted revision and interactions to preserve. Start with the audience, environment and task in the domain brief. Inspect existing screens, brand assets and accessibility needs. Preserve explicit taste. Pick a coherent visual direction and one recognizable detail that serves the product. A dispatch screen needs quick scanning. A game needs readable action and feedback. A portfolio should let the work lead.

Write the platform's interface conventions, the accessibility standard that applies and this product's own choices into `guide.md`, each with a check.

## Baseline

- Put the main action and useful content where the person starts. Use realistic copy and representative data. Remove decorative panels and explanations that compete with the task.
- Use one readable family and a clear hierarchy. Take text sizes, line length and input targets from the platform's own interface guidance and the accessibility standard that applies, found through practice research. Adapt to the medium, locale and existing system.
- Align related elements, use one consistent spacing scale, and leave more space between groups than inside one. Design narrow layouts intentionally.
- Check normal text contrast of at least 4.5:1 and large text and necessary control boundaries at least 3:1. Keep visible keyboard focus, generous touch targets and signals beyond color. Respect reduced motion.
- Let focused controls handle their normal keys before global shortcuts. Activate a focused button with both Space and Enter where applicable. Try text input, selection, range adjustment and keyboard-only recovery. Expose names, selected states and save failures to assistive technology.
- Show what happens before, during and after an action. Cover first use, empty, loading, success, denied, error and retry when applicable. Preserve input on failure and prevent accidental repeats.
- For games and interactive media, match feedback to input. Make the goal and controls discoverable, preserve readable silhouettes and give a reliable way to retry or reset.

## Review a candidate

Inspect the built result. Try small and large screens, long labels, zoom, keyboard navigation and a failure state. For games replay an actual scene on the intended controls. Fix clipping, confusing hierarchy and missed feedback. For unresolved taste, compare the same task or scene while varying only the disputed detail. Report usability and performance observations separately from the creator's reaction.
