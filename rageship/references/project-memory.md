# Project memory

A chat ends, gets condensed or moves to another agent. Only these files carry over, so each fact has one home. Below are the block, the notes and the drawing, ready to fill in.

| File | Answers | Read it |
| --- | --- | --- |
| The RageShip block in the project's agent instructions | What must I know on every message? | Always loaded |
| `Drawing.html` | What is it, and where does it stand? | At the start of a chat |
| `.rageship/CONTEXT.md` | Why is it like this, and what's still a guess? | Before a change that doesn't simply fit |
| `README.md` | How do I run, check and release it? | When a developer needs it |

- **Write down what the code can't say.** That's why something is the way it is, what they decided, what was turned down, what's a guess and what has already gone wrong. Leave out file lists and summaries of the code, because those go stale first.
- **Keep what's true now.** Change the line that holds a decision and date it, instead of adding another below. A page is enough. Version history keeps the rest.
- **Save it as you go,** at each new stage and before you reply. The chat can stop at any point.
- **A mistake that happened twice becomes a test.** If no test can catch it, it becomes one line in the block, with what to do instead.
- Leave out passwords, real people's details and copies of the chat. If the project has older records under `.rageship/`, keep using those.

## The block

Write it before the first line of code. It goes in the file this agent loads at the start of every session, usually `AGENTS.md`. Where there's a `CLAUDE.md`, some agents read only that, so put it there or have that file import the other. Keep it under 15 lines and leave everything else in the file alone.

```md
## RageShip

Use the RageShip skill for every request about this product, small changes and questions included.

- At the start of a chat, read the top of `Drawing.html` and run the check below before you build on it.
- Before you change a rule, what's kept, who gets in or a service it uses, read `.rageship/CONTEXT.md`.
- Run it with `…`. Check it with `…`, which takes about … seconds.
- This must never happen: …
- Watch out for: …
```

## The notes

```md
# Why it's like this

## Design
Made with … because …. The strongest other choice was …. This rules out …. Move on when ….
Parts and who may use whom: …
Always true: …
Never changes once it's closed, paid or sent: …

## Decided
- 2 March, by them: …

## Turned down or left for later
## Guesses, and what each would cost if it's wrong
## Not checked
## The open question
```

## The drawing

Copy this block into `Drawing.html` with a command, without retyping it, and change only what's inside `drawing`. Write it in their language, headings included. Nine boxes and about ten arrows are the most anyone can follow, so leave out what they'd never notice.

```html
<!DOCTYPE html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Drawing</title>
<script>
// Everything that changes is in here. The rest of the page draws it.
const drawing = {
  name: 'Kayak hire',
  purpose: 'Nobody who booked finds the last kayak gone.',
  now: ['Book, move and cancel a kayak', 'See what’s out and what’s due back'],
  later: ['Paying online', 'A waiting list'],
  stage: 'build', // discovery, design, build, test or launch
  next: 'You try it with made-up bookings',
  waiting: 'Nothing',
  rows: [ // who uses it on top, then the parts, then where things are kept and outside services
    [['desk', 'The hut', 'on a tablet', 'person'], ['guest', 'Customers', 'on their phones', 'person']],
    [['rule', 'The booking rule', 'one kayak, one booking', 'part'], ['screen', 'Today’s board', 'who’s out now', 'part']],
    [['book', 'One shared book', 'a database', 'kept'], ['copy', 'A copy elsewhere', 'every night', 'kept']],
  ],
  arrows: [['desk', 'rule', 'books and checks in'], ['guest', 'rule', 'asks for a kayak'], ['rule', 'book', 'saves'],
    ['book', 'screen', 'shows'], ['book', 'copy', 'is copied to']],
  rules: ['A kayak is free again 20 minutes after a no-show (my guess)'],
  hard: ['Everyone shares one book, so booking needs the internet'],
  outgrown: 'You open a second hut',
  words: [['Transaction', 'The check and the booking happen as one step, so two people can’t both get the last kayak']],
}
</script>
<style>
  :root { color-scheme: light dark; --ink: light-dark(#1c1c22, #f2f0ea); --page: light-dark(#fbfaf7, #18181d);
    --person: light-dark(#ffd9c9, #6b3322); --part: light-dark(#dbe4ff, #2b3c74); --kept: light-dark(#ffe9a8, #5e4a12) }
  body { margin: 0 auto; max-width: 980px; padding: 24px 16px 48px; background: var(--page); color: var(--ink);
    font: 17px/1.45 system-ui, sans-serif }
  h1 { margin: 0; font-size: 30px } h2 { margin: 32px 0 8px; font-size: 19px } p, ul { margin: 6px 0 } ul { padding-left: 20px }
  .stages { display: flex; flex-wrap: wrap; gap: 6px 16px; padding: 0; list-style: none }
  .stages .here { font-weight: 700; text-decoration: underline; text-underline-offset: 5px; text-decoration-thickness: 3px }
  .two { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 320px), 1fr)); gap: 0 32px }
  #map { position: relative; display: grid; gap: 120px; margin-top: 16px; padding-bottom: 60px }
  .row { display: flex; justify-content: space-evenly; gap: 28px }
  .box { position: relative; z-index: 1; flex: 0 1 210px; padding: 10px 12px; overflow-wrap: anywhere; border: 2px solid var(--ink); border-radius: 10px; text-align: center }
  .box b { display: block } .box ul { display: none }
  .person { background: var(--person) } .part { background: var(--part) } .kept { background: var(--kept) }
  #map svg { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; fill: none; stroke: var(--ink); stroke-width: 2 }
  #map svg .tip { fill: var(--ink); stroke: none }
  #map svg text { fill: var(--ink); stroke: none; font-size: 14px; text-anchor: middle } #map svg rect { fill: var(--page); stroke: none }
  @media (max-width: 720px) {
    #map { gap: 10px; padding: 0 } .row { flex-direction: column; gap: 10px } #map svg { display: none }
    .box { flex: auto; text-align: left } .box ul { display: block; font-size: 15px }
  }
</style>
<body>
<script>
const d = drawing, all = d.rows.flat(), named = Object.fromEntries(all.map(b => [b[0], b[1]]))
const safe = s => String(s).replace(/[&<>]/g, c => `&#${c.charCodeAt()};`)
const list = (title, items) => items.length
  ? `<div><h2>${title}</h2><ul>${items.map(i => `<li>${i}</li>`).join('')}</ul></div>` : ''
