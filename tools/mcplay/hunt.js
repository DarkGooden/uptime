#!/usr/bin/env node
// Hunts mobs as a player would at night: finds the nearest mob matching a filter within 48 blocks, walks to it and
// attacks it, until the bag holds the wanted amount of a drop or nothing is left around.
// Usage: node tools/mcplay/hunt.js <mob filter> <drop item id> <wanted> [max kills]
'use strict'
const { client } = require('./rcon')
const J = s => { try { return JSON.parse(s) } catch { return { ok: false, raw: s } } }
const [filter, drop, want, maxKills = '30'] = process.argv.slice(2)
;(async () => {
  const c = await client()
  const bot = async a => J(await c.cmd('dcbot ' + a))
  const have = async () => ((await bot('inv')).items || {})[drop] || 0
  let kills = 0
  while (kills < Number(maxKills) && (await have()) < Number(want)) {
    const m = await bot(`mobs 48 ${filter}`)
    const v = Object.values(m.mobs || {})[0]
    const p = v && v.match(/nearest (-?\d+) (-?\d+) (-?\d+)/)
    if (!p) { console.log(`no ${filter} within 48`); break }
    await bot(`goto ${p[1]} ${p[2]} ${p[3]}`)
    const r = await bot(`attack ${filter}`)
    if (r.killed) kills++
    else if (!r.ok) { console.log(r.error); break }
  }
  console.log(`killed ${kills} ${filter}; have ${await have()} ${drop}`)
  c.close()
})()
