"""Quests for the other mods of the packs: one group per mod (or theme) in the side bar, a few chapters inside, each
chapter a line of progression. Quests link across mods where the pack's recipes do (kubejs/server_scripts): the
datacenter's controller waits for Create's electron tube, Mekanism's QIO for the datacenter's chips, and so on.

Description lines are (pt, en) pairs, except lines kept from older quests, which quests_en.py translates."""
from quests_lib import item, adv, dim, check, give, xp, q, ch, group

# ---- Create (Uptime) ---------------------------------------------------------------------------------------------

def create():
    basics = ch("create_basics", "1 · Primeiros Passos", "1 · First Steps", "create:cogwheel", [
        q("andesite", (0, 0), "create:andesite_alloy", "Andesite Alloy", "Liga de Andesito",
          [("A **Liga de Andesito** (andesito com pepitas de ferro ou zinco) é a base de quase tudo no Create.",
            "**Andesite Alloy** (andesite with iron or zinc nuggets) is the base of almost everything in Create.")],
          [item("create:andesite_alloy", 16)], [], [xp(5)]),
        q("kinetics", (2, 0), "create:cogwheel", "Moving Parts", "Peças em Movimento",
          [("**Eixos** e **rodas dentadas** levam a rotação de bloco em bloco.",
            "**Shafts** and **cogwheels** carry rotation from block to block."),
           ("Uma roda dentada grande ao lado de uma pequena muda a velocidade.",
            "A large cogwheel next to a small one changes the speed.")],
          [item("create:shaft", 8), item("create:cogwheel", 8)], ["andesite"], [give("create:large_cogwheel", 2)]),
        q("wheel", (4, 0), "create:water_wheel", "Spin", "Rodar",
          ["O **Create** dá força mecânica. Uma roda de água é o início."],
          [item("create:water_wheel"), item("create:andesite_alloy", 16)], ["kinetics"], [give("create:cogwheel", 16)]),
        q("casing", (2, 2), "create:andesite_casing", "Casing", "Carcaça",
          [("A **Carcaça de Andesito** (madeira descascada e liga) protege eixos e faz muitas máquinas.",
            "**Andesite Casing** (stripped wood and alloy) covers shafts and makes many machines.")],
          [item("create:andesite_casing", 8)], ["andesite"], [xp(5)]),
        q("press", (6, 0), "create:mechanical_press", "Sheet Metal", "Chapa",
          [("A **Prensa Mecânica** sobre um depósito ou uma passadeira faz chapas a partir de lingotes.",
            "A **Mechanical Press** over a depot or a belt makes sheets from ingots."),
           ("As **chapas de ferro** entram nos racks do datacenter.",
            "**Iron sheets** go into the datacenter's racks.")],
          [item("create:mechanical_press"), item("create:iron_sheet", 8)], ["wheel", "casing"],
          [give("create:iron_sheet", 8)]),
        q("mixer", (8, 0), "create:mechanical_mixer", "Mix It", "Misturar",
          [("A **Misturadora** sobre uma **bacia** junta ingredientes: ligas, massas e, com calor, latão.",
            "A **Mixer** over a **basin** combines ingredients: alloys, doughs and, with heat, brass."),
           ("Precisa de **30 RPM** ou mais: a roda de água dá 8. Uma **roda dentada grande** a engrenar na diagonal com uma pequena duplica a velocidade; dois andares dão 32.",
            "It needs **30 RPM** or more: a water wheel gives 8. A **large cogwheel** meshing diagonally with a small one doubles the speed; two stages give 32.")],
          [item("create:mechanical_mixer"), item("create:basin")], ["press"], [xp(10)]),
    ], sub=("Rotação, chapas e misturas.", "Rotation, sheets and mixing."))

    brass = ch("create_brass", "2 · Latão e Eletrónica", "2 · Brass and Electronics", "create:electron_tube", [
        q("rose_quartz", (0, 0), "create:rose_quartz", "Rose Quartz", "Quartzo Rosa",
          [("O **Quartzo Rosa** é quartzo do Nether com redstone.",
            "**Rose Quartz** is Nether quartz with redstone.")],
          [item("create:rose_quartz", 4)], ["press"], [give("minecraft:redstone", 16)]),
        q("polished", (2, 0), "create:polished_rose_quartz", "Sanded", "Lixado",
          [("Com **lixa** na mão (botão direito), ou num Deployer, o quartzo rosa fica polido.",
            "With **sandpaper** in hand (right-click), or in a Deployer, rose quartz gets polished.")],
          [item("create:sand_paper"), item("create:polished_rose_quartz", 4)], ["rose_quartz"], [xp(5)]),
        q("electron_tube", (4, 0), "create:electron_tube", "Vacuum Tube", "Válvula",
          [("O **Tubo de Eletrões** (quartzo rosa polido e chapa de ferro) faz as máquinas mais finas do Create.",
            "The **Electron Tube** (polished rose quartz and an iron sheet) makes Create's finer machines."),
           ("No Uptime também é preciso para o **Controlador** do datacenter.",
            "In Uptime the datacenter's **Controller** needs one too.")],
          [item("create:electron_tube", 4)], ["polished"], [xp(10)]),
        q("blaze_burner", (2, 2), "create:blaze_burner", "Caged Fire", "Fogo Enjaulado",
          [("Apanha um blaze com um **Queimador Vazio** (no Nether) e põe-no por baixo da bacia.",
            "Catch a blaze with an **Empty Blaze Burner** (in the Nether) and put it under the basin.")],
          [item("create:blaze_burner")], ["mixer"], [give("minecraft:coal", 16)]),
        q("brass", (4, 2), "create:brass_ingot", "Brass", "Latão",
          [("**Cobre** e **zinco** na misturadora, com o queimador aceso, dão latão.",
            "**Copper** and **zinc** in the mixer, over a lit burner, make brass.")],
          [item("create:brass_ingot", 8)], ["blaze_burner"], [give("create:brass_ingot", 8)]),
        q("brass_casing", (6, 2), "create:brass_casing", "Brass Casing", "Carcaça de Latão",
          [("A **Carcaça de Latão** é a base das máquinas de logística mais espertas.",
            "**Brass Casing** is the base of the smarter logistics machines.")],
          [item("create:brass_casing", 4)], ["brass", "electron_tube"], [xp(10)]),
        q("precision", (8, 2), "create:precision_mechanism", "Precision", "Precisão",
          [("O **Mecanismo de Precisão** sai de uma linha de montagem sequencial (vê no JEI).",
            "The **Precision Mechanism** comes out of a sequenced assembly line (see JEI).")],
          [item("create:precision_mechanism")], ["brass_casing"], [xp(20)]),
        q("arm", (10, 2), "create:mechanical_arm", "Helping Hand", "Uma Mãozinha",
          [("O **Braço Mecânico** tira e põe itens entre depósitos, máquinas e baús à volta dele.",
            "The **Mechanical Arm** moves items between the depots, machines and chests around it.")],
          [item("create:mechanical_arm")], ["precision"], [xp(20)]),
    ], sub=("Do quartzo rosa ao braço mecânico.", "From rose quartz to the mechanical arm."))

    processing = ch("create_processing", "3 · Processamento", "3 · Processing", "create:crushing_wheel", [
        q("millstone", (0, 0), "create:millstone", "Grind", "Moer",
          [("A **Mó** mói minério e pedra devagar. Primeiro passo para mais lingotes por minério.",
            "The **Millstone** slowly grinds ore and stone. A first step to more ingots per ore.")],
          [item("create:millstone")], ["kinetics"], [xp(5)]),
        q("crushing", (2, 0), "create:crushing_wheel", "Crushed", "Triturado",
          [("Duas **Rodas Trituradoras** a rodar uma contra a outra: o minério dá mais, com extras.",
            "Two **Crushing Wheels** spinning against each other: ore yields more, with extras.")],
          [item("create:crushing_wheel", 2)], ["millstone"], [xp(20)]),
        q("fan", (0, 2), "create:encased_fan", "Air Flow", "Corrente de Ar",
          [("Uma **Ventoinha** sopra itens através de água (lava-os), lava (funde-os) ou fogo (assa-os).",
            "A **Fan** blows items through water (washes them), lava (smelts them) or fire (smokes them).")],
          [item("create:encased_fan")], ["kinetics"], [xp(10)]),
        q("deployer", (4, 0), "create:deployer", "Robot Hand", "Mão Robótica",
          [("O **Deployer** usa itens como um jogador: monta, lixa e coloca blocos.",
            "The **Deployer** uses items like a player: assembles, sands and places blocks.")],
          [item("create:deployer")], ["crushing", "brass_casing"], [xp(20)]),
        q("drill", (2, 2), "create:mechanical_drill", "Contraptions", "Engenhocas",
          [("**Brocas** e **serras** mecânicas partem blocos à frente. Numa engenhoca que se move, escavam sozinhas.",
            "Mechanical **drills** and **saws** break the blocks in front. On a moving contraption they dig by themselves.")],
          [item("create:mechanical_drill"), item("create:mechanical_saw")], ["fan"], [xp(10)]),
    ], sub=("Mais lingotes por minério.", "More ingots per ore."))

    logistics = ch("create_logistics", "4 · Logística", "4 · Logistics", "create:belt_connector", [
        q("belt", (0, 0), "create:belt_connector", "Conveyor", "Passadeira",
          [("Com a **passadeira** na mão, liga dois eixos: leva itens (e jogadores).",
            "With a **belt** in hand, link two shafts: it carries items (and players).")],
          [item("create:belt_connector", 4)], ["kinetics"], [give("create:belt_connector", 4)]),
        q("funnel", (2, 0), "create:andesite_funnel", "In and Out", "Entra e Sai",
          [("**Funis** põem e tiram itens de passadeiras, depósitos e baús.",
            "**Funnels** put items on and take them off belts, depots and chests.")],
          [item("create:andesite_funnel", 4), item("create:depot")], ["belt"], [xp(5)]),
        q("tunnel", (4, 0), "create:brass_tunnel", "Split", "Dividir",
          [("**Túneis de Latão** dividem os itens de uma passadeira por várias saídas.",
            "**Brass Tunnels** split a belt's items across several outputs.")],
          [item("create:brass_tunnel", 2)], ["funnel", "brass"], [xp(10)]),
        q("pump", (0, 2), "create:mechanical_pump", "Plumbing", "Canalização",
          [("**Bombas**, **canos** e **tanques** movem fluidos.",
            "**Pumps**, **pipes** and **tanks** move fluids."),
           ("Água canalizada também enche o chiller do datacenter.", "Piped water also fills the datacenter's chiller.")],
          [item("create:mechanical_pump"), item("create:fluid_pipe", 8), item("create:fluid_tank")], ["kinetics"],
          [give("create:fluid_pipe", 8)]),
    ], sub=("Passadeiras, funis e canos.", "Belts, funnels and pipes."))

    power = ch("create_power", "5 · Energia", "5 · Power", "create_new_age:generator_coil", [
        q("coil", (0, 0), "create_new_age:generator_coil", "Rotation to FE", "Rotação em FE",
          ["O **Create: New Age** transforma rotação em FE para o datacenter.",
           "Põe os **ímanes** num anel à volta da bobina, a **2 blocos do eixo** (encostados não geram); as **escovas de carbono** recolhem o FE.",
           "Uma roda de água dá ~16 FE/t: são precisas **~5 rodas** por gerador a carvão. Junta várias ou passa ao vapor."],
          [item("create_new_age:generator_coil"), item("create_new_age:carbon_brushes"),
           item("create_new_age:redstone_magnet", 4)], ["wheel"], [xp(10)]),
        q("wires", (2, 2), "create_new_age:electrical_connector", "Power Lines", "Linhas Elétricas",
          [("**Conectores** e **fio de cobre** levam o FE do New Age para longe, sem cabos no chão.",
            "**Connectors** and **copper wire** carry New Age FE far away, with no cables on the ground.")],
          [item("create_new_age:electrical_connector", 2), item("create_new_age:copper_wire", 8)], ["coil"], [xp(5)]),
        q("steam", (2, 0), "create:steam_engine", "Full Steam", "A Todo o Vapor",
          ["Motores a vapor dão muito mais força: caldeira, queimador de blaze e água."],
          [item("create:steam_engine", 2), item("create:blaze_burner")], ["coil", "blaze_burner"], [xp(20)]),
        q("motor", (4, 2), "create_new_age:basic_motor", "Electric Motor", "Motor Elétrico",
          [("O **Motor** faz o contrário: gasta FE e dá rotação, onde não há água nem vapor.",
            "The **Motor** does the opposite: it uses FE and gives rotation, where there is no water or steam.")],
          [item("create_new_age:basic_motor")], ["wires"], [xp(10)]),
        q("energiser", (4, 0), "create_new_age:basic_energiser", "Overcharged", "Sobrecarregado",
          [("O **Energizador** carrega itens com FE e faz **ferro sobrecarregado** para as peças melhores do New Age.",
            "The **Energiser** charges items with FE and makes **overcharged iron** for New Age's better parts.")],
          [item("create_new_age:basic_energiser"), item("create_new_age:overcharged_iron", 4)], ["steam"], [xp(20)]),
    ], sub=("Create e Create: New Age a alimentar o datacenter.", "Create and Create: New Age powering the datacenter."))

    return group("create", "Create", "Create", "create:cogwheel", [basics, brass, processing, logistics, power])


