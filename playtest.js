// Simulated playtest (copied into the test server by test_boot.sh --playtest, never shipped in a pack).
// Builds four small datacenters with commands, runs one in-game hour with /tick sprint and logs what they did,
// with the pack's own config: DataCoin mined by a GPU, a Basic contract's pay, and the heat of a full rack (8 Pro
// CPUs) with no, three and five fans. Every line starts with PLAYTEST so test_boot.sh can print it.
const PT_HOUR = 72000            // ticks in one hour of play
const PT_SAMPLE = 6000           // log the racks every 5 minutes
const PT_WARMUP = 200            // let the networks form before measuring

function ptServer(cpu, os, extra) {
  // parts of one server: CPU (slot 0), RAM (2), drives (10+), GPU (18), motherboard (20), boot SSD with the OS (21)
  let items = [`{Slot:0,id:"datacenter:${cpu}",count:1}`, `{Slot:2,id:"datacenter:ram_64gb",count:1}`,
    `{Slot:20,id:"datacenter:motherboard_single",count:1}`,
    `{Slot:21,id:"datacenter:ssd_drive",count:1,components:{"datacenter:installed_os":"${os}"}}`].concat(extra || [])
  return `{Size:23,Items:[${items.join(',')}],overclock:0b,raid:0b,install:-1,lun:0}`
}

function ptRack(x, servers, chassis) {
  let slots = [], parts = []
  for (let i = 0; i < 8; i++) {
    if (i < servers.length) slots.push(`{Slot:${i},id:"datacenter:server_1u",count:1}`.replace('server_1u', chassis || 'server_1u'))
    parts.push(i < servers.length ? servers[i] : '{Size:23,Items:[]}')
  }
  return [`setblock ${x} 100 0 datacenter:server_rack[facing=north,half=lower,open=false]{servers:{Size:8,Items:[${slots.join(',')}]},parts:[${parts.join(',')}]}`,
    `setblock ${x} 101 0 datacenter:server_rack[facing=north,half=upper,open=false]`]
}

function ptFans(x, n) {
  // cooling fans touching the rack at x, facing the same way as the rack: east side (both halves), on top, then
  // behind it (both halves). The west side is the fiber.
  return [`${x + 1} 100 0`, `${x + 1} 101 0`, `${x} 102 0`, `${x} 100 1`, `${x} 101 1`].slice(0, n || 3)
    .map(p => `setblock ${p} datacenter:cooling_fan[facing=north]`)
}

function ptNetwork(x, unmapped) {
  // power -> controller -> fiber; the rack goes at x+3 and consoles touch the fiber or the rack. craftMask: autocrafting
  // (where contract pay goes) reaches every LUN, as after mapping it in a SAN console (requireMapping = true)
  return [`setblock ${x} 100 0 datacenter:creative_power`, `setblock ${x + 1} 100 0 datacenter:controller${unmapped ? '' : '{craftMask:255}'}`,
    `setblock ${x + 2} 100 0 datacenter:fiber_cable`]
}

const PT_FULL = []
for (let i = 0; i < 8; i++) PT_FULL.push(ptServer('cpu_pro', 'hypervisor'))

const PT_SETUP = [].concat(
  ['forceload add -4 -4 124 8'],
  // A (x=0): one 2U compute server (1U has no PCIe slot) with one basic GPU, mining at 100 %
  ptNetwork(0), ptRack(3, [ptServer('cpu_basic', 'compute', ['{Slot:18,id:"datacenter:gpu_basic",count:1}'])], 'server_2u'),
  ['setblock 3 100 -1 datacenter:crypto_console[facing=north]'], ptFans(3),
  // B (x=20): two hypervisors (cores + an NVMe for the pay) and a Basic contract
  ptNetwork(20), ptRack(23, [ptServer('cpu_pro', 'hypervisor', ['{Slot:10,id:"datacenter:nvme_drive",count:1}']),
    ptServer('cpu_pro', 'hypervisor', ['{Slot:10,id:"datacenter:nvme_drive",count:1}'])]),
  ['setblock 22 100 -1 datacenter:billing_console{Items:[{Slot:0b,id:"datacenter:contract_basic",count:1}]}'], ptFans(23),
  // C (x=40): a full rack, no cooling
  ptNetwork(40), ptRack(43, PT_FULL),
  // D (x=60): the same rack with three fans; E (x=80): with five
  ptNetwork(60), ptRack(63, PT_FULL), ptFans(63),
  ptNetwork(80), ptRack(83, PT_FULL), ptFans(83, 5),
  // F (x=100): B as a new player builds it, with no SAN mapping: where does the pay go?
  ptNetwork(100, true), ptRack(103, [ptServer('cpu_pro', 'hypervisor', ['{Slot:10,id:"datacenter:nvme_drive",count:1}'])]),
  ['setblock 102 100 -1 datacenter:billing_console{Items:[{Slot:0b,id:"datacenter:contract_basic",count:1}]}'], ptFans(103)
)

