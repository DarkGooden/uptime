"""Generates the Heracles quest book of each pack into packs/<id>/overrides/config/heracles.

Quests are plain data below: shared chapters (the datacenter progression) plus a power chapter per pack. Titles and
subtitles are translatable (kubejs/assets/uptime/lang, EN + PT, PT as fallback); Heracles has no translation for
descriptions, so those are in Portuguese, the pack's main language, with the English (quests_en.py) in a collapsible
block underneath.

Usage: python quests.py   (build.py runs it too)
"""
import json, os, shutil, sys

from quests_en import EN

HERE = os.path.dirname(os.path.abspath(__file__))
# Layout (see layout()): one column per step of the chapter, the longest chain in a straight line through the middle
X_STEP, Y_STEP = 56, 40  # pixels between two columns, two rows

# Quest frames (Heracles' own shapes, recoloured by questbook.py): what kind of step a quest is, at a glance
SHAPE = {"milestone": "hexagons", "machine": "gears", "main": "rounded_squares", "side": "circles"}

# ---- helpers -----------------------------------------------------------------------------------------------------

def item(id, n=1, consume=False):
    return {"type": "heracles:item", "item": id, "amount": n, "collection": "CONSUME" if consume else "AUTOMATIC"}

def adv(*ids):
    return {"type": "heracles:advancement", "advancements": list(ids)}

def dim(to):
    return {"type": "heracles:changed_dimension", "to": to}

def check():
    return {"type": "heracles:check"}

def give(id, n=1):
    return ("item", id, n)

def xp(levels):
    return ("xp", levels)

def q(id, pos, icon, en, pt, desc, tasks, deps=(), rewards=(), sub=None):
    return dict(id=id, pos=pos, icon=icon, en=en, pt=pt, desc=desc, tasks=tasks, deps=list(deps), rewards=list(rewards), sub=sub)

# ---- chapters ----------------------------------------------------------------------------------------------------

def server_quests(hard, pos, deps):
    """The first server and its parts. In REALISTIC recipes (Uptime Advanced) CPUs come out of the Chip Tester, so these
    move from the garage to the chip fab chapter."""
    (x, y) = pos
    return [
        q("server", (x, y), "datacenter:server_1u", "Bare Metal", "Bare Metal",
          ["Um servidor vazio não faz nada: precisa de **CPU**, **RAM**, **sistema operativo** e **discos**.",
           "Mete as peças no servidor e o servidor no rack."],
          [item("datacenter:server_1u")], deps, [give("datacenter:hdd_drive")]),
        q("parts", (x, y + 2), "datacenter:cpu_basic", "Parts", "Peças",
          ["CPU básico, 16 GB de RAM, os SO de armazenamento e de computação e um disco HDD." +
           (" Saem da Montadora e do Testador de Chips." if hard else ""),
           "O SO decide o que o servidor faz: **armazenamento**, **computação** ou **hipervisor**.",
           "O SO de armazenamento guarda os itens mas **não dá núcleos**: o terminal e o autocrafting",
           "precisam de pelo menos um servidor com o **SO de computação**."],
          [item("datacenter:cpu_basic"), item("datacenter:ram_16gb"), item("datacenter:os_storage"),
           item("datacenter:os_compute"), item("datacenter:hdd_drive")], ["server"], [xp(10)]),
    ]


def garage(hard):
    if hard:
        return garage_hard()
    return ("1 · Garagem", "datacenter:server_rack", [
        q("welcome", (0, 0), "datacenter:manual", "Welcome to Uptime", "Bem-vindo ao Uptime",
          ["Constróis um **datacenter a sério**: racks, servidores, energia, calor e clientes que pagam.",
           "",
           "O modo é **" + ("HARDCORE" if hard else "CASUAL") + "**: " +
           ("um rack quente corrompe dados e queima peças, e os clientes saem à 2.ª falha."
            if hard else "um rack quente desliga-se até arrefecer, sem perder nada."),
           "",
           "O Manual (item) e o JEI explicam cada bloco. Marca esta quest para começar."],
          [check()], rewards=[give("datacenter:manual")]),
        q("power", (2, 0), "datacenter:combustion_generator", "First Power", "Primeira Energia",
          ["Tudo no datacenter gasta FE. O **Gerador a Combustão** queima carvão e chega para começar.",
           "Liga-o com **Cabo de Energia**.", "O cabo leva cobre e alga seca ou **lã**."],
          [item("datacenter:combustion_generator"), item("datacenter:power_cable", 8)], ["welcome"],
          [give("minecraft:coal", 32)]),
        q("controller", (4, 0), "datacenter:controller", "The Controller", "O Controlador",
          ["O **Controlador** é o cérebro da rede: só pode haver um por rede.",
           "Tudo o que ligares a ele com fibra passa a fazer parte do datacenter.",
           "Leva placas de circuito (quartzo do Nether ou, com metade do rendimento, **cobre**) e um **Electron Tube** do Create:",
           "rose quartz polida com lixa e uma iron sheet."],
          [item("datacenter:controller")], ["power"], [xp(5)]),
        q("fiber", (4, 2), "datacenter:fiber_cable", "Fiber", "Fibra",
          ["A **Fibra** liga racks, terminais e buses ao controlador. Acende quando há dados a passar.",
           "Faz-se com vidro, linha e **cobre** (ou cristais de prismarine, que rendem o dobro)."],
          [item("datacenter:fiber_cable", 16)], ["controller"], [give("datacenter:fiber_cable", 16)]),
        q("rack", (6, 0), "datacenter:server_rack", "Server Rack", "Rack de Servidores",
          ["Um **Rack** leva até 8 servidores. Cada servidor precisa de energia e arrefecimento."],
          [item("datacenter:server_rack")], ["controller"], [xp(5)]),
        *server_quests(False, (8, 0), ["rack"]),
        q("terminal", (6, 2), "datacenter:terminal", "Single Pane of Glass", "Painel Único",
          ["O **Terminal** mostra tudo o que está guardado nos discos da rede. Pesquisa, tira e põe.",
           "Só funciona com núcleos de computação na rede (um servidor com o SO de computação)."],
          [item("datacenter:terminal")], ["parts", "fiber"], [give("datacenter:ssd_drive")]),
        q("cooling", (10, 0), "datacenter:cooling_fan", "Keep It Running", "Mantém-no a Funcionar",
          ["Servidores aquecem. Sem ventilação o rack chega a **crítico** e desliga-se.",
           "Cada carga estabiliza numa temperatura: mais CPUs aquecem mais, cada ventoinha baixa-a.",
           "Põe ventoinhas e deixa espaço para o ar sair."],
          [item("datacenter:cooling_fan", 2)], ["server"], [xp(5)]),
    ])