# ---- Powah (Uptime) ----------------------------------------------------------------------------------------------

def powah():
    basics = ch("powah_basics", "1 · Básico", "1 · Basics", "powah:energizing_orb", [
        q("paste", (0, 0), "powah:dielectric_paste", "Dielectric", "Dielétrico",
          [("A **Pasta Dielétrica** (carvão, argila e lava) isola tudo no Powah.",
            "**Dielectric Paste** (coal, clay and lava) insulates everything in Powah.")],
          [item("powah:dielectric_paste", 8)], [], [give("powah:dielectric_paste", 8)]),
        q("furnator", (2, 0), "powah:furnator_starter", "Powah!", "Powah!",
          ["O **Powah** é energia simples: o Furnator queima combustível e dá FE."],
          [item("powah:furnator_starter")], ["paste"], [give("powah:energy_cell_starter")]),
        q("powah_cable", (2, 2), "powah:energy_cable_starter", "Wired", "Ligado",
          [("Os **cabos de energia** do Powah ligam geradores, células e o datacenter.",
            "Powah's **energy cables** link generators, cells and the datacenter.")],
          [item("powah:energy_cable_starter", 8)], ["paste"], [xp(5)]),
        q("orb", (4, 0), "powah:energizing_orb", "Energizing", "Energizar",
          [("O **Orbe Energizante**, com **hastes energizantes** viradas para ele, transforma itens com FE.",
            "The **Energizing Orb**, with **energizing rods** facing it, transforms items with FE.")],
          [item("powah:energizing_orb"), item("powah:energizing_rod_starter", 2)], ["furnator"], [xp(10)]),
        q("energized_steel", (6, 0), "powah:steel_energized", "Energized Steel", "Aço Energizado",
          [("Ferro e ouro no orbe dão **Aço Energizado**, a base dos tiers seguintes.",
            "Iron and gold in the orb make **Energized Steel**, the base of the next tiers.")],
          [item("powah:steel_energized", 8)], ["orb"], [xp(10)]),
        q("niotic", (8, 0), "powah:crystal_niotic", "Crystals", "Cristais",
          [("Diamantes no orbe dão **cristais nióticos**; esmeraldas dão **espirituosos**. Cada um abre um tier.",
            "Diamonds in the orb make **niotic crystals**; emeralds make **spirited** ones. Each opens a tier.")],
          [item("powah:crystal_niotic", 4), item("powah:crystal_spirited", 2)], ["energized_steel"], [xp(20)]),
    ], sub=("Pasta, orbe e cristais.", "Paste, orb and crystals."))

    power = ch("powah_power", "2 · Geração", "2 · Generation", "powah:reactor_basic", [
        q("magmator", (0, 2), "powah:magmator_starter", "Liquid Heat", "Calor Líquido",
          [("O **Magmator** queima lava em vez de carvão.", "The **Magmator** burns lava instead of coal.")],
          [item("powah:magmator_starter")], ["furnator"], [xp(10)]),
        q("solar", (0, 0), "powah:solar_panel_basic", "Free Energy", "Energia Grátis",
          ["Painéis solares não gastam nada, mas param à noite. Junta baterias."],
          [item("powah:solar_panel_basic", 4), item("datacenter:battery_bank")], ["energized_steel", "ups"], [xp(10)]),
        q("thermo", (2, 2), "powah:thermo_generator_starter", "Geothermal", "Geotermia",
          [("O **Gerador Térmico** tira FE do calor por baixo dele (lava, magma) e gasta água.",
            "The **Thermo Generator** makes FE from the heat below it (lava, magma) and uses water.")],
          [item("powah:thermo_generator_starter")], ["magmator"], [xp(10)]),
        q("reactor", (2, 0), "powah:reactor_basic", "Reactor", "Reator",
          ["O **Reator** do Powah aguenta um datacenter grande. Precisa de urânio e arrefecimento."],
          [item("powah:reactor_basic", 36)], ["solar", "niotic"], [give("powah:energy_cell_hardened")]),
        q("cells", (4, 0), "powah:energy_cell_hardened", "Uninterruptible", "Sem Interrupções",
          ["Uma falha de energia é uma falha de SLA. Guarda energia para as noites e os picos."],
          [item("powah:energy_cell_hardened", 2)], ["reactor", "steam"], [xp(20)]),
        q("ender", (6, 0), "powah:ender_cell_starter", "Wireless Power", "Energia Sem Fios",
          [("As **Ender Cells** partilham a mesma energia em qualquer sítio, e o **Transmissor** carrega o que levas contigo.",
            "**Ender Cells** share the same energy anywhere, and the **Player Transmitter** charges what you carry.")],
          [item("powah:ender_cell_starter", 2), item("powah:player_transmitter_starter")], ["cells"], [xp(20)]),
    ], sub=("Do Furnator ao reator.", "From the Furnator to the reactor."))

    return group("powah", "Powah", "Powah", "powah:energizing_orb", [basics, power])


