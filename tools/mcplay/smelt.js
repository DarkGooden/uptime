#!/usr/bin/env node
// Smelts a stack across the base furnaces, as a player would: input from the top, coal from the side, waits next to
// them (furnaces only run in loaded chunks) and takes the output from below.
// Usage: node tools/mcplay/smelt.js <input item> <count> [output item]
'use strict'
const { client } = require('./rcon')
const J = s => { try { return JSON.parse(s) } catch { return { ok: false, error: s } } }
// the base furnaces and where to stand: env SMELT_FURNACES="x y z;x y z;..." and SMELT_STAND="x y z" (default: playtest 6's base)
const FURNACES = (process.env.SMELT_FURNACES || '-11 64 19;-11 64 20;-11 64 21;-11 64 22;-11 64 23;-11 64 24').split(';').map(s => s.trim())
const STAND = process.env.SMELT_STAND || '-10 64 20'
const FUEL = process.env.SMELT_FUEL || 'minecraft:coal'   // any furnace fuel the bot carries
const [input, countArg, output] = process.argv.slice(2)
const sleep = ms => new Promise(r => setTimeout(r, ms))

;(async () => {
  const c = await client()
  const bot = async a => J(await c.cmd('dcbot ' + a))
  await bot(`goto ${STAND}`)
  const live = []
  for (const f of FURNACES) { const b = await bot(`block ${f}`); if (/furnace/.test(b.state || '')) live.push(f) }
  let left = Number(countArg)
  const each = Math.ceil(left / live.length)
  for (const f of live) {
    if (left <= 0) break
    const r = await bot(`insert ${f} ${input} ${Math.min(each, left)} up`)
    left -= r.inserted || 0
    await bot(`insert ${f} ${FUEL} ${Math.ceil(Math.min(each, 64) / 8) + 1} north`)
  }
  let got = 0, idle = 0, stuck = 0
  while (idle < 3 && stuck < 4) {
    await sleep(15000)
    let busy = false, starving = false
    for (const f of live) {
      const cont = await bot(`contents ${f}`)
      const items = cont.items || {}
      if (items['0']) {
        busy = true
        if (!items['1'] && !/lit=true/.test((await bot(`block ${f}`)).state || '')) {   // out of fuel: top it up
          const r = await bot(`insert ${f} ${FUEL} 4 north`)
          if (!r.inserted) starving = true
        }
      }
      if (items['2']) { const r = await bot(`extract ${f} ${items['2'].split('*')[0]} 64 down`); for (const v of Object.values(r.got || {})) got += v }
    }
    idle = busy ? 0 : idle + 1
    stuck = starving ? stuck + 1 : 0
  }
  if (stuck) console.log('stopped: no coal left for the furnaces')
  console.log(`smelted: got ${got} ${output || ''}`.trim())
  c.close()
})()
