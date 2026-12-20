#!/usr/bin/env node
// Runs bot actions; when one fails because the target is out of reach or not in sight, the bot walks to spots around
// the target (as a player would step closer) and tries again. Stops at the first action that still fails.
// Usage: node tools/mcplay/act.js "insert -11 64 20 minecraft:coal 4 north" "break 1 2 3" ...
'use strict'
const { client } = require('./rcon')
const J = s => { try { return JSON.parse(s) } catch { return { ok: false, error: s } } }
const SPOTS = []
for (const r of [1, 2, 3]) for (const dy of [0, -1, 1, -2, 2]) for (const [dx, dz] of [[r, 0], [-r, 0], [0, r], [0, -r], [r, r], [-r, r], [r, -r], [-r, -r]]) SPOTS.push([dx, dy, dz])
SPOTS.unshift([0, 1, 0], [0, 2, 0])

;(async () => {
  const c = await client()
  const bot = async a => J(await c.cmd('dcbot ' + a))
  for (const action of process.argv.slice(2).join('\n').split('\n').map(s => s.trim()).filter(Boolean)) {
    let r = await bot(action)
    const m = action.match(/^\w+ (-?\d+) (-?\d+) (-?\d+)/)
    if (!r.ok && m && /out of reach|not in sight|nowhere to stand|bot stands there/.test(r.error || '')) {
      const [x, y, z] = m.slice(1).map(Number)
      for (const [dx, dy, dz] of SPOTS) {
        if (/bot stands there/.test(r.error || '') && dx === 0 && dz === 0) continue
        const g = await bot(`goto ${x + dx} ${y + dy} ${z + dz}`)
        if (!g.ok) continue
        r = await bot(action)
        if (r.ok || !/out of reach|not in sight|bot stands there/.test(r.error || '')) break
      }
    }
    // terrain in the way (dirt, stone, snow...): dig it, as a player would; never machines or builds
    for (let k = 0; k < 4 && !r.ok && /in the way/.test(r.error || ''); k++) {
      const w = r.error.match(/(minecraft:[a-z_]+) at (-?\d+ -?\d+ -?\d+) is in the way/)
      if (!w || !/dirt|grass|stone|snow|gravel|sand|ice|deepslate|tuff|andesite|diorite|granite|leaves|clay/.test(w[1])) break
      await bot(`break ${w[2]}`)
      r = await bot(action)
    }
    console.log(`> ${action}\n${JSON.stringify(r).slice(0, 600)}`)
    if (!r.ok) process.exit(2)
  }
  c.close()
})().catch(e => { console.error('act: ' + e.message); process.exit(1) })
