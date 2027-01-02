# Project memory

A chat ends, gets condensed or moves to another agent. The folder carries over, so what the team knows lives there and not in the chat. Below are how to fill it, the block that points to it, the brief for another agent and the drawing.

## Fill the folder

Copy the whole `assets/project-folder/` from this skill to `.rageship/` in their project, with one command. The pages are the same for every product, and what you write on them is only about this one.

| Page | Holds | Comes from |
| --- | --- | --- |
| `CONTEXT.md` | The map, the stage, the open questions and what's not checked | You |
| `product.md` | The trouble, the people, this version and every decision | The person |
| `industry.md` | How this trade does it, with the odd cases and its words | Looking it up, then the person |
| `architecture.md` | The stack, the parts, what's kept and why | Your choice, tested where it's risky |
| `engineering.md` | Best practice for this kind of product on this stack | Official docs and what goes wrong here |

- **Every line changes what someone would build.** “Validate input” changes nothing. “A hire can end after midnight, so store the return time and not the day” does. Generic advice buries the lines that matter.
- **Say where it came from.** They said it, a source with the date you read it, or GUESS. Look up what you can. Start each open question with OPEN and who can answer it.
- **Add a page when something else decides what gets built,** such as a law, a device or a file format. Give it a row in the map.
- **Each fact has one page.** The others point to it. If the code or a test already says it, leave it out.
- **Keep what's true now.** Change the line and its date. Version history keeps the old one. About a page each is enough, and a heading with nothing under it goes.
- **Write as you go,** at each new stage and before you reply, because the chat can stop at any point.
- **A mistake that happened twice becomes a test.** If no test can catch it, it becomes a gotcha in `engineering.md`.
- Leave out passwords, real people's details and copies of the chat. If the project already has records under `.rageship/` or its own docs, keep them and point the map at them.

## The block

Write it before the first line of code. It goes in the file this agent loads at the start of every session, usually `AGENTS.md`. Where there's a `CLAUDE.md`, some agents read only that, so put it there or have that file import the other. Leave everything else in the file alone.

```md
## RageShip

Use the RageShip skill for every request about this product, small changes and questions included.

- Start at `.rageship/CONTEXT.md` and read the pages it names for your job. Write down what you learn on the page it belongs to.
- Run it with `…`. Check it with `…`, which takes about … seconds.
- This must never happen: …
```

## The brief for another agent

It hasn't seen the chat, so the folder is all it knows. Fill this in, and don't repeat what's already on a page.

```md
Your whole job is …. It's done when …. Take about … minutes.
Work the way … tells you (the path to the role's page in this skill).
Start at `.rageship/CONTEXT.md` and read the pages it names for this job.
Change only …. Leave … as it is.
Send back what you changed, what you saw working, and anything on the pages that turned out wrong.
Don't publish, spend, message anyone, delete their entries or start other agents. You've been given no passwords, so say if you need one.
```

A builder works the way the software architect's page says, and opens the designer's page and the screen check when its part has a screen. For a researcher, the job is the page it fills. “Fill `industry.md` for a kayak hire on a lake in Austria. Every line has to change what we'd build, and says where you read it.” Tell it what the person has already settled, and that it can add a page when something else decides what gets built.

Run what a builder says works before you rely on it. If it had to guess, a page was missing something, so fill that gap before the next one starts.

## The drawing

It shows the person what the pages say, so draw it from them. Copy this block into `Drawing.html` in the project's main folder with a command, without retyping it, and change only what's inside `drawing`. Write it in their language, headings included. Nine boxes and about ten arrows are the most anyone can follow, so leave out what they'd never notice.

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
