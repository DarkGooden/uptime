#!/usr/bin/env node
// Command-line RCON client for the playtest server (the same protocol as server.js), for when the mcplay MCP is not
// connected: node tools/mcplay/rcon.js "time query daytime" ... runs each command in turn;
// node tools/mcplay/rcon.js -b "status" "scan 8" runs bot actions and stops at the first that fails.
'use strict'
const net = require('net')
const PORT = Number(process.env.MCPLAY_RCON_PORT || 25575)
const PASS = process.env.MCPLAY_RCON_PASS || 'dcbot'

function client() {
  const s = net.connect(PORT, '127.0.0.1')
  let buf = Buffer.alloc(0), waiting = null, id = 10
  s.on('data', d => {
    buf = Buffer.concat([buf, d])
    while (buf.length >= 4) {
      const len = buf.readInt32LE(0)
      if (buf.length < 4 + len) break
      const rid = buf.readInt32LE(4), body = buf.toString('utf8', 12, 4 + len - 2)
      buf = buf.subarray(4 + len)
      if (!waiting) continue
      waiting.parts.push(body)
      clearTimeout(waiting.timer)
      const w = waiting
      const finish = () => { if (waiting === w) { waiting = null; w.resolve({ id: rid, body: w.parts.join('') }) } }
      if (Buffer.byteLength(body, 'utf8') < 4096) finish(); else w.timer = setTimeout(finish, 400)
    }
  })
  const send = (type, body) => new Promise((resolve, reject) => {
    const b = Buffer.from(body, 'utf8'), p = Buffer.alloc(14 + b.length), i = id++
    p.writeInt32LE(10 + b.length, 0); p.writeInt32LE(i, 4); p.writeInt32LE(type, 8); b.copy(p, 12)
    waiting = { resolve, reject, parts: [] }
    s.write(p)
  })
  return new Promise((resolve, reject) => {
    s.once('error', reject)
    s.once('connect', async () => {
      const r = await send(3, PASS)
      if (r.id === -1) return reject(new Error('RCON password refused'))
      resolve({ cmd: c => send(2, c.replace(/^\//, '')).then(r => r.body.trim() || '(no output)'), close: () => s.end() })
    })
  })
}

module.exports = { client }
if (require.main === module) (async () => {
  const c = await client()
  let args = process.argv.slice(2)
  const bot = args[0] === '-b'   // -b: bot actions (one per argument or per line), stop at the first that fails
  if (bot) args = args.slice(1).join('\n').split('\n').map(l => l.trim()).filter(Boolean)
  for (const cmd of args) {
    const r = await c.cmd(bot ? 'dcbot ' + cmd : cmd)
    console.log(`> ${cmd}\n${r}`)
    if (bot && (!r.startsWith('{') || r.includes('"ok":false'))) break
  }
  c.close()
})().catch(e => { console.error('rcon: ' + e.message); process.exit(1) })