# ---- Immersive Engineering (Advanced) ----------------------------------------------------------------------------

def immersive():
    start = ch("ie_start", "1 · Aço", "1 · Steel", "immersiveengineering:ingot_steel", [
        q("hammer", (0, 0), "immersiveengineering:hammer", "Engineer's Hammer", "Martelo de Engenheiro",
          [("O **Martelo** forma os multiblocos: constrói a estrutura e bate no bloco do meio.",
            "The **Hammer** forms multiblocks: build the structure and hit its middle block."),
           ("O manual do Immersive Engineering mostra cada estrutura.", "Immersive Engineering's manual shows every structure.")],
          [item("immersiveengineering:hammer")], [], [give("immersiveengineering:manual")]),
        q("coke", (2, 0), "immersiveengineering:coal_coke", "Coke", "Coque",
          [("O **Forno de Coque** (27 tijolos de coque, 3×3×3) transforma carvão em coque e creosoto.",
            "The **Coke Oven** (27 coke bricks, 3×3×3) turns coal into coke and creosote."),
           ("Carvão solto rende mal (16 carvão → 1 coque). Usa **blocos de carvão**: 2 dão 1 bloco de coque, que são 9 coques.",
            "Loose coal yields little (16 coal → 1 coke). Use **coal blocks**: 2 make 1 coke block, which is 9 coke."),
           ("O forno para quando o tanque de creosoto enche: tira-o com baldes. Serve para a madeira tratada.",
            "The oven stops when its creosote tank is full: empty it with buckets. It makes treated wood.")],
          [item("immersiveengineering:cokebrick", 27), item("immersiveengineering:coal_coke", 16)], ["hammer"],
          [give("immersiveengineering:coal_coke", 16)]),
        q("blast", (4, 0), "immersiveengineering:blastbrick", "Blast Furnace", "Alto-Forno",
          [("O **Alto-Forno** (27 tijolos refratários) junta ferro e coque.",
            "The **Blast Furnace** (27 blast bricks) combines iron and coke.")],
          [item("immersiveengineering:blastbrick", 27)], ["coke"], [xp(10)]),
        q("steel", (6, 0), "immersiveengineering:ingot_steel", "Steel", "Aço",
          ["Aço entra nos racks e no controlador. O **Forno de Coque** e o **Alto-Forno** do",
           "Immersive Engineering são o caminho mais curto."],
          [item("immersiveengineering:ingot_steel", 32)], ["blast"], [give("immersiveengineering:coal_coke", 16)]),
        q("components", (2, 2), "immersiveengineering:component_iron", "Components", "Componentes",
          [("**Componentes de ferro** (chapas e cobre) entram em quase todas as máquinas do IE.",
            "**Iron components** (sheets and copper) go into almost every IE machine.")],
          [item("immersiveengineering:component_iron", 4)], ["hammer"], [xp(5)]),
    ], sub=("Do forno de coque ao aço dos racks.", "From the coke oven to the racks' steel."))

    power = ch("ie_power", "2 · Energia", "2 · Power", "immersiveengineering:capacitor_lv", [
        q("ie_wires", (0, 0), "immersiveengineering:wirecoil_copper", "Wire It Up", "Puxar Fios",
          [("**Bobinas de fio** e **conectores** levam FE por cima, de poste em poste.",
            "**Wire coils** and **connectors** carry FE overhead, from post to post.")],
          [item("immersiveengineering:wirecoil_copper", 8), item("immersiveengineering:connector_lv", 4)],
          ["components"], [xp(5)]),
        q("capacitor", (2, 2), "immersiveengineering:capacitor_lv", "Capacitor", "Condensador",
          [("O **Condensador** guarda FE entre os geradores e o consumo.", "The **Capacitor** stores FE between generators and use.")],
          [item("immersiveengineering:capacitor_lv")], ["ie_wires"], [xp(5)]),
        q("windmill", (2, 0), "immersiveengineering:windmill", "Wind and Water", "Vento e Água",
          [("Um **moinho** ou uma **roda de água** a rodar um **dínamo cinético** dá FE sem combustível.",
            "A **windmill** or a **water wheel** turning a **kinetic dynamo** gives FE without fuel.")],
          [item("immersiveengineering:windmill"), item("immersiveengineering:dynamo")], ["ie_wires"], [xp(10)]),
        q("thermoelectric", (4, 0), "immersiveengineering:thermoelectric_generator", "Hot and Cold", "Quente e Frio",
          [("O **Gerador Termoelétrico** dá FE com calor de um lado e frio do outro (lava e gelo, por exemplo).",
            "The **Thermoelectric Generator** makes FE with heat on one side and cold on the other (lava and ice, say).")],
          [item("immersiveengineering:thermoelectric_generator")], ["windmill", "ingot_constantan"], [xp(10)]),
        q("ingot_constantan", (4, 2), "immersiveengineering:ingot_constantan", "Constantan", "Constantan",
          [("Cobre e níquel no **Forno de Liga** (tijolos de liga) dão constantan.",
            "Copper and nickel in the **Alloy Kiln** (kiln bricks) make constantan.")],
          [item("immersiveengineering:alloybrick", 4), item("immersiveengineering:ingot_constantan", 4)], ["capacitor"],
          [xp(5)]),
    ], sub=("Fios, moinhos e geradores.", "Wires, windmills and generators."))

    industry = ch("ie_industry", "3 · Indústria", "3 · Industry", "immersiveengineering:heavy_engineering", [
        q("light", (0, 0), "immersiveengineering:light_engineering", "Light Engineering", "Engenharia Ligeira",
          [("Os **blocos de engenharia ligeira** são o esqueleto da prensa, do triturador e das outras máquinas grandes.",
            "**Light engineering blocks** are the frame of the press, the crusher and the other big machines.")],
          [item("immersiveengineering:light_engineering", 8)], ["components", "steel"], [xp(10)]),
        q("heavy", (2, 0), "immersiveengineering:heavy_engineering", "Heavy Engineering", "Engenharia Pesada",
          [("Com aço fazes **engenharia pesada**: a **Prensa** e o **Triturador** do IE precisam dela.",
            "Steel makes **heavy engineering**: IE's **Metal Press** and **Crusher** need it.")],
          [item("immersiveengineering:heavy_engineering", 4)], ["light"], [xp(20)]),
        q("conveyor", (0, 2), "immersiveengineering:conveyor_basic", "Conveyors", "Tapetes",
          [("**Tapetes rolantes** levam os itens entre as máquinas.", "**Conveyors** carry items between machines.")],
          [item("immersiveengineering:conveyor_basic", 8)], ["light"], [give("immersiveengineering:conveyor_basic", 8)]),
        q("ie_circuits", (4, 0), "immersiveengineering:circuit_board", "Circuits", "Circuitos",
          [("**Válvulas** e **placas de circuito** do IE: as máquinas mais finas pedem-nas.",
            "IE **vacuum tubes** and **circuit boards**: the finer machines ask for them.")],
          [item("immersiveengineering:electron_tube", 4), item("immersiveengineering:circuit_board", 2)], ["heavy"],
          [xp(20)]),
    ], sub=("As máquinas grandes do IE.", "IE's big machines."))

    return group("immersive", "Immersive Engineering", "Immersive Engineering", "immersiveengineering:hammer",
                 [start, power, industry])


