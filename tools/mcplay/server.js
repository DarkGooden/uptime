#!/usr/bin/env node
// mcplay: an MCP server (stdio, no dependencies) to playtest an Uptime pack with Claude. It runs the pack's server
// (../../play_server.sh) and talks to it over RCON; the player is the /dcbot bot of Advanced Datacenter, which answers
// every action with one line of JSON, so playing costs text, not screenshots.
'use strict'
const net = require('net')
const fs = require('fs')
const path = require('path')
const { spawn, execSync } = require('child_process')

const UPTIME = path.resolve(__dirname, '..', '..')
const RCON_PORT = Number(process.env.MCPLAY_RCON_PORT || 25575)
const RCON_PASS = process.env.MCPLAY_RCON_PASS || 'dcbot'
const JAVA_HOME = process.env.JAVA_HOME_21 || 'C:/Program Files/Android/openjdk/jdk-21.0.8'
let pack = process.env.MCPLAY_PACK || 'uptime'

const logFile = () => path.join(UPTIME, 'test', pack + '-play', 'boot.log')
const sleep = ms => new Promise(r => setTimeout(r, ms))

// ---- RCON

class Rcon {
  constructor() { this.sock = null; this.buf = Buffer.alloc(0); this.waiting = new Map(); this.id = 10 }
  connect() {
    return new Promise((resolve, reject) => {
      const s = net.connect(RCON_PORT, '127.0.0.1')
      s.once('error', reject)
      s.on('data', d => this.onData(d))
      s.on('close', () => { this.sock = null; for (const w of this.waiting.values()) w.reject(new Error('RCON connection closed')); this.waiting.clear() })
      s.once('connect', async () => {
        s.removeListener('error', reject)
        s.on('error', () => {})
        this.sock = s
        try {
          const r = await this.request(3, RCON_PASS)
          if (r.id === -1) throw new Error('RCON password refused')
          resolve()
        } catch (e) { reject(e) }
      })
    })
  }
  onData(d) {
    this.buf = Buffer.concat([this.buf, d])
    while (this.buf.length >= 4) {
      const len = this.buf.readInt32LE(0)
      if (this.buf.length < 4 + len) break
      const id = this.buf.readInt32LE(4)
      const body = this.buf.toString('utf8', 12, 4 + len - 2)
      this.buf = this.buf.subarray(4 + len)
      const key = id === -1 ? [...this.waiting.keys()][0] : id
      const w = this.waiting.get(key)
      if (!w) continue
      if (w.parts) {   // a long answer comes in packets of 4096 bytes: the last one is shorter
        w.parts.push(body)
        clearTimeout(w.timer)
        if (Buffer.byteLength(body, 'utf8') < 4096) { this.waiting.delete(key); w.resolve({ id, body: w.parts.join('') }) }
        else w.timer = setTimeout(() => { this.waiting.delete(key); w.resolve({ id, body: w.parts.join('') }) }, 400)
      } else { this.waiting.delete(key); w.resolve({ id, body }) }
    }
  }
  send(id, type, body) {
    const b = Buffer.from(body, 'utf8')
    const p = Buffer.alloc(14 + b.length)
    p.writeInt32LE(10 + b.length, 0); p.writeInt32LE(id, 4); p.writeInt32LE(type, 8); b.copy(p, 12)
    this.sock.write(p)
  }
  request(type, body) {
    const id = this.id++
    return new Promise((resolve, reject) => { this.waiting.set(id, { resolve, reject }); this.send(id, type, body) })
  }
  command(cmd, timeoutMs = 60000) {
    const id = this.id++
    return new Promise((resolve, reject) => {
      const t = setTimeout(() => { this.waiting.delete(id); reject(new Error('RCON timeout')) }, timeoutMs)
      // Minecraft reads one packet per socket read, so only one request may be in flight
      this.waiting.set(id, { resolve: r => { clearTimeout(t); resolve(r.body) }, reject, parts: [] })
      this.send(id, 2, cmd)
    })
  }
}

