// Uptime: the story start. "You inherited a bankrupt hosting company." On a new world, a small ruined server room
// appears once next to the world spawn: two dead racks, the liquidator's letter on a lectern and a chest with what the
// creditors left. A world that already existed (older than a few minutes) never gets it, so a running server's builds
// near spawn are safe. Done once per world: the flag lives in the server's persistent data.

const STORY_FLAG = 'uptimeRuinBuilt'
const STORY_NEW_WORLD_TICKS = 20 * 60 * 5  // only worlds younger than 5 minutes of game time get the ruin
const STORY_ADVANCED = Platform.isLoaded('immersiveengineering')

// what the creditors did not take: enough for the first quests of each pack (generator, power cable, first tools)
const STORY_LOOT = STORY_ADVANCED
  ? [['minecraft:coal', 24], ['minecraft:iron_ingot', 10], ['minecraft:copper_ingot', 12], ['minecraft:white_wool', 4],
     ['minecraft:bread', 8], ['minecraft:torch', 16], ['minecraft:redstone', 8]]
  : [['minecraft:coal', 24], ['minecraft:iron_ingot', 8], ['minecraft:copper_ingot', 12], ['minecraft:white_wool', 4],
     ['minecraft:bread', 8], ['minecraft:torch', 16], ['minecraft:andesite', 16]]

const STORY_PAGES = [
  'UPTIME HOSTING LTD.\n(in liquidation)\n\nTo the heir of the late owner.\n\nDear Sir or Madam,\n\nThe company has gone bankrupt. Its customers left, its staff left, and the creditors took nearly everything.',
  'What remains is yours: this server room, two racks that no longer boot, and a chest of odds and ends.\n\nThe lease is paid. The power is not.',
  'Your late relative left a note on the wall: "Five nines or bust." I am told it means the servers must never go down.\n\nIf you mean to start again, open your quest book (the key is in the controls). It begins with the paperwork.',
  'Small print:\n\n- Customers pay only while the service is up.\n- Heat breaks things.\n- Nobody will lend you money.\n\nGood luck.\n\n- The Liquidator',
]

function storySurface(level, x, z) {
  for (let y = 200; y > level.minBuildHeight + 1; y--) {
    let b = level.getBlock(x, y, z)
    let id = String(b.id)
    if (id.indexOf('leaves') >= 0 || id.indexOf('_log') >= 0 || id.indexOf('_wood') >= 0) continue
    let state = b.blockState
    if (state.liquid() || state.blocksMotion()) return y
  }
  return 63
}

// deterministic "random" per block, so the ruin is the same on every world
function storyNoise(x, y, z) {
  let h = (x * 73856093) ^ (y * 19349663) ^ (z * 83492791)
  h = (h ^ (h >>> 13)) * 1274126177
  return ((h ^ (h >>> 16)) >>> 0) % 100
}

function storyWall(x, y, z) {
  let n = storyNoise(x, y, z)
  return n < 40 ? 'minecraft:cracked_stone_bricks' : n < 65 ? 'minecraft:mossy_stone_bricks' : 'minecraft:stone_bricks'
}