# ---- Mekanism (Advanced) -----------------------------------------------------------------------------------------

def mekanism():
    start = ch("mek_start", "1 · Início", "1 · Getting Started", "mekanism:metallurgic_infuser", [
        q("osmium", (0, 0), "mekanism:ingot_osmium", "Osmium", "Ósmio",
          [("O **ósmio** é o metal do Mekanism: procura minério de ósmio.",
            "**Osmium** is Mekanism's metal: look for osmium ore.")],
          [item("mekanism:ingot_osmium", 16)], [], [xp(5)]),
        q("infuser", (2, 0), "mekanism:metallurgic_infuser", "Mekanism", "Mekanism",
          ["O **Infusor Metalúrgico** abre o Mekanism e os circuitos de controlo."],
          [item("mekanism:metallurgic_infuser"), item("mekanism:basic_control_circuit", 4)], ["osmium", "steel"], [xp(10)]),
        q("steel_casing", (4, 2), "mekanism:steel_casing", "Steel Casing", "Carcaça de Aço",
          [("A **Carcaça de Aço** é a base de todas as máquinas do Mekanism.",
            "The **Steel Casing** is the base of every Mekanism machine.")],
          [item("mekanism:steel_casing", 2)], ["infuser"], [xp(5)]),
        q("circuits", (4, 0), "mekanism:advanced_control_circuit", "Better Circuits", "Circuitos Melhores",
          [("O **Controlador** do datacenter pede circuitos avançados; os de elite abrem as máquinas melhores do Mekanism.",
            "The datacenter's **Controller** asks for advanced circuits; elite ones open Mekanism's better machines.")],
          [item("mekanism:advanced_control_circuit", 4), item("mekanism:elite_control_circuit", 2)], ["infuser"],
          [xp(20)]),
        q("mek_cables", (2, 2), "mekanism:basic_universal_cable", "Transport", "Transporte",
          [("**Cabos universais** (FE), **transportadores logísticos** (itens) e **canos mecânicos** (fluidos).",
            "**Universal cables** (FE), **logistical transporters** (items) and **mechanical pipes** (fluids).")],
          [item("mekanism:basic_universal_cable", 8), item("mekanism:basic_logistical_transporter", 8),
           item("mekanism:basic_mechanical_pipe", 8)], ["infuser"], [xp(5)]),
    ], sub=("Ósmio, infusor e circuitos.", "Osmium, the infuser and circuits."))

    ore = ch("mek_ore", "2 · Minério", "2 · Ore Processing", "mekanism:purification_chamber", [
        q("enrichment", (0, 0), "mekanism:enrichment_chamber", "Times Two", "Vezes Dois",
          [("A **Câmara de Enriquecimento** dá 2 lingotes por minério.", "The **Enrichment Chamber** gives 2 ingots per ore.")],
          [item("mekanism:enrichment_chamber")], ["steel_casing"], [xp(10)]),
        q("purification", (2, 0), "mekanism:purification_chamber", "Times Three", "Vezes Três",
          [("A **Câmara de Purificação** com oxigénio dá 3 por minério.",
            "The **Purification Chamber** with oxygen gives 3 per ore.")],
          [item("mekanism:purification_chamber")], ["enrichment", "separator"], [xp(20)]),
        q("separator", (0, 2), "mekanism:electrolytic_separator", "Split Water", "Separar a Água",
          [("O **Separador Eletrolítico** divide água em hidrogénio e oxigénio.",
            "The **Electrolytic Separator** splits water into hydrogen and oxygen.")],
          [item("mekanism:electrolytic_separator")], ["circuits"], [xp(10)]),
        q("injection", (4, 0), "mekanism:chemical_injection_chamber", "Times Four", "Vezes Quatro",
          [("A **Câmara de Injeção Química** com cloreto de hidrogénio dá 4 por minério.",
            "The **Chemical Injection Chamber** with hydrogen chloride gives 4 per ore.")],
          [item("mekanism:chemical_injection_chamber")], ["purification"], [xp(30)]),
    ], sub=("Mais lingotes por minério.", "More ingots per ore."))

    power = ch("mek_power", "3 · Geração", "3 · Generation", "mekanismgenerators:fission_reactor_casing", [
        q("heat_gen", (0, 2), "mekanismgenerators:heat_generator", "Heat", "Calor",
          [("O **Gerador de Calor** queima combustível ou usa lava à volta.",
            "The **Heat Generator** burns fuel or uses lava around it.")],
          [item("mekanismgenerators:heat_generator")], ["infuser"], [xp(5)]),
        q("gas", (0, 0), "mekanismgenerators:gas_burning_generator", "Burn It", "Queimar",
          ["O **Gerador a Gás** com etileno é a primeira energia a sério."],
          [item("mekanismgenerators:gas_burning_generator", 2)], ["separator"], [xp(20)]),
        q("turbine", (2, 2), "mekanismgenerators:turbine_casing", "Turbine", "Turbina",
          ["Uma **Turbina Industrial** transforma vapor em muito FE."],
          [item("mekanismgenerators:turbine_casing", 32), item("mekanismgenerators:turbine_rotor", 4)],
          ["gas", "bigreactor"], [xp(30)]),
        q("fission", (2, 0), "mekanismgenerators:fission_reactor_casing", "Fission", "Fissão",
          ["O **Reator de Fissão**: imensa energia, imenso risco. Vigia a temperatura."],
          [item("mekanismgenerators:fission_reactor_casing", 32), item("mekanismgenerators:fission_fuel_assembly", 4)],
          ["gas", "circuits"], [xp(30)]),
        q("cube", (4, 1), "mekanism:elite_energy_cube", "Uninterruptible", "Sem Interrupções",
          ["Uma falha de energia é uma falha de SLA. Os cubos de energia seguram os picos."],
          [item("mekanism:elite_energy_cube", 2)], ["fission", "turbine"], [xp(20)]),
        q("fusion", (6, 1), "mekanismgenerators:fusion_reactor_controller", "Fusion", "Fusão",
          ["O **Reator de Fusão**: a energia de uma estrela para o teu datacenter."],
          [item("mekanismgenerators:fusion_reactor_controller")], ["cube"], [xp(50)]),
    ], sub=("Do gás à fusão.", "From gas to fusion."))

    ties = ch("mek_datacenter", "4 · Datacenter", "4 · Datacenter", "mekanism:qio_drive_array", [
        q("teleport", (0, 0), "mekanism:teleportation_core", "Teleportation", "Teletransporte",
          [("O **Núcleo de Teletransporte** faz teletransportadores e, no Uptime Advanced, o **Cloud Gateway**.",
            "The **Teleportation Core** makes teleporters and, in Uptime Advanced, the **Cloud Gateway**.")],
          [item("mekanism:teleportation_core", 2)], ["circuits"], [xp(20)]),
        q("qio_base", (2, 0), "mekanism:qio_drive_base", "Quantum Storage", "Armazenamento Quântico",
          [("A base dos discos **QIO** leva um **chip NAND** da fábrica de chips do datacenter.",
            "The **QIO** drive base takes a **NAND chip** from the datacenter's chip fab.")],
          [item("mekanism:qio_drive_base")], ["teleport", "litho"], [xp(20)]),
        q("qio_array", (4, 0), "mekanism:qio_drive_array", "QIO", "QIO",
          [("O **QIO Drive Array** guarda os discos QIO e leva **chips controladores** do datacenter.",
            "The **QIO Drive Array** holds QIO drives and takes the datacenter's **controller chips**.")],
          [item("mekanism:qio_drive_array"), item("mekanism:qio_dashboard")], ["qio_base", "tester"], [xp(30)]),
        q("digital_miner", (2, 2), "mekanism:digital_miner", "Digital Miner", "Mineiro Digital",
          [("O **Mineiro Digital** escava uma área inteira sozinho. Pede um **CPU Pro** do datacenter.",
            "The **Digital Miner** digs a whole area by itself. It takes a datacenter **CPU Pro**.")],
          [item("mekanism:digital_miner")], ["teleport", "tester"], [xp(30)]),
        q("antimatter", (6, 0), "mekanism:pellet_antimatter", "Antimatter", "Antimatéria",
          [("O **Nucleossintetizador** leva um **CPU Extreme** do datacenter e faz antimatéria, que o fim de jogo pede.",
            "The **Nucleosynthesizer** takes a datacenter **CPU Extreme** and makes antimatter, which the endgame asks for.")],
          [item("mekanism:antiprotonic_nucleosynthesizer"), item("mekanism:pellet_antimatter")], ["qio_array", "topbin"],
          [xp(50)]),
    ], sub=("O Mekanism a correr em silício do datacenter.", "Mekanism running on datacenter silicon."))

    return group("mekanism", "Mekanism", "Mekanism", "mekanism:metallurgic_infuser", [start, ore, power, ties])


