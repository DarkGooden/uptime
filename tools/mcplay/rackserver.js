#!/usr/bin/env node
// Builds one server in a rack through the menus, as a player would: chassis into a free rack slot, then in the
// server screen the motherboard, the CPUs, one RAM module, a blank boot drive and the OS install media; presses
// Install OS, lets the 20 s pass and takes the media back.
// Usage: node tools/mcplay/rackserver.js <rack x y z> <chassis> <board> <cpu> [cpu2]
//        node tools/mcplay/rackserver.js <rack x y z> install <server slot>   (installs the OS again)
//   e.g. node tools/mcplay/rackserver.js 2 67 30 datacenter:server_1u datacenter:motherboard_dual datacenter:cpu_pro datacenter:cpu_basic
// Env: RAM (default datacenter:ram_16gb), BOOT (datacenter:hdd_drive), MEDIA (datacenter:os_compute)
'use strict'
const { client } = require('./rcon')
const J = s => { try { return JSON.parse(s) } catch { return { ok: false, error: s } } }
const [x, y, z, chassis, board, cpu1, cpu2] = process.argv.slice(2)
const RAM = process.env.RAM || 'datacenter:ram_16gb'
const BOOT = process.env.BOOT || 'datacenter:hdd_drive'
const MEDIA = process.env.MEDIA || 'datacenter:os_compute'
// server screen slots (ServerParts order); the bag follows
const CPU0 = 0, RAM0 = 2, BOARD = 20, BOOTSLOT = 21, MEDIASLOT = 22

;(async () => {
  const c = await client()
  const bot = async a => J(await c.cmd('dcbot ' + a))
  const fail = m => { console.log('FAIL ' + m); c.close(); process.exit(1) }
  const bagSlot = (m, item) => (m.bag || {})[item]
  // put one item from the bag into a menu slot (pick up, place one with a right click, put the rest back)
  const put = async (item, slot) => {
    let m = await bot('menu')
    const s = bagSlot(m, item)
    if (s === undefined) fail(`no ${item} in the bag`)
    await bot(`click ${s} 0 pickup`)
    await bot(`click ${slot} 1 pickup`)
    m = await bot('menu')
    if (m.carried) await bot(`click ${s} 0 pickup`)
    m = await bot('menu')
    if (!m.slots || m.slots[slot] !== item) fail(`${item} did not go into slot ${slot}: ${JSON.stringify(m.slots).slice(0, 200)}`)
  }
  // the install takes 20 s: sprint past it and wait until the sprint is over before taking the media back
  const installWait = async () => {
    await c.cmd('tick sprint 600')
    for (let i = 0; i < 60; i++) {
      await new Promise(r => setTimeout(r, 1000))
      if (!/sprint/i.test(await c.cmd('tick query'))) break
    }
    await new Promise(r => setTimeout(r, 1000))
  }
  let m = await bot(`use ${x} ${y} ${z}`)
  if (!m.menu) fail('rack: ' + JSON.stringify(m).slice(0, 200))
  if (chassis === 'install') {
    // reinstall mode: server.js <rack> install <slot>
    await bot(`button ${board}`)
    await put(MEDIA, MEDIASLOT)
    m = await bot('button 3')
    console.log('install: ' + JSON.stringify(m.msgs || m.error || '').slice(0, 160))
    await installWait()
    await bot(`click ${MEDIASLOT} 0 quick_move`)
    await bot('close')
    c.close()
    return
  }
  let k = -1
  for (let i = 0; i < 8; i++) if (m.slots[i] === '') { k = i; break }
  if (k < 0) fail('rack is full')
  await put(chassis, k)
  m = await bot(`button ${k}`)
  m = await bot('menu')
  if (!/server/i.test(m.type || '')) fail('no server screen: ' + JSON.stringify(m).slice(0, 200))
  await put(board, BOARD)
  await put(cpu1, CPU0)
  if (cpu2) await put(cpu2, CPU0 + 1)
  await put(RAM, RAM0)
  await put(BOOT, BOOTSLOT)
  await put(MEDIA, MEDIASLOT)
  m = await bot('button 3')
  console.log('install: ' + JSON.stringify(m.msgs || m.error || '').slice(0, 160))
  await installWait()
  await bot(`click ${MEDIASLOT} 0 quick_move`)
  m = await bot('menu')
  console.log(`server in slot ${k}: ${JSON.stringify(m.data || m.msgs || '').slice(0, 200)}`)
  await bot('button 1')
  await bot('close')
  c.close()
})()
