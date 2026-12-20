#!/usr/bin/env node
// Digs down to a level as a careful player would: a staircase (one step forward, one down), never digging into or
// next to lava; then, with "tunnel <dir> <n>", a 1x2 strip tunnel at that level. Throws away the rubble as it goes.
// Usage: node tools/mcplay/dig.js down <y>    |    node tools/mcplay/dig.js tunnel <+x|-x|+z|-z> <length>
'use strict'
const { client } = require('./rcon')
const J = s => { try { return JSON.parse(s) } catch { return { ok: false, error: s } } }
const [mode, a1, a2] = process.argv.slice(2)
const RUBBLE = /^minecraft:(netherrack|cobblestone|cobbled_deepslate|stone|deepslate|tuff|granite|diorite|andesite|dirt|gravel|basalt|blackstone|soul_sand|soul_soil|magma_block)$/

;(async () => {
  const c = await client()
  const bot = async a => J(await c.cmd('dcbot ' + a))
  const pos = async () => (await bot('status')).pos.split(' ').map(Number)
  const state = async (x, y, z) => (await bot(`block ${x} ${y} ${z}`)).state || ''
  const hot = async (x, y, z) => {
    for (const [dx, dy, dz] of [[0, 0, 0], [1, 0, 0], [-1, 0, 0], [0, 0, 1], [0, 0, -1], [0, -1, 0], [0, 1, 0]]) {
      if (/lava/.test(await state(x + dx, y + dy, z + dz))) return true
    }
    return false
  }
  const clean = async () => {
    const inv = await bot('inv')
    for (const [id, n] of Object.entries(inv.items || {})) {
      { const keep = id === 'minecraft:cobblestone' || id === 'minecraft:netherrack' ? 16 : 0; if (RUBBLE.test(id) && n > keep) await bot(`drop ${id} ${n - keep}`) }
    }
  }
  const dirs = { '+x': [1, 0], '-x': [-1, 0], '+z': [0, 1], '-z': [0, -1] }
  let [x, y, z] = await pos()
  if (mode === 'down') {
    const target = Number(a1)
    const order = ['+x', '+z', '-x', '-z']
    let d = 0, steps = 0
    while (y > target && steps < 200) {
      const [dx, dz] = dirs[order[d]]
      const nx = x + dx, nz = z + dz, ny = y - 1
      if (await hot(nx, ny, nz) || await hot(nx, ny + 1, nz) || await hot(nx, ny - 1, nz)) { d = (d + 1) % 4; steps++; continue }
      await bot(`break ${nx} ${ny + 2} ${nz}`); await bot(`break ${nx} ${ny + 1} ${nz}`); await bot(`break ${nx} ${ny} ${nz}`)
      const g = await bot(`goto ${nx} ${ny} ${nz}`)
      ;[x, y, z] = await pos()
      if (!g.ok) d = (d + 1) % 4
      if (++steps % 10 === 0) await clean()
    }
  } else {
    const [dx, dz] = dirs[a1]
    for (let i = 0; i < Number(a2); i++) {
      const nx = x + dx, nz = z + dz
      if (await hot(nx, y, nz) || await hot(nx, y + 1, nz)) {
        // as a player does: plug every lava block around the next two cells with netherrack/cobblestone, then go on
        const filler = Object.keys((await bot('inv')).items || {}).find(id => /^minecraft:(netherrack|cobblestone|cobbled_deepslate|blackstone)$/.test(id))
        if (filler) {
          for (const [cx, cy, cz] of [[nx, y, nz], [nx, y + 1, nz]]) {
            for (const [ddx, ddy, ddz] of [[0, 0, 0], [1, 0, 0], [-1, 0, 0], [0, 0, 1], [0, 0, -1], [0, -1, 0], [0, 1, 0]]) {
              const [px, py, pz] = [cx + ddx, cy + ddy, cz + ddz]
              if (/lava/.test(await state(px, py, pz))) await bot(`place ${px} ${py} ${pz} ${filler}`)
            }
          }
        }
        if (await hot(nx, y, nz) || await hot(nx, y + 1, nz)) { console.log(`lava ahead at ${nx} ${y} ${nz}`); break }
      }
      await bot(`break ${nx} ${y + 1} ${nz}`); await bot(`break ${nx} ${y} ${nz}`)
      await bot(`goto ${nx} ${y} ${nz}`)
      ;[x, y, z] = await pos()
      if (i % 10 === 9) await clean()
    }
  }
  await clean()
  console.log(`bot at ${(await pos()).join(' ')}`)
  c.close()
})()