# ---- Modern Industrialization (Advanced) -------------------------------------------------------------------------

def modern():
    steam = ch("mi_steam", "1 · Era do Vapor", "1 · Steam Age", "modern_industrialization:bronze_boiler", [
        q("forge_hammer", (0, 0), "modern_industrialization:forge_hammer", "Forge Hammer", "Martelo de Forja",
          [("O **Martelo de Forja** faz chapas e varões sem máquinas, gastando durabilidade do martelo.",
            "The **Forge Hammer** makes plates and rods with no machines, using up hammer durability.")],
          [item("modern_industrialization:forge_hammer")], [], [xp(5)]),
        q("bronze", (2, 0), "modern_industrialization:bronze_ingot", "Bronze", "Bronze",
          [("Cobre e estanho dão **bronze**, o metal das máquinas a vapor.",
            "Copper and tin make **bronze**, the metal of steam machines."),
           ("O bronze do datacenter (forno de ligas) troca-se por este na mesa de trabalho, 1 por 1, e ao contrário.",
            "The datacenter's bronze (alloy furnace) trades for this one at a crafting table, 1 for 1, and back.")],
          [item("modern_industrialization:bronze_ingot", 16)], ["forge_hammer"], [xp(5)]),
        q("boiler", (4, 0), "modern_industrialization:bronze_boiler", "Boiler", "Caldeira",
          [("A **Caldeira de Bronze** queima combustível e faz vapor para as máquinas de bronze.",
            "The **Bronze Boiler** burns fuel and makes steam for the bronze machines.")],
          [item("modern_industrialization:bronze_boiler")], ["bronze"], [xp(10)]),
        q("bronze_machines", (6, 0), "modern_industrialization:bronze_macerator", "Steam Machines", "Máquinas a Vapor",
          [("**Triturador** e **compressor** de bronze: mais pó por minério e chapas em série.",
            "Bronze **macerator** and **compressor**: more dust per ore and plates in bulk.")],
          [item("modern_industrialization:bronze_macerator"), item("modern_industrialization:bronze_compressor")],
          ["boiler"], [xp(10)]),
        q("mi_coke", (6, 2), "modern_industrialization:coke_oven", "Coke Oven", "Forno de Coque",
          [("O **Forno de Coque** do MI (multibloco com tijolos de argila refratária) faz coque para o aço.",
            "MI's **Coke Oven** (a multiblock of fire clay bricks) makes coke for steel.")],
          [item("modern_industrialization:coke_oven"), item("modern_industrialization:fire_clay_bricks", 16)], ["boiler"],
          [xp(10)]),
        q("mi_steel", (8, 0), "modern_industrialization:steel_ingot", "Steel Age", "Idade do Aço",
          [("O **Alto-Forno a Vapor** junta ferro e coque em **aço**.", "The **Steam Blast Furnace** turns iron and coke into **steel**.")],
          [item("modern_industrialization:steam_blast_furnace"), item("modern_industrialization:steel_ingot", 16)],
          ["bronze_machines", "mi_coke"], [xp(20)]),
    ], sub=("Bronze e vapor antes da eletricidade.", "Bronze and steam before electricity."))

    electric = ch("mi_electric", "2 · Era Elétrica", "2 · Electric Age", "modern_industrialization:assembler", [
        q("analog", (0, 0), "modern_industrialization:analog_circuit", "Analog", "Analógico",
          [("O **circuito analógico** abre as máquinas elétricas.", "The **analog circuit** opens the electric machines.")],
          [item("modern_industrialization:analog_circuit", 4)], ["mi_steel"], [xp(10)]),
        q("lv_turbine", (0, 2), "modern_industrialization:lv_steam_turbine", "Steam Turbine", "Turbina a Vapor",
          [("A **Turbina a Vapor LV** passa o vapor das caldeiras a energia elétrica.",
            "The **LV Steam Turbine** turns boiler steam into electricity.")],
          [item("modern_industrialization:lv_steam_turbine")], ["analog"], [xp(10)]),
        q("ebf", (2, 0), "modern_industrialization:electric_blast_furnace", "Electric Blast Furnace", "Alto-Forno Elétrico",
          [("O **Alto-Forno Elétrico** com **bobinas de cuproníquel** funde as ligas difíceis.",
            "The **Electric Blast Furnace** with **cupronickel coils** smelts the hard alloys.")],
          [item("modern_industrialization:electric_blast_furnace"), item("modern_industrialization:cupronickel_coil", 8)],
          ["analog"], [xp(20)]),
        q("mi_assembler", (4, 0), "modern_industrialization:assembler", "Assembler", "Montadora",
          [("A **Montadora** faz circuitos eletrónicos e digitais.", "The **Assembler** makes electronic and digital circuits.")],
          [item("modern_industrialization:assembler"), item("modern_industrialization:electronic_circuit", 2)], ["ebf"],
          [xp(20)]),
        q("mi_processing_unit", (6, 0), "modern_industrialization:processing_unit", "Processing Unit", "Unidade de Processamento",
          [("No Uptime Advanced a **Unidade de Processamento** leva um **CPU Pro** do datacenter em vez da ALU.",
            "In Uptime Advanced the **Processing Unit** takes a datacenter **CPU Pro** instead of the ALU.")],
          [item("modern_industrialization:processing_unit")], ["mi_assembler", "tester"], [xp(30)]),
    ], sub=("Circuitos e as máquinas elétricas.", "Circuits and electric machines."))

    return group("modern", "Modern Industrialization", "Modern Industrialization",
                 "modern_industrialization:bronze_boiler", [steam, electric])