let ptTick = -1, ptStart = {}

function ptGet(server, cmd) {
  // the command's result (runCommandSilent returns nothing); a failing check counts as 0
  try {
    return server.getCommands().getDispatcher().execute(cmd, server.createCommandSourceStack().withSuppressedOutput())
  } catch (e) {
    return 0
  }
}

function ptRackState(server, x) {
  let t = ptGet(server, `data get block ${x} 100 0 temperature 10`) / 10
  let crit = ptGet(server, `data get block ${x} 100 0 critical`)
  let cpus = 0
  for (let i = 0; i < 8; i++) cpus += ptGet(server, `execute if data block ${x} 100 0 parts[${i}].Items[{Slot:0}]`)
  return `${t.toFixed(1)}C${crit ? ' CRITICAL' : ''} cpus=${cpus}`
}

ServerEvents.loaded(event => {
  const server = event.server
  PT_SETUP.forEach(c => server.runCommandSilent(c))
  let failed = PT_SETUP.filter(c => !c.startsWith('forceload') && ptGet(server, c.replace(/^setblock (\S+ \S+ \S+) (\S+?)[[{].*$|^setblock (\S+ \S+ \S+) (\S+)$/, (m, p1, b1, p2, b2) => `execute if block ${p1 || p2} ${b1 || b2}`)) !== 1)
  console.info(`PLAYTEST setup: ${PT_SETUP.length} commands, ${failed.length} blocks missing${failed.length ? ': ' + failed.map(c => c.substring(0, 60)).join(' / ') : ''}`)
  ptTick = 0
})

ServerEvents.tick(event => {
  if (ptTick < 0) return
  const server = event.server
  ptTick++
  if (ptTick === PT_WARMUP) {
    server.runCommandSilent('datacenter crypto 3 100 -1 share 4')  // the console needs a formed network
    ptStart.coin = ptGet(server, 'datacenter crypto 3 100 -1 balance')
    console.info(`PLAYTEST start: controller A active=${ptGet(server, 'execute if block 1 100 0 datacenter:controller[active=true]')} B active=${ptGet(server, 'execute if block 21 100 0 datacenter:controller[active=true]')}`)
    server.runCommandSilent(`tick sprint ${PT_HOUR}`)
  }
  let t = ptTick - PT_WARMUP
  if (t > 0 && t % PT_SAMPLE === 0) {
    let c = 'data get block 22 100 -1 Items[0].components."datacenter:contract"'
    console.info(`PLAYTEST ${t / 1200} min: full rack, no fans ${ptRackState(server, 43)} | 3 fans ${ptRackState(server, 63)} | 5 fans ${ptRackState(server, 83)}` +
      ` | GPU rack ${ptRackState(server, 3)} | contract rack ${ptRackState(server, 23)}, up ${ptGet(server, c + '.up')}/${ptGet(server, c + '.seconds')} s, billed ${ptGet(server, c + '.billed')}, owed ${ptGet(server, c + '.owed')}`)
  }
  if (t === PT_HOUR) {
    let coin = (ptGet(server, 'datacenter crypto 3 100 -1 balance') - ptStart.coin) / 1000
    let billed = ptGet(server, 'data get block 22 100 -1 Items[0].components."datacenter:contract".billed')
    let breaches = ptGet(server, 'data get block 22 100 -1 Items[0].components."datacenter:contract".breaches')
    let pos = ptGet(server, 'data get block 22 100 -1 Items[0].components."datacenter:contract".seconds')
    console.info(`PLAYTEST result: 1 basic GPU mined ${coin.toFixed(2)} DC in 1 h`)
    console.info(`PLAYTEST result: Basic contract billed ${billed} currency in 1 h (breaches ${breaches}, ${pos} s into the current cycle)`)
    let f = 'data get block 102 100 -1 Items[0].components."datacenter:contract"'
    console.info(`PLAYTEST result: same contract without SAN mapping: billed ${ptGet(server, f + '.billed')}, owed ${ptGet(server, f + '.owed')}`)
    console.info('PLAYTEST_DONE')
    ptTick = -1
  }
})
