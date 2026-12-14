// Uptime: light ties between Create and the datacenter. Early game stays easy.

// [output, input to replace, replacement], checked after they are applied (a warning in logs/kubejs/server.log)
const UPTIME_TIES = [
  // racks are sheet metal (a Create sheet or the mod's own plate); the controller needs a vacuum tube
  ['datacenter:server_rack', 'minecraft:iron_ingot', '#c:plates/iron'],
  ['datacenter:controller', 'minecraft:diamond', 'create:electron_tube'],
]

// Early-game recipes without far-away materials (playtest 2026-12-14: prismarine needs guardians, dried kelp an ocean,
// quartz the Nether). Advanced Datacenter has them from 0.8.1; until the pack ships that version they are added here,
// and skipped when the mod already has them (the filter finds the mod's own recipe).
// [id, output, count, pattern, key, filter that finds the mod's version]
const UPTIME_EARLY = [
  ['uptime:fiber_cable_copper', 'datacenter:fiber_cable', 4, ['GGG', 'CSC', 'GGG'],
    { G: 'minecraft:glass_pane', C: '#c:ingots/copper', S: 'minecraft:string' }, { id: 'datacenter:fiber_cable_copper' }],
  ['uptime:power_cable_wool', 'datacenter:power_cable', 12, ['KKK', 'CCC', 'KKK'],
    { K: '#minecraft:wool', C: '#c:ingots/copper' }, { id: 'datacenter:power_cable', input: 'minecraft:white_wool' }],
  // SIMPLE recipe mode only
  ['uptime:circuit_board_copper', 'datacenter:circuit_board', 1, ['NRN', 'CIC'],
    { N: 'minecraft:gold_nugget', R: 'minecraft:redstone', C: '#c:ingots/copper', I: 'minecraft:iron_ingot' },
    { id: 'datacenter:circuit_board_copper' }],
  ['uptime:cpu_basic_amethyst', 'datacenter:cpu_basic', 1, ['AGA', 'GCG', 'ARA'],
    { A: 'minecraft:amethyst_shard', G: 'minecraft:gold_nugget', C: 'datacenter:circuit_board', R: 'minecraft:redstone' },
    { id: 'datacenter:cpu_basic_amethyst' }],
]

function addEarly(event, tag) {
  let added = 0
  UPTIME_EARLY.forEach(r => {
    let has = 0
    event.forEachRecipe(r[5], x => { has++ })
    if (has > 0) return
    event.shaped(Item.of(r[1], r[2]), r[3], r[4]).id(r[0])
    added++
  })
  console.info(`[${tag}] ${added}/${UPTIME_EARLY.length} early recipes added (the rest come with the mod)`)
}

ServerEvents.recipes(event => {
  addEarly(event, 'Uptime')
  UPTIME_TIES.forEach(t => event.replaceInput({ output: t[0] }, t[1], t[2]))
  let missing = 0
  UPTIME_TIES.forEach(t => {
    let n = 0
    event.forEachRecipe({ output: t[0], input: t[2] }, r => { n++ })
    if (n === 0) { missing++; console.warn(`[Uptime] tie not applied: ${t[0]} <- ${t[2]}`) }
  })
  console.info(`[Uptime] ${UPTIME_TIES.length - missing}/${UPTIME_TIES.length} recipe ties applied`)
})