# ---- Oritech (Advanced) ------------------------------------------------------------------------------------------

def oritech():
    start = ch("ori_start", "1 · Oritech", "1 · Oritech", "oritech:atomic_forge_block", [
        q("ori_generator", (0, 0), "oritech:basic_generator_block", "Spark", "Faísca",
          [("O **Gerador Básico** queima combustível e alimenta as primeiras máquinas do Oritech.",
            "The **Basic Generator** burns fuel and runs Oritech's first machines.")],
          [item("oritech:basic_generator_block")], [], [xp(5)]),
        q("pulverizer", (2, 0), "oritech:pulverizer_block", "Pulverizer", "Pulverizador",
          [("O **Pulverizador** dá pó de minério e mais lingotes.", "The **Pulverizer** gives ore dust and more ingots.")],
          [item("oritech:pulverizer_block")], ["ori_generator"], [xp(10)]),
        q("foundry", (4, 0), "oritech:foundry_block", "Foundry", "Fundição",
          [("A **Fundição** faz ligas: **electrum**, aço e as do Oritech.",
            "The **Foundry** makes alloys: **electrum**, steel and Oritech's own.")],
          [item("oritech:foundry_block"), item("oritech:electrum_ingot", 8)], ["pulverizer"], [xp(10)]),
        q("ori_assembler", (6, 0), "oritech:assembler_block", "Assembly", "Montagem",
          [("A **Montadora** do Oritech faz motores e **unidades de processamento**.",
            "Oritech's **Assembler** makes motors and **processing units**.")],
          [item("oritech:assembler_block"), item("oritech:processing_unit", 2)], ["foundry"], [xp(20)]),
        q("atomic_forge", (8, 0), "oritech:atomic_forge_block", "Atomic Forge", "Forja Atómica",
          [("A **Forja Atómica** é um multibloco: precisa de **braços laser** para a alimentar.",
            "The **Atomic Forge** is a multiblock: it needs **laser arms** to power it.")],
          [item("oritech:atomic_forge_block"), item("oritech:laser_arm_block")], ["ori_assembler"], [xp(30)]),
        q("adv_computing", (10, 0), "oritech:advanced_computing_engine", "Advanced Computing", "Computação Avançada",
          [("No Uptime Advanced o **Motor de Computação Avançada** leva **wafers de silício** do datacenter.",
            "In Uptime Advanced the **Advanced Computing Engine** takes datacenter **silicon wafers**.")],
          [item("oritech:advanced_computing_engine")], ["atomic_forge", "wafer"], [xp(30)]),
    ], sub=("Do gerador básico à forja atómica.", "From the basic generator to the atomic forge."))

    return group("oritech", "Oritech", "Oritech", "oritech:atomic_forge_block", [start])


# ---- Extreme Reactors (Advanced) ---------------------------------------------------------------------------------

def reactors():
    reactor = ch("er_reactor", "1 · Reator", "1 · Reactor", "bigreactors:basic_reactorcontroller", [
        q("yellorium", (0, 0), "bigreactors:yellorium_ingot", "Yellorium", "Yellorium",
          [("O **minério de yellorite** fica bem fundo. Funde-o em **yellorium**, o combustível dos reatores.",
            "**Yellorite ore** sits deep down. Smelt it into **yellorium**, the reactors' fuel.")],
          [item("bigreactors:yellorium_ingot", 16)], [], [xp(5)]),
        q("graphite", (0, 2), "bigreactors:graphite_ingot", "Graphite", "Grafite",
          [("O **grafite** (carvão fundido) faz as hastes e a carcaça do reator.",
            "**Graphite** (smelted coal) makes the reactor's rods and casing.")],
          [item("bigreactors:graphite_ingot", 16)], [], [xp(5)]),
        q("bigreactor", (2, 0), "bigreactors:basic_reactorcontroller", "Big Reactor", "Grande Reator",
          ["O **Extreme Reactors** constrói reatores de yellorium do tamanho que quiseres."],
          [item("bigreactors:basic_reactorcontroller"), item("bigreactors:yellorium_ingot", 16)],
          ["yellorium", "graphite"], [give("bigreactors:yellorium_ingot", 8)]),
        q("powertap", (4, 2), "bigreactors:basic_reactorpowertapfe_active", "Power Tap", "Tomada",
          [("A **Tomada de Energia** tira o FE do reator para os cabos.", "The **Power Tap** takes the reactor's FE out to cables.")],
          [item("bigreactors:basic_reactorpowertapfe_active")], ["bigreactor"], [xp(10)]),
    ], sub=("Um reator de yellorium.", "A yellorium reactor."))

    turbine = ch("er_turbine", "2 · Turbina", "2 · Turbine", "bigreactors:reinforced_turbinecontroller", [
        q("reinforced", (0, 0), "bigreactors:reinforced_reactorcontroller", "Reinforced", "Reforçado",
          [("Os **reatores reforçados** aguentam mais e podem fazer vapor em vez de FE.",
            "**Reinforced reactors** take more and can make steam instead of FE.")],
          [item("bigreactors:reinforced_reactorcontroller"), item("bigreactors:reinforced_reactorcasing", 16)],
          ["bigreactor"], [xp(20)]),
        q("er_turbine", (2, 0), "bigreactors:reinforced_turbinecontroller", "Spin Up", "Rodar",
          [("Uma **turbina** transforma o vapor do reator em muito mais FE.",
            "A **turbine** turns the reactor's steam into much more FE.")],
          [item("bigreactors:reinforced_turbinecontroller"), item("bigreactors:reinforced_turbinerotorblade", 8)],
          ["reinforced"], [xp(30)]),
        q("computer_port", (4, 0), "bigreactors:reinforced_reactorcomputerport", "Remote Control", "Controlo Remoto",
          [("A **porta de computador** liga o reator ao CC: Tweaked. No Uptime Advanced leva um **chip controlador** do datacenter.",
            "The **computer port** links the reactor to CC: Tweaked. In Uptime Advanced it takes a datacenter **controller chip**.")],
          [item("bigreactors:reinforced_reactorcomputerport")], ["er_turbine", "tester", "cc_computer"], [xp(20)]),
    ], sub=("Vapor e turbinas.", "Steam and turbines."))

    return group("reactors", "Extreme Reactors", "Extreme Reactors", "bigreactors:basic_reactorcontroller",
                 [reactor, turbine])


# ---- Computers (both) --------------------------------------------------------------------------------------------

