#!/usr/bin/env node
// Gathers blocks with the bot, as a player holding the mouse would: scan for the nearest block matching a filter, walk
// next to it, break it, repeat. Stays away from the base box given in GATHER_AVOID="x1 z1 x2 z2".
// Usage: node tools/mcplay/gather.js <filter> <count> [radius] [-y min max]
'use strict'
const { client } = require('./rcon')
const [filter, count = '16', radius = '16'] = process.argv.slice(2)
const yi = process.argv.indexOf('-y')
const yMin = yi > 0 ? Number(process.argv[yi + 1]) : -64, yMax = yi > 0 ? Number(process.argv[yi + 2]) : 320
const avoid = (process.env.GATHER_AVOID || '').split(/\s+/).filter(Boolean).map(Number)
// GATHER_KEEP="regex": rubble the player is collecting on purpose (netherrack, magma...), never thrown away
const KEEP = process.env.GATHER_KEEP ? new RegExp(process.env.GATHER_KEEP) : null
const J = s => { try { return JSON.parse(s) } catch { return { ok: false, raw: s } } }

;(async () => {
  const c = await client()
  const bot = async a => J(await c.cmd('dcbot ' + a))
  let got = 0, misses = 0, skip = new Set()
  const NATURAL = /^minecraft:(.*(dirt|grass_block|stone|deepslate|tuff|granite|diorite|andesite|gravel|sand|clay|snow|ice|leaves|log|netherrack|basalt|calcite|terracotta|moss|mud|podzol|mycelium|ore|kelp|seagrass))|^[a-z_]+:.*_ore$/
  const RUBBLE = /^(create:(limestone|asurine|crimsite|ochrum|veridium|scorchia|scoria)$)|^minecraft:(dirt|cobblestone|cobbled_deepslate|tuff|granite|diorite|andesite|calcite|smooth_basalt|netherrack|stone|deepslate|dripstone_block|pointed_dripstone|snow_block|ice|packed_ice|sandstone|terracotta|blackstone|basalt|.*_flower|cornflower|dandelion|poppy|wheat_seeds|rotten_flesh)$/
  const dropRubble = async () => {   // keep a stack of cobblestone for building
    const inv = await bot('inv'); let freed = 0
    for (const [id, n] of Object.entries(inv.items || {})) {
      if (id.includes(filter) || !RUBBLE.test(id) || (KEEP && KEEP.test(id))) continue
      const keep = id === 'minecraft:cobblestone' ? 16 : id === 'minecraft:netherrack' ? 64 : 0
      if (n > keep) { await bot(`drop ${id} ${n - keep}`); freed++ }
    }
    return freed
  }
  while (got < Number(count) && misses < 6) {
    if (got % 4 === 0 && (await bot('status')).freeSlots < 5) await dropRubble()
    const s = await bot(`scan ${radius} ${filter}`)
    const entries = Object.entries(s.blocks || {})
    let target = null
    for (const [, v] of entries) {
      const m = v.match(/nearest (-?\d+) (-?\d+) (-?\d+)/)
      if (!m) continue
      const [x, y, z] = m.slice(1).map(Number)
      const key = `${x} ${y} ${z}`
      if (skip.has(key) || y < yMin || y > yMax) continue
      if (avoid.length === 4 && x >= avoid[0] && x <= avoid[2] && z >= avoid[1] && z <= avoid[3]) continue
      target = [x, y, z]; break
    }
    if (!target) { console.log(`no more ${filter} within ${radius}`); break }
    const key = target.join(' ')
    let r = await bot(`break ${key}`)
    const [x, y, z] = target
    for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1], [0, 0]]) {
      if (r.ok) break
      if (/out of reach|not in sight/.test(r.error || '')) {
        await bot(`goto ${x + dx} ${Math.max(y - 1, yMin)} ${z + dz}`)
        r = await bot(`break ${key}`)
      }
      for (let i = 0; i < 4 && !r.ok && /in the way/.test(r.error || ''); i++) {   // dig through, as a player would
        const w = r.error.match(/([a-z_]+:[a-z_]+) at (-?\d+ -?\d+ -?\d+) is in the way/)
        if (!w || !NATURAL.test(w[1])) break   // never dig through builds and machines
        await bot(`break ${w[2]}`)
        r = await bot(`break ${key}`)
      }
    }
    // still too far (ore inside rock): dig a 1x2 tunnel toward it, step by step, as a player would
    for (let step = 0; step < 40 && !r.ok && /out of reach|not in sight/.test(r.error || ''); step++) {
      const st = await bot('status')
      const [bx, by, bz] = st.pos.split(' ').map(Number)
      const d = [x - bx, y - by, z - bz], ax = d.map(Math.abs)
      const i = ax[0] >= ax[1] && ax[0] >= ax[2] ? 0 : ax[2] >= ax[1] ? 2 : 1
      const nx = bx + (i === 0 ? Math.sign(d[0]) : 0), ny = by + (i === 1 ? Math.sign(d[1]) : 0), nz = bz + (i === 2 ? Math.sign(d[2]) : 0)
      await bot(`break ${nx} ${ny} ${nz}`)
      await bot(`break ${nx} ${ny + 1} ${nz}`)
      if (i === 1 && d[1] > 0) await bot(`break ${bx} ${by + 2} ${bz}`)
      const g = await bot(`goto ${nx} ${ny} ${nz}`)
      if (!g.ok || g.pos !== `${nx} ${ny} ${nz}` && i !== 1) { if (g.pos === st.pos) break }
      r = await bot(`break ${key}`)
      for (let k = 0; k < 4 && !r.ok && /in the way/.test(r.error || ''); k++) {
        const w = r.error.match(/([a-z_]+:[a-z_]+) at (-?\d+ -?\d+ -?\d+) is in the way/)
        if (!w || !NATURAL.test(w[1])) break   // never dig through builds and machines
        await bot(`break ${w[2]}`)
        r = await bot(`break ${key}`)
      }
    }
    if (r.ok && r.tool === 'hand' && !/log|leaves|dirt|sand|gravel|snow|clay|wool|cane|grass|flower|kelp|vine|mushroom|wart|bamboo|melon|pumpkin|web|wheat|carrot|potato|berry/.test(r.broke || '')) {
      console.log(`stop: broke ${r.broke} by hand (no tool left?)`); break
    }
    if (r.ok && (r.broke || '').includes(filter) && Array.isArray(r.got) && r.got.length === 0 && !/full/i.test(r.warning || '')) {
      console.log(`stop: ${r.broke} dropped nothing (${r.warning || 'tool too weak?'})`); break
    }
    if (r.warning && /full/i.test(r.warning)) {   // throw away the rubble a player would not keep, then go on
      await bot('pickup')
      if (!(await dropRubble())) { console.log('warning: ' + r.warning); got++; break }
    }
    if (r.ok) { got++; misses = 0 } else { misses++; skip.add(key); console.log(`skip ${key}: ${JSON.stringify(r).slice(0, 160)}`) }
  }
  await bot('pickup')
  await dropRubble()   // after the pickup, or it takes the rubble back
  const st = await bot('status')
  console.log(`broke ${got} ${filter}; bot at ${st.pos}, travelled ${st.travelled}, free slots ${st.freeSlots}`)
  c.close()
})().catch(e => { console.error('gather: ' + e.message); process.exit(1) })
