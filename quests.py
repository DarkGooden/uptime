"""Generates the FTB Quests book of each pack into packs/<id>/overrides/config/ftbquests/quests.

Quests are plain data: the datacenter's chapters below, the other mods' in quests_mods.py, the building blocks in
quests_lib.py. Each pack is a list of groups (one per mod, in the side bar) with chapters inside. Titles, subtitles and
descriptions go in lang/<locale>.snbt: Portuguese (pt_pt, pt_br) and English (en_us, the fallback for every other
language); English lines not written next to the Portuguese come from quests_en.py.

Ids are fixed: each object's hex id is a hash of its name in this file, so a pack update keeps players' progress.
Positions come from layout(), from the dependencies alone.

Usage: python quests.py   (build.py runs it too)
       python quests.py --expected <pack> | --items <pack>   (for test_boot.sh)
"""
import hashlib, json, os, re, shutil, sys

from quests_en import EN
from quests_lib import item, adv, dim, check, give, xp, q, ch, group, guide, chapter_goal
import quests_mods as mods

HERE = os.path.dirname(os.path.abspath(__file__))
# Layout (see layout()): one column per step of the chapter, the longest chain in a straight line through the middle
X_STEP, Y_STEP = 1.75, 1.5  # grid units between two columns, two rows

# Quest shapes and sizes (FTB Quests' own shapes, themed by questbook.py): what kind of step a quest is, at a glance
SHAPE = {"milestone": ("hexagon", 1.5), "machine": ("gear", 1.25), "main": ("rsquare", 1.0), "side": ("circle", 1.0)}

# ---- chapters ----------------------------------------------------------------------------------------------------
# Each datacenter chapter says, under its title, the one goal it is for (the way Create: Above and Beyond's chapters
# each have one aim). Side quests marked optional are lessons: a checkmark that explains one idea before it bites.

GOAL_GARAGE = chapter_goal("um servidor a correr, ligado ao terminal e fresco", "one server running, on a terminal, kept cool")
GOAL_STARTUP = chapter_goal("clientes a pagar e a rede sempre com energia", "paying customers and a network that never loses power")
GOAL_FAB = chapter_goal("fazer os teus próprios CPUs, até ao Extreme", "make your own CPUs, up to Extreme")
GOAL_HYPER = chapter_goal("uma sala cheia e fresca a servir um contrato Enterprise", "a full, cool hall serving an Enterprise contract")
GOAL_CLOUD = chapter_goal("chegar à rede a partir da Lua", "reach the network from the Moon")
GOAL_END = chapter_goal("o Mainframe online e cinco noves durante um dia inteiro", "the Mainframe online and five nines for a whole day")
GOAL_INCIDENTS = chapter_goal("aprender com cada falha: as quests aparecem quando a falha acontece",
                              "learn from every outage: the quests show up when it happens")

# where the datacenter needs another mod, that mod's quest shows in the datacenter chapter as a link
POWER_LINKS = {False: [("furnator", "ups"), ("reactor", "lesson_power"), ("magmator", "lesson_power")],
               True: [("thermoelectric", "ups"), ("bigreactor", "lesson_power"), ("fission", "lesson_power")]}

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
          ["Placa-mãe, CPU básico, 16 GB de RAM, os SO de armazenamento e de computação e um disco HDD." +
           (" Saem da Montadora e do Testador de Chips." if hard else ""),
           "A **placa-mãe** entra primeiro no servidor (⚙ por baixo do slot do rack): sem ela o CPU e a RAM não encaixam.",
           "O SO decide o que o servidor faz: **armazenamento**, **computação** ou **hipervisor**.",
           "O SO de armazenamento guarda os itens mas **não dá núcleos**: o terminal e o autocrafting",
           "precisam de pelo menos um servidor com o **SO de computação**."],
          [item("datacenter:motherboard_single"), item("datacenter:cpu_basic"), item("datacenter:ram_16gb"), item("datacenter:os_storage"),
           item("datacenter:os_compute"), item("datacenter:hdd_drive")], ["server"], [xp(10)]),
    ]


# The story start (shared/kubejs/server_scripts/uptime_story.js builds the ruin and the letter on a new world): the
# welcome quest reads as the liquidator's email. Lore only: the quest still just asks for a checkmark.
LIQUIDATOR_EMAIL = [
    ("**De:** o Liquidatário · **Assunto:** A sua herança",
     "**From:** the Liquidator · **Subject:** Your inheritance"),
    ("Caro herdeiro, a **Uptime Hosting** faliu. Os clientes foram-se, a equipa foi-se e os credores levaram quase tudo.",
     "Dear heir, **Uptime Hosting** has gone bankrupt. The customers left, the staff left and the creditors took nearly everything."),
    ("O que sobra é seu: uma sala de servidores em ruínas ao lado do ponto de partida, dois racks que já não arrancam "
     "e um baú com o que ninguém quis. A minha carta está no atril.",
     "What remains is yours: a ruined server room next to the world spawn, two racks that no longer boot "
     "and a chest of what nobody wanted. My letter is on the lectern."),
    ("Se quiser recomeçar, faça um **datacenter a sério**: racks, servidores, energia, calor e clientes que pagam. "
     "E que nunca vá abaixo.",
     "If you mean to start again, build a **real datacenter**: racks, servers, power, heat and paying customers. "
     "And never let it go down."),
]
LIQUIDATOR_SIGN = ("O Manual (item) e o JEI explicam cada bloco. Marque esta quest para assinar a herança.",
                   "The Manual (item) and JEI explain every block. Check this quest to sign for the inheritance.")