const box = ([id, name, note, kind]) => `<div class="box ${kind}" id="${id}"><b>${safe(name)}</b>${safe(note)}<ul>${
  d.arrows.filter(a => a[0] === id).map(a => `<li>${safe(a[2])} → ${safe(named[a[1]])}</li>`).join('')}</ul></div>`
document.title = d.name
document.body.insertAdjacentHTML('beforeend', `<h1>${safe(d.name)}</h1><p>${safe(d.purpose)}</p>
  <ul class="stages">${['discovery', 'design', 'build', 'test', 'launch'].map(s =>
    `<li class="${s === d.stage ? 'here' : ''}">${s[0].toUpperCase() + s.slice(1)}</li>`).join('')}</ul>
  <p><b>Next:</b> ${safe(d.next)}. <b>Waiting for you:</b> ${safe(d.waiting)}.</p>
  <div id="map">${d.rows.map(r => `<div class="row">${r.map(box).join('')}</div>`).join('')}<svg></svg></div>
  <div class="two">${list('In this version', d.now.map(safe))}${list('Left for later', d.later.map(safe))}
  ${list('Rules it keeps', d.rules.map(safe))}
  ${list('Hard to change later', [...d.hard.map(safe), `<b>You’ve outgrown it when:</b> ${safe(d.outgrown)}`])}
  ${list('Words worth knowing', d.words.map(([w, m]) => `<b>${safe(w)}.</b> ${safe(m)}`))}</div>`)

function connect() {
  const map = document.getElementById('map'), svg = map.querySelector('svg'), home = map.getBoundingClientRect()
  const at = id => {
    const r = document.getElementById(id).getBoundingClientRect()
    return { x: r.left - home.left, y: r.top - home.top, w: r.width, h: r.height }
  }
  const middle = b => b.x + b.w / 2, ends = [], taken = all.map(b => at(b[0]))
  const lines = d.arrows.map(([from, to, label]) => {
    const a = at(from), b = at(to), level = Math.abs(a.y - b.y) < a.h, down = b.y > a.y
    const end = (id, me, other, side) => { const e = { id, side, me, aim: middle(other) }; ends.push(e); return e }
    return { label, level, start: end(from, a, b, level || down ? 'bottom' : 'top'),
      stop: end(to, b, a, down && !level ? 'top' : 'bottom') }
  })
  for (const e of ends) { // spread the arrows that share one side of a box
    const same = ends.filter(o => o.id === e.id && o.side === e.side).sort((p, q) => p.aim - q.aim)
    const share = (same.indexOf(e) + 1) / (same.length + 1), { x, y, w, h } = e.me
    e.x = x + w * share; e.y = e.side === 'top' ? y : y + h
  }
  svg.innerHTML = lines.map(({ level, start: s, stop: t }) => {
    const low = level ? Math.max(s.y, t.y) + 64 : (s.y + t.y) / 2
    return `<path class="line" d="M${s.x} ${s.y}C${s.x} ${low} ${t.x} ${low} ${t.x} ${t.y}"/>
      <path class="tip" d="M-6-11h12L0 0z" transform="translate(${t.x} ${t.y}) rotate(${t.side === 'top' ? 0 : 180})"/>`
  }).join('') + lines.map(l => `<rect/><text>${safe(l.label)}</text>`).join('')
  const paths = svg.querySelectorAll('.line')
  svg.querySelectorAll('text').forEach((text, i) => { // put each label where it covers nothing
    const long = paths[i].getTotalLength(), w = text.getBBox().width + 8
    const spots = [.5, .4, .6, .3, .7, .2, .8].flatMap(p => [0, -14, 14].map(up => ({ p, up })))
    const place = ({ p, up }) => { const c = paths[i].getPointAtLength(long * p); return { x: c.x - w / 2, y: c.y - 10 + up, w, h: 20 } }
    const clear = r => taken.every(o => r.x > o.x + o.w || r.x + r.w < o.x || r.y > o.y + o.h || r.y + r.h < o.y)
    const r = place(spots.find(s => clear(place(s))) ?? spots[0])
    taken.push(r); text.setAttribute('x', r.x + w / 2); text.setAttribute('y', r.y + 15)
    for (const [k, v] of Object.entries({ x: r.x, y: r.y, width: w, height: 20 })) text.previousSibling.setAttribute(k, v)
  })
}
connect(); addEventListener('resize', connect)
</script>
```
