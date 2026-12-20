#!/usr/bin/env node
// Stores bag items in the datacenter through a Storage Terminal (shift-click, as a player would), or takes them out.
// Usage: node tools/mcplay/store.js <terminal x y z> put <item> [item...]
//        node tools/mcplay/store.js <terminal x y z> take <item> <count>
'use strict'
const { client } = require('./rcon')
const J = s => { try { return JSON.parse(s) } catch { return { ok: false, error: s } } }
const [x, y, z, mode, ...rest] = process.argv.slice(2)

;(async () => {
  const c = await client()
  const bot = async a => J(await c.cmd('dcbot ' + a))
  let m = await bot(`use ${x} ${y} ${z}`)
  for (const [dx, dz] of [[0, 2], [0, -2], [2, 0], [-2, 0], [1, 1], [-1, -1]]) {   // step next to it, as a player would
    if (m.menu || !/out of reach|not in sight/.test(m.error || '')) break
    await bot(`goto ${Number(x) + dx} ${y} ${Number(z) + dz}`)
    m = await bot(`use ${x} ${y} ${z}`)
  }
  if (!m.menu) { console.log('FAIL ' + JSON.stringify(m).slice(0, 200)); c.close(); process.exit(1) }
  if (mode === 'put') {
    for (const item of rest) { const r = await bot(`store ${item}`); if (!r.ok) console.log(`${item}: ${r.error}`) }
    m = await bot('menu')
  } else {
    const [item, count] = rest
    const r = await bot(`take ${item} ${count}`)
    console.log(JSON.stringify(r).slice(0, 200))
    m = await bot('menu')
  }
  console.log('stored: ' + JSON.stringify(m.stored || {}).slice(0, 600))
  await bot('close')
  c.close()
})()