let rcon = null
async function rconReady() {
  if (rcon && rcon.sock) return rcon
  const r = new Rcon()
  await r.connect()
  rcon = r
  return r
}
let queue = Promise.resolve()
function run(cmd) {   // one command at a time (see Rcon.command)
  const next = queue.then(async () => {
    const r = await rconReady()
    return (await r.command(cmd.replace(/^\//, ''))).trim() || '(no output)'
  })
  queue = next.catch(() => {})
  return next
}
async function isUp() { try { await rconReady(); return true } catch { return false } }

// ---- server

let child = null
async function start({ pack: p, fresh }) {
  if (await isUp()) return `A server is already running (pack ${pack}). Use stop first to change pack or start fresh.`
  if (p) pack = p
  if (!fs.existsSync(path.join(UPTIME, 'packs', pack))) throw new Error(`no pack ${pack}: see ${path.join(UPTIME, 'packs')}`)
  try { fs.rmSync(logFile()) } catch {}
  const bash = fs.existsSync('C:/Program Files/Git/bin/bash.exe') ? 'C:/Program Files/Git/bin/bash.exe' : 'bash'
  const args = ['play_server.sh', pack, fresh ? '--fresh' : '-', String(RCON_PORT), RCON_PASS]
  child = spawn(bash, args, { cwd: UPTIME, env: { ...process.env, JAVA_HOME }, detached: true, stdio: 'ignore', windowsHide: true })
  child.unref()
  const t0 = Date.now()
  while (Date.now() - t0 < 15 * 60 * 1000) {
    await sleep(3000)
    let log = ''
    try { log = fs.readFileSync(logFile(), 'utf8') } catch {}
    const done = log.match(/Done \(([0-9.,]+)s\)!/)
    if (done) {
      await sleep(1000)
      await rconReady()
      const errors = (log.match(/^.*\/ERROR\].*$/gm) || []).length
      return `Server for pack ${pack} is up (boot ${done[1]}s, ${errors} error lines in the log). Next: bot spawn.`
    }
    const bad = log.match(/BUILD FAILED|Crash report saved|Failed to start the minecraft server|Missing or unsupported mandatory dependencies/)
    if (bad) return `Boot failed (${bad[0]}). Last log lines:\n` + log.split('\n').slice(-25).join('\n')
  }
  return 'Boot timed out after 15 minutes. See log.'
}

async function stop() {
  if (!(await isUp())) return 'No server running.'
  try { await run('stop') } catch {}
  for (let i = 0; i < 40; i++) {
    await sleep(1500)
    if (!(await isUp())) break
  }
  rcon = null
  await sleep(4000)
  try { // the gradle wrapper can leave the game's java behind
    execSync(`powershell -NoProfile -Command "Get-CimInstance Win32_Process | Where-Object { ($_.Name -match 'java') -and $_.CommandLine -match '${pack}-play' -and $_.CommandLine -notmatch 'GradleDaemon' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }"`, { stdio: 'ignore' })
  } catch {}
  return 'Server stopped (world and bot saved).'
}

function readLog({ pattern, lines }) {
  let log
  try { log = fs.readFileSync(logFile(), 'utf8') } catch { return 'No log yet.' }
  let ls = log.split('\n')
  if (pattern) { const re = new RegExp(pattern, 'i'); ls = ls.filter(l => re.test(l)) }
  return ls.slice(-(lines || 30)).map(l => l.slice(0, 300)).join('\n') || '(nothing matched)'
}

// ---- MCP

const BOT_HELP = `/dcbot actions of the survival test player ClaudeBot: one per line (several lines run in order and stop at the first that fails).
Answers are one line of JSON each; "msgs" are messages blocks showed the player, "warning" what a player would notice (full inventory...).
Actions (coordinates are absolute "x y z"; items are ids like minecraft:oak_log or datacenter:server_rack):
 spawn [x y z] | reset (empty inventory, at world spawn) | status | inv | pickup (items at its feet)
 goto x y z (teleports to the nearest standable spot; distance is counted) | surface x z | portal (go through the portal it stands in)
 scan [radius 1-24] [filter] (block ids around, with nearest position; no filter hides stone/dirt/water...)
 block x y z (state, block entity data, whether it is in reach)
 break x y z (uses its best tool, picks up drops; reach ~4.5 blocks) | place x y z item [north|south|east|west|up|down] (looking that way: clicks the face of the block on that side if there is one, which is what buses, hoppers... attach to)
 use x y z [item] (right-click; opens the block's menu, else uses the item: a bucket on water, flint and steel...)
 useitem item [offhand item] (right-click in the air and hold until done: eat, Create sandpaper with the item to polish in the off hand)
 menu ("bag" = menu slot of each of its items) | click slot [button] [pickup|quick_move|swap|throw|pickup_all] | button id (a rack's server ⚙ = 0-7) | close
 craft item [count] (crafting-table recipes from its inventory; 3x3 needs a crafting table within reach)
 recipes item (every recipe that makes it: crafting, smelting, the mod's machines...)
 insert x y z item [count] [side] | extract x y z [item] [count] [side] | contents x y z [side] | drop item count
 take item [count] | store item (in an open terminal; menu shows its "stored" grid and the warning a player would read)
 mobs [radius] [filter] (living mobs around) | attack filter (walks to the nearest such mob, hits it with its best weapon until it dies, picks up drops) | useon filter [item] (right-click a mob: shears on a sheep...)
 san action x y z slot value [text] (in an open SAN console, its screen's clicks: 0 put device x y z slot on LUN value (-1 none), 1 toggle host kind slot at x y z on LUN value, 2 rename LUN value to text; the menu lists luns, devices, hosts)`

const TOOLS = [
  { name: 'start', description: 'Start the playtest server of an Uptime pack (takes 1-5 minutes). The world is kept between runs unless fresh.',
    inputSchema: { type: 'object', properties: { pack: { type: 'string', description: 'uptime or uptime-advanced (default: the last one)' }, fresh: { type: 'boolean', description: 'delete the world first' } } } },
  { name: 'stop', description: 'Stop the server, saving the world and the bot.', inputSchema: { type: 'object', properties: {} } },
  { name: 'bot', description: BOT_HELP,
    inputSchema: { type: 'object', properties: { action: { type: 'string', description: 'e.g. "break 10 64 -3" or "craft minecraft:crafting_table"' } }, required: ['action'] } },
  { name: 'cmd', description: 'Run a server console command over RCON and return its output (e.g. "time query daytime", "datacenter craft ..."). For inspection and test setup; play through the bot tool.',
    inputSchema: { type: 'object', properties: { command: { type: 'string' } }, required: ['command'] } },
  { name: 'wait', description: 'Let the game run for some real seconds (machines, crafting jobs, contracts progress at 20 ticks/s).',
    inputSchema: { type: 'object', properties: { seconds: { type: 'number', description: '1-300' } }, required: ['seconds'] } },
  { name: 'log', description: 'Tail the server log, optionally filtered by a regex (e.g. "ERROR|Exception").',
    inputSchema: { type: 'object', properties: { pattern: { type: 'string' }, lines: { type: 'number' } } } },
]

const INSTRUCTIONS = `Playtest an Uptime modpack as a real survival player would, through the bot tool (the /dcbot player): gather, craft,
build and progress with what the bot has. Do not give items, use creative or edit blocks with cmd unless the user asks for that; use cmd to
inspect, and wait to let time pass. Use "recipes" to look up how things are made, as a player would in JEI. Note what is confusing,
impossible, too slow or broken (with the JSON that showed it) and report it. The pack's quests are in ../uptime/quests.py.
Mobs never spawn naturally around the bot (it is not a real player). When a player would meet a mob (squid in water, spiders and
endermen at night, slimes in swamps), you may /summon one such mob near the bot, then hunt it with the bot, and list each summon in the report.`

async function callTool(name, a) {
  switch (name) {
    case 'start': return start(a || {})
    case 'stop': return stop()
    case 'bot': {
      const out = []
      for (const line of String(a.action).split('\n').map(l => l.trim()).filter(Boolean)) {
        const r = await run('dcbot ' + line.replace(/^\/?dcbot\s+/, ''))
        out.push(r)
        if (!r.startsWith('{') || r.includes('"ok":false')) break
      }
      return out.join('\n')
    }
    case 'cmd': return run(String(a.command))
    case 'wait': { const s = Math.max(1, Math.min(300, Number(a.seconds) || 1)); await sleep(s * 1000); return `Waited ${s}s.` }
    case 'log': return readLog(a || {})
    default: throw new Error('unknown tool ' + name)
  }
}

function reply(id, result) { process.stdout.write(JSON.stringify({ jsonrpc: '2.0', id, result }) + '\n') }
function replyError(id, code, message) { process.stdout.write(JSON.stringify({ jsonrpc: '2.0', id, error: { code, message } }) + '\n') }

async function handle(msg) {
  const { id, method, params } = msg
  if (id === undefined) return // notification
  try {
    if (method === 'initialize') {
      return reply(id, { protocolVersion: params && params.protocolVersion || '2025-06-18', capabilities: { tools: {} },
        serverInfo: { name: 'mcplay', version: '1.0.0' }, instructions: INSTRUCTIONS })
    }
    if (method === 'ping') return reply(id, {})
    if (method === 'tools/list') return reply(id, { tools: TOOLS })
    if (method === 'tools/call') {
      try {
        const text = await callTool(params.name, params.arguments || {})
        return reply(id, { content: [{ type: 'text', text: String(text) }] })
      } catch (e) {
        return reply(id, { content: [{ type: 'text', text: 'Error: ' + e.message + (/ECONNREFUSED/.test(e.message) ? ' (is the server running? use start)' : '') }], isError: true })
      }
    }
    return replyError(id, -32601, 'Method not found: ' + method)
  } catch (e) { replyError(id, -32603, e.message) }
}

let pending = ''
process.stdin.setEncoding('utf8')
process.stdin.on('data', chunk => {
  pending += chunk
  let i
  while ((i = pending.indexOf('\n')) >= 0) {
    const line = pending.slice(0, i).trim()
    pending = pending.slice(i + 1)
    if (!line) continue
    let msg
    try { msg = JSON.parse(line) } catch { continue }
    handle(msg)
  }
})