def computers(hard):
    cc = ch("cc", "1 · CC: Tweaked", "1 · CC: Tweaked", "computercraft:computer_advanced", [
        q("cc_computer", (0, 0), "computercraft:computer_normal", "Hello, World", "Olá, Mundo",
          [("Os **computadores** correm programas em Lua. Um programa chamado `startup` arranca sozinho.",
            "**Computers** run Lua programs. A program called `startup` runs by itself.")],
          [item("computercraft:computer_normal")], [], [xp(5)]),
        q("turtle", (2, 2), "computercraft:turtle_normal", "Turtle Power", "Tartarugas",
          [("Uma **tartaruga** é um computador que anda, cava e constrói.",
            "A **turtle** is a computer that moves, digs and builds.")],
          [item("computercraft:turtle_normal")], ["cc_computer"], [xp(10)]),
        q("modem", (2, 0), "computercraft:wired_modem", "Networked", "Em Rede",
          [("**Modems** e **cabo** ligam periféricos e outros computadores.",
            "**Modems** and **cable** link peripherals and other computers.")],
          [item("computercraft:wired_modem", 2), item("computercraft:cable", 8)], ["cc_computer"], [xp(5)]),
        q("computers", (4, 0), "computercraft:computer_advanced", "Automate the Watch", "Automatizar a Vigia",
          ["Com **CC: Tweaked** e **Advanced Peripherals** podes escrever programas em Lua",
           "que vigiam os racks e dão alarmes."] +
          ([("No Uptime Advanced o computador avançado leva um **CPU básico** do datacenter.",
             "In Uptime Advanced the advanced computer takes a datacenter **basic CPU**.")] if hard else []),
          [item("computercraft:computer_advanced"), item("computercraft:monitor_advanced", 4)],
          ["modem", "noc"] + (["parts"] if hard else []), [give("computercraft:wired_modem", 4)]),
    ], sub=("Programas em Lua a vigiar o datacenter.", "Lua programs watching the datacenter."))

    ap = ch("ap", "2 · Advanced Peripherals", "2 · Advanced Peripherals", "advancedperipherals:energy_detector", [
        q("peripheral_casing", (0, 0), "advancedperipherals:peripheral_casing", "Peripherals", "Periféricos",
          [("A **Carcaça de Periférico** é a base dos sensores do Advanced Peripherals.",
            "The **Peripheral Casing** is the base of Advanced Peripherals' sensors.")],
          [item("advancedperipherals:peripheral_casing")], ["cc_computer"], [xp(5)]),
        q("energy_detector", (2, 0), "advancedperipherals:energy_detector", "Power Meter", "Contador",
          [("O **Detetor de Energia** mede o FE/t que passa: liga-o entre os geradores e o datacenter.",
            "The **Energy Detector** measures the FE/t going through: put it between the generators and the datacenter.")],
          [item("advancedperipherals:energy_detector")], ["peripheral_casing"], [xp(10)]),
        q("environment", (2, 2), "advancedperipherals:environment_detector", "Weather Station", "Estação Meteorológica",
          [("O **Detetor de Ambiente** lê hora, tempo, luz e bioma.", "The **Environment Detector** reads time, weather, light and biome.")],
          [item("advancedperipherals:environment_detector")], ["peripheral_casing"], [xp(5)]),
        q("chat_box", (4, 0), "advancedperipherals:chat_box", "Pager", "Pager",
          [("A **Caixa de Chat** manda mensagens: um alarme no chat quando um rack aquece.",
            "The **Chat Box** sends messages: an alarm in chat when a rack heats up.")],
          [item("advancedperipherals:chat_box")], ["energy_detector", "computers"], [xp(10)]),
    ], sub=("Sensores e alarmes.", "Sensors and alarms."))

    chapters = [cc, ap]
    if hard:
        chapters.append(ch("xnet", "3 · XNet", "3 · XNet", "xnet:controller", [
            q("xnet_controller", (0, 0), "xnet:controller", "One Cable", "Um Só Cabo",
              [("O **Controlador XNet** move itens, fluidos e energia por um só cabo, com canais.",
                "The **XNet Controller** moves items, fluids and energy over one cable, in channels."),
               ("Cada cor de cabo é uma rede à parte; a quest pede os vermelhos.",
                "Each cable colour is a separate network; the quest asks for red.")],
              [item("xnet:controller"), item("xnet:connector_red", 4), item("xnet:netcable_red", 16)], ["cc_computer"],
              [give("xnet:netcable_red", 16)]),
            q("xnet_advanced", (2, 0), "xnet:advanced_connector_red", "Faster", "Mais Rápido",
              [("O **Conector Avançado** move mais por operação e liga a mais lados.",
                "The **Advanced Connector** moves more per operation and reaches more sides.")],
              [item("xnet:advanced_connector_red", 2)], ["xnet_controller"], [xp(10)]),
            q("xnet_router", (4, 0), "xnet:router", "Routing", "Encaminhamento",
              [("O **Router** liga várias redes XNet; o **Router Sem Fios** liga-as à distância.",
                "The **Router** links several XNet networks; the **Wireless Router** links them at a distance.")],
              [item("xnet:router"), item("xnet:wireless_router")], ["xnet_advanced"], [xp(20)]),
        ], sub=("Itens, fluidos e energia num cabo.", "Items, fluids and energy in one cable.")))
    return group("computers", "Computadores", "Computers", "computercraft:computer_advanced", chapters)


# ---- Ad Astra (both) ---------------------------------------------------------------------------------------------

def space():
    rockets = ch("astra_rockets", "1 · Foguetões", "1 · Rockets", "ad_astra:tier_1_rocket", [
        q("astra_steel", (0, 0), "ad_astra:steel_ingot", "Space Steel", "Aço Espacial",
          [("O foguetão leva **aço** e **chapas de aço**: o **Compressor** do Ad Astra faz as chapas.",
            "The rocket takes **steel** and **steel plates**: Ad Astra's **Compressor** makes the plates.")],
          [item("ad_astra:compressor"), item("ad_astra:steel_plate", 8)], ["business"], [give("ad_astra:steel_ingot", 8)]),
        q("workbench", (2, 0), "ad_astra:nasa_workbench", "Rocket Science", "Ciência de Foguetões",
          ["A **Bancada da NASA** do Ad Astra faz foguetões. Começa por juntar aço e combustível.",
           "O foguetão não se faz na mesa de crafting: monta-se na bancada (vê no JEI)."],
          [item("ad_astra:nasa_workbench"), item("ad_astra:launch_pad")], ["astra_steel"], [give("ad_astra:steel_ingot", 8)]),
        q("fuel", (2, 2), "ad_astra:fuel_refinery", "Rocket Fuel", "Combustível",
          [("A **Refinaria** transforma petróleo em **combustível** de foguetão.",
            "The **Fuel Refinery** turns oil into rocket **fuel**."),
           ("O petróleo brota no **oceano** e o balde apanha a água primeiro: faz uma coluna de terra ao lado e enche de cima.",
            "Oil wells rise in the **ocean** and the bucket picks up the water first: build a column beside one and fill from above.")],
          [item("ad_astra:fuel_refinery"), item("ad_astra:fuel_bucket")], ["astra_steel"], [xp(10)]),
        q("suit", (0, 2), "ad_astra:space_suit", "Suit Up", "Fato Espacial",
          ["Lá fora não há ar. Fato espacial completo e oxigénio.",
           ("Enche o fato num **Oxygen Loader** antes de partir, e veste também as calças e as botas.",
            "Fill the suit at an **Oxygen Loader** before leaving, and wear the pants and boots too.")],
          [item("ad_astra:space_helmet"), item("ad_astra:space_suit")], ["workbench"], [xp(10)]),
        q("rocket", (4, 0), "ad_astra:tier_1_rocket", "Liftoff", "Descolagem",
          ["Um foguetão de nível 1 chega à Lua.",
           ("Cada viagem gasta **3000 mB**. Leva uma **Plataforma de Lançamento** e combustível para a volta:",
            "Each trip burns **3000 mB**. Take a **Launch Pad** and fuel for the way back:"),
           ("o foguetão só se coloca e só descola numa plataforma.", "the rocket can only be placed on, and launch from, a pad.")],
          [item("ad_astra:tier_1_rocket")], ["workbench", "fuel"], [give("ad_astra:launch_pad"), xp(20)]),
    ], sub=("Aço, combustível e o primeiro foguetão.", "Steel, fuel and the first rocket."))

    planets = ch("astra_planets", "2 · Lua e Marte", "2 · Moon and Mars", "ad_astra:desh_ingot", [
        q("moon", (0, 0), "ad_astra:desh_ingot", "One Small Step", "Um Pequeno Passo",
          ["Aterra na **Lua**."],
          [dim("ad_astra:moon")], ["rocket", "suit"], [xp(30)]),
        q("oxygen", (2, 2), "ad_astra:oxygen_distributor", "Air to Breathe", "Ar para Respirar",
          [("O **Distribuidor de Oxigénio** enche de ar uma sala fechada: a base lunar fica habitável.",
            "The **Oxygen Distributor** fills a sealed room with air: the moon base becomes livable.")],
          [item("ad_astra:oxygen_distributor")], ["moon"], [xp(20)]),
        q("desh", (2, 0), "ad_astra:desh_ingot", "Desh", "Desh",
          [("O **desh** só existe na Lua. Faz o foguetão de nível 2.", "**Desh** only exists on the Moon. It makes the tier 2 rocket.")],
          [item("ad_astra:desh_ingot", 8)], ["moon"], [xp(20)]),
        q("mars", (4, 0), "ad_astra:tier_2_rocket", "Red Planet", "Planeta Vermelho",
          ["Um foguetão de nível 2 chega a **Marte**."],
          [dim("ad_astra:mars")], ["desh"], [xp(40)]),
        q("ostrum", (6, 0), "ad_astra:ostrum_ingot", "Ostrum", "Ostrum",
          [("O **ostrum** de Marte abre o foguetão de nível 3.", "Martian **ostrum** opens the tier 3 rocket.")],
          [item("ad_astra:ostrum_ingot", 8)], ["mars"], [xp(30)]),
    ], sub=("Uma base na Lua e a viagem a Marte.", "A moon base and the trip to Mars."))

    return group("space", "Ad Astra", "Ad Astra", "ad_astra:tier_1_rocket", [rockets, planets])


