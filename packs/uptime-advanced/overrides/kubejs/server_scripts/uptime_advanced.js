// Uptime Advanced: the datacenter sits on top of the industry. Steel from any mod, Mekanism circuits.
ServerEvents.recipes(event => {
  const steel = '#c:ingots/steel'
  event.replaceInput({ output: 'datacenter:server_rack' }, 'minecraft:iron_ingot', steel)
  event.replaceInput({ output: 'datacenter:controller' }, 'minecraft:iron_ingot', steel)
  event.replaceInput({ output: 'datacenter:controller' }, 'minecraft:diamond', 'mekanism:advanced_control_circuit')
  event.replaceInput({ output: 'datacenter:crypto_console' }, 'minecraft:gold_ingot', 'mekanism:elite_control_circuit')
  event.replaceInput({ output: 'datacenter:cloud_gateway' }, 'minecraft:ender_pearl', 'mekanism:teleportation_core')
  console.info('[Uptime Advanced] datacenter recipes tied to steel and Mekanism')
})
