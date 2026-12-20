"""English text of the older quest descriptions and subtitles, by Portuguese line. quests.py writes it to the FTB Quests
en_us lang file (the Portuguese goes to pt_pt and pt_br). Newer quests give both languages as a (pt, en) tuple instead.
A Portuguese line missing here fails the build: add its translation."""

EN = {
    # 1 · Garage
    "Constróis um **datacenter a sério**: racks, servidores, energia, calor e clientes que pagam.":
        "You build a **real datacenter**: racks, servers, power, heat and paying customers.",
    "O modo é **CASUAL**: um rack quente desliga-se até arrefecer, sem perder nada.":
        "The mode is **CASUAL**: a hot rack shuts down until it cools, losing nothing.",
    "O modo é **HARDCORE**: um rack quente corrompe dados e queima peças, e os clientes saem à 2.ª falha.":
        "The mode is **HARDCORE**: a hot rack corrupts data and burns parts, and customers leave after the 2nd outage.",
    "As receitas são **realistas**: placas, CPUs, RAM e discos só saem das máquinas.":
        "Recipes are **realistic**: boards, CPUs, RAM and disks only come out of machines.",
    "O Manual (item) e o JEI explicam cada bloco. Marca esta quest para começar.":
        "The Manual (item) and JEI explain every block. Check this quest to start.",
    "Tudo no datacenter gasta FE. O **Gerador a Combustão** queima carvão e chega para começar.":
        "Everything in the datacenter uses FE. The **Combustion Generator** burns coal and is enough to start.",
    "Tudo gasta FE. O **Gerador a Combustão** queima carvão e chega para começar.":
        "Everything uses FE. The **Combustion Generator** burns coal and is enough to start.",
    "Liga-o com **Cabo de Energia**.": "Hook it up with **Power Cable**.",
    "O cabo leva cobre e alga seca ou **lã**.": "The cable takes copper and dried kelp or **wool**.",
    "Faz-se com vidro, linha e **cobre** (ou cristais de prismarine, que rendem o dobro).":
        "It is made of glass, string and **copper** (or prismarine crystals, which make twice as much).",
    "Leva placas de circuito (quartzo do Nether ou, com metade do rendimento, **cobre**) e um **Electron Tube** do Create:":
        "It takes circuit boards (Nether quartz or, at half the yield, **copper**) and a Create **Electron Tube**:",
    "rose quartz polida com lixa e uma iron sheet.": "rose quartz polished with sandpaper, and an iron sheet.",
    "Liga-o às máquinas com **Cabo de Energia**.": "Hook it up to the machines with **Power Cable**.",
    "O **Controlador** é o cérebro da rede: só pode haver um por rede.":
        "The **Controller** is the network's brain: one per network.",
    "Tudo o que ligares a ele com fibra passa a fazer parte do datacenter.":
        "Everything you connect to it with fiber becomes part of the datacenter.",
    "No Uptime Advanced leva aço (Immersive Engineering) e circuitos avançados (Mekanism).":
        "In Uptime Advanced it takes steel (Immersive Engineering) and advanced circuits (Mekanism).",
    "No Uptime Advanced leva um núcleo de teletransporte do Mekanism.":
        "In Uptime Advanced it takes a Mekanism teleportation core.",
    "A **Fibra** liga racks, terminais e buses ao controlador. Acende quando há dados a passar.":
        "**Fiber** links racks, terminals and buses to the controller. It lights up when data flows.",
    "Um **Rack** leva até 8 servidores. Cada servidor precisa de energia e arrefecimento.":
        "A **Rack** holds up to 8 servers. Each server needs power and cooling.",
    "Um **Rack** leva até 8 servidores. Os servidores e as peças fazem-se no capítulo 3.":
        "A **Rack** holds up to 8 servers. Servers and parts are made in chapter 3.",
    "Um servidor vazio não faz nada: precisa de **CPU**, **RAM**, **sistema operativo** e **discos**.":
        "An empty server does nothing: it needs a **CPU**, **RAM**, an **operating system** and **disks**.",
    "Mete as peças no servidor e o servidor no rack.": "Put the parts in the server and the server in the rack.",
    "CPU básico, 16 GB de RAM, o SO de armazenamento e um disco HDD.":
        "A basic CPU, 16 GB of RAM, the storage OS and an HDD.",
    "CPU básico, 16 GB de RAM, o SO de armazenamento e um disco HDD. Saem da Montadora e do Testador de Chips.":
        "A basic CPU, 16 GB of RAM, the storage OS and an HDD. They come out of the Assembler and the Chip Tester.",
    "O SO decide o que o servidor faz: **armazenamento**, **computação** ou **hipervisor**.":
        "The OS decides what the server does: **storage**, **compute** or **hypervisor**.",
    "O **Terminal** mostra tudo o que está guardado nos discos da rede. Pesquisa, tira e põe.":
        "The **Terminal** shows everything stored on the network's disks. Search, take and insert.",
    "Servidores aquecem. Sem ventilação o rack chega a **crítico** e desliga-se.":
        "Servers get hot. Without airflow the rack reaches **critical** and shuts down.",
    "Servidores aquecem. Sem ventilação o rack chega a **crítico** e queima peças.":
        "Servers get hot. Without airflow the rack reaches **critical** and burns parts.",
    "Põe ventoinhas e deixa espaço para o ar sair.": "Add fans and leave room for the air to get out.",
    "Com bronze fazes a **Montadora** e o **Reator Químico**: daqui saem placas, RAM e discos.":
        "Bronze makes the **Assembler** and the **Chemical Reactor**: boards, RAM and disks come from them.",
    "O Reator Químico grava **placas de circuito**. Quase tudo no datacenter leva uma.":
        "The Chemical Reactor etches **circuit boards**. Almost everything in the datacenter needs one.",
    # 2 · Startup
    "A **Consola de Faturação** aceita contratos de alojamento. Os clientes pagam a cada ciclo":
        "The **Billing Console** takes hosting contracts. Customers pay every cycle",
    "enquanto o SLA de uptime for cumprido. Falhas custam dinheiro.":
        "as long as the uptime SLA is met. Outages cost money.",
    "enquanto o SLA de uptime for cumprido. Falhas custam dinheiro e clientes.":
        "as long as the uptime SLA is met. Outages cost money and customers.",
    "Um contrato **Básico** é o primeiro cliente. Mete-o na consola e mantém a rede ligada.":
        "A **Basic** contract is your first customer. Put it in the console and keep the network up.",
    "O pagamento vai para os LUNs do autocrafting, e no Advanced tens de os mapear numa **Consola SAN**.":
        "The pay goes to the autocrafting LUNs, and in Advanced you have to map them in a **SAN Console**.",
    "Sem isso o cliente fica a dever: não se perde, paga tudo quando mapeares.":
        "Until then the customer owes you: nothing is lost, they pay it all once you map them.",
    "O **Storage Array** junta discos em RAID. Um disco que morre deixa de ser um desastre.":
        "The **Storage Array** puts disks in RAID. A dead disk is no longer a disaster.",
    "Os **Buses** de importação e exportação ligam a rede a baús e máquinas.":
        "Import and export **Buses** connect the network to chests and machines.",
    "O **Stock Keeper** mantém quantidades e o **Level Emitter** dá redstone quando há pouco.":
        "The **Stock Keeper** keeps quantities up and the **Level Emitter** gives redstone when stock is low.",
    "O **Pattern Provider** e os **Processing Patterns** deixam o autocrafting usar qualquer máquina,":
        "The **Pattern Provider** and **Processing Patterns** let autocrafting use any machine,",
    "também de outros mods, com fluidos à entrada e à saída.":
        "from other mods too, with fluids in and out.",
    "Com GPUs a **Consola Cripto** mina **DataCoin**. Há halvings: quanto mais cedo, melhor.":
        "With GPUs the **Crypto Console** mines **DataCoin**. There are halvings: the earlier, the better.",
    "Mina a primeira DataCoin. Fica como item ou como saldo da rede.":
        "Mine your first DataCoin. Keep it as an item or as network balance.",
    "Um contrato **Business** paga mais e exige mais uptime.":
        "A **Business** contract pays more and demands more uptime.",
    # 3 · Chip Fab
    "Britadeira, Forno de Ligas, Prensa e Trefiladora: as máquinas base da produção.":
        "Crusher, Alloy Furnace, Press and Wire Drawer: the base production machines.",
    "Precisam de **Carcaças de Máquina** (ferro + estanho) e de energia.":
        "They need **Machine Casings** (iron + tin) and power.",
    "Opcional no Uptime: as receitas simples também fazem chips":
        "Optional in Uptime: the simple recipes make chips too",
    "O **Forno de Arco** (multibloco) transforma quartzo em silício metalúrgico.":
        "The **Arc Furnace** (multiblock) turns quartz into metallurgical silicon.",
    "O **Puxador de Cristal** faz o lingote de silício e a **Serra** corta-o em wafers.":
        "The **Crystal Puller** grows the silicon ingot and the **Saw** slices it into wafers.",
    "A **Litografia** grava o desenho da máscara no wafer. Daqui sai o primeiro die.":
        "**Lithography** prints the mask's design onto the wafer. Your first die comes out of it.",
    "Pó estraga chips. Fecha a litografia numa **sala limpa** com filtros HEPA.":
        "Dust ruins chips. Enclose the lithography in a **clean room** with HEPA filters.",
    "O **Testador de Chips** separa os dies por qualidade. Os melhores dão CPUs Pro.":
        "The **Chip Tester** bins dies by quality. The best become Pro CPUs.",
    "A lente **EUV** abre os chips topo de gama.": "The **EUV** lens unlocks the top-end chips.",
    "Um **CPU Extreme** ou uma **GPU Pro**: o melhor silício que sabes fazer.":
        "An **Extreme CPU** or a **Pro GPU**: the best silicon you can make.",
    # 4 · Hyperscaler
    "Ventoinhas não chegam para muitos racks. **Chillers**, **tanques de imersão** ou uma":
        "Fans aren't enough for many racks. **Chillers**, **immersion tanks** or a",
    "**torre de arrefecimento** levam o calor para fora.": "**cooling tower** carry the heat away.",
    "Os **painéis de contenção** separam o ar quente do frio. Os racks ficam mais frescos.":
        "**Containment panels** separate hot air from cold. Racks run cooler.",
    "Servidores dentro de líquido dielétrico: o arrefecimento mais eficiente que há.":
        "Servers inside dielectric fluid: the most efficient cooling there is.",
    "A **Biblioteca de Fitas** guarda imenso por pouco: ideal para o que quase não se usa.":
        "The **Tape Library** stores a lot for little: ideal for what you rarely touch.",
    "A **Consola SAN** divide o armazenamento em LUNs e decide quem vê o quê.":
        "The **SAN Console** splits storage into LUNs and decides who sees what.",
    "O SO **Hipervisor** junta computação e armazenamento no mesmo servidor.":
        "The **Hypervisor** OS runs compute and storage on the same server.",
    "O **Ecrã NOC** mostra gráficos em direto, energia, temperatura e PUE.":
        "The **NOC Display** shows live graphs, power, temperature and PUE.",
    "Com **CC: Tweaked** e **Advanced Peripherals** podes escrever programas em Lua":
        "With **CC: Tweaked** and **Advanced Peripherals** you can write Lua programs",
    "que vigiam os racks e dão alarmes.": "that watch the racks and raise alarms.",
    "Clientes de **armazenamento** pagam pelo espaço livre que lhes guardas.":
        "**Storage** customers pay for the free space you keep for them.",
    "Clientes **burst** têm picos de carga. Precisas de núcleos de sobra.":
        "**Burst** customers have load spikes. You need spare cores.",
    "O contrato mais exigente e o que paga melhor. Nada pode falhar.":
        "The most demanding contract, and the best paid. Nothing may fail.",
    # 5 · Power
    "O **Create** dá força mecânica. Uma roda de água é o início.":
        "**Create** gives mechanical power. A water wheel is the start.",
    "O **Create: New Age** transforma rotação em FE para o datacenter.":
        "**Create: New Age** turns rotation into FE for the datacenter.",
    "Motores a vapor dão muito mais força: caldeira, queimador de blaze e água.":
        "Steam engines give far more power: boiler, blaze burner and water.",
    "O **Powah** é energia simples: o Furnator queima combustível e dá FE.":
        "**Powah** is simple power: the Furnator burns fuel and gives FE.",
    "Painéis solares não gastam nada, mas param à noite. Junta baterias.":
        "Solar panels cost nothing to run, but stop at night. Add batteries.",
    "O **Reator** do Powah aguenta um datacenter grande. Precisa de urânio e arrefecimento.":
        "The Powah **Reactor** can carry a large datacenter. It needs uranium and cooling.",
    "Uma falha de energia é uma falha de SLA. Guarda energia para as noites e os picos.":
        "A power outage is an SLA breach. Store energy for the nights and the spikes.",
    "Aço entra nos racks e no controlador. O **Forno de Coque** e o **Alto-Forno** do":
        "Steel goes into racks and the controller. The **Coke Oven** and **Blast Furnace** from",
    "Immersive Engineering são o caminho mais curto.": "Immersive Engineering are the shortest path.",
    "O **Infusor Metalúrgico** abre o Mekanism e os circuitos de controlo.":
        "The **Metallurgic Infuser** opens up Mekanism and its control circuits.",
    "O controlador pede circuitos avançados. A Consola Cripto pede circuitos de elite.":
        "The controller takes advanced circuits. The Crypto Console takes elite circuits.",
    "O **Gerador a Gás** com etileno é a primeira energia a sério.":
        "The **Gas-Burning Generator** on ethylene is the first serious power.",
    "O **Extreme Reactors** constrói reatores de yellorium do tamanho que quiseres.":
        "**Extreme Reactors** builds yellorium reactors of any size you like.",
    "Uma **Turbina Industrial** transforma vapor em muito FE.": "An **Industrial Turbine** turns steam into lots of FE.",
    "O **Reator de Fissão**: imensa energia, imenso risco. Vigia a temperatura.":
        "The **Fission Reactor**: huge power, huge risk. Watch the temperature.",
    "Uma falha de energia é uma falha de SLA. Os cubos de energia seguram os picos.":
        "A power outage is an SLA breach. Energy cubes absorb the spikes.",
    "O **Reator de Fusão**: a energia de uma estrela para o teu datacenter.":
        "The **Fusion Reactor**: the power of a star for your datacenter.",
    # 6 · Space
    "A **Bancada da NASA** do Ad Astra faz foguetões. Começa por juntar aço e combustível.":
        "Ad Astra's **NASA Workbench** builds rockets. Start by gathering steel and fuel.",
    "Lá fora não há ar. Fato espacial completo e oxigénio.": "There's no air out there. A full space suit and oxygen.",
    "Um foguetão de nível 1 chega à Lua.": "A tier 1 rocket reaches the Moon.",
    "Aterra na **Lua**.": "Land on the **Moon**.",
    "O **Cloud Gateway** deixa-te chegar à rede a partir de qualquer dimensão, com latência e custo em FE.":
        "The **Cloud Gateway** reaches the network from any dimension, with latency and an FE cost.",
    "Monta um posto avançado lunar ligado ao datacenter da Terra.":
        "Build a lunar outpost linked to the datacenter on Earth.",
    "O **Terminal Sem Fios** leva a rede no bolso.": "The **Wireless Terminal** puts the network in your pocket.",
    "Um foguetão de nível 2 chega a **Marte**.": "A tier 2 rocket reaches **Mars**.",
    # 7 · Endgame
    "99,999% de uptime: cinco minutos de falha por ano. Três contratos Enterprise ao mesmo tempo.":
        "99.999% uptime: five minutes of downtime a year. Three Enterprise contracts at once.",
    "Junta DataCoin a sério. O mercado sobe e desce: vende na altura certa.":
        "Stack serious DataCoin. The market goes up and down: sell at the right time.",
    "Uma sala cheia de racks topo de gama.": "A room full of top-end racks.",
    "Uma sala cheia de racks topo de gama e antimatéria a sobrar.":
        "A room full of top-end racks and antimatter to spare.",
    "Todas as conquistas do datacenter. Parabéns: o teu datacenter é lenda.":
        "Every datacenter advancement. Congratulations: your datacenter is a legend.",
    # playtest 6
    'Placa-mãe, CPU básico, 16 GB de RAM, os SO de armazenamento e de computação e um disco HDD.':
        'A motherboard, a basic CPU, 16 GB of RAM, the storage and compute OS and an HDD.',
    'Placa-mãe, CPU básico, 16 GB de RAM, os SO de armazenamento e de computação e um disco HDD. Saem da Montadora e do Testador de Chips.':
        'A motherboard, a basic CPU, 16 GB of RAM, the storage and compute OS and an HDD. They come out of the Assembler and the Chip Tester.',
    'A **placa-mãe** entra primeiro no servidor (⚙ por baixo do slot do rack): sem ela o CPU e a RAM não encaixam.':
        'The **motherboard** goes into the server first (⚙ under the rack slot): without it the CPU and RAM do not fit.',
    # playtest 2
    'CPU básico, 16 GB de RAM, os SO de armazenamento e de computação e um disco HDD.':
        'A basic CPU, 16 GB of RAM, the storage and compute OS and an HDD.',
    'CPU básico, 16 GB de RAM, os SO de armazenamento e de computação e um disco HDD. Saem da Montadora e do Testador de Chips.':
        'A basic CPU, 16 GB of RAM, the storage and compute OS and an HDD. They come out of the Assembler and the Chip Tester.',
    'O SO de armazenamento guarda os itens mas **não dá núcleos**: o terminal e o autocrafting':
        'The storage OS keeps the items but **gives no cores**: the terminal and autocrafting',
    'precisam de pelo menos um servidor com o **SO de computação**.':
        'need at least one server with the **compute OS**.',
    'Só funciona com núcleos de computação na rede (um servidor com o SO de computação).':
        'It only works with compute cores on the network (a server with the compute OS).',
    'Cada carga estabiliza numa temperatura: mais CPUs aquecem mais, cada ventoinha baixa-a.':
        'Each load settles at its own temperature: more CPUs run hotter, each fan brings it down.',
    'Pagam em **esmeraldas**: procura minério de esmeralda nas **montanhas**.':
        'They pay in **emeralds**: look for emerald ore in the **mountains**.',
    'Leva papel, uma pena e um **saco de tinta** (lulas, em rios e oceanos).':
        'It takes paper, a feather and an **ink sac** (squid, in rivers and oceans).',
    'Um ciclo falhado é uma falha; um ciclo limpo apaga uma falha antiga.':
        'A failed cycle is a breach; a clean cycle wipes an old breach.',
    'A quota de GPU começa a **0 %**: sobe-a na consola para começar a minerar.':
        'The GPU share starts at **0 %**: raise it on the console to start mining.',
    'Uma falha de energia é uma falha de SLA. Quando o carvão acaba, o gerador pára e os clientes notam.':
        'A power outage is an SLA breach. When the coal runs out the generator stops and customers notice.',
    'O **Banco de Baterias** guarda 2 M FE e alimenta a rede quando os geradores não chegam:':
        'The **Battery Bank** stores 2 M FE and feeds the network when the generators fall short:',
    'com um datacenter pequeno, dá mais de 10 minutos de autonomia.':
        'a small datacenter gets over 10 minutes of runtime.',
    'Liga-o ao **controlador** com um **cabo de energia**: através dos geradores não chega.':
        'Connect it to the **controller** with a **power cable**: it does not reach it through the generators.',
    'Põe os **ímanes** num anel à volta da bobina, a **2 blocos do eixo** (encostados não geram); as **escovas de carbono** recolhem o FE.':
        'Put the **magnets** in a ring around the coil, **2 blocks from its axis** (touching it they generate nothing); the **carbon brushes** collect the FE.',
    'Uma roda de água dá ~16 FE/t: são precisas **~5 rodas** por gerador a carvão. Junta várias ou passa ao vapor.':
        'One water wheel gives ~16 FE/t: it takes **~5 wheels** per coal generator. Add more or move on to steam.',
    'O chiller gasta água: uma **fonte de água encostada** enche-o sozinha (2 baldes nas pontas de um buraco 3×1 fazem uma fonte infinita).':
        'The chiller uses water: a **water source next to it** fills it by itself (2 buckets at the ends of a 3×1 hole make an infinite source).',
    'Só carrega com o que sobra: precisa de mais geração do que a base gasta (um gerador a mais).':
        'It only charges with the surplus: it needs more generation than the base uses (one more generator).',
    'Sem energia, o terminal não abre: guarda algum combustível fora da rede para um apagão.':
        'Without power the terminal does not open: keep some fuel outside the network for an outage.',
    'O foguetão não se faz na mesa de crafting: monta-se na bancada (vê no JEI).':
        'The rocket is not made on a crafting table: it is assembled on the workbench (see JEI).',
}
