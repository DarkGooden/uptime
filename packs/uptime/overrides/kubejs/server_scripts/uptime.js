// Uptime: light ties between Create and the datacenter. Early game stays easy.

// [output, input to replace, replacement], checked after they are applied (a warning in logs/kubejs/server.log)
const UPTIME_TIES = [
  // racks are sheet metal; the controller needs a vacuum tube
  ['datacenter:server_rack', 'minecraft:iron_ingot', 'create:iron_sheet'],
  ['datacenter:controller', 'minecraft:diamond', 'create:electron_tube'],
]

ServerEvents.recipes(event => {
  UPTIME_TIES.forEach(t => event.replaceInput({ output: t[0] }, t[1], t[2]))
  let missing = 0
  UPTIME_TIES.forEach(t => {
    let n = 0
    event.forEachRecipe({ output: t[0], input: t[2] }, r => { n++ })
    if (n === 0) { missing++; console.warn(`[Uptime] tie not applied: ${t[0]} <- ${t[2]}`) }
  })
  console.info(`[Uptime] ${UPTIME_TIES.length - missing}/${UPTIME_TIES.length} recipe ties applied`)
})