# ---- Logistics and utilities (both) ------------------------------------------------------------------------------

def logistics(hard):
    chapters = []
    if not hard:
        chapters.append(ch("pipez", "Pipez", "Pipez", "pipez:item_pipe", [
            q("pipes", (0, 0), "pipez:item_pipe", "Pipes", "Canos",
              [("Canos de **itens**, **fluidos** e **energia**. Com a **chave**, escolhe que lados puxam e quais empurram.",
                "**Item**, **fluid** and **energy** pipes. With the **wrench**, choose which sides pull and which push.")],
              [item("pipez:item_pipe", 8), item("pipez:wrench")], [], [give("pipez:item_pipe", 8)]),
            q("energy_pipes", (2, 2), "pipez:energy_pipe", "Power Pipes", "Canos de Energia",
              [("Canos de energia levam FE dos geradores ao datacenter.", "Energy pipes carry FE from generators to the datacenter.")],
              [item("pipez:energy_pipe", 8)], ["pipes"], [xp(5)]),
            q("pipe_upgrades", (2, 0), "pipez:improved_upgrade", "Faster Pipes", "Canos Mais Rápidos",
              [("**Melhorias** num cano (botão direito no lado de saída) aumentam a velocidade e dão filtros.",
                "**Upgrades** in a pipe (right-click the output side) raise its speed and add filters.")],
              [item("pipez:basic_upgrade"), item("pipez:improved_upgrade")], ["pipes"], [xp(10)]),
            q("universal_pipe", (4, 0), "pipez:universal_pipe", "One Pipe", "Um Só Cano",
              [("O **cano universal** leva itens, fluidos e energia ao mesmo tempo.",
                "The **universal pipe** carries items, fluids and energy at once.")],
              [item("pipez:universal_pipe", 8), item("pipez:advanced_upgrade")], ["pipe_upgrades"], [xp(20)]),
        ], sub=("Canos simples.", "Simple pipes.")))
    chapters.append(ch("drawers", "Storage Drawers", "Storage Drawers", "storagedrawers:controller", [
        q("drawer", (0, 0), "storagedrawers:oak_full_drawers_1", "Drawers", "Gavetas",
          [("Uma **gaveta** guarda muitos itens de um só tipo. A quest pede de carvalho; as outras madeiras fazem o mesmo.",
            "A **drawer** holds lots of one item. The quest asks for oak; other woods do the same.")],
          [item("storagedrawers:oak_full_drawers_1", 4)], [], [xp(5)]),
        q("drawer_upgrade", (2, 2), "storagedrawers:iron_storage_upgrade", "Bigger Drawers", "Gavetas Maiores",
          [("**Melhorias de armazenamento** multiplicam o que cabe numa gaveta.",
            "**Storage upgrades** multiply what fits in a drawer.")],
          [item("storagedrawers:upgrade_template"), item("storagedrawers:iron_storage_upgrade")], ["drawer"], [xp(5)]),
        q("compacting", (2, 0), "storagedrawers:compacting_drawers_3", "Compacting", "Compactar",
          [("A **gaveta compactadora** guarda lingotes, pepitas e blocos juntos e converte entre eles.",
            "The **compacting drawer** keeps ingots, nuggets and blocks together and converts between them.")],
          [item("storagedrawers:compacting_drawers_3")], ["drawer"], [xp(10)]),
        q("drawer_controller", (4, 0), "storagedrawers:controller", "Drawer Wall", "Parede de Gavetas",
          [("O **Controlador** junta as gavetas encostadas: mete itens nele e vão para a gaveta certa.",
            "The **Controller** joins the drawers next to it: put items in it and they go to the right drawer.")],
          [item("storagedrawers:controller")], ["compacting", "drawer_upgrade"], [xp(10)]),
    ], sub=("Armazenamento antes da rede do datacenter.", "Storage before the datacenter network.")))
    chapters.append(ch("backpacks", "Sophisticated Backpacks", "Sophisticated Backpacks", "sophisticatedbackpacks:backpack", [
        q("backpack", (0, 0), "sophisticatedbackpacks:backpack", "Backpack", "Mochila",
          [("Uma **mochila** leva um baú às costas. Coloca-a no chão com Shift + botão direito.",
            "A **backpack** carries a chest on your back. Place it with Shift + right-click.")],
          [item("sophisticatedbackpacks:backpack")], [], [xp(5)]),
        q("backpack_upgrade", (2, 2), "sophisticatedbackpacks:pickup_upgrade", "Upgrades", "Melhorias",
          [("A **base de melhoria** faz melhorias: **apanhar** itens, íman, crafting, comer sozinho...",
            "The **upgrade base** makes upgrades: **pickup**, magnet, crafting, auto-feeding...")],
          [item("sophisticatedbackpacks:upgrade_base"), item("sophisticatedbackpacks:pickup_upgrade")], ["backpack"],
          [xp(5)]),
        q("iron_backpack", (2, 0), "sophisticatedbackpacks:iron_backpack", "Bigger Bag", "Mochila Maior",
          [("Cada metal (cobre, ferro, ouro, diamante, netherite) dá mais espaço e mais melhorias.",
            "Each metal (copper, iron, gold, diamond, netherite) gives more room and more upgrade slots.")],
          [item("sophisticatedbackpacks:iron_backpack")], ["backpack"], [xp(10)]),
        q("diamond_backpack", (4, 0), "sophisticatedbackpacks:diamond_backpack", "Diamond Bag", "Mochila de Diamante",
          [("A mochila de **diamante** já leva quase um baú duplo.", "The **diamond** backpack holds nearly a double chest.")],
          [item("sophisticatedbackpacks:diamond_backpack")], ["iron_backpack"], [xp(20)]),
    ], sub=("Mais espaço no inventário.", "More inventory room.")))
    if not hard:
        chapters.append(ch("waystones", "Waystones", "Waystones", "waystones:waystone", [
            q("waystone", (0, 0), "waystones:waystone", "Waystone", "Waystone",
              [("As **waystones** aparecem nas aldeias ou fazem-se. Ativa-as e viaja entre elas.",
                "**Waystones** appear in villages or can be crafted. Activate them and travel between them.")],
              [item("waystones:waystone")], [], [xp(5)]),
            q("warp_stone", (2, 0), "waystones:warp_stone", "Warp Stone", "Pedra de Teletransporte",
              [("A **Pedra de Teletransporte** leva-te a qualquer waystone ativada, de qualquer sítio.",
                "The **Warp Stone** takes you to any activated waystone, from anywhere.")],
              [item("waystones:warp_stone")], ["waystone"], [xp(10)]),
            q("return_scroll", (2, 2), "waystones:return_scroll", "Home", "Casa",
              [("O **Pergaminho de Regresso** leva-te à última waystone que usaste.",
                "The **Return Scroll** takes you to the last waystone you used.")],
              [item("waystones:return_scroll")], ["waystone"], [xp(5)]),
        ], sub=("Viajar depressa entre bases.", "Fast travel between bases.")))
    return group("logistics", "Logística", "Logistics", "sophisticatedbackpacks:backpack", chapters)
