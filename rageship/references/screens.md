# Check every screen

The block below runs inside an open page and lists what looks wrong at that size, such as words cut off, a button alone on a second line, faint text or a column that stops halfway down. You'll miss most of these in a picture, so run it first and look second.

1. Copy the block into a file in your scratch folder with a command. Don't retype it.
2. Open the product in a browser with a week of made-up entries in it, some with long names. Go through every main screen the way they would, and run the block on each one, before and after its main button is pressed. Do that 360, 390 and 1366 pixels wide and at the size of any other device they named.
3. Fix each thing at its cause, in the look's file or the shared piece that draws it, so it's gone everywhere. A long table becomes a list on a phone. Two uneven columns become one, or the short one gets what's further down the page.
4. Take one picture of each screen at full size, one screen to a picture, and look at it as the person who has to show it to others. Fix what makes it look unfinished. If the block is wrong about something, leave that as it is.

With no browser to hand, go through the block's messages one by one against your code, and say in the reply that you haven't seen the screens.

```js
() => {
  const W = innerWidth, H = innerHeight, found = {}
  const box = el => el.getBoundingClientRect(), css = el => getComputedStyle(el)
  const say = (what, el) => (found[what] ??= new Set()).add(el ? (el.innerText || el.getAttribute('aria-label') || el.tagName).trim().replace(/\s+/g, ' ').slice(0, 40) : '')
  const shown = el => box(el).width > 1 && box(el).height > 1 && el.checkVisibility({ opacityProperty: true, visibilityProperty: true })
  const all = [...document.body.querySelectorAll('*')].filter(el => !el.closest('svg') && shown(el))
  const worded = el => [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())
  const lines = el => { const g = document.createRange(); g.selectNodeContents(el); return new Set([...g.getClientRects()].filter(r => r.width > 1).map(r => Math.round(r.top / 8))).size }
  const pinned = el => { for (; el; el = el.parentElement) if (/fixed|sticky/.test(css(el).position)) return el }
  const pen = document.createElement('canvas').getContext('2d', { willReadFrequently: true }), known = {}
  const rgb = c => known[c] ??= (pen.clearRect(0, 0, 1, 1), pen.fillStyle = c, pen.fillRect(0, 0, 1, 1), [...pen.getImageData(0, 0, 1, 1).data])
  const behind = el => { for (; el; el = el.parentElement) { const s = css(el), c = rgb(s.backgroundColor); if (s.backgroundImage !== 'none') return null; if (c[3] > 240) return c } return [255, 255, 255] }
  const light = c => c.slice(0, 3).map(v => (v /= 255) <= 0.04 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4).reduce((t, v, i) => t + v * [0.2126, 0.7152, 0.0722][i], 0)
  const text = all.filter(worded)
  if (document.documentElement.scrollWidth > W + 1) say('the page scrolls sideways')
  for (const el of text) {
    const r = box(el), s = css(el), n = el.innerText.trim().length, back = behind(el)
    if (r.right > W + 1 && !pinned(el)) say('runs off the right edge', el)
    if (/hidden|clip/.test(s.overflowX) && el.scrollWidth > el.clientWidth + 1) say('words cut off', el)
    if (n > 24 && r.width < 120 && lines(el) > 3) say('words squeezed into a narrow column', el)
    if (parseFloat(s.fontSize) < 13) say('smaller than 13 pixels', el)
    if (back && !el.closest(':disabled')) { const [a, b] = [light(rgb(s.color)), light(back)]; if ((Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05) < 4.4) say('too faint to read', el) }
    if (el.matches('button, [role=button], [role=tab], nav a, th') && n < 24 && !el.children.length && lines(el) > 1) say('a short label breaks onto two lines', el)
  }
  for (const el of all) {
    const r = box(el), s = css(el), kids = [...el.children].filter(shown)
    if (el.matches('button') && Math.min(r.width, r.height) < 32) say('too small to press', el)
    if (el.matches('button') && kids.length === 0) {
      const next = el.nextElementSibling && shown(el.nextElementSibling) && box(el.nextElementSibling), p = box(el.parentElement), ps = css(el.parentElement)
      if (next && css(el).borderRadius !== '0px' && next.top >= r.bottom && next.top - r.bottom < 4) say('touches what is under it', el)
      if (rgb(ps.backgroundColor)[3] !== 0 && p.width > r.width * 1.5 && !el.closest('nav, [role=tablist]') && p.bottom - r.bottom < 4) say('touches the edge of its panel', el)
    }
    if (/flex/.test(s.display) && s.flexWrap === 'wrap' && kids.length > 2) {
      const rows = {}; for (const k of kids) (rows[Math.round((box(k).top + box(k).bottom) / 24)] ??= []).push(k)
      const list = Object.values(rows), last = list.at(-1)
      if (list.length === 2 && last.length === 1 && box(last[0]).width < r.width / 2) say('drops alone onto a second line', last[0])
    }
    if (/flex|grid/.test(s.display) && kids.length === 2 && r.width > 700 && Math.abs(box(kids[0]).top - box(kids[1]).top) < 40) {
      const ends = kids.map(k => Math.max(0, ...text.filter(t => k.contains(t)).map(t => box(t).bottom)))
      if (Math.min(...kids.map(k => box(k).width)) > 220 && Math.abs(ends[0] - ends[1]) > H * 0.6) say('one column stops far above the other', kids[ends[0] < ends[1] ? 0 : 1])
    }
  }
  const spread = text.map(box)
  if (W > 1000 && spread.length && Math.max(...spread.map(r => r.right)) - Math.min(...spread.map(r => r.left)) < W * 0.45) say('more than half the width is empty')
  if (new Set(text.map(el => css(el).fontFamily)).size > 2) say('more than two kinds of lettering')
  if (new Set(text.map(el => css(el).fontSize)).size > 8) say('more than eight sizes of lettering')
  return Object.entries(found).map(([what, where]) => what + ' (' + where.size + '): ' + [...where].slice(0, 4).join(' | '))
}
```