def workshop(pos, deps, sub=None):
    return q("machines", pos, "datacenter:crusher", "Workshop", "Oficina",
             ["Britadeira, Forno de Ligas, Prensa e Trefiladora: as máquinas base da produção.",
              "Precisam de **Carcaças de Máquina** (ferro + estanho) e de energia."],
             [item("datacenter:crusher"), item("datacenter:alloy_furnace"), item("datacenter:metal_press"),
              item("datacenter:wiremill")], deps, [give("datacenter:copper_plate", 16)], sub=sub)


def garage_hard():
    """REALISTIC recipes: circuit boards come out of the Chemical Reactor, so the machines come before the network."""
    return ("1 · Garagem", "datacenter:server_rack", [
        q("welcome", (0, 0), "datacenter:manual", "Welcome to Uptime", "Bem-vindo ao Uptime",
          ["Constróis um **datacenter a sério**: racks, servidores, energia, calor e clientes que pagam.",
           "",
           "O modo é **HARDCORE**: um rack quente corrompe dados e queima peças, e os clientes saem à 2.ª falha.",
           "As receitas são **realistas**: placas, CPUs, RAM e discos só saem das máquinas.",
           "",
           "O Manual (item) e o JEI explicam cada bloco. Marca esta quest para começar."],
          [check()], rewards=[give("datacenter:manual")]),
        q("power", (2, 0), "datacenter:combustion_generator", "First Power", "Primeira Energia",
          ["Tudo gasta FE. O **Gerador a Combustão** queima carvão e chega para começar.",
           "Liga-o às máquinas com **Cabo de Energia**.", "O cabo leva cobre e alga seca ou **lã**."],
          [item("datacenter:combustion_generator"), item("datacenter:power_cable", 8)], ["welcome"],
          [give("minecraft:coal", 32)]),
        workshop((4, 0), ["power"]),
        q("assembly", (6, 0), "datacenter:assembler", "Assembly Line", "Linha de Montagem",
          ["Com bronze fazes a **Montadora** e o **Reator Químico**: daqui saem placas, RAM e discos."],
          [item("datacenter:assembler"), item("datacenter:chemical_reactor")], ["machines"], [xp(10)]),
        q("boards", (8, 0), "datacenter:circuit_board", "Printed Circuits", "Circuitos Impressos",
          ["O Reator Químico grava **placas de circuito**. Quase tudo no datacenter leva uma."],
          [item("datacenter:circuit_board", 8)], ["assembly"], [give("datacenter:copper_clad_board", 4)]),
        q("controller", (8, 2), "datacenter:controller", "The Controller", "O Controlador",
          ["O **Controlador** é o cérebro da rede: só pode haver um por rede.",
           "No Uptime Advanced leva aço e circuitos avançados do Mekanism (capítulo 5)."],
          [item("datacenter:controller")], ["boards", "infuser"], [xp(5)]),
        q("fiber", (6, 2), "datacenter:fiber_cable", "Fiber", "Fibra",
          ["A **Fibra** liga racks, terminais e buses ao controlador. Acende quando há dados a passar.",
           "Faz-se com vidro, linha e **cobre** (ou cristais de prismarine, que rendem o dobro)."],
          [item("datacenter:fiber_cable", 16)], ["controller"], [give("datacenter:fiber_cable", 16)]),
        q("terminal", (6, 4), "datacenter:terminal", "Single Pane of Glass", "Painel Único",
          ["O **Terminal** mostra tudo o que está guardado nos discos da rede. Pesquisa, tira e põe.",
           "Só funciona com núcleos de computação na rede (um servidor com o SO de computação)."],
          [item("datacenter:terminal")], ["fiber"], [xp(5)]),
        q("rack", (10, 2), "datacenter:server_rack", "Server Rack", "Rack de Servidores",
          ["Um **Rack** leva até 8 servidores. Os servidores e as peças fazem-se no capítulo 3."],
          [item("datacenter:server_rack")], ["controller"], [xp(5)]),
        q("cooling", (12, 2), "datacenter:cooling_fan", "Keep It Running", "Mantém-no a Funcionar",
          ["Servidores aquecem. Sem ventilação o rack chega a **crítico** e queima peças.",
           "Cada carga estabiliza numa temperatura: mais CPUs aquecem mais, cada ventoinha baixa-a.",
           "Põe ventoinhas e deixa espaço para o ar sair."],
          [item("datacenter:cooling_fan", 2)], ["rack"], [xp(5)]),
    ])


