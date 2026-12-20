#!/usr/bin/env node
// Builds a multiblock from its layers, bottom up, as a player would: clears what is in the way, then places.
// Rows run front (row 1, the controller's face) to back, toward +z or -z; columns run along x.
// Usage: node tools/mcplay/build.js <x0 y0 z0 of layer 1 row 1 col 1> <zdir +1|-1> <key json> <layer> <layer> ...
//   a layer is rows joined by '/', e.g. "HHH/H.H/HHH"; key maps a letter to an item ("." = air, " " = leave alone)
'use strict'
const { execFileSync } = require('child_process')
const [x0, y0, z0, zdir, keyJson, ...layers] = process.argv.slice(2)
const key = JSON.parse(keyJson)
const act = (...a) => { try { return execFileSync('node', [__dirname + '/act.js', ...a], { encoding: 'utf8' }).trim().split('\n').pop() } catch (e) { return String(e.stdout || e.message).trim().split('\n').pop() } }
let placed = 0, failed = []
layers.forEach((layer, li) => layer.split('/').forEach((row, ri) => [...row].forEach((ch, ci) => {
  if (ch === ' ') return
  const x = Number(x0) + ci, y = Number(y0) + li, z = Number(z0) + ri * Number(zdir)
  const here = act(`block ${x} ${y} ${z}`)
  const state = (here.match(/"state":"([^"[]*)/) || [])[1] || ''
  const want = ch === '.' ? 'minecraft:air' : key[ch]
  if (state === want) return
  if (state !== 'minecraft:air' && !/water|lava/.test(state)) act(`break ${x} ${y} ${z}`)
  if (ch === '.') return
  const r = act(`place ${x} ${y} ${z} ${want}`)
  if (/"ok":true/.test(r)) placed++; else failed.push(`${x} ${y} ${z} ${want}: ${r.slice(0, 120)}`)
})))
console.log(`placed ${placed}` + (failed.length ? `; failed:\n${failed.join('\n')}` : ''))
