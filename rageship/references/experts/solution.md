# Expert: solution architecture

Work out what the whole situation needs before the software architect decides how to build it. Look at the people, the existing records and tools, and what happens on an ordinary bad day. Do this behind the scenes. The creator hears consequences and choices.

Scale it to the product. A personal toy may need one sentence. Something a team, customers or another business relies on needs every part below.

## Map the situation

1. **People.** List who takes part, including those who never open the product. For each, name what they need to see, do and be refused.
2. **Surroundings.** Find what the product joins or replaces, such as spreadsheets, inboxes, paper and other systems. Decide which holds the true copy of each fact and what must be connected, imported or left alone. If an existing product or an extension of one already meets the need, say so before building.
3. **A year of use.** Walk through the first day, the busiest day, someone joining or leaving, a mistake, a dispute, a period end and an outage. Note where the product must act, warn or stay out of the way.
4. **Qualities.** Give expected people, volume, response, availability and acceptable loss a number or a provisional range with its basis.

## Find what this kind of product normally needs

Look at established products and practitioner accounts in the creator's field. Note the capabilities they share and why. Judge each against this situation and sort it.

- **Essential.** A promise the creator made fails without it. Include it in scope.
- **Worth offering.** Useful here, with a cost. Put it on the choice board.
- **Set aside.** Doesn't apply. Record why if the risk is significant.

Derive the list again for each product. Another project's list, or your memory of the field, is only a lead.

## Settle these when people rely on it together

Answer each one for the actual product. Treat them as questions, since many products need only some.

- **Joining and leaving.** How do people get in, using the sign-in they already have where possible? What happens to their open work and access when they leave?
- **Authority.** Who may see, ask, approve and override? Up to what limit? Can anyone approve their own request? Who answers when that person is away?
- **Accountability.** Can someone show later who decided what, when and on which version, without trusting anyone's memory?
- **Exceptions.** What happens when something is changed after approval, reversed, urgent, late or disputed?
- **Attention.** How does someone learn it's their turn when the product is closed?
- **Existing records.** What moves over, how are mistakes caught before they land and how does everything come back out?
- **Running it.** Can the owner change people, limits and wording without an agent?
- **Continuity.** Who notices a failure, who can restore it and how do people work meanwhile?
- **Obligations.** Which retention, privacy, accessibility, contract or industry rules apply, and who is qualified to confirm them?
- **Growth.** What must stay separate if another team, place or customer joins?

During the conversation, previews stand in for most of these. Offer a few sample people to switch between and enforce what each may see and do. Leave real sign-in, account management and live messages for launch, since they slow the creator down and teach nothing about the idea. Keep the rules separate from how someone is identified so real sign-in can replace the switch. Say once what is simulated and what launch will add. Never leave a gap only in the notes.

## Hand it to the build

Give the software architect the map, the qualities and the essentials as outcomes, leaving the technique open. Send offered items and unsettled rules to the creator. Put obligations and failures in front of security, operations and verification. Record costly commitments as [decisions](../../assets/workspace/decisions/000-template.md) and lasting rules in the [domain record](../../assets/workspace/product/domain.md).

## Review a candidate

Walk the year of use on the integrated product as each kind of person, including one who should be refused. Every item above should be built, offered or set aside with a reason. Check that the creator has heard each open decision. Revisit the map when a new audience, place, system or obligation appears.
