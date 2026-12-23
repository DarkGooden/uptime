#!/usr/bin/env node
// Empties the bag into the base chests, as a player would after a trip: every item except tools, weapons, buckets
// and what matches the keep regex goes into the first chest that takes it.
// Usage: node tools/mcplay/stash.js "<x y z>;<x y z>;..." [keep regex]     (stands next to each chest in turn)
'use strict'
const { client } = require('./rcon')
const J = s => { try { return JSON.parse(s) } catch { return { ok: false, raw: s } } }
const chests = (process.argv[2] || '').split(';').map(s => s.trim()).filter(Boolean)
const keep = new RegExp(process.argv[3] || '^$')
const TOOL = /_(pickaxe|axe|shovel|hoe|sword)$|shears|flint_and_steel|hammer$|wirecutter|bucket$|_helmet|_chestplate|_leggings|_boots/
;(async () => {
  const c = await client()
  const bot = async a => J(await c.cmd('dcbot ' + a))
  let stored = 0
  for (const ch of chests) {
    const [x, y, z] = ch.split(' ').map(Number)
    await bot(`goto ${x} ${y} ${z - 1}`)
    const items = (await bot('inv')).items || {}
    for (const [id, n] of Object.entries(items)) {
      if (TOOL.test(id) || keep.test(id)) continue
      const r = await bot(`insert ${ch} ${id} ${n}`)
      if (/reach|sight/.test(r.error || '')) break
      stored += r.inserted || 0
    }
  }
  console.log(`stored ${stored} items; free slots ${(await bot('status')).freeSlots}`)
  c.close()
})()