function storyBook() {
  let pages = STORY_PAGES.map(p => "'" + JSON.stringify({ text: p }).replace(/\\/g, '\\\\').replace(/'/g, "\\'") + "'")
  return '{id:"minecraft:written_book",count:1,components:{"minecraft:written_book_content":{title:"Letter from the liquidator",author:"The Liquidator",pages:[' + pages.join(',') + ']}}}'
}

function buildRuin(server) {
  let level = server.overworld()
  let spawn = level.getSharedSpawnPos()
  // 9 x 7 footprint east of spawn, the doorway (west wall) facing it
  let x0 = spawn.x + 8, z0 = spawn.z - 3
  let heights = [[x0, z0], [x0 + 8, z0], [x0, z0 + 6], [x0 + 8, z0 + 6], [x0 + 4, z0 + 3]]
    .map(p => storySurface(level, p[0], p[1])).sort((a, b) => a - b)
  let g = heights[2]  // the floor sits on the median ground height
  let cmds = []
  let set = (x, y, z, block) => cmds.push(`setblock ${x} ${y} ${z} ${block}`)
  let fill = (a, b, c, d, e, f, block) => cmds.push(`fill ${a} ${b} ${c} ${d} ${e} ${f} ${block}`)
  // foundation where the ground dips, then a clear box above the floor (trees, hills)
  fill(x0, g - 5, z0, x0 + 8, g - 1, z0 + 6, 'minecraft:cobblestone replace minecraft:air')
  fill(x0, g - 5, z0, x0 + 8, g - 1, z0 + 6, 'minecraft:cobblestone replace minecraft:water')
  fill(x0 - 1, g + 1, z0 - 1, x0 + 9, g + 9, z0 + 7, 'minecraft:air')
  for (let x = x0; x <= x0 + 8; x++) for (let z = z0; z <= z0 + 6; z++) {
    let n = storyNoise(x, g, z)
    set(x, g, z, n < 15 ? 'minecraft:gravel' : n < 45 ? 'minecraft:cracked_stone_bricks' : n < 60 ? 'minecraft:mossy_stone_bricks' : 'minecraft:stone_bricks')
  }
  for (let y = g + 1; y <= g + 3; y++) for (let x = x0; x <= x0 + 8; x++) for (let z = z0; z <= z0 + 6; z++) {
    let edge = x == x0 || x == x0 + 8 || z == z0 || z == z0 + 6
    if (!edge) continue
    if (y == g + 3 && storyNoise(x, y, z) < 22) continue  // crumbled top course
    set(x, y, z, storyWall(x, y, z))
  }
  // doorway facing spawn, broken windows
  fill(x0, g + 1, z0 + 3, x0, g + 2, z0 + 3, 'minecraft:air')
  ;[[x0 + 2, z0], [x0 + 6, z0], [x0 + 2, z0 + 6], [x0 + 6, z0 + 6]].forEach(p => set(p[0], g + 2, p[1], 'minecraft:iron_bars'))
  set(x0 + 8, g + 2, z0 + 3, 'minecraft:air')
  // roof of slabs with a collapsed corner (rubble on the floor below it)
  for (let x = x0; x <= x0 + 8; x++) for (let z = z0; z <= z0 + 6; z++) {
    let hole = x >= x0 + 5 && x <= x0 + 7 && z >= z0 + 1 && z <= z0 + 2
    if (hole || storyNoise(x, g + 4, z) < 12) continue
    set(x, g + 4, z, storyNoise(x, g + 5, z) < 50 ? 'minecraft:stone_brick_slab' : 'minecraft:cobblestone_slab')
  }
  set(x0 + 5, g + 1, z0 + 1, 'minecraft:cobblestone')
  set(x0 + 6, g + 1, z0 + 2, 'minecraft:gravel')
  set(x0 + 6, g + 1, z0 + 1, 'minecraft:cobblestone_slab')
  // two dead racks against the back wall, facing the door (one with its door hanging open)
  set(x0 + 7, g + 1, z0 + 4, 'datacenter:server_rack[facing=west,half=lower,open=true]')
  set(x0 + 7, g + 2, z0 + 4, 'datacenter:server_rack[facing=west,half=upper,open=true]')
  set(x0 + 7, g + 1, z0 + 5, 'datacenter:server_rack[facing=west,half=lower,open=false]')
  set(x0 + 7, g + 2, z0 + 5, 'datacenter:server_rack[facing=west,half=upper,open=false]')
  // cobwebs in the corners, under the roof
  ;[[x0 + 1, z0 + 1], [x0 + 1, z0 + 5], [x0 + 7, z0 + 3], [x0 + 3, z0 + 5], [x0 + 4, z0 + 1]].forEach(p => set(p[0], g + 3, p[1], 'minecraft:cobweb'))
  set(x0 + 7, g + 1, z0 + 3, 'minecraft:cobweb')
  // the letter and the chest
  set(x0 + 2, g + 1, z0 + 1, 'minecraft:lectern[facing=south,has_book=true]{Book:' + storyBook() + '}')
  let items = STORY_LOOT.map((it, i) => `{Slot:${i}b,id:"${it[0]}",count:${it[1]}}`).join(',')
  set(x0 + 3, g + 1, z0 + 5, `minecraft:chest[facing=north]{Items:[${items}]}`)
  // the old sign by the door
  set(x0 - 1, g + 3, z0 + 2, `minecraft:oak_wall_sign[facing=west]{front_text:{messages:['""','"UPTIME"','"HOSTING"','"- closed -"']}}`)
  let failed = 0
  cmds.forEach(c => { if (server.runCommandSilent(c) <= 0 && c.indexOf(' replace ') < 0) failed++ })
  console.info(`[Uptime] story ruin built at ${x0} ${g} ${z0} (${cmds.length} commands, ${failed} failed)`)
}

// game ticks the world has run (the overworld's game time), or -1 if it cannot be read
function storyAge(server) {
  let level = server.overworld()
  let tries = [() => level.getGameTime(), () => level.gameTime, () => level.getLevelData().getGameTime(), () => level.levelData.gameTime]
  for (let i = 0; i < tries.length; i++) {
    try { let t = Number(tries[i]()); if (!isNaN(t)) return t } catch (e) { }
  }
  return -1
}

ServerEvents.loaded(event => {
  let server = event.server
  let data = server.persistentData
  if (data.getBoolean(STORY_FLAG)) return
  data.putBoolean(STORY_FLAG, true)
  let age = storyAge(server)
  if (age < 0 || age > STORY_NEW_WORLD_TICKS) {
    console.info(`[Uptime] story ruin skipped: not a new world (age ${age} ticks)`)
    return
  }
  buildRuin(server)
})
