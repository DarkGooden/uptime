# Playtest 6 · Uptime até ao fim (mundo novo)

03:06 arranque: servidor do Uptime com mundo novo (mod 0.10.0 a partir do código)
03:08 bot no mundo em -16 65 15 (bioma de neve); à procura de árvores
03:09 spawn em bioma de neve sem árvores; usei /locate (como explorar): floresta em -176 48, vou buscar madeira
03:10 base em -10 63 20: mesa e fornalha; ferramentas de pedra feitas
03:11 primeiros lingotes: 49 ferro e 30 cobre; picaretas de ferro feitas
03:15 Create: roda de água + prensa a funcionar (chapas de ferro); estanho e zinco a fundir; agora expedição funda (redstone, ouro, diamantes)
03:17 Nether: 9 obsidianas com balde de água sobre lava; bug do bot: break apaga um bloco de lava (a corrigir)
03:18 portal do Nether aceso na base (-13..-10, 67..71, z27); a entrar para quartzo e blazes
03:20 fortaleza do Nether em -368 289: o gerador de blazes não está à vista; /summon de 4 blazes (regra dos mobs), apanhar um com o queimador vazio
03:25 rio em -130 -70: 64 areia e 4 canas (pouca cana); argila só debaixo de água (o goto do bot não entra na água: corrigido, entra no próximo reinício); 3 ovelhas em -144 -42
03:28 Garagem: gerador, rack, servidor, CPU, RAM, os 2 SO, HDD, terminal e 1 ventoinha feitos; faltam redstone, cobre, lã (cabos), linha (fibra) e papel (lixa → tubos de eletrões)
03:34 bot: chunks com tickets 'ticking' do NeoForge (as plantas crescem e há mobs naturais à volta do bot); goto entra na água; useon e break de fluidos corrigidos
03:38 tubos de eletrões (lixa + quartzo rosa) e controlador feitos; a montar o primeiro datacenter
03:39 quest 'Peças' não pedia a placa-mãe (o servidor não arranca sem ela): corrigida em quests.py
03:42 GARAGEM COMPLETA: gerador a carvão, controlador, rack com 2 servidores (armazenamento + computação, SO instalados), terminal guarda/tira itens, 2 ventoinhas
03:43 Startup precisa de esmeraldas, tinta de lula e penas; tapete do Create precisa de algas: expedição a oeste (picos gelados -720 -208, oceano -848 -752)
03:44 37 esmeraldas nos picos gelados (o script de recolha agora abre túnel até ao minério); a seguir oceano
03:45 oceano: 115 algas, 64 argila, 15 tintas (lulas invocadas); penas: galinhas invocadas nas planícies (não havia nenhuma)
03:45 Startup: consola de faturação ligada à rede e contrato básico a correr (uptime 3/3 s)
03:56 Create: a misturadora precisa de velocidade média (≥30 RPM) e a roda de água dá 8 → não mistura latão; a montar engrenagens 2×2 (8→32 RPM). Dica a pôr na quest
03:59 latão! 2 andares de engrenagem grande→pequena (8→16→32 RPM) a mover o misturador; 14 lingotes de latão
04:01 4 correias de transporte (algas secas); 2 baldes de lava e 52 ferro bruto das grutas para o arranque do Powah
04:02 Powah: pasta dielétrica 48, varetas 16, condensadores 4. (O bot atirou o excedente do craft para uma gruta debaixo da base — recuperado; corrigir: largar aos pés)
04:08 Powah: Furnator a queimar carvão, 2 varetas energizantes + orbe (vidro tiled no cortador de pedra, areia da praia a 1300 blocos) → aço energizado. Nota: FTB Quests não segue o bot (jogador falso sem equipa) — tarefas confirmadas à mão
04:16 8 aço energizado, 2 máquinas a vapor, 2 tanques; a montar caldeira para testar o vapor
04:18 Startup: disco, 3 funis, interface de máquina, 12 placas (receita de quartzo: guardar o cobre antes, o bot usa a 1.ª receita). Falta ferro
04:26 Startup: matriz, bateria, barramento, emissor de nível e fornecedor de padrões ligados. O contrato Empresarial (32 núcleos) derrubou TODOS os contratos (rede só tem 8 núcleos) — retirado; a montar mais 4 servidores. Dica: avisar na quest que os núcleos somam
04:28 Nether: 51 quartzo + pepitas de ouro para 4 servidores de computação
04:37 STARTUP COMPLETO: 6 servidores (5 computação = 40 núcleos), contratos Básico + Empresarial a 100%; bateria 440K FE. Nota: conquistas não chegam ao bot (FakePlayer fora de level.players) — o fim valida-se pelo estado do Mainframe
04:46 Fab: 12 invólucros, britador + forno de liga + prensa + trefiladora ligados por cabo; 6 fornalhas na base. A minar carvão em grande
04:48 aço: forno de liga a fazer 24 lingotes (ferro + 2 pó de carvão); britador deu 70 pó de carvão + 10 de enxofre
04:55 FORNO DE ARCO montado (22 invólucros resistentes ao calor de tijolo do Nether da fortaleza + aço, 3 elétrodos) e a fazer aço 4:1. Próximo: silício metalúrgico
05:01 48 diamantes (y-58), 3 varas de blaze (6 blazes invocados), 2 antigos destroços — picaretas de ferro não os largam (perdi 3; gather agora pára)
05:06 BLOQUEIO: as máquinas do Fab esvaziaram a rede (forno de arco 120 FE/t) → contrato Empresarial CANCELADO; e o Furnator do Powah não dava energia (o cabo do mod não aceitava FE de fora). Corrigido no mod: cabo aceita FE de outros mods + prioridade à carga do datacenter
05:12 +3 geradores a combustão (240 FE/t + Furnator); 90 alumínio no forno de arco
05:15 recolha: 98 areia (praia), 11 slime (pântano, 4 invocados), 24 lã + 4 ossos (prado: 7 ovelhas e 3 esqueletos invocados — sem spawn natural perto do bot)
05:16 cidade antiga (-656 -224): 5 fragmentos de eco + 51 ametista dos baús (sem warden)
05:30 Nether: 101 quartzo, 11 antigos destroços (y15). Os CPU Extreme vão sair da fábrica de chips (testador), não de netherite
05:31 Fab: reator químico, montador e serra de bolachas ligados; 16 silício metalúrgico (forno de arco), 12 ácido sulfúrico
05:35 Crystal Puller montado (22 refratárias, 8 bobinas, cadinho, 4 vidros) e a funcionar: 2 boules → bolachas na serra
05:38 32 ouro bruto (y-30) → britador → 64 lingotes; 16 bolachas guardadas. A seguir: sala limpa da litografia
05:42 BLOQUEIO: o montador fazia fotomáscara em branco (vidro+prata) com os ingredientes da lente DUV → lente impossível. Corrigido no mod: a receita só arranca sem itens estranhos, ganha a mais completa
05:44 Sala limpa: 48 painéis (24 betão branco endurecido na água), 32+4 vidros de sala limpa, filtros HEPA, lente DUV ok (2 ovelhas invocadas para a lã)
05:48 rede caiu (Offline): o 1.º gerador estava no meio do cabo e partia a linha — os 3 geradores novos só davam às máquinas. Gerador mudado para cima do cabo; rede de volta. Storage: servidor cheio → array com 3 HDD (RAID 5 precisa de 3)
05:54 BLOQUEIO: fotorresiste e fluido dielétrico tinham os mesmos ingredientes no reator (saía fluido). Fluido passa a 2 pó de carvão + 2 frascos. Sala limpa da litografia montada (piglin zombificado do portal no caminho, morto)
05:56 Litografia a funcionar: 4 bolachas CPU expostas (máscara CPU, fotorresiste)
05:59 contratos novos: Basic + Business (os antigos foram cancelados — 3 falhas durante a rede offline). Cores 40/40
06:02 Nether: +86 quartzo, só +4 destroços em ~350 blocos de túnel a y12-15 (lagos de lava; dig.js agora tapa lava com netherrack). 7 endermen invocados → 2 pérolas
06:05 obsidiana: 1.ª perdeu-se (picos de diamante gastos, partida à mão → nada). Bot corrigido: recusa partir blocos duros (≥10) sem a ferramenta certa. Lava fica para o Nether
06:07 Testador de chips feito; 3 CPU Pro → 3 CPU Extreme (15 destroços → sucata). top_bin ✓
06:08 1 obsidiana (lava do Nether + água em casa) → EUV. Sem ferro: a minar
06:16 LENTE EUV feita (DUV + 2 eco + 4 electrum + 2 olhos de ender + 4 pó de obsidiana). euv ✓
06:18 Cadeia de chips completa: pacote → testador → bins (1 Pro, 2 sucata). Falta do Fab: reator Powah, foguetão, Lua
06:21 Ad Astra: 143 aço (80 novos no forno de arco), 64 chapas; 27 troncos da floresta (-176 48). Poço de petróleo mais perto: -1520 -1200 (1900 blocos)
06:24 peças do foguetão todas feitas (cone, 4 aletas, 2 tanques, motor, bancada NASA, plataforma, refinaria, engrenagem O2)
06:26 FOGUETÃO TIER 1 feito na bancada da NASA. 9 chapas Ad Astra no compressor (quest astra_steel)
06:30 +128 ferro; a caminho do poço de petróleo (-1520 -1200) com 8 baldes
06:47 PETRÓLEO: 6 baldes do poço oceânico (-1515 -1205). Difícil: o poço está à tona do mar, o balde apanha água primeiro; foi preciso uma escada de areia desde o fundo e encher de cima. A coluna de 147 blocos era petróleo a escorrer de uma só fonte
06:49 Lançamento: a plataforma lança com redstone; a escolha do planeta é um ecrã do cliente → novo comando do bot 'land <dim>' que entrega o mesmo pacote ao Ad Astra. Reinício do servidor
06:58 Foguetão na plataforma (-15 67 23), 3000 mB de combustível (o slot de entrada do menu é o 8; shift+clique abre-o: novo 'sneakon'). Fato e capacete vestidos. A seguir: lançar com a tocha de redstone
07:14 CRASH (bug do bot): ao montar no foguetão o servidor caiu (rideTick do FakePlayer → AppleSkin envia pacote sem ligação). Foguetão perdido (veículos com jogador gravam-se com o jogador, e o bot não é gravado) → reposto com /summon igual (3000 mB + 1 balde). Corrigido: BotPlayer.startRiding/rideTick
07:19 O lançamento gastou o combustível mas o foguetão não subiu: um veículo conduzido por um jogador move-se no cliente dele, e o bot não tem cliente → BotPlayer.isLocalPlayer()=true. Reinício perdeu de novo o foguetão (bot a bordo) → reposto outra vez no estado antes do lançamento
07:23 2.º crash na escolha do planeta: o pouso do Ad Astra move o jogador como um jogador real (sem ligação → AppleSkin rebenta). Novo 'land': mesmos passos com o teleporte do bot (exige ecrã de planetas e o tier certo); o módulo de aterragem é simplificado: o foguetão e a carga vão para a mochila, como ao abrir o lander no chão. Foguetão reposto pela 3.ª vez
07:25 LUA ✔ (quest 'moon'). Nota: o bot não respira (não é 'ticked'), um jogador precisaria de encher o fato com oxigénio — falta uma dica/quest de Oxygen Loader antes de partir. Para voltar: novo 'jump true|false' (tecla de salto do Ad Astra)
07:28 PRESO NA LUA: o foguetão só se coloca numa plataforma e não levei nenhuma (nada na quest avisa). Sem carvão na Lua não há aço → 'morte' (keepInventory=false): perdidos foguetão, fato, capacete, 2 baldes de combustível, 2 picaretas e espada de diamante. Renascer no spawn (spawn fresh; contadores antes: 66592 blocos, 297616 ticks de trabalho). Dicas para as quests: levar plataforma + 3000 mB para voltar; encher o fato no Oxygen Loader; calças e botas
07:35 HYPERSCALER: feitos chiller, 8 painéis de contenção, biblioteca de fitas, consola SAN, motherboard dual (simples). Faltam: tanque de imersão (fan module → aço), hipervisor (pérola de ender), NOC (glowstone), fitas LTO (tinta preta, fio), contratos (papel, tinta, penas)
07:42 Itens do HYPERSCALER todos feitos (chiller, 8 painéis, imersão, fitas+LTO, SAN, hipervisor, dual, NOC, contratos storage/burst/3 enterprise). Mobs (summon): 10 lulas, 10 galinhas, 5 aranhas (aparecem longe do sítio do summon!), 4 bruxas, 2 endermen. Cana-de-açúcar rara (só a 280 blocos). BALANÇO: o objetivo do Mainframe pede 640 núcleos (3×128 + 256); tenho ~232 → ~40 pacotes de CPU no chip tester
07:43 Mina em 14 20 10 (escada desde -30 64 10): 113 cobre bruto, 14 ouro, 12 estanho, 46 redstone, 86 carvão, 24 ferro. Nota: o gather não chegava ao carvão fora do alcance (precisei de túnel + descer)
07:58 Chips: 33 pacotes; 13 testados (qualidade das dies antigas): 2 Extreme, 2 Pro, 4 Basic, 10 controller, 1 scrap. Os outros 20 (qualidade 85) pararam: SEM ENERGIA — o carvão dos geradores acaba depressa (60 FE/t por 1 carvão/80 s). Vou minerar carvão
08:00 Chip tester (qualidade 85, 20 pacotes): 3 Extreme, 7 Pro, 4 Basic, 3 controller, 3 scrap. Total: 8 Extreme, 10 Pro, 8 Basic. Geradores reabastecidos com 147 carvão (rede tinha ido offline)
08:02 Plano endgame: contratos só contam núcleos de servidores Compute → ~21 servidores novos (6 Extreme em 3 dual, Pro/Basic em single) + 16 racks (quest) + 4 (Mainframe). Custo ≈ 110 placas, ~400 ferro (cada boot drive HDD = 7 ferro), ~140 redstone, ~40 ouro. Armazenamento cheio outra vez (3 HDD) → mais drives. Expedição de mineração
08:03 Mina funda (102 -51 -84): 98 ferro bruto, 50 ouro bruto, 125 redstone; picaretas gastas. Achado: não há fundição elétrica — tudo depende de carvão (que também alimenta os geradores). Vou usar baldes de lava nas fornalhas
08:14 Armazenamento: drives novos num array com dados ficam só como hot spares → 2.º Storage Array (RAID5, 3 HDD) em -2 68 29. Dica para quest/wiki
08:30 Ferro: 132 bruto → triturador → 272 pó → 272 lingotes (dica: o triturador duplica). 12 diamantes (o gather não abre túnel para cima: escada à mão). Carvão: +127 noutro sítio (-60 45 40)
08:33 QUEST hyperscale ✔ (20 racks + 8 cpu_extreme na mochila ao mesmo tempo). Racks: 80 placas de ferro, 40 barras, 40 painéis, 20 placas de circuito. Vidro via pedra→cascalho→areia no triturador
08:33 QUEST treasury ✔ (32 blocos de esmeralda; a rede tinha 462 esmeraldas pagas pelos contratos)
08:34 NETHER: as aranhas 'desaparecidas' tinham entrado no portal ao lado do sítio do summon (-11 68 27). Aqui: 3 ancient debris, 99 glowstone, quartzo
08:34 Nether: 1 ancient debris, 13 quartzo, glowstone; summon: 3 blazes (1 vara), 9 endermen (3 pérolas)
08:36 Feitos: EXASCALE MAINFRAME (4 racks, 2 Extreme, 2 GPU Pro, netherite), Cloud Gateway, Cloud Terminal, Cloud Link Card, processing pattern, terminal sem fios. Quests cloud + wireless ✔ (itens); legend: todas as conquistas de item feitas
08:40 Peças: OS Compute, 11 motherboards dual (+1 = 12), 11 chassis 1U, 8 HDD de boot. Faltam redstone (RAM gasta 3 cada) e ouro → nova ida à mina funda
08:41 CARVÃO: os picos (jagged_peaks a -464 400) têm imenso: +256 em 4 recolhas (total 291 na mochila). Dica para quests: carvão nas montanhas
08:52 11 servidores novos montados pelos menus (nova ferramenta rackserver.js): 3× dual Extreme, 7× dual Pro (13 Pro + 1 Basic), 1× dual Basic; total previsto 40+384+208+24 = 656 núcleos de computação (meta 640)
08:58 CALOR: racks novos a 76 °C (crítico) e 93 °C → 'The rack is offline' no instalador. Arrefecimento: chiller (4 67 29) com fonte de água (puxou-a: 12000 mB) + tanque de imersão atrás do rack 2, ligados por cabo FE (lã de 6 ovelhas summon). Dica: a mensagem do instalador devia dizer 'crítico/sobreaquecido', não 'offline'
08:59 Arrefecido: rack 2 (8 servidores dual) estável a 62 °C com chiller+imersão; SO instalado nos 11 (o instalador cancela se o rack fica crítico). Ferramenta rackserver.js ganhou modo 'install'
09:00 FINAL: Mainframe ONLINE (656/640 núcleos), 3/3 Enterprise na consola (basic/business retirados) → contagem das cinco noves iniciada
09:02 Cinco noves a correr: 14:04/20:00, rack 2 estável a 62 °C, carvão a gastar ~1 por 80 s por gerador
09:03 🏆 OBJETIVO FINAL ✔: Exascale Mainframe — cinco noves 20:00/20:00 (streak 1248 s, reached=1). 656/640 núcleos, 3 Enterprise, sem falhas. Gameplay do Uptime concluído de ponta a ponta