def startup(hard):
    k = 2 if hard else 1
    first = "parts" if hard else "terminal"  # a server with parts, in the garage or (Advanced) in the chip fab
    return ("2 · Startup", "datacenter:billing_console", [
        q("billing", (0, 0), "datacenter:billing_console", "First Customers", "Primeiros Clientes",
          ["A **Consola de Faturação** aceita contratos de alojamento. Os clientes pagam a cada ciclo",
           "enquanto o SLA de uptime for cumprido. Falhas custam dinheiro" + (" e clientes." if hard else "."),
           "Pagam em **esmeraldas**: procura minério de esmeralda nas **montanhas**."],
          [item("datacenter:billing_console")], [first], [xp(10)]),
        q("contract", (2, 0), "datacenter:contract_basic", "Signed", "Assinado",
          ["Um contrato **Básico** é o primeiro cliente. Mete-o na consola e mantém a rede ligada.",
           "Leva papel, uma pena e um **saco de tinta** (lulas, em rios e oceanos).",
           "Um ciclo falhado é uma falha; um ciclo limpo apaga uma falha antiga."] +
          (["", "O pagamento vai para os LUNs do autocrafting, e no Advanced tens de os mapear numa **Consola SAN**.",
            "Sem isso o cliente fica a dever: não se perde, paga tudo quando mapeares."] if hard else []),
          [item("datacenter:contract_basic")] + ([item("datacenter:san_console")] if hard else []), ["billing"],
          [give("datacenter:datacoin", 4 // k)]),
        q("array", (0, 2), "datacenter:storage_array", "Redundancy", "Redundância",
          ["O **Storage Array** junta discos em RAID. Um disco que morre deixa de ser um desastre."],
          [item("datacenter:storage_array")], [first], [give("datacenter:hdd_drive", 2)]),
        q("buses", (2, 2), "datacenter:import_bus", "In and Out", "Entrada e Saída",
          ["Os **Buses** de importação e exportação ligam a rede a baús e máquinas."],
          [item("datacenter:import_bus"), item("datacenter:export_bus")], ["array"], [xp(10)]),
        q("jit", (4, 2), "datacenter:stock_keeper", "Just in Time", "Just in Time",
          ["O **Stock Keeper** mantém quantidades e o **Level Emitter** dá redstone quando há pouco."],
          [adv("datacenter:just_in_time")], ["buses"], [xp(10)]),
        q("patterns", (6, 2), "datacenter:processing_pattern", "Teaching Machines", "Ensinar as Máquinas",
          ["O **Pattern Provider** e os **Processing Patterns** deixam o autocrafting usar qualquer máquina,",
           "também de outros mods, com fluidos à entrada e à saída."],
          [item("datacenter:pattern_provider"), item("datacenter:processing_pattern")], ["jit"],
          [give("datacenter:processing_pattern", 4)]),
        q("crypto", (4, 0), "datacenter:crypto_console", "Proof of Work", "Prova de Trabalho",
          ["Com GPUs a **Consola Cripto** mina **DataCoin**. Há halvings: quanto mais cedo, melhor.",
           "A quota de GPU começa a **0 %**: sobe-a na consola para começar a minerar."],
          [item("datacenter:crypto_console"), item("datacenter:gpu_basic")], ["contract"], [xp(10)]),
        q("coin", (6, 0), "datacenter:datacoin", "First Coin", "Primeira Moeda",
          ["Mina a primeira DataCoin. Fica como item ou como saldo da rede."],
          [adv("datacenter:proof_of_work")], ["crypto"], [give("datacenter:wallet")]),
        q("business", (8, 0), "datacenter:contract_business", "Business Class", "Classe Executiva",
          ["Um contrato **Business** paga mais e exige mais uptime."],
          [item("datacenter:contract_business")], ["coin"], [give("datacenter:datacoin", 8 // k)]),
        q("ups", (0, 4), "datacenter:battery_bank", "No Break", "Sem Interrupções",
          ["Uma falha de energia é uma falha de SLA. Quando o carvão acaba, o gerador pára e os clientes notam.",
           "O **Banco de Baterias** guarda 2 M FE e alimenta a rede quando os geradores não chegam:",
           "com um datacenter pequeno, dá mais de 10 minutos de autonomia.",
           "Liga-o ao **controlador** com um **cabo de energia**: através dos geradores não chega.",
           "Só carrega com o que sobra: precisa de mais geração do que a base gasta (um gerador a mais).",
           "Sem energia, o terminal não abre: guarda algum combustível fora da rede para um apagão."],
          [item("datacenter:battery_bank")], ["billing"], [give("minecraft:coal", 32)]),
    ])


def fab(hard):
    first = [] if hard else [workshop((0, 0), [], sub="Opcional no Uptime: as receitas simples também fazem chips")]
    return ("3 · Fábrica de Chips", "datacenter:silicon_wafer", first + [
        q("silicon", (2, 0), "datacenter:metallurgical_silicon", "Silicon", "Silício",
          ["O **Forno de Arco** (multibloco) transforma quartzo em silício metalúrgico."],
          [item("datacenter:arc_furnace_controller"), item("datacenter:metallurgical_silicon", 8)],
          ["assembly" if hard else "machines"],
          [give("datacenter:graphite_electrode", 2)]),
        q("wafer", (4, 0), "datacenter:silicon_wafer", "Wafers", "Wafers",
          ["O **Puxador de Cristal** faz o lingote de silício e a **Serra** corta-o em wafers."],
          [item("datacenter:crystal_puller_controller"), item("datacenter:silicon_wafer", 4)], ["silicon"],
          [give("datacenter:quartz_crucible")]),
        q("litho", (6, 0), "datacenter:lithography_controller", "Life in the Fab", "Vida de Fábrica",
          ["A **Litografia** grava o desenho da máscara no wafer. Daqui sai o primeiro die."],
          [item("datacenter:lithography_controller"), adv("datacenter:fab")], ["wafer"], [xp(20)]),
        q("cleanroom", (6, 2), "datacenter:cleanroom_casing", "Clean Room", "Sala Limpa",
          ["Pó estraga chips. Fecha a litografia numa **sala limpa** com filtros HEPA."],
          [item("datacenter:cleanroom_casing", 16), item("datacenter:hepa_filter", 2)], ["litho"],
          [give("datacenter:cleanroom_glass", 8)]),
        q("tester", (8, 0), "datacenter:chip_tester", "Binning", "Binning",
          ["O **Testador de Chips** separa os dies por qualidade. Os melhores dão CPUs Pro."],
          [item("datacenter:chip_tester"), item("datacenter:cpu_pro")], ["litho"], [xp(20)]),
        *(server_quests(True, (8, 2), ["tester", "rack"]) if hard else []),
        q("euv", (10, 0), "datacenter:euv_lens", "Extreme Ultraviolet", "Ultravioleta Extremo",
          ["A lente **EUV** abre os chips topo de gama."],
          [adv("datacenter:euv")], ["tester", "cleanroom"], [xp(30)]),
        q("topbin", (12, 0), "datacenter:cpu_extreme", "Top Bin", "Topo de Gama",
          ["Um **CPU Extreme** ou uma **GPU Pro**: o melhor silício que sabes fazer."],
          [adv("datacenter:top_bin")], ["euv"], [give("datacenter:datacoin", 4 if hard else 8)]),
    ])


def hyperscaler(hard):
    return ("4 · Hyperscaler", "datacenter:noc_display", [
        q("chiller", (0, 0), "datacenter:chiller", "Cold Blooded", "Sangue Frio",
          ["Ventoinhas não chegam para muitos racks. **Chillers**, **tanques de imersão** ou uma",
           "**torre de arrefecimento** levam o calor para fora.",
           "O chiller gasta água: uma **fonte de água encostada** enche-o sozinha (2 baldes nas pontas de um buraco 3×1 fazem uma fonte infinita)."],
          [adv("datacenter:keep_cool")], ["business"], [xp(20)]),
        q("aisles", (2, 0), "datacenter:containment_panel", "Hot Aisle, Cold Aisle", "Corredor Quente, Corredor Frio",
          ["Os **painéis de contenção** separam o ar quente do frio. Os racks ficam mais frescos."],
          [item("datacenter:containment_panel", 8)], ["chiller"], [give("datacenter:containment_panel", 8)]),
        q("immersion", (2, 2), "datacenter:immersion_tank", "Deep Dive", "Mergulho",
          ["Servidores dentro de líquido dielétrico: o arrefecimento mais eficiente que há."],
          [item("datacenter:immersion_tank")], ["chiller"], [xp(20)]),
        q("tape", (4, 0), "datacenter:tape_library", "Cold Storage", "Armazenamento a Frio",
          ["A **Biblioteca de Fitas** guarda imenso por pouco: ideal para o que quase não se usa."],
          [item("datacenter:tape_library"), adv("datacenter:cold_storage")], ["aisles"], [give("datacenter:lto_tape", 2)]),
        q("san", (6, 0), "datacenter:san_console", "SAN", "SAN",
          ["A **Consola SAN** divide o armazenamento em LUNs e decide quem vê o quê."],
          [item("datacenter:san_console")], ["tape"], [xp(20)]),
        q("hypervisor", (6, 2), "datacenter:os_hypervisor", "Virtualization", "Virtualização",
          ["O SO **Hipervisor** junta computação e armazenamento no mesmo servidor."],
          [item("datacenter:os_hypervisor"), item("datacenter:motherboard_dual")], ["san"], [xp(20)]),
        q("noc", (8, 0), "datacenter:noc_display", "Network Operations Center", "Centro de Operações",
          ["O **Ecrã NOC** mostra gráficos em direto, energia, temperatura e PUE."],
          [item("datacenter:noc_display")], ["san"], [xp(20)]),
        q("computers", (8, 2), "computercraft:computer_advanced", "Automate the Watch", "Automatizar a Vigia",
          ["Com **CC: Tweaked** e **Advanced Peripherals** podes escrever programas em Lua",
           "que vigiam os racks e dão alarmes."],
          [item("computercraft:computer_advanced"), item("computercraft:monitor_advanced", 4)], ["noc"],
          [give("computercraft:wired_modem", 4)]),
        q("storage_contract", (10, 2), "datacenter:contract_storage", "Storage for Rent", "Armazenamento à Venda",
          ["Clientes de **armazenamento** pagam pelo espaço livre que lhes guardas."],
          [item("datacenter:contract_storage")], ["noc"], [give("datacenter:datacoin", 4 if hard else 8)]),
        q("burst", (10, 0), "datacenter:contract_burst", "Burst", "Picos de Carga",
          ["Clientes **burst** têm picos de carga. Precisas de núcleos de sobra."],
          [item("datacenter:contract_burst")], ["noc"], [give("datacenter:datacoin", 4 if hard else 8)]),
        q("enterprise", (12, 0), "datacenter:contract_enterprise", "Enterprise", "Enterprise",
          ["O contrato mais exigente e o que paga melhor. Nada pode falhar."],
          [item("datacenter:contract_enterprise")], ["burst", "storage_contract"],
          [give("datacenter:datacoin", 8 if hard else 16)]),
    ])


def power_casual():
    return ("5 · Energia", "powah:reactor_basic", [
        q("wheel", (0, 0), "create:water_wheel", "Spin", "Rodar",
          ["O **Create** dá força mecânica. Uma roda de água é o início."],
          [item("create:water_wheel"), item("create:andesite_alloy", 16)], [], [give("create:cogwheel", 16)]),
        q("coil", (2, 0), "create_new_age:generator_coil", "Rotation to FE", "Rotação em FE",
          ["O **Create: New Age** transforma rotação em FE para o datacenter.",
           "Põe os **ímanes** num anel à volta da bobina, a **2 blocos do eixo** (encostados não geram); as **escovas de carbono** recolhem o FE.",
           "Uma roda de água dá ~16 FE/t: são precisas **~5 rodas** por gerador a carvão. Junta várias ou passa ao vapor."],
          [item("create_new_age:generator_coil"), item("create_new_age:carbon_brushes"),
           item("create_new_age:redstone_magnet", 4)], ["wheel"], [xp(10)]),
        q("steam", (4, 0), "create:steam_engine", "Full Steam", "A Todo o Vapor",
          ["Motores a vapor dão muito mais força: caldeira, queimador de blaze e água."],
          [item("create:steam_engine", 2), item("create:blaze_burner")], ["coil"], [xp(20)]),
        q("furnator", (0, 2), "powah:furnator_starter", "Powah!", "Powah!",
          ["O **Powah** é energia simples: o Furnator queima combustível e dá FE."],
          [item("powah:furnator_starter")], [], [give("powah:energy_cell_starter")]),
        q("solar", (2, 2), "powah:solar_panel_basic", "Free Energy", "Energia Grátis",
          ["Painéis solares não gastam nada, mas param à noite. Junta baterias."],
          [item("powah:solar_panel_basic", 4), item("datacenter:battery_bank")], ["furnator"], [xp(10)]),
        q("reactor", (4, 2), "powah:reactor_basic", "Reactor", "Reator",
          ["O **Reator** do Powah aguenta um datacenter grande. Precisa de urânio e arrefecimento."],
          [item("powah:reactor_basic", 36)], ["solar"], [give("powah:energy_cell_hardened")]),
        q("cells", (6, 1), "powah:energy_cell_hardened", "Uninterruptible", "Sem Interrupções",
          ["Uma falha de energia é uma falha de SLA. Guarda energia para as noites e os picos."],
          [item("powah:energy_cell_hardened", 2)], ["reactor", "steam"], [xp(20)]),
    ])


def power_hard():
    return ("5 · Energia a Sério", "mekanismgenerators:fission_reactor_casing", [
        q("steel", (0, 0), "immersiveengineering:coke_oven", "Steel", "Aço",
          ["Aço entra nos racks e no controlador. O **Forno de Coque** e o **Alto-Forno** do",
           "Immersive Engineering são o caminho mais curto."],
          [item("#c:ingots/steel", 32)], [], [give("immersiveengineering:coke", 16)]),
        q("infuser", (2, 0), "mekanism:metallurgic_infuser", "Mekanism", "Mekanism",
          ["O **Infusor Metalúrgico** abre o Mekanism e os circuitos de controlo."],
          [item("mekanism:metallurgic_infuser"), item("mekanism:basic_control_circuit", 4)], ["steel"], [xp(10)]),
        q("circuits", (4, 0), "mekanism:advanced_control_circuit", "Better Circuits", "Circuitos Melhores",
          ["O controlador pede circuitos avançados. A Consola Cripto pede circuitos de elite."],
          [item("mekanism:advanced_control_circuit", 4), item("mekanism:elite_control_circuit", 2)], ["infuser"],
          [xp(20)]),
        q("gas", (2, 2), "mekanismgenerators:gas_burning_generator", "Burn It", "Queimar",
          ["O **Gerador a Gás** com etileno é a primeira energia a sério."],
          [item("mekanismgenerators:gas_burning_generator", 2)], ["infuser"], [xp(20)]),
        q("bigreactor", (4, 2), "bigreactors:basic_reactorcontroller", "Big Reactor", "Grande Reator",
          ["O **Extreme Reactors** constrói reatores de yellorium do tamanho que quiseres."],
          [item("bigreactors:basic_reactorcontroller"), item("bigreactors:yellorium_ingot", 16)], ["gas"],
          [give("bigreactors:yellorium_ingot", 8)]),
        q("turbine", (6, 2), "mekanismgenerators:turbine_casing", "Turbine", "Turbina",
          ["Uma **Turbina Industrial** transforma vapor em muito FE."],
          [item("mekanismgenerators:turbine_casing", 32), item("mekanismgenerators:turbine_rotor", 4)],
          ["bigreactor"], [xp(30)]),
        q("fission", (6, 0), "mekanismgenerators:fission_reactor_casing", "Fission", "Fissão",
          ["O **Reator de Fissão**: imensa energia, imenso risco. Vigia a temperatura."],
          [item("mekanismgenerators:fission_reactor_casing", 32), item("mekanismgenerators:fission_fuel_assembly", 4)],
          ["circuits"], [xp(30)]),
        q("cube", (8, 1), "mekanism:elite_energy_cube", "Uninterruptible", "Sem Interrupções",
          ["Uma falha de energia é uma falha de SLA. Os cubos de energia seguram os picos."],
          [item("mekanism:elite_energy_cube", 2)], ["fission", "turbine"], [xp(20)]),
        q("fusion", (10, 1), "mekanismgenerators:fusion_reactor_controller", "Fusion", "Fusão",
          ["O **Reator de Fusão**: a energia de uma estrela para o teu datacenter."],
          [item("mekanismgenerators:fusion_reactor_controller")], ["cube"], [xp(50)]),
    ])


def space(hard):
    return ("6 · Espaço", "ad_astra:tier_1_rocket", [
        q("workbench", (0, 0), "ad_astra:nasa_workbench", "Rocket Science", "Ciência de Foguetões",
          ["A **Bancada da NASA** do Ad Astra faz foguetões. Começa por juntar aço e combustível.",
           "O foguetão não se faz na mesa de crafting: monta-se na bancada (vê no JEI)."],
          [item("ad_astra:nasa_workbench"), item("ad_astra:launch_pad")], ["business"], [give("ad_astra:steel_ingot", 8)]),
        q("suit", (0, 2), "ad_astra:space_suit", "Suit Up", "Fato Espacial",
          ["Lá fora não há ar. Fato espacial completo e oxigénio."],
          [item("ad_astra:space_helmet"), item("ad_astra:space_suit")], ["workbench"], [xp(10)]),
        q("rocket", (2, 0), "ad_astra:tier_1_rocket", "Liftoff", "Descolagem",
          ["Um foguetão de nível 1 chega à Lua."],
          [item("ad_astra:tier_1_rocket")], ["workbench"], [xp(20)]),
        q("moon", (4, 0), "ad_astra:desh_ingot", "One Small Step", "Um Pequeno Passo",
          ["Aterra na **Lua**."],
          [dim("ad_astra:moon")], ["rocket", "suit"], [xp(30)]),
        q("cloud", (6, 0), "datacenter:cloud_gateway", "Head in the Clouds", "Cabeça nas Nuvens",
          ["O **Cloud Gateway** deixa-te chegar à rede a partir de qualquer dimensão, com latência e custo em FE.",
           "Monta um posto avançado lunar ligado ao datacenter da Terra."],
          [item("datacenter:cloud_gateway"), item("datacenter:cloud_terminal")], ["moon"],
          [give("datacenter:cloud_link_card")]),
        q("wireless", (8, 0), "datacenter:wireless_terminal", "Untethered", "Sem Fios",
          ["O **Terminal Sem Fios** leva a rede no bolso."],
          [adv("datacenter:untethered")], ["cloud"], [xp(20)]),
        q("mars", (6, 2), "ad_astra:tier_2_rocket", "Red Planet", "Planeta Vermelho",
          ["Um foguetão de nível 2 chega a **Marte**."],
          [dim("ad_astra:mars")], ["moon"], [xp(40)]),
    ])


def endgame(hard):
    m = 2 if hard else 1
    tasks = [item("datacenter:server_rack", 16 * m), item("datacenter:cpu_extreme", 8 * m)]
    if hard:
        tasks.append(item("mekanism:pellet_antimatter"))
    return ("7 · Fim de Jogo", "datacenter:cpu_extreme", [
        q("five_nines", (0, 0), "datacenter:contract_enterprise", "Five Nines", "Cinco Noves",
          ["99,999% de uptime: cinco minutos de falha por ano. Três contratos Enterprise ao mesmo tempo."],
          [item("datacenter:contract_enterprise", 3)], ["enterprise"], [give("datacenter:datacoin", 16 * m)]),
        q("treasury", (2, 0), "datacenter:wallet", "Treasury", "Tesouraria",
          ["Junta DataCoin a sério. O mercado sobe e desce: vende na altura certa."],
          [item("datacenter:datacoin", 64 * m)], ["five_nines"], [xp(50)]),
        q("hyperscale", (4, 0), "datacenter:server_rack", "Hyperscaler", "Hyperscaler",
          ["Uma sala cheia de racks topo de gama" + (" e antimatéria a sobrar." if hard else ".")],
          tasks, ["treasury"], [xp(100)]),
        q("legend", (6, 0), "datacenter:noc_display", "Uptime", "Uptime",
          ["Todas as conquistas do datacenter. Parabéns: o teu datacenter é lenda."],
          [adv("datacenter:top_bin", "datacenter:untethered", "datacenter:recipe_book", "datacenter:cold_storage",
               "datacenter:keep_cool", "datacenter:uptime")], ["hyperscale"],
          [give("minecraft:nether_star"), xp(100)]),
    ])


PACKS = {
    "uptime": [garage(False), startup(False), fab(False), hyperscaler(False), power_casual(), space(False),
               endgame(False)],
    "uptime-advanced": [garage(True), startup(True), fab(True), hyperscaler(True), power_hard(), space(True),
                        endgame(True)],
}

# ---- writer ------------------------------------------------------------------------------------------------------

def text(key, fallback):
    return json.dumps({"translate": key, "fallback": fallback}, ensure_ascii=False)

def reward_json(r):
    if r[0] == "item":
        return {"type": "heracles:item", "item": {"id": r[1], "count": r[2]}}
    return {"type": "heracles:xp", "xptype": "LEVEL", "amount": r[1]}

def english(line):
    if not line:
        return line
    assert line in EN, f"quests_en.py has no English for: {line}"
    return EN[line]

def description(lines):
    """Portuguese, then the English in a <details> block (blank lines around the markdown so it is still parsed)."""
    return lines + ["", "<details><summary>English</summary>", ""] + [english(l) for l in lines] + ["", "</details>"]

def layout(quests):
    """Positions and kinds for one chapter, from the dependencies alone (the hand-set pos only breaks ties).

    Column = 1 + the deepest dependency inside the chapter. The longest chain runs straight along y = 0; every other
    quest takes the free row nearest the average of its parents, so branches fan out above and below the main line.
    Kinds: the chain's first and last quests are milestones, a quest that asks for a multiblock controller is a machine,
    the rest of the chain is main and anything off it is side."""
    ids = [qd["id"] for qd in quests]
    deps = {qd["id"]: [d for d in qd["deps"] if d in ids] for qd in quests}
    col = {}
    def column(i):
        if i not in col:
            col[i] = 1 + max((column(d) for d in deps[i]), default=-1)
        return col[i]
    for i in ids:
        column(i)
    # longest chain (ties: the one ending at the quest listed last, the chapter's goal)
    best = {}
    def chain(i):
        if i not in best:
            best[i] = max(([*chain(d), i] for d in deps[i]), key=len, default=[i])
        return best[i]
    main = max((chain(i) for i in ids), key=lambda c: (len(c), ids.index(c[-1])))
    order = {qd["id"]: (qd["pos"][1], qd["pos"][0]) for qd in quests}
    y = {}
    for c in range(max(col.values()) + 1):
        layer = sorted((i for i in ids if col[i] == c), key=lambda i: order[i])
        taken = set()
        for i in layer:
            if i in main:
                y[i] = 0
                taken.add(0)
        for i in layer:
            if i in main:
                continue
            want = sum(y[d] for d in deps[i]) / len(deps[i]) if deps[i] else 0
            # a branch that feeds the main line goes above it, any other branch on the emptier side (below on a tie),
            # so lines into the main line and lines out of it do not cross
            if any(i in deps[o] for o in main):
                up = True
            else:
                placed = [v for v in y.values() if v]
                up = sum(v < 0 for v in placed) < sum(v > 0 for v in placed)
            slot = min((r for r in range(-8, 9) if r not in taken and (r != 0 or 0 not in taken and not deps[i])),
                       key=lambda r: (abs(r * Y_STEP - want), (r > 0) if up else (r < 0)))
            y[i] = slot * Y_STEP
            taken.add(slot)
    kinds = {}
    for qd in quests:
        i = qd["id"]
        if i in (main[0], main[-1]):
            kinds[i] = "milestone"
        elif any(t.get("item", "").endswith("_controller") for t in qd["tasks"]):
            kinds[i] = "machine"
        else:
            kinds[i] = "main" if i in main else "side"
    # Heracles 2.0.3 opens a chapter scrolled by (max - min) / 2 + 100 on each axis (its OffsetBounds.center has the sign
    # wrong; it should be -(max + min) / 2), so the chapter's far corner sits at (0, 0) and the middle lands in the middle
    w, top, bottom = max(col.values()) * X_STEP, min(y.values()), max(y.values())
    return {i: (col[i] * X_STEP - w - 100, y[i] - bottom - 100) for i in ids}, kinds


def write(pack_id):
    out = os.path.join(HERE, "packs", pack_id, "overrides", "config", "heracles")
    shutil.rmtree(out, ignore_errors=True)
    en, pt, groups, seen = {}, {}, [], set()
    for group, _icon, quests in PACKS[pack_id]:
        groups.append(group)
        # One flat folder: a quest that moves to another chapter keeps its file, so a pack update
        # (which only adds and overwrites files) never leaves a stale copy with the same id behind
        folder = os.path.join(out, "quests")
        os.makedirs(folder, exist_ok=True)
        pos, kinds = layout(quests)
        for qd in quests:
            assert qd["id"] not in seen, qd["id"]
            seen.add(qd["id"])
            key = f"quest.uptime.{qd['id']}"
            en[key], pt[key] = qd["en"], qd["pt"]
            display = {"icon": {"type": "heracles:item", "item": {"id": qd["icon"], "count": 1}} if not qd["icon"].startswith("#")
                       else {"type": "heracles:item", "item": qd["icon"]},
                       "icon_background": f"heracles:textures/gui/quest_backgrounds/{SHAPE[kinds[qd['id']]]}.png",
                       "title": text(key, qd["pt"]), "description": description(qd["desc"]),
                       "groups": {group: {"position": list(pos[qd["id"]])}}}
            if qd["sub"]:
                en[key + ".sub"], pt[key + ".sub"] = english(qd["sub"]), qd["sub"]
                display["subtitle"] = text(key + ".sub", qd["sub"])
            quest = {"display": display,
                     # the whole chapter shows from the start, locked quests greyed out, so you see where it leads
                     "settings": {"hidden": "DEPENDENCIES_VISIBLE", "unlockNotification": True},
                     "dependencies": qd["deps"],
                     "tasks": {f"t{i}": t for i, t in enumerate(qd["tasks"])},
                     "rewards": {f"r{i}": reward_json(r) for i, r in enumerate(qd["rewards"])}}
            with open(os.path.join(folder, qd["id"] + ".json"), "w", encoding="utf-8", newline="\n") as f:
                json.dump(quest, f, ensure_ascii=False, indent=2)
    for _g, _i, quests in PACKS[pack_id]:  # a quest may depend on one in a later chapter
        for qd in quests:
            for d in qd["deps"]:
                assert d in seen, f"{qd['id']} depends on unknown {d}"
    with open(os.path.join(out, "groups.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(groups))
    lang = os.path.join(HERE, "packs", pack_id, "overrides", "kubejs", "assets", "uptime", "lang")
    os.makedirs(lang, exist_ok=True)
    for name, data in (("en_us", en), ("pt_pt", pt), ("pt_br", pt)):
        with open(os.path.join(lang, name + ".json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(data, f, ensure_ascii=False, indent=1, sort_keys=True)
    print(f"{pack_id}: {len(seen)} quests in {len(groups)} chapters")


def items_used(pack_id):
    """Every item id the pack's quests use (tasks, rewards, icons), for a check against the registry."""
    ids = set()
    for _g, icon, quests in PACKS[pack_id]:
        ids.add(icon)
        for qd in quests:
            ids.add(qd["icon"])
            ids.update(t["item"] for t in qd["tasks"] if t["type"] == "heracles:item" and not t["item"].startswith("#"))
            ids.update(r[1] for r in qd["rewards"] if r[0] == "item")
    return sorted(i for i in ids if not i.startswith("#"))


def expected(pack_id):
    """One line per quest, as test_boot.sh's quest check prints what Heracles loaded: Heracles drops a task or reward it
    cannot read without an error, so the boot test compares counts."""
    return sorted(f"{qd['id']} tasks={len(qd['tasks'])} rewards={len(qd['rewards'])} deps={len(qd['deps'])}"
                  for _g, _i, quests in PACKS[pack_id] for qd in quests)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--expected":
        print("\n".join(expected(sys.argv[2])))
    elif len(sys.argv) == 3 and sys.argv[1] == "--items":
        print(json.dumps(items_used(sys.argv[2])))
    else:
        for p in PACKS:
            write(p)
