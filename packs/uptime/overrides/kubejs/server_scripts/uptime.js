// Uptime: light ties between Create and the datacenter. Early game stays easy.
ServerEvents.recipes(event => {
  // racks are sheet metal; the controller needs a vacuum tube
  event.replaceInput({ output: 'datacenter:server_rack' }, 'minecraft:iron_ingot', 'create:iron_sheet')
  event.replaceInput({ output: 'datacenter:controller' }, 'minecraft:diamond', 'create:electron_tube')
  console.info('[Uptime] datacenter recipes tied to Create')
})
