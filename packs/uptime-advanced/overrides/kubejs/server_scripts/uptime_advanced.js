// Uptime Advanced: the datacenter sits on top of the industry, and the industry's computers run on datacenter silicon.

// [output, input to replace, replacement]. Each tie is checked after it is applied: a mod update that renames an item
// or rewrites a recipe shows up as a warning in logs/kubejs/server.log instead of silently dropping the tie.
const UPTIME_TIES = [
  // the datacenter needs the industry: steel and Mekanism circuits
  ['datacenter:server_rack', 'minecraft:iron_ingot', '#c:ingots/steel'],
  ['datacenter:controller', 'minecraft:iron_ingot', '#c:ingots/steel'],
  ['datacenter:controller', 'minecraft:diamond', 'mekanism:advanced_control_circuit'],
  ['datacenter:cloud_gateway', 'minecraft:ender_pearl', 'mekanism:teleportation_core'],
  // the industry's computers need datacenter chips
  ['computercraft:computer_advanced', '#c:dusts/redstone', 'datacenter:cpu_basic'],
  ['bigreactors:reinforced_reactorcomputerport', '#c:storage_blocks/gold', 'datacenter:controller_chip'],
  ['bigreactors:reinforced_turbinecomputerport', '#c:storage_blocks/gold', 'datacenter:controller_chip'],
  ['mekanism:qio_drive_base', 'mekanism:ultimate_control_circuit', 'datacenter:nand_chip'],
  ['mekanism:antiprotonic_nucleosynthesizer', '#c:circuits/ultimate', 'datacenter:cpu_extreme'],
  // the end goal needs the end of Mekanism
  ['datacenter:exascale_mainframe', 'minecraft:netherite_ingot', 'mekanism:pellet_antimatter'],
  ['modern_industrialization:processing_unit', 'modern_industrialization:arithmetic_logic_unit', 'datacenter:cpu_pro'],
]

// Recipe types KubeJS cannot edit (Mekanism's mek_data keeps the item's contents, Oritech's Atomic Forge): replaced whole,
// same id, the original JSON with one ingredient changed
const UPTIME_REWRITES = {
  'mekanism:digital_miner': { type: 'mekanism:mek_data', category: 'misc',
    key: { A: { tag: 'mekanism:alloys/atomic' }, C: { item: 'datacenter:cpu_pro' }, R: { item: 'mekanism:robit' },
           S: { item: 'mekanism:logistical_sorter' }, T: { item: 'mekanism:teleportation_core' }, X: { item: 'mekanism:steel_casing' } },
    pattern: ['ACA', 'SRS', 'TXT'], result: { count: 1, id: 'mekanism:digital_miner' } },
  'mekanism:qio_drive_array': { type: 'mekanism:mek_data', category: 'misc',
    key: { '#': { tag: 'mekanism:personal_storage' }, C: { item: 'datacenter:controller_chip' }, G: { tag: 'c:glass_panes' },
           I: { tag: 'c:ender_pearls' }, T: { item: 'mekanism:teleportation_core' } },
    pattern: ['TGT', 'C#C', 'TIT'], result: { count: 1, id: 'mekanism:qio_drive_array' } },
  'oritech:atomicforge/advcomputer': { type: 'oritech:atomic_forge',
    ingredients: [{ item: 'oritech:processing_unit' }, { item: 'datacenter:silicon_wafer' }, { item: 'datacenter:silicon_wafer' }],
    results: [{ count: 1, id: 'oritech:advanced_computing_engine' }], time: 5 },
}

// Early-game recipes without far-away materials (playtest 2026-12-14: prismarine needs guardians, dried kelp an ocean,
// quartz the Nether). Advanced Datacenter has them from 0.8.1; until the pack ships that version they are added here,
// and skipped when the mod already has them (the filter finds the mod's own recipe).
// [id, output, count, pattern, key, filter that finds the mod's version]
const UPTIME_EARLY = [
  ['uptime:fiber_cable_copper', 'datacenter:fiber_cable', 4, ['GGG', 'CSC', 'GGG'],
    { G: 'minecraft:glass_pane', C: '#c:ingots/copper', S: 'minecraft:string' }, { id: 'datacenter:fiber_cable_copper' }],
  ['uptime:power_cable_wool', 'datacenter:power_cable', 12, ['KKK', 'CCC', 'KKK'],
    { K: '#minecraft:wool', C: '#c:ingots/copper' }, { id: 'datacenter:power_cable', input: 'minecraft:white_wool' }],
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
  addEarly(event, 'Uptime Advanced')
  // one bronze: the datacenter's alloy furnace bronze and Modern Industrialization's trade 1 for 1 (playtest 7)
  event.shapeless('modern_industrialization:bronze_ingot', ['datacenter:bronze_ingot']).id('uptime:bronze_to_mi')
  event.shapeless('datacenter:bronze_ingot', ['modern_industrialization:bronze_ingot']).id('uptime:bronze_from_mi')
  UPTIME_TIES.forEach(t => event.replaceInput({ output: t[0] }, t[1], t[2]))
  Object.keys(UPTIME_REWRITES).forEach(id => {
    event.remove({ id: id })
    event.custom(UPTIME_REWRITES[id]).id(id)
  })
  let ok = 0
  UPTIME_TIES.forEach(t => {
    let n = 0
    event.forEachRecipe({ output: t[0], input: t[2] }, r => { n++ })
    if (n > 0) ok++
    else console.warn(`[Uptime Advanced] tie not applied: ${t[0]} <- ${t[2]}`)
  })
  console.info(`[Uptime Advanced] ${ok}/${UPTIME_TIES.length} recipe ties applied`)
})

// The rewrites are checked in the loaded recipes (forEachRecipe does not see recipes added by event.custom)
ServerEvents.loaded(event => {
  const RL = Java.loadClass('net.minecraft.resources.ResourceLocation')
  let ok = 0
  Object.keys(UPTIME_REWRITES).forEach(id => {
    let holder = event.server.recipeManager.byKey(RL.parse(id)).orElse(null)
    let json = UPTIME_REWRITES[id]
    let wanted = JSON.stringify(json).match(/datacenter:[a-z_]+/)[0]
    let found = holder != null && holder.value().getIngredients().stream().anyMatch(i => i.test(Item.of(wanted)))
    if (found) ok++
    else console.warn(`[Uptime Advanced] rewrite not applied: ${id} has no ${wanted}`)
  })
  console.info(`[Uptime Advanced] ${ok}/${Object.keys(UPTIME_REWRITES).length} recipe rewrites loaded`)
})