def garage(hard):
    if hard:
        return garage_hard()
    return ch("garage", "1 · Garagem", "1 · Garage", "datacenter:server_rack", sub=GOAL_GARAGE, quests=[
        q("welcome", (0, 0), "datacenter:manual", "Welcome to Uptime", "Bem-vindo ao Uptime",
          [*LIQUIDATOR_EMAIL,
           "",
           "O modo é **" + ("HARDCORE" if hard else "CASUAL") + "**: " +
           ("um rack quente corrompe dados e queima peças, e os clientes saem à 2.ª falha."
            if hard else "um rack quente desliga-se até arrefecer, sem perder nada."),
           "",
           LIQUIDATOR_SIGN,
           ("Cada quest tem um link para a página do **guia** que explica o assunto; no inventário, segura **G** sobre um item.",
            "Every quest links to the **guide** page that explains it; in the inventory, hold **G** over an item."),
           guide("index", "começar aqui", "start here")],
          [check()], rewards=[give("datacenter:manual")]),
        q("power", (2, 0), "datacenter:combustion_generator", "First Power", "Primeira Energia",
          ["Tudo no datacenter gasta FE. O **Gerador a Combustão** queima carvão e chega para começar.",
           "Liga-o com **Cabo de Energia**.", "O cabo leva cobre e alga seca ou **lã**.",
           guide("power", "energia", "power")],
          [item("datacenter:combustion_generator"), item("datacenter:power_cable", 8)], ["welcome"],
          [give("minecraft:coal", 32)]),
        q("controller", (4, 0), "datacenter:controller", "The Controller", "O Controlador",
          ["O **Controlador** é o cérebro da rede: só pode haver um por rede.",
           "Tudo o que ligares a ele com fibra passa a fazer parte do datacenter.",
           "Leva placas de circuito (quartzo do Nether ou, com metade do rendimento, **cobre**) e um **Electron Tube** do Create:",
           "rose quartz polida com lixa e uma iron sheet."],
          [item("datacenter:controller")], ["power", "electron_tube"], [xp(5)]),
        q("fiber", (4, 2), "datacenter:fiber_cable", "Fiber", "Fibra",
          ["A **Fibra** liga racks, terminais e buses ao controlador. Acende quando há dados a passar.",
           "Faz-se com vidro, linha e **cobre** (ou cristais de prismarine, que rendem o dobro)."],
          [item("datacenter:fiber_cable", 16)], ["controller"], [give("datacenter:fiber_cable", 16)]),
        q("rack", (6, 0), "datacenter:server_rack", "Server Rack", "Rack de Servidores",
          ["Um **Rack** leva até 8 servidores. Cada servidor precisa de energia e arrefecimento."],
          [item("datacenter:server_rack")], ["controller", "press"], [xp(5)]),
        *server_quests(False, (8, 0), ["rack"]),
        q("lesson_rack", (7, 3), "datacenter:server_1u", "Reading the Rack", "Ler o Rack",
          [("Abre o rack e clica num servidor: o ecrã diz o que falta, por esta ordem:",
            "Open the rack and click a server: the screen says what is missing, in this order:"),
           ("placa-mãe → CPU → RAM → disco de arranque → sistema operativo → a instalar → **a correr**.",
            "motherboard → CPU → RAM → boot drive → operating system → installing → **running**."),
           ("O SO instala-se a partir da pen (que não se gasta) em 20 s, com o rack ligado e abaixo de crítico.",
            "The OS installs from the USB stick (which is not used up) in 20 s, with the rack powered and not critical."),
           ("LEDs: verde normal · laranja a partir de 70 °C (não aceita itens novos) · vermelho a piscar a 100 °C (crítico).",
            "LEDs: green normal · orange from 70 °C (takes no new items) · blinking red at 100 °C (critical)."),
           guide("servers", "servidores", "servers")],
          [check()], ["rack"], [xp(5)], optional=True),
        q("terminal", (6, 2), "datacenter:terminal", "Single Pane of Glass", "Painel Único",
          ["O **Terminal** mostra tudo o que está guardado nos discos da rede. Pesquisa, tira e põe.",
           "Só funciona com núcleos de computação na rede (um servidor com o SO de computação)."],
          [item("datacenter:terminal")], ["parts", "fiber"], [give("datacenter:ssd_drive")]),
        q("cooling", (10, 0), "datacenter:cooling_fan", "Keep It Running", "Mantém-no a Funcionar",
          ["Servidores aquecem. Sem ventilação o rack chega a **crítico** e desliga-se.",
           "Cada carga estabiliza numa temperatura: mais CPUs aquecem mais, cada ventoinha baixa-a.",
           "Põe ventoinhas e deixa espaço para o ar sair.",
           guide("heat", "calor e arrefecimento", "heat and cooling")],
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
    return ch("garage", "1 · Garagem", "1 · Garage", "datacenter:server_rack", sub=GOAL_GARAGE, quests=[
        q("welcome", (0, 0), "datacenter:manual", "Welcome to Uptime", "Bem-vindo ao Uptime",
          [*LIQUIDATOR_EMAIL,
           "",
           "O modo é **HARDCORE**: um rack quente corrompe dados e queima peças, e os clientes saem à 2.ª falha.",
           "As receitas são **realistas**: placas, CPUs, RAM e discos só saem das máquinas.",
           "",
           LIQUIDATOR_SIGN,
           ("Cada quest tem um link para a página do **guia** que explica o assunto; no inventário, segura **G** sobre um item.",
            "Every quest links to the **guide** page that explains it; in the inventory, hold **G** over an item."),
           guide("index", "começar aqui", "start here")],
          [check()], rewards=[give("datacenter:manual")]),
        q("power", (2, 0), "datacenter:combustion_generator", "First Power", "Primeira Energia",
          ["Tudo gasta FE. O **Gerador a Combustão** queima carvão e chega para começar.",
           "Liga-o às máquinas com **Cabo de Energia**.", "O cabo leva cobre e alga seca ou **lã**.",
           guide("power", "energia", "power")],
          [item("datacenter:combustion_generator"), item("datacenter:power_cable", 8)], ["welcome"],
          [give("minecraft:coal", 32)]),
        workshop((4, 0), ["power"]),
        q("assembly", (6, 0), "datacenter:assembler", "Assembly Line", "Linha de Montagem",
          ["Com bronze fazes a **Montadora** e o **Reator Químico**: daqui saem placas, RAM e discos.",
           ("O Reator Químico leva 2 **suportes de poções**, que pedem varas de blaze: vai a uma fortaleza do Nether antes.",
            "The Chemical Reactor takes 2 **brewing stands**, which need blaze rods: visit a Nether fortress first.")],
          [item("datacenter:assembler"), item("datacenter:chemical_reactor")], ["machines"], [xp(10)]),
        q("boards", (8, 0), "datacenter:circuit_board", "Printed Circuits", "Circuitos Impressos",
          ["O Reator Químico grava **placas de circuito**. Quase tudo no datacenter leva uma."],
          [item("datacenter:circuit_board", 8)], ["assembly"], [give("datacenter:copper_clad_board", 4)]),
        q("controller", (8, 2), "datacenter:controller", "The Controller", "O Controlador",
          ["O **Controlador** é o cérebro da rede: só pode haver um por rede.",
           "No Uptime Advanced leva aço (Immersive Engineering) e circuitos avançados (Mekanism)."],
          [item("datacenter:controller")], ["boards", "steel", "circuits"], [xp(5)]),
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
        q("lesson_rack", (7, 3), "datacenter:server_1u", "Reading the Rack", "Ler o Rack",
          [("Abre o rack e clica num servidor: o ecrã diz o que falta, por esta ordem:",
            "Open the rack and click a server: the screen says what is missing, in this order:"),
           ("placa-mãe → CPU → RAM → disco de arranque → sistema operativo → a instalar → **a correr**.",
            "motherboard → CPU → RAM → boot drive → operating system → installing → **running**."),
           ("O SO instala-se a partir da pen (que não se gasta) em 20 s, com o rack ligado e abaixo de crítico.",
            "The OS installs from the USB stick (which is not used up) in 20 s, with the rack powered and not critical."),
           ("LEDs: verde normal · laranja a partir de 70 °C (não aceita itens novos) · vermelho a piscar a 100 °C (crítico).",
            "LEDs: green normal · orange from 70 °C (takes no new items) · blinking red at 100 °C (critical)."),
           guide("servers", "servidores", "servers")],
          [check()], ["rack"], [xp(5)], optional=True),
        q("cooling", (12, 2), "datacenter:cooling_fan", "Keep It Running", "Mantém-no a Funcionar",
          ["Servidores aquecem. Sem ventilação o rack chega a **crítico** e queima peças.",
           "Cada carga estabiliza numa temperatura: mais CPUs aquecem mais, cada ventoinha baixa-a.",
           "Põe ventoinhas e deixa espaço para o ar sair.",
           guide("heat", "calor e arrefecimento", "heat and cooling")],
          [item("datacenter:cooling_fan", 2)], ["rack"], [xp(5)]),
    ])


def startup(hard):
    k = 2 if hard else 1
    first = "parts" if hard else "terminal"  # a server with parts, in the garage or (Advanced) in the chip fab
    return ch("startup", "2 · Startup", "2 · Startup", "datacenter:billing_console", sub=GOAL_STARTUP,
              xlinks=POWER_LINKS[hard][:1], quests=[
        q("billing", (0, 0), "datacenter:billing_console", "First Customers", "Primeiros Clientes",
          ["A **Consola de Faturação** aceita contratos de alojamento. Os clientes pagam a cada ciclo",
           "enquanto o SLA de uptime for cumprido. Falhas custam dinheiro" + (" e clientes." if hard else "."),
           "Pagam em **esmeraldas**: procura minério de esmeralda nas **montanhas**.",
           guide("contracts", "contratos e SLA", "contracts and SLA")],
          [item("datacenter:billing_console")], [first], [xp(10)]),
        q("contract", (2, 0), "datacenter:contract_basic", "Signed", "Assinado",
          ["Um contrato **Básico** é o primeiro cliente. Mete-o na consola e mantém a rede ligada.",
           "Leva papel, uma pena e um **saco de tinta** (lulas, em rios e oceanos).",
           "Um ciclo falhado é uma falha; um ciclo limpo apaga uma falha antiga."] +
          (["", "O pagamento vai para os LUNs do autocrafting, e no Advanced tens de os mapear numa **Consola SAN**.",
            "Sem isso o cliente fica a dever: não se perde, paga tudo quando mapeares."] if hard else []),
          [item("datacenter:contract_basic")] + ([item("datacenter:san_console")] if hard else []), ["billing"],
          [give("minecraft:emerald", 8 // k)]),
        q("array", (0, 2), "datacenter:storage_array", "Redundancy", "Redundância",
          ["O **Storage Array** junta discos em RAID. Um disco que morre deixa de ser um desastre.",
           guide("storage", "armazenamento", "storage")],
          [item("datacenter:storage_array")], [first], [give("datacenter:hdd_drive", 2)]),
        q("lesson_cores", (2, -2), "datacenter:cpu_basic", "Counting Cores", "Contar Núcleos",
          [("Cada contrato **reserva núcleos** dos servidores com o **SO de computação** (um hipervisor conta 75 %),",
            "Every contract **reserves cores** of the servers running the **compute OS** (a hypervisor counts 75 %),"),
           ("somados em toda a rede. Os servidores de armazenamento não contam.",
            "added up across the network. Storage servers do not count."),
           ("Básico 8 · Burst 16 · Business 32 · Enterprise 128 núcleos. CPU Basic 8 · Pro 16 · Extreme 64.",
            "Basic 8 · Burst 16 · Business 32 · Enterprise 128 cores. CPU Basic 8 · Pro 16 · Extreme 64."),
           ("Se os núcleos não chegam, **todos** os contratos falham ao mesmo tempo: soma antes de assinar.",
            "If there are not enough cores, **every** contract fails at once: add it up before you sign."),
           guide("contracts", "contratos e núcleos", "contracts and cores")],
          [check()], ["billing"], [xp(5)], optional=True),
        q("lesson_raid", (0, 6), "datacenter:hdd_drive", "Drives and RAID", "Discos e RAID",
          [("Um array guarda os itens num **volume** feito de vários discos. RAID5 pede pelo menos 3 e aguenta a morte de 1.",
            "An array stores items in a **volume** made of several drives. RAID5 needs at least 3 and survives losing 1."),
           ("Um disco que metes depois num volume que já tem dados fica como **hot spare**: entra sozinho quando outro morre,",
            "A drive you add later to a volume that already holds data becomes a **hot spare**: it steps in when another dies,"),
           ("mas não dá espaço. Para mais espaço, **monta outro array**.",
            "but adds no space. For more space, **build another array**."),
           guide("storage", "armazenamento", "storage")],
          [check()], ["array"], [xp(5)], optional=True),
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
        q("business", (8, 0), "datacenter:contract_business", "Business Class", "Classe Executiva",
          ["Um contrato **Business** paga mais e exige mais uptime."],
          [item("datacenter:contract_business")], ["contract"], [give("minecraft:emerald", 16 // k)]),
        q("supplier", (4, 0), "datacenter:hardware_supplier", "Procurement", "Compras",
          [("O **Fornecedor de Hardware** vende peças pelas esmeraldas dos clientes: cabos, ventoinhas, módulos PSU, discos.",
            "The **Hardware Supplier** sells parts for your customers' emeralds: cables, fans, PSU modules, drives."),
           ("Não precisa de rede. As ofertas esgotadas são de fases que a tua empresa ainda não atingiu.",
            "It needs no network. Sold-out offers belong to stages your company has not reached yet."),
           ("Guarda uns **módulos PSU** de reserva: uma fonte avariada só se arranja com um.",
            "Keep a few spare **PSU modules**: a failed power supply is only fixed with one."),
           guide("contracts", "a tua empresa", "your company")],
          [item("datacenter:hardware_supplier")], ["contract"], [give("minecraft:emerald", 8 // k)]),
        q("colocation", (10, 0), "datacenter:hardware_supplier", "Out of the Garage", "Fora da Garagem",
          [(f"Quando os clientes tiverem pago **{240 if hard else 360}** esmeraldas no total, a empresa passa a **Colocation**.",
            f"Once your customers have paid **{240 if hard else 360}** emeralds in all, your company becomes a **Colocation** provider."),
           ("Os clientes **Enterprise** só assinam com um fornecedor de Colocation: até lá o contrato fica em espera.",
            "**Enterprise** customers only sign with a Colocation provider: until then the contract stays on hold."),
           ("Escreve **/sla** para ver a faturação, o uptime médio e os tickets da tua empresa.",
            "Type **/sla** to see your company's revenue, average uptime and tickets.")],
          [adv("datacenter:stage_colocation")], ["business", "supplier"], [give("minecraft:emerald_block", 2 // k + 1)]),
        q("leaderboard", (10, 2), "minecraft:gold_ingot", "League Table", "Classificação",
          [("Num servidor com amigos, cada dono de rede tem a sua empresa. A barra lateral mostra a faturação de todas.",
            "On a server with friends, every network owner runs a company. The sidebar shows everyone's revenue."),
           ("**/sla top** mostra a classificação: faturação, uptime e tickets resolvidos. Quem chega primeiro a Hyperscaler?",
            "**/sla top** shows the leaderboard: revenue, uptime and tickets met. Who reaches Hyperscaler first?")],
          [check()], ["colocation"], [xp(5)], optional=True),
        q("ups", (0, 4), "datacenter:battery_bank", "No Break", "Sem Interrupções",
          ["Uma falha de energia é uma falha de SLA. Quando o carvão acaba, o gerador pára e os clientes notam.",
           "O **Banco de Baterias** guarda 2 M FE e alimenta a rede quando os geradores não chegam:",
           "com um datacenter pequeno, dá mais de 10 minutos de autonomia.",
           "Liga-o ao **controlador** com um **cabo de energia**: através dos geradores não chega.",
           "Só carrega com o que sobra: precisa de mais geração do que a base gasta (um gerador a mais).",
           "Sem energia, o terminal não abre: guarda algum combustível fora da rede para um apagão.",
           guide("power", "energia", "power")],
          [item("datacenter:battery_bank")], ["billing"], [give("minecraft:coal", 32)]),
    ])


def fab(hard):
    first = [] if hard else [workshop((0, 0), [], sub="Opcional no Uptime: as receitas simples também fazem chips")]
    return ch("fab", "3 · Fábrica de Chips", "3 · Chip Fab", "datacenter:silicon_wafer", sub=GOAL_FAB, quests=first + [
        q("silicon", (2, 0), "datacenter:metallurgical_silicon", "Silicon", "Silício",
          ["O **Forno de Arco** (multibloco) transforma quartzo em silício metalúrgico.",
           guide("multiblocks", "multiblocos (em 3D)", "multiblocks (in 3D)")],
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
        q("lesson_binning", (8, -2), "datacenter:chip_tester", "Silicon Lottery", "Lotaria do Silício",
          [("Cada die tem uma **qualidade**. O testador sorteia o bin: quanto melhor a qualidade, mais Pro e Extreme saem.",
            "Every die has a **quality**. The tester rolls its bin: the better the quality, the more Pro and Extreme come out."),
           ("A qualidade vem da máscara, da sala limpa e da lente: com a lente **EUV** um Extreme sai ~1 vez em 5.",
            "Quality comes from the mask, the clean room and the lens: with the **EUV** lens about 1 in 5 is Extreme."),
           ("Os chips fracos não se perdem: viram controller chips ou sucata que volta à cadeia.",
            "Weak chips are not wasted: they become controller chips or scrap that goes back into the chain."),
           guide("fab", "fábrica de chips", "chip fab")],
          [check()], ["tester"], [xp(5)], optional=True),
        *(server_quests(True, (8, 2), ["tester", "rack"]) if hard else []),
        q("euv", (10, 0), "datacenter:euv_lens", "Extreme Ultraviolet", "Ultravioleta Extremo",
          ["A lente **EUV** abre os chips topo de gama."],
          [adv("datacenter:euv")], ["tester", "cleanroom"], [xp(30)]),
        q("topbin", (12, 0), "datacenter:cpu_extreme", "Top Bin", "Topo de Gama",
          ["Um **CPU Extreme** ou uma **GPU Pro**: o melhor silício que sabes fazer."],
          [adv("datacenter:top_bin")], ["euv"], [give("minecraft:emerald", 8 if hard else 16)]),
    ])


def hyperscaler(hard):
    return ch("hyperscaler", "4 · Hyperscaler", "4 · Hyperscaler", "datacenter:noc_display", sub=GOAL_HYPER,
              xlinks=POWER_LINKS[hard][1:], quests=[
        q("chiller", (0, 0), "datacenter:chiller", "Cold Blooded", "Sangue Frio",
          ["Ventoinhas não chegam para muitos racks. **Chillers**, **tanques de imersão** ou uma",
           "**torre de arrefecimento** levam o calor para fora.",
           "O chiller gasta água: uma **fonte de água encostada** enche-o sozinha (2 baldes nas pontas de um buraco 3×1 fazem uma fonte infinita).",
           guide("heat", "calor e arrefecimento", "heat and cooling")],
          [adv("datacenter:keep_cool")], ["business"], [xp(20)]),
        q("lesson_power", (0, 2), "datacenter:combustion_generator", "Power Budget", "Orçamento de Energia",
          [("Antes de crescer, faz as contas. Um **Gerador a Combustão** dá 60 FE/t e queima 1 carvão a cada 80 s.",
            "Before you grow, do the sums. A **Combustion Generator** gives 60 FE/t and burns 1 coal every 80 s."),
           ("Gastos: controlador 10, rack 5, cada CPU 4 (Basic) · 8 (Pro) · 16 (Extreme), chiller 80, tanque de imersão 10 FE/t.",
            "Usage: controller 10, rack 5, each CPU 4 (Basic) · 8 (Pro) · 16 (Extreme), chiller 80, immersion tank 10 FE/t."),
           ("O fim de jogo pede ~640 núcleos: 400+ FE/t só de TI. A carvão são 7+ geradores e centenas de carvões por hora.",
            "The endgame needs ~640 cores: 400+ FE/t of IT alone. On coal that is 7+ generators and hundreds of coal an hour."),
           (("Passa a energia a sério: um **Reator** do Powah dá 1000 FE/t (Basic), o **Magmator** queima lava,"
             " e os painéis solares e a geotermia são grátis. Os cabos do datacenter aceitam FE de outros mods.")
            if not hard else
            ("Passa a energia a sério: um **Big Reactor**, a **fissão** do Mekanism ou as turbinas a vapor."
             " Os cabos do datacenter aceitam FE de outros mods."),
            ("Move to real power: a Powah **Reactor** gives 1000 FE/t (Basic), the **Magmator** burns lava,"
             " and solar panels and geothermal are free. Datacenter cables take FE from other mods.")
            if not hard else
            ("Move to real power: a **Big Reactor**, Mekanism **fission** or steam turbines."
             " Datacenter cables take FE from other mods.")),
           guide("power", "energia", "power")],
          [check()], ["chiller"], [xp(10)], optional=True),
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
        q("storage_contract", (10, 2), "datacenter:contract_storage", "Storage for Rent", "Armazenamento à Venda",
          ["Clientes de **armazenamento** pagam pelo espaço livre que lhes guardas."],
          [item("datacenter:contract_storage")], ["noc"], [give("minecraft:emerald", 8 if hard else 16)]),
        q("burst", (10, 0), "datacenter:contract_burst", "Burst", "Picos de Carga",
          ["Clientes **burst** têm picos de carga. Precisas de núcleos de sobra."],
          [item("datacenter:contract_burst")], ["noc"], [give("minecraft:emerald", 8 if hard else 16)]),
        q("enterprise", (12, 0), "datacenter:contract_enterprise", "Enterprise", "Enterprise",
          ["O contrato mais exigente e o que paga melhor. Nada pode falhar.",
           ("Só corre quando a empresa é **Colocation**; antes disso fica em espera na consola.",
            "It only runs once your company is a **Colocation** provider; before that it waits on the console.")],
          [item("datacenter:contract_enterprise")], ["burst", "storage_contract", "colocation"],
          [give("minecraft:emerald_block", 2 if hard else 4)]),
        q("company_hyperscaler", (14, 0), "datacenter:exascale_mainframe", "Hyperscale Company", "Empresa Hyperscaler",
          [(f"**{2400 if hard else 3600}** esmeraldas pagas pelos clientes fazem da tua empresa um **Hyperscaler**.",
            f"**{2400 if hard else 3600}** emeralds paid by your customers make your company a **Hyperscaler**."),
           ("O Fornecedor abre as ofertas de topo: CPUs Extreme, GPUs Pro, ótica EUV e netherite.",
            "The Supplier opens its top offers: Extreme CPUs, Pro GPUs, EUV optics and netherite.")],
          [adv("datacenter:stage_hyperscaler")], ["enterprise"], [xp(50)], optional=True),
    ])


def cloud(hard):
    """The datacenter's side of space: reach the network from the Moon (Ad Astra group)."""
    return ch("cloud", "5 · Nuvem", "5 · Cloud", "datacenter:cloud_gateway", sub=GOAL_CLOUD, quests=[
        q("cloud", (6, 0), "datacenter:cloud_gateway", "Head in the Clouds", "Cabeça nas Nuvens",
          ["O **Cloud Gateway** deixa-te chegar à rede a partir de qualquer dimensão, com latência e custo em FE.",
           "Monta um posto avançado lunar ligado ao datacenter da Terra."] +
          (["No Uptime Advanced leva um núcleo de teletransporte do Mekanism."] if hard else []),
          [item("datacenter:cloud_gateway"), item("datacenter:cloud_terminal")], ["moon"] + (["teleport"] if hard else []),
          [give("datacenter:cloud_link_card")]),
        q("wireless", (8, 0), "datacenter:wireless_terminal", "Untethered", "Sem Fios",
          ["O **Terminal Sem Fios** leva a rede no bolso."],
          [adv("datacenter:untethered")], ["cloud"], [xp(20)]),
        q("offworld", (8, 2), "datacenter:billing_console", "Off-World Uptime", "Uptime Fora da Terra",
          [("Na Lua o ar está a **−30 °C** e em órbita a **−40 °C**: os racks arrefecem quase de graça.",
            "On the Moon the air is **−30 °C** and in orbit **−40 °C**: racks cool almost for free."),
           ("Monta uma rede lá em cima com uma Consola de Faturação e cumpre o SLA de um contrato durante um ciclo inteiro.",
            "Build a network up there with a Billing Console and meet a contract's SLA for a whole cycle."),
           ("No Nether é ao contrário: 40 °C, e em Vénus 60 °C.",
            "The Nether is the opposite: 40 °C, and Venus 60 °C."),
           guide("heat", "calor e arrefecimento", "heat and cooling")],
          [adv("datacenter:offworld")], ["cloud"], [give("minecraft:emerald_block", 2), xp(50)]),
    ])


def endgame(hard):
    m = 2 if hard else 1
    tasks = [item("datacenter:server_rack", 16 * m), item("datacenter:cpu_extreme", 8 * m)]
    if hard:
        tasks.append(item("mekanism:pellet_antimatter"))
    return ch("endgame", "6 · Fim de Jogo", "6 · Endgame", "datacenter:cpu_extreme", sub=GOAL_END, quests=[
        q("five_nines", (0, 0), "datacenter:contract_enterprise", "Five Nines", "Cinco Noves",
          ["99,999% de uptime: cinco minutos de falha por ano. Três contratos Enterprise ao mesmo tempo.",
           ("Os contratos só contam núcleos de servidores **Compute** (hipervisores a 75%), somados em toda a rede.",
            "Contracts count only the cores of **Compute** servers (hypervisors at 75%), added up across the network."),
           ("Três Enterprise reservam 384 núcleos; o Mainframe pede mais 256: planeia **640**.",
            "Three Enterprise contracts reserve 384 cores; the Mainframe wants 256 more: plan for **640**."),
           guide("endgame", "fim de jogo", "endgame")],
          [item("datacenter:contract_enterprise", 3)], ["enterprise"], [give("minecraft:emerald_block", 4 * m)]),
        q("treasury", (2, 0), "minecraft:emerald_block", "Treasury", "Tesouraria",
          [("Os clientes pagam em esmeraldas: junta uma reserva a sério para os meses maus.",
            "Customers pay in emeralds: build up a real reserve for the bad months.")],
          [item("minecraft:emerald_block", 32 * m)], ["five_nines"], [xp(50)]),
        q("hyperscale", (4, 0), "datacenter:server_rack", "Hyperscaler", "Hyperscaler",
          ["Uma sala cheia de racks topo de gama" + (" e antimatéria a sobrar." if hard else "."),
           ("Tudo gasta carvão (geradores e fornalhas): os **picos das montanhas** têm veios à vista, e o triturador duplica o minério.",
            "Everything burns coal (generators and furnaces): **mountain peaks** have exposed veins, and the crusher doubles ore."),
           ("Racks cheios de CPUs Extreme aquecem muito: chiller e tanque de imersão antes de os ligar.",
            "Racks full of Extreme CPUs run hot: a chiller and an immersion tank before you boot them.")],
          tasks, ["treasury"] + (["antimatter"] if hard else []), [xp(100)]),
        q("legend", (6, 0), "datacenter:noc_display", "Uptime", "Uptime",
          ["Todas as conquistas do datacenter. Parabéns: o teu datacenter é lenda."],
          [adv("datacenter:top_bin", "datacenter:untethered", "datacenter:recipe_book", "datacenter:cold_storage",
               "datacenter:keep_cool", "datacenter:uptime")], ["hyperscale"],
          [give("minecraft:nether_star"), xp(100)]),
        q("mainframe", (8, 0), "datacenter:exascale_mainframe", "Exascale", "Exascale",
          [("O supercomputador: 4 racks, 2 CPUs extremos, 2 GPUs Pro e " + ("um pellet de antimatéria" if hard else "um lingote de netherite")
            + ". Liga-o à rede com fibra: fica online com os núcleos dos contratos e mais 256.",
            "The supercomputer: 4 racks, 2 extreme CPUs, 2 Pro GPUs and " + ("an antimatter pellet" if hard else "a netherite ingot")
            + ". Wire it to the network with fiber: it goes online with the contracts' cores plus 256 more.")],
          [adv("datacenter:exascale")], ["legend"], [give("minecraft:emerald_block", 8 * m), xp(100)]),
        q("forever", (10, 0), "datacenter:uptime_award", "Five Nines, For Real", "Cinco Noves a Sério",
          [("O objetivo final. Três contratos Enterprise, o Mainframe online e nem um segundo em baixo durante um dia inteiro "
            "(20 minutos seguidos). Usa o Mainframe para ver a contagem. Uma falha recomeça do zero.",
            "The final goal. Three Enterprise contracts, the Mainframe online and not one second of downtime for a whole day "
            "(20 minutes in a row). Use the Mainframe to see the count. One outage starts over.")],
          [adv("datacenter:five_nines_day")], ["mainframe"], [give("datacenter:uptime_award"), xp(200)]),
    ])


def incidents(hard):
    """Post-mortems: one invisible quest per kind of outage, shown (and done) when it first happens to you. Each
    explains what happened and how to stop it happening again, at the moment the player most wants to know."""
    def pm(key, icon, en, pt, lines, page, rewards):
        return q(f"incident_{key}", (0, 0), icon, en, pt, lines + [guide(*page)],
                 [adv(f"datacenter:incident_{key}")], [], rewards, sub=("Post-mortem", "Post-mortem"), invisible=True)
    return ch("incidents", "Incidentes", "Incidents", "minecraft:redstone_torch", sub=GOAL_INCIDENTS, quests=[
        q("incidents_intro", (0, 0), "minecraft:redstone_torch", "Blameless Post-Mortems", "Post-Mortems sem Culpados",
          [("Num datacenter a sério, cada falha acaba num **post-mortem**: o que aconteceu, porquê, e o que muda.",
            "In a real datacenter, every outage ends in a **post-mortem**: what happened, why, and what changes."),
           ("Este capítulo começa vazio. Quando algo correr mal, aparece aqui uma quest a explicar o que foi.",
            "This chapter starts empty. When something goes wrong, a quest shows up here to explain it."),
           ("Com contratos a correr, de vez em quando chega um **ticket** no chat: um incidente com prazo. **/sla tickets** mostra os abertos.",
            "With contracts running, now and then a **ticket** arrives in chat: an incident with a deadline. **/sla tickets** lists the open ones."),
           guide("incidents", "incidentes", "incidents")],
          [check()], [], [xp(1)]),
        pm("overheat", "datacenter:cooling_fan", "Thermal Runaway", "Fuga Térmica",
           [("Um rack chegou a **100 °C** e ficou crítico" + (": os discos começam a corromper." if hard else ": desligou-se para arrefecer."),
             "A rack hit **100 °C** and went critical" + (": its drives start to corrupt." if hard else ": it shut down to cool."),),
            ("Só volta abaixo de **70 °C**. Cada carga estabiliza numa temperatura: mais CPUs aquecem mais.",
             "It only comes back below **70 °C**. Every load settles at its own temperature: more CPUs run hotter."),
            ("Ventoinhas viradas para a frente do rack, corredores fechados com painéis, e para racks cheios um chiller ou imersão.",
             "Fans facing the rack's front, aisles closed with panels, and for full racks a chiller or immersion."),],
           ("heat", "calor e arrefecimento", "heat and cooling"), [give("datacenter:cooling_fan", 2)]),
        pm("blackout", "datacenter:battery_bank", "Lights Out", "Apagão",
           [("A rede ficou **sem energia**: o controlador parou, os racks desligaram e os contratos contaram uma falha.",
             "The network **lost power**: the controller stopped, the racks went down and contracts logged an outage."),
            ("Quase sempre é combustível a acabar ou uma máquina gulosa ligada à mesma rede.",
             "It is nearly always fuel running out or a hungry machine on the same grid."),
            ("Um **Banco de Baterias** dá autonomia; um gerador a mais deixa-o carregar; e troca o carvão por energia que não acaba.",
             "A **Battery Bank** buys time; one generator more lets it charge; and swap coal for power that does not run out."),],
           ("power", "energia", "power"), [give("minecraft:coal", 32)]),
        pm("breach", "datacenter:billing_console", "SLA Breach", "Falha de SLA",
           [("Um contrato **falhou um ciclo**: a rede esteve em baixo ou faltaram núcleos durante o ciclo.",
             "A contract **failed a cycle**: the network was down or short of cores during the cycle."),
            ("Um ciclo limpo apaga uma falha antiga; falhas a mais e o cliente cancela.",
             "A clean cycle wipes an old breach; too many and the customer cancels."),
            ("Vê na consola o uptime de cada contrato, e soma os núcleos que reservam.",
             "Check each contract's uptime on the console, and add up the cores they reserve."),],
           ("contracts", "contratos e SLA", "contracts and SLA"), [xp(5)]),
        pm("no_cores", "datacenter:cpu_basic", "Oversold", "Vendido a Mais",
           [("Os contratos pedem **mais núcleos** do que a rede tem: todos ficam em falha ao mesmo tempo.",
             "The contracts ask for **more cores** than the network has: all of them fail at once."),
            ("Só contam servidores com o **SO de computação** (hipervisores a 75 %). Tira um contrato ou monta mais servidores.",
             "Only servers running the **compute OS** count (hypervisors at 75 %). Remove a contract or build more servers."),],
           ("contracts", "contratos e núcleos", "contracts and cores"), [xp(5)]),
        pm("cancelled", "datacenter:contract_basic", "Churn", "Cliente Perdido",
           [("Um cliente **cancelou** o contrato depois de demasiadas falhas. O contrato perdeu-se.",
             "A customer **cancelled** after too many breaches. The contract is gone."),
            ("Antes de assinar o próximo: energia de reserva, arrefecimento com margem e núcleos a sobrar.",
             "Before you sign the next one: backup power, cooling with headroom and spare cores."),],
           ("incidents", "incidentes", "incidents"), [xp(5)]),
        pm("spare", "datacenter:hdd_drive", "Hot Spare", "Disco de Reserva",
           [("O disco que meteste no array ficou como **hot spare**: o volume já tinha dados, por isso não cresce.",
             "The drive you put in the array became a **hot spare**: the volume already held data, so it does not grow."),
            ("O spare entra sozinho quando um disco morre. Para mais espaço, monta **outro array**.",
             "The spare steps in when a drive dies. For more space, build **another array**."),],
           ("storage", "armazenamento", "storage"), [xp(5)]),
        pm("heat_wave", "datacenter:chiller", "Heat Wave", "Onda de Calor",
           [("Uma **onda de calor** subiu 15 °C ao ar à volta dos racks durante 3 minutos.",
             "A **heat wave** added 15 °C to the air around your racks for 3 minutes."),
            ("Racks que já andavam nos 60 °C passam o crítico. Arrefecimento com **folga** é o que te salva: um chiller a mais, imersão, corredores fechados.",
             "Racks already running at 60 °C cross the critical line. Cooling with **headroom** is what saves you: one more chiller, immersion, closed aisles."),],
           ("heat", "calor e arrefecimento", "heat and cooling"), [give("datacenter:cooling_fan", 2)]),
        pm("grid_fault", "datacenter:battery_bank", "Generator Trip", "Disparo dos Geradores",
           [("Os geradores **dispararam**: durante 90 segundos só as baterias alimentaram o controlador.",
             "Your generators **tripped**: for 90 seconds only the battery banks fed the controller."),
            ("Sem **Banco de Baterias** ligado ao controlador, o buffer dele acaba e a rede cai. Com uma bateria carregada, nem dás por isso.",
             "Without a **Battery Bank** wired to the controller, its buffer runs dry and the network goes down. With a charged bank you barely notice."),],
           ("power", "energia", "power"), [xp(5)]),
        pm("psu_fault", "datacenter:psu_module", "Dead PSU", "Fonte Avariada",
           [("A **fonte de alimentação** de um servidor avariou e ele foi abaixo: os núcleos dele saíram das contas.",
             "A server's **power supply** failed and it went down: its cores left the count."),
            ("Clica no rack com um **módulo PSU** para a trocar. Guarda sempre uns de reserva (o Fornecedor vende-os).",
             "Click the rack with a **PSU module** to swap it. Always keep a few spares (the Supplier sells them)."),],
           ("incidents", "incidentes", "incidents"), [give("datacenter:psu_module", 2)]),
        pm("fiber_cut", "datacenter:fiber_cable", "Backhoe Fade", "Fibra Cortada",
           [("Alguma coisa **roeu um cabo de fibra**. Se era o único caminho, metade da rede ficou isolada.",
             "Something **chewed through a fibre cable**. If it was the only path, half the network was cut off."),
            ("Volta a pôr o cabo. Melhor ainda: liga os racks por **dois caminhos**, e um corte deixa de ser um incidente.",
             "Put the cable back. Better still: wire the racks along **two paths**, and a cut stops being an incident."),],
           ("incidents", "incidentes", "incidents"), [give("datacenter:fiber_cable", 16)]),
    ])


PACKS = {
    "uptime": [
        group("datacenter", "Advanced Datacenter", "Advanced Datacenter", "datacenter:server_rack",
              [garage(False), startup(False), fab(False), hyperscaler(False), cloud(False), endgame(False),
               incidents(False)]),
        mods.create(), mods.powah(), mods.space(), mods.logistics(False),
    ],
    "uptime-advanced": [
        group("datacenter", "Advanced Datacenter", "Advanced Datacenter", "datacenter:server_rack",
              [garage(True), startup(True), fab(True), hyperscaler(True), cloud(True), endgame(True),
               incidents(True)]),
        mods.immersive(), mods.mekanism(), mods.modern(), mods.oritech(), mods.reactors(), mods.computers(True),
        mods.space(), mods.logistics(True),
    ],
}

# ---- stages -------------------------------------------------------------------------------------------------------
# The Roadmap chapter sits above the groups: one column per stage, showing (as links) the key quests of every mod
# for that stage, under a stage quest that depends on them. Chapters open as you go: a chapter's first quests stay
# hidden until their dependencies are done, and the rest of the chapter shows with them. A first quest with no
# dependencies at all is either open from the start or listed under the stage that opens it ("opens").

def stage(key, pt, en, intro, links, rewards, opens=()):
    return dict(key=key, pt=pt, en=en, intro=intro, links=links, rewards=rewards, opens=list(opens))


STAGES = {
    "uptime": [
        stage("mechanical", "Era Mecânica", "Mechanical Age",
              ("Rodas, eixos e prensas: o Create põe tudo a mexer.", "Wheels, shafts and presses: Create gets everything moving."),
              ["welcome", "andesite", "wheel", "press", "belt"], [give("minecraft:emerald", 8), xp(5)], opens=["paste"]),
        stage("power", "Eletricidade", "Electricity",
              ("A primeira energia a sério, e as válvulas que o datacenter vai pedir.",
               "Real power at last, and the vacuum tubes the datacenter will ask for."),
              ["power", "electron_tube", "brass", "furnator", "energized_steel", "steam"], [give("minecraft:emerald", 16), xp(10)]),
        stage("garage", "Garagem", "Garage",
              ("O primeiro rack, ligado e arrefecido.", "Your first rack, wired and cooled."),
              ["controller", "rack", "server", "terminal", "cooling"], [give("minecraft:emerald", 24), xp(15)], opens=["machines"]),
        stage("startup", "Startup", "Startup",
              ("Os primeiros clientes e o autocrafting.", "Your first customers, and autocrafting."),
              ["billing", "contract", "patterns", "business", "ups"], [give("minecraft:emerald", 32), xp(20)]),
        stage("fab", "Fábrica e Espaço", "Fab and Space",
              ("Chips feitos por ti, um reator e o primeiro foguetão.", "Chips of your own, a reactor and your first rocket."),
              ["topbin", "reactor", "rocket", "moon"], [give("minecraft:emerald_block", 4), xp(30)]),
        stage("hyperscaler", "Hyperscaler", "Hyperscaler",
              ("Um datacenter a sério, na Terra e na nuvem.", "A real datacenter, on Earth and in the cloud."),
              ["enterprise", "hypervisor", "cloud", "five_nines", "hyperscale"], [give("minecraft:emerald_block", 8), xp(50)]),

        stage("exascale", "Exascale", "Exascale",
              ("O supercomputador e cinco noves durante um dia inteiro: o fim do jogo.",
               "The supercomputer, and five nines for a whole day: the end of the game."),
              ["legend", "mainframe", "forever"], [give("minecraft:nether_star"), xp(100)]),
    ],
    "uptime-advanced": [
        stage("steam", "Vapor e Aço", "Steam and Steel",
              ("Martelo, coque e altos-fornos: o aço vem antes de tudo.", "Hammer, coke and blast furnaces: steel comes first."),
              ["welcome", "hammer", "coke", "steel", "bronze", "osmium"], [give("minecraft:emerald", 8), xp(5)]),
        stage("power", "Energia", "Power",
              ("Fios, geradores e os primeiros circuitos.", "Wires, generators and the first circuits."),
              ["power", "ie_wires", "windmill", "infuser", "circuits", "mi_steel"], [give("minecraft:emerald", 12), xp(10)],
              opens=["ori_generator"]),
        stage("garage", "Garagem", "Garage",
              ("As máquinas do datacenter, a primeira placa e o rack.", "The datacenter's machines, the first board and the rack."),
              ["machines", "assembly", "boards", "controller", "rack", "cooling"], [give("minecraft:emerald", 16), xp(15)]),
        stage("fab", "Fábrica de Chips", "Chip Fab",
              ("Silício, litografia e o primeiro servidor.", "Silicon, lithography and your first server."),
              ["silicon", "litho", "tester", "server", "parts"], [give("minecraft:emerald", 24), xp(20)],
              opens=["yellorium", "graphite", "cc_computer"]),
        stage("startup", "Startup", "Startup",
              ("Os primeiros clientes, autocrafting, um reator grande e computadores.",
               "Your first customers, autocrafting, a big reactor and computers."),
              ["billing", "contract", "patterns", "business", "bigreactor", "modem"], [give("minecraft:emerald", 32), xp(25)]),
        stage("industry", "Indústria Pesada", "Heavy Industry",
              ("Chips de topo, fissão, turbinas e o QIO.", "Top-bin chips, fission, turbines and QIO."),
              ["topbin", "fission", "turbine", "qio_array", "enterprise"], [give("minecraft:emerald_block", 4), xp(35)]),
        stage("frontier", "Última Fronteira", "Final Frontier",
              ("Espaço, fusão, antimatéria e a nuvem.", "Space, fusion, antimatter and the cloud."),
              ["moon", "fusion", "antimatter", "cloud", "five_nines", "hyperscale"], [give("minecraft:emerald_block", 8), xp(50)]),

        stage("exascale", "Exascale", "Exascale",
              ("O supercomputador e cinco noves durante um dia inteiro: o fim do jogo.",
               "The supercomputer, and five nines for a whole day: the end of the game."),
              ["legend", "mainframe", "forever"], [give("minecraft:nether_star"), xp(100)]),
    ],
}
STAGE_DX, STAGE_TOP, LINK_DY = 2.5, -2.5, 1.25


def roadmap(pack_id):
    """Build the Roadmap chapter and add the stage dependencies to the chapters' first quests."""
    byid = {qd["id"]: qd for g in PACKS[pack_id] for c in g["chapters"] for qd in c["quests"]}
    stages, quests, links = STAGES[pack_id], [], []
    n = len(stages)
    for i, st in enumerate(stages):
        x = round((i - (n - 1) / 2) * STAGE_DX, 3)
        desc = [st["intro"]] + [(f"- {byid[l]['pt']}", f"- {byid[l]['en']}") for l in st["links"]]
        desc.append(("Quando acabares, confirma esta quest para abrir os capítulos seguintes.",
                     "When you are done, check this quest to open the next chapters."))
        deps = list(st["links"]) + ([f"stage_{stages[i - 1]['key']}"] if i else [])
        sq = q(f"stage_{st['key']}", (x, STAGE_TOP), byid[st["links"][-1]]["icon"], st["en"], st["pt"], desc,
               [check()], deps, st["rewards"], sub=(f"Estágio {i + 1}", f"Stage {i + 1}"))
        quests.append(sq)
        for j, l in enumerate(st["links"]):
            assert l in byid, f"stage {st['key']} links unknown quest {l}"
            links.append({"quest": l, "x": x, "y": round(STAGE_TOP + 1.75 + j * LINK_DY, 3)})
        for r in st["opens"]:
            assert not byid[r]["deps"], f"{r} already has dependencies"
            byid[r]["deps"].append(sq["id"])
    c = ch("roadmap", "Roteiro", "Roadmap", "minecraft:compass", quests,
           sub=("O caminho de todo o pack, estágio a estágio.", "The whole pack's path, stage by stage."))
    c["links"] = links
    return dict(key=None, pt="", en="", icon="minecraft:compass", chapters=[c])


for _p in PACKS:
    PACKS[_p].insert(0, roadmap(_p))


def check_cycles(pack_id):
    deps = {qd["id"]: qd["deps"] for qd in all_quests(pack_id)}
    state = {}
    def visit(i, path):
        if state.get(i) == 1:
            raise AssertionError(f"{pack_id}: dependency cycle {' -> '.join(path + [i])}")
        if state.get(i) == 2:
            return
        state[i] = 1
        for d in deps[i]:
            visit(d, path + [i])
        state[i] = 2
    for i in deps:
        visit(i, [])


# ---- writer ------------------------------------------------------------------------------------------------------

def hexid(name):
    """A stable FTB Quests id (16 hex digits, positive, never 0) for an object of this file."""
    n = int(hashlib.sha1(name.encode()).hexdigest()[:16], 16) & 0x7FFFFFFFFFFFFFFF
    return f"{n or 1:016X}"

def snbt(v, ind=0):
    """FTB Quests' SNBT: tabs, one key per line, doubles as 1.5d, longs as 8L."""
    t = "\t" * ind
    if isinstance(v, dict):
        if not v:
            return "{ }"
        return "{\n" + "".join(f"{t}\t{k}: {snbt(x, ind + 1)}\n" for k, x in v.items()) + t + "}"
    if isinstance(v, list):
        if not v:
            return "[ ]"
        if all(not isinstance(x, (dict, list)) for x in v):
            return "[" + ", ".join(snbt(x) for x in v) + "]" if len(v) < 4 and all(not isinstance(x, str) for x in v) \
                else "[\n" + "".join(f"{t}\t{snbt(x, ind + 1)}\n" for x in v) + t + "]"
        return "[\n" + "".join(f"{t}\t{snbt(x, ind + 1)}\n" for x in v) + t + "]"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, Long):
        return f"{int(v)}L"
    if isinstance(v, int):
        return str(v)
    if isinstance(v, float):
        return f"{v}d"
    return json.dumps(v, ensure_ascii=False)

class Long(int):
    pass

def fmt(line):
    """quests_lib's **highlight** in FTB colour codes (&b aqua, &r reset); & on its own is escaped. A JSON text
    component line (a guide link) goes as it is."""
    if line.startswith("{") and line.endswith("}"):
        return line
    line = line.replace("&", "\\&")
    return re.sub(r"\*\*(.+?)\*\*", r"&b\1&r", line)

def lines(desc):
    """(pt, en) lines of a description, the English of a plain Portuguese line from quests_en.py."""
    out = []
    for l in desc:
        if isinstance(l, tuple):
            out.append(l)
        elif not l:
            out.append(("", ""))
        else:
            assert l in EN, f"quests_en.py has no English for: {l}"
            out.append((l, EN[l]))
    return out

def tasks_of(qd):
    """quests_lib tasks as FTB Quests tasks: an advancement task per advancement."""
    out = []
    for t in qd["tasks"]:
        if t["type"] == "advancement":
            out += [{"type": "advancement", "advancement": a, "criterion": ""} for a in t["advancements"]]
        elif t["type"] == "item":
            x = {"type": "item", "item": {"id": t["item"], "count": 1}, "count": Long(t["count"])}
            if t["consume"]:
                x["consume_items"] = True
            out.append(x)
        else:
            out.append(dict(t))
    return out

def rewards_of(qd):
    return [{"type": "item", "item": {"id": r[1], "count": r[2]}} if r[0] == "item" else
            {"type": "xp_levels", "xp_levels": r[1]} for r in qd["rewards"]]

def layout(quests):
    """Grid positions and kinds for one chapter, from the dependencies alone (the hand-set pos only breaks ties).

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
    best = {}
    def chain(i):
        if i not in best:
            best[i] = max(([*chain(d), i] for d in deps[i]), key=len, default=[i])
        return best[i]
    main = max((chain(i) for i in ids), key=lambda c: (len(c), ids.index(c[-1])))
    order = {qd["id"]: (qd["pos"][1], qd["pos"][0]) for qd in quests}
    row = {}
    for c in range(max(col.values()) + 1):
        layer = sorted((i for i in ids if col[i] == c), key=lambda i: order[i])
        taken = set()
        for i in layer:
            if i in main:
                row[i] = 0
                taken.add(0)
        for i in layer:
            if i in main:
                continue
            want = sum(row[d] for d in deps[i]) / len(deps[i]) if deps[i] else 0
            # a branch that feeds the main line goes above it, any other branch on the emptier side (below on a tie),
            # so lines into the main line and lines out of it do not cross
            if any(i in deps[o] for o in main):
                up = True
            else:
                placed = [v for v in row.values() if v]
                up = sum(v < 0 for v in placed) < sum(v > 0 for v in placed)
            slot = min((r for r in range(-8, 9) if r not in taken and (r != 0 or 0 not in taken and not deps[i])),
                       key=lambda r: (abs(r - want), (r > 0) if up else (r < 0)))
            row[i] = slot
            taken.add(slot)
    kinds = {}
    for qd in quests:
        i = qd["id"]
        if i in (main[0], main[-1]):
            kinds[i] = "milestone"
        elif any(t.get("item", "").endswith("_controller") or t.get("item", "").endswith("controller")
                 for t in qd["tasks"] if t["type"] == "item"):
            kinds[i] = "machine"
        else:
            kinds[i] = "main" if i in main else "side"
    # centred on (0, 0): FTB Quests opens a chapter at its middle
    w, top, bottom = max(col.values()), min(row.values()), max(row.values())
    return {i: (round((col[i] - w / 2) * X_STEP, 3), round((row[i] - (top + bottom) / 2) * Y_STEP, 3)) for i in ids}, kinds


def all_quests(pack_id):
    return [qd for g in PACKS[pack_id] for c in g["chapters"] for qd in c["quests"]]


def write(pack_id):
    out = os.path.join(HERE, "packs", pack_id, "overrides", "config", "ftbquests", "quests")
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(os.path.join(out, "chapters"))
    os.makedirs(os.path.join(out, "lang"))
    shutil.rmtree(os.path.join(HERE, "packs", pack_id, "overrides", "config", "heracles"), ignore_errors=True)
    ids = {qd["id"]: hexid(f"quest:{qd['id']}") for qd in all_quests(pack_id)}
    assert len(ids) == len(all_quests(pack_id)), "two quests with the same id"
    en, pt = {}, {}
    def tr(kind, oid, key, p, e):
        k = f"{kind}.{oid}.{key}"
        pt[k], en[k] = p, e
    file_id = "0000000000000001"
    name = "Uptime Advanced" if pack_id == "uptime-advanced" else "Uptime"
    tr("file", file_id, "title", name, name)
    groups, order = [], 0
    check_cycles(pack_id)
    for g in PACKS[pack_id]:
        if g["key"] is None:   # chapters above the groups
            gid = ""
        else:
            gid = hexid(f"group:{g['key']}")
            groups.append({"id": gid})
            tr("chapter_group", gid, "title", g["pt"], g["en"])
        for c in g["chapters"]:
            cid = hexid(f"chapter:{c['key']}")
            tr("chapter", cid, "title", c["pt"], c["en"])
            if c["sub"]:
                pt[f"chapter.{cid}.chapter_subtitle"], en[f"chapter.{cid}.chapter_subtitle"] = [c["sub"][0]], [c["sub"][1]]
            fixed = "links" in c
            if fixed:
                pos, kinds = {qd["id"]: qd["pos"] for qd in c["quests"]}, {qd["id"]: "milestone" for qd in c["quests"]}
            else:
                pos, kinds = layout(c["quests"])
            here = {qd["id"] for qd in c["quests"]}
            quests = []
            for qd in c["quests"]:
                for d in qd["deps"]:
                    assert d in ids, f"{qd['id']} depends on unknown {d}"
                qid = ids[qd["id"]]
                shape, size = SHAPE[kinds[qd["id"]]]
                quest = {"id": qid, "x": float(pos[qd["id"]][0]), "y": float(pos[qd["id"]][1]), "shape": shape,
                         "size": float(size), "icon": {"id": qd["icon"], "count": 1}}
                if qd["deps"]:
                    quest["dependencies"] = [ids[d] for d in qd["deps"]]
                    if not fixed:   # chapters open as you go
                        if any(d in here for d in qd["deps"]):
                            quest["hide_until_deps_visible"] = True
                        else:
                            quest["hide_until_deps_complete"] = True
                if qd.get("optional"):
                    quest["optional"] = True
                if qd.get("invisible"):
                    quest["invisible"] = True
                    quest["invisible_until_tasks"] = 1
                quest["tasks"] = [{"id": hexid(f"task:{qd['id']}:{n}"), **t} for n, t in enumerate(tasks_of(qd))]
                if qd["rewards"]:
                    quest["rewards"] = [{"id": hexid(f"reward:{qd['id']}:{n}"), **r} for n, r in enumerate(rewards_of(qd))]
                quests.append(quest)
                tr("quest", qid, "title", qd["pt"], qd["en"])
                if isinstance(qd["sub"], tuple):
                    tr("quest", qid, "quest_subtitle", *qd["sub"])
                elif qd["sub"]:
                    tr("quest", qid, "quest_subtitle", qd["sub"], EN[qd["sub"]] if qd["sub"] in EN else qd["sub"])
                desc = lines(qd["desc"])
                pt[f"quest.{qid}.quest_desc"] = [fmt(p) for p, _ in desc]
                en[f"quest.{qid}.quest_desc"] = [fmt(e) for _, e in desc]
            xl = []
            taken = {(round(x, 3), round(y, 3)) for x, y in pos.values()}
            for other, anchor in c.get("xlinks", []):
                assert other in ids and other not in here, f"{c['key']}: link to unknown or local quest {other}"
                ax, ay = pos[anchor]
                spot = next((ax + dx * X_STEP, ay + dy * Y_STEP) for dy, dx in
                            ((1, 0), (-1, 0), (2, 0), (-2, 0), (1, -1), (-1, -1), (1, 1), (-1, 1), (3, 0), (-3, 0))
                            if (round(ax + dx * X_STEP, 3), round(ay + dy * Y_STEP, 3)) not in taken)
                taken.add((round(spot[0], 3), round(spot[1], 3)))
                xl.append({"quest": other, "x": round(spot[0], 3), "y": round(spot[1], 3), "lines": False})
            chapter = {"id": cid, "group": gid, "order_index": order, "filename": c["key"],
                       "icon": {"id": c["icon"], "count": 1}, "default_quest_shape": "",
                       "quest_links": [{"id": hexid(f"link:{c['key']}:{l['quest']}"), "linked_quest": ids[l["quest"]],
                                        "x": float(l["x"]), "y": float(l["y"]), "shape": "", "size": 1.0,
                                        "hide_dependency_lines": True}
                                       for l in c.get("links", []) + xl],
                       "quests": quests}
            order += 1
            with open(os.path.join(out, "chapters", c["key"] + ".snbt"), "w", encoding="utf-8", newline="\n") as f:
                f.write(snbt(chapter) + "\n")
    with open(os.path.join(out, "chapter_groups.snbt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(snbt({"chapter_groups": groups}) + "\n")
    data = {"version": 13, "id": file_id, "default_reward_team": False, "default_consume_items": False,
            "default_autoclaim_rewards": "disabled", "default_quest_shape": "circle", "default_quest_disable_jei": False,
            "emergency_items_cooldown": 300, "drop_loot_crates": False, "disable_gui": False, "grid_scale": 0.5,
            "pause_game": False, "lock_message": "", "progression_mode": "linear", "detection_delay": 20,
            "show_lock_icons": True, "drop_book_on_death": False, "fallback_locale": "en_us",
            "icon": {"id": "datacenter:server_rack", "count": 1}}
    with open(os.path.join(out, "data.snbt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(snbt(data) + "\n")
    for name, table in (("en_us", en), ("pt_pt", pt), ("pt_br", pt)):
        with open(os.path.join(out, "lang", name + ".snbt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(snbt(dict(sorted(table.items()))) + "\n")
    n_ch = sum(len(g["chapters"]) for g in PACKS[pack_id])
    print(f"{pack_id}: {len(ids)} quests in {n_ch} chapters, {len(groups)} groups")


def items_used(pack_id):
    """Every item id the pack's quests use (tasks, rewards, icons), for a check against the registry."""
    found = set()
    for g in PACKS[pack_id]:
        found.add(g["icon"])
        for c in g["chapters"]:
            found.add(c["icon"])
            for qd in c["quests"]:
                found.add(qd["icon"])
                found.update(t["item"] for t in qd["tasks"] if t["type"] == "item")
                found.update(r[1] for r in qd["rewards"] if r[0] == "item")
    return sorted(found)


def expected(pack_id):
    """One line per quest, as test_boot.sh's quest check prints what FTB Quests loaded (hex id, counts)."""
    return sorted(f"{hexid('quest:' + qd['id'])} tasks={len(tasks_of(qd))} rewards={len(qd['rewards'])} deps={len(qd['deps'])}"
                  for qd in all_quests(pack_id))


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--expected":
        print("\n".join(expected(sys.argv[2])))
    elif len(sys.argv) == 3 and sys.argv[1] == "--items":
        print(json.dumps(items_used(sys.argv[2])))
    else:
        for p in PACKS:
            write(p)
