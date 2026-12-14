# Playtest 2 do Uptime (modo simples)

14 de dezembro de 2026 · ClaudeBot via mcplay + /dcbot · Advanced Datacenter (código-fonte) · CASUAL + SIMPLE

Continuação do mundo e do bot do playtest 1 (`start` com o pack `uptime`, sem `fresh`). O log do KubeJS diz `0/4 early recipes added`, como o brief pede.

## 1. Resumo

- **Até onde cheguei:** capítulo 1 e capítulo 2 completos (marcos 1 a 9). Do capítulo 4 fiz chiller, SAN (com LUNs mapeados), NOC, biblioteca de fitas e um computador do CC:Tweaked. No capítulo 5 montei uma bobina do Create New Age, que deu 0 FE. Os capítulos 3 e 6 e a parte do Uptime Advanced ficaram por fazer.
- **Esforço:** o bot percorreu 2841 → 24 065 blocos (~21 200; cerca de 5000 são falsos, de um ciclo do meu script de mineração, ver secção 7) e fez 17 604 → 46 755 work ticks (~29 000, cerca de 24 min de escavação de um jogador). O gametime foi de ≈45 000 a 402 748 (~5 h de jogo, quase tudo em `/tick sprint`).
- **Os 3 maiores bloqueios:**
  1. **A energia a carvão não chega e uma falha nunca se perdoa.** Dois geradores a combustão gastam ~55 carvões por hora real com 40 núcleos. Quando o carvão acaba (fui ao Nether), o ciclo falha o SLA, as falhas nunca baixam e o contrato Basic foi **cancelado** à 3.ª falha. O caminho para sair do carvão (cap. 5) é caro: a bobina do Create New Age deu 0 FE, e no máximo uma roda de água daria ~7,5 FE/t.
  2. **Itens de mobs são impossíveis neste servidor** (spawn-monsters=false, e o FakePlayer não faz nascer mobs): ender pearl (OS hypervisor, EUV), slime ball (photoresist), echo shard (EUV), saco de tinta (todos os contratos e a fita LTO). Para os sacos de tinta usei `/summon minecraft:squid` uma vez.
  3. **O terminal não funciona só com o servidor de storage.** O SO de storage dá 0 núcleos e o terminal pede computação, mas a quest "parts" só pede o `os_storage` e a mensagem "No booted servers: add a CPU and RAM" engana, porque o servidor tem CPU e RAM.

## 2. Percurso

"Viagem" e "work" são o aumento do contador do bot desde o início do playtest 2 (2841 blocos, 17 604 work ticks). O gametime só foi medido a partir do marco 5.

| Marco | O que foi preciso | Viagem | Work | Gametime |
|---|---|---|---|---|
| 1 Fibra com cobre | 6 vidraças + 2 cobre + linha → 4 fibras. A linha veio de lã moída na millstone do Create (o bot não pode matar aranhas). Controller 6 70 4 → fibra → rack 8 70 5 | +1714 | +3112 | <61 k |
| 2 Cabo de energia com lã | Tesoura numa ovelha (ação nova `useon`), 6 lã + 3 cobre → 12 cabos | +134 | 0 | <61 k |
| 3 Disco e terminal | HDD no servidor 1, terminal na fibra. Só funcionou depois de montar um 2.º servidor de computação (CPU de ametista, RAM, MB, `os_compute`) e carregar em "Instalar" | +2349 | +4272 | <61 k |
| 4 Arrefecimento | 2 ventoinhas atrás do rack. O rack nunca passou de 20,0 °C, nem com 40 núcleos e 1 GPU (secção 4) | ~0 | 0 | <61 k |
| 5 Faturação + Basic | Esmeraldas (cherry grove a ~250 blocos, encontrada com `/locate`), penas de galinhas, saco de tinta (`/summon squid`), papel de cana. Paga 6 por ciclo de 1200 s | +6708 | +6323 | 61 173 |
| 6 Storage Array, buses, Stock Keeper | Array RAID1 com 2 HDD, import bus e export bus com baús, Stock Keeper com 16 fios de cobre | +14 844* | +13 835 | ~230 k |
| 7 Autocrafting | Processing Pattern (cobre → 2 fios) num Pattern Provider virado para uma Wiremill; `/datacenter craft 6 70 4 datacenter:copper_wire 8` | (no 6) | (no 6) | ~230 k |
| 8 Cripto | Servidor 2U com GPU básica, consola cripto, `/datacenter crypto 9 70 3 share 100`, depois `withdraw 3` | +15 206* | +15 288 | 309 999 |
| 9 Business | 2 CPUs Pro (4 diamantes + 4 ouro + CPU básico cada) em 2 servidores 1U: 40 núcleos no total. Cana a 140 blocos para o papel | +18 801* | +19 988 | 329 229 |
| Cap. 4 (parcial) | Nether (quartzo, glowstone), vidro, madeira; SAN + NOC + biblioteca de fitas + computador do CC; chiller com 3 baldes | +19 817* | +24 395 | 354 946 |
| Cap. 5 (tentado) | Bobina + 4 ímanes de redstone + escovas de carbono na roda de água, com 12 cabos até à rede | +21 224* | +29 151 | 360 847 |

\* Inclui ~5000 blocos falsos de um ciclo do `vein.js` (secção 7).

**Comandos que contam como "carregar no botão"** (ecrãs que o bot não consegue clicar):

- `/datacenter craft 6 70 4 datacenter:copper_wire 8`: marco 7.
- `/datacenter craft 6 70 4 minecraft:stone ...`: teste na fornalha, ficou parado (secção 3).
- `/datacenter craft 6 70 4 minecraft:emerald_block`, logo seguido de `/datacenter cancel 6 70 4`: as esmeraldas na rede passaram de 30 para 27 e há 1 `emerald_block` no terminal, por isso a receita correu uma vez antes do cancel. Não houve perda.
- `/datacenter crypto 9 70 3 share 100`, depois `withdraw 3`: marco 8.

**Outros comandos e erros meus (transparência):**

- `/locate biome` / `/locate` serviram de "mapa" para achar a cherry grove (esmeraldas) e um rio.
- `/summon minecraft:squid` uma vez em 16 72 12, porque o bot não faz nascer mobs. O bot matou-a e ficou com 2 sacos de tinta.
- **Erro meu:** um `/fill ... minecraft:air replace minecraft:furnace` acidental apagou uma das fornalhas da base. O bot fez outra com 8 pedras (5 70 7). Não sei o que estava lá dentro.
- O resto do `cmd` foi só inspeção (`/data get`, `/time query`) e `/tick sprint`.

## 3. Bloqueios e problemas

### Pack (receitas, quests, config, equilíbrio)

| Gravidade | Problema | Sugestão |
|---|---|---|
| Alta | **Energia a carvão contra SLA.** 1 gerador = 60 FE/t. A rede com 2 servidores básicos já gasta ~57 FE/t de média (45 carvões/h); com 40 núcleos + GPU gasta ~121 FE/t (2 geradores no limite, ~110 carvões/h). Uma ida de 10 min ao Nether chega para os geradores pararem. | Bateria cedo (o `battery_bank` pede 4 estanho + 3 blocos de redstone + casing, mas nenhuma quest a mostra no cap. 1-2), ou um gerador maior, ou um aviso de "combustível baixo" |
| Alta | **Itens de mobs com spawn-monsters=false:** ender pearl (`os_hypervisor`, `euv_lens` pela ender eye), slime ball (`photoresist`), echo shard (`euv_lens`). O saco de tinta (lula) entra em **todos** os contratos e na `lto_tape`. | Receitas alternativas sem mobs (`os_hypervisor` pela via do assembler também pede ender pearl), ou confirmar que o pack real tem monstros |
| Alta | **A quest "parts" só pede `os_storage`**, mas o terminal precisa de núcleos de computação. O texto da quest do terminal ("mostra tudo…") não fala nisso. | Pedir `os_compute` na quest, ou dar núcleos ao SO de storage |
| Média | **O Create New Age como energia do cap. 5.** Com `suToEnergy = 0.0293`, uma roda de água (256 SU) dá no máximo ~7,5 FE/t, e são precisos ~16 rodas para 120 FE/t. Na prática, bobina + 4 ímanes de redstone + escovas deram `lastOutput: 0`, com stress 224/256 SU. Ao ligar a bobina, a rede da roda ficou sobrecarregada (288/256) com a prensa e a millstone. | Subir o `suToEnergy` ou explicar na quest os ímanes, as escovas e o SU necessário |
| Média | **Papel e cana escassos:** 2 de papel por contrato; a cana aparecia em 2-4 por mancha, a 140-200 blocos do spawn. | Aceitar outra fonte de papel, ou usar 1 papel por contrato |
| Média | **As esmeraldas só existem em biomas de montanha** (13 minérios numa cherry grove a ~250 blocos). O Basic pede 2 e o Business 2. | Aceitável, mas pôr na quest onde procurar |
| Média | **O chiller gasta 80 FE/t e evapora 0,25 mB/t** mesmo com o rack a 20 °C: esvaziou 1 balde em ~4000 ticks sem nada para arrefecer. | Parar quando nenhum rack em alcance está acima da temperatura ambiente |
| Baixa | **`ad_astra:tier_1_rocket` não tem receita** no índice de receitas (é feito na NASA workbench), mas a quest pede-o. | Confirmar que a workbench aparece no JEI e na quest |
| Baixa | **O `cleanroom_casing`, o `hepa_filter`, o `heatsink` e o `fan_module` precisam de alumínio** (bauxite no forno de arco, que pede aço e elétrodos de grafite). O cap. 3 é longo, como esperado. | Info |
| Info | **Pattern numa fornalha vanilla nunca despacha:** o Pattern Provider usa a face lateral da fornalha, onde só entra combustível. | Usar a face de cima para os blocos vanilla, ou avisar no ecrã |

### Mod (Advanced Datacenter)

| Gravidade | Problema | Sugestão |
|---|---|---|
| Alta | **As falhas de SLA nunca diminuem.** Basic: falhas 2 → 3 por causa de um apagão de carvão, seguido de `cancelled: 1b`. O ciclo seguinte tinha começado já com 82 % de uptime (493/597 s), por isso falhou o SLA de 95 % mesmo com a energia reposta. Business: uma falha ao entrar (o apagão apanhou o 1.º ciclo) e outra no ciclo seguinte (94,1 % de 99 %). JSON: `{billed: 69L, last: 913, breaches: 3, cancelled: 1b}` | As falhas recuperarem com ciclos limpos, ou um apagão contar uma só falha |
| Média | **O rack não aquece com carga real.** Com 1 CPU básico, 2 Pro, 3 RAM, 4 HDD e 1 GPU, o rack ficou sempre a 20,0 °C (`passiveCooling 0.06` contra ~0,05 °C/tick de calor). O marco 4 ("um rack que não passe de morno sob carga") é trivial. | Baixar o arrefecimento passivo, ou subir o `cpuHeat` dos Pro |
| Média | **O Stock Keeper pede tudo de uma vez:** com cobre para 6 fios e um alvo de 24, não pede nada nem avisa. | Pedir o que der, ou mostrar "falta X" |
| Média | **Mensagem errada no terminal sem computação:** "No booted servers: add a CPU and RAM to a server", quando há um servidor com CPU e RAM mas com SO de storage. | "Nenhum servidor de computação: instala um OS Compute" |
| Baixa | **O output do pattern é um slot fantasma que pede o item na mão** (sem JEI). Para o primeiro fio de cobre tive de fazer um à mão. | Normal com JEI; sem JEI, aceitar um id escrito |
| Baixa | **O terminal diz "offline" logo depois de colocado** (ligação à rede ainda por fazer); à segunda tentativa funciona. | Info |
| Info | **A biblioteca de fitas aparece no SAN com capacidade 0/0** enquanto não tem fitas (`lto_tape` pede saco de tinta para o corante preto). | Info |
| Info | **O mapeamento SAN funciona:** "producao" = servidor + array (16 384), com 4 hosts (terminal, import, export, crafting). Com `requireMapping=false` não muda nada no SIMPLE. | — |

## 4. Equilíbrio

| Medida | Playtest 2 (bot) | `playtest.js` (simulado) |
|---|---|---|
| Basic por hora real (3 ciclos de 1200 s) | 18 esmeraldas/h limpo (+15 numa hora com 1 apagão; +12 na 1.ª hora com carvão a acabar) | 18/h, 0 falhas |
| Business por hora | 24 por ciclo limpo = **72/h**; com falhas paga 12 (penalização 0,5) | — |
| DataCoin | **3,654 DC/h** com 1 GPU básica a 100 %; preço 2,000 → 1,825 depois de vender | 3,60 DC/h |
| Energia, fase 1 (1 servidor de storage + 1 de computação) | ~57 FE/t de média contra 60 FE/t de 1 gerador | — |
| Energia, fase 2 (2U + GPU a minerar) | ~72 FE/t (55 carvões/h em 2 geradores) | — |
| Energia, fase 3 (40 núcleos, Business + Basic, chiller) | ~121 FE/t = os 2 geradores no máximo; o chiller junta 80 FE/t quando tem água | — |
| Calor do rack (1 básico + 2 Pro + GPU, 2 ventoinhas) | 20,0 °C sempre | 8 Pro sem ventoinhas: 71-100 °C (CRITICAL); com 3 ou 5 ventoinhas: 20,0 °C |
| Armazenamento de energia | O controller guarda 200 000 FE ≈ 1650 ticks (82 s) a 121 FE/t | — |

O custo em carvão é o centro do equilíbrio no início. 1 carvão = 96 000 FE (1600 ticks a 60 FE/t). Um Business limpo paga 72 esmeraldas/h e gasta ~110 carvões/h. Para manter isso, o bot gastou cerca de 1/3 do tempo de jogo a minerar carvão.

A simulação confirma o que o bot mediu: 18/h no Basic e ~3,6 DC/h por GPU. A simulação mostra também que o calor só aparece com o rack cheio (8 Pro) e **sem** ventoinhas, oscilando entre 71 e 100 °C. Com 3 ventoinhas fica logo nos 20 °C, por isso não há meio-termo, e o chiller e a contenção (cap. 4) não têm uso real no SIMPLE com esta config. A simulação não paga energia e por isso não vê o problema do carvão.

Resultado do `../test_boot.sh uptime --playtest`:

```
PLAYTEST setup: 51 commands, 0 blocks missing
PLAYTEST 60 min: full rack, no fans 97.6C CRITICAL cpus=8 | 3 fans 20.0C cpus=8 | 5 fans 20.0C cpus=8 | GPU rack 20.0C cpus=1 | contract rack 20.0C cpus=2, up 10/10 s, billed 18, owed 0
PLAYTEST result: 1 basic GPU mined 3.60 DC in 1 h
PLAYTEST result: Basic contract billed 18 currency in 1 h (breaches 0, 10 s into the current cycle)
PLAYTEST result: same contract without SAN mapping: billed 18, owed 0
(QUESTS OK: 55 loaded as generated; QUEST ITEMS OK; [Uptime] 0/4 early recipes added)
```

## 5. Quests

| Quest | Possível? | Comentário |
|---|---|---|
| Garagem: fibra, cabo de energia, controller | Sim | As receitas novas resolvem. A quest do controller fala das boards de cobre com metade do rendimento, e está correto |
| Garagem: "parts" e terminal | Sim, mas engana | Pede só `os_storage`; o terminal precisa de computação (ver secção 3) |
| Garagem: cooling | Sim, trivial | O rack não aquece |
| Startup: billing, contracts | Sim | Pede saco de tinta (lula). Impossível sem mobs, e no mundo real requer oceano/rio. O texto não diz onde há esmeraldas |
| Startup: storage, buses, stock keeper, autocrafting | Sim | O advancement `just_in_time` desbloqueia ao ter o Stock Keeper |
| Startup: crypto | Sim | O texto não diz que a quota começa a 0 % (é preciso subir o "share") |
| Chip fab (cap. 3) | Não testado | Possível com aço, alumínio e prata. A EUV e o `photoresist` são impossíveis sem mobs (echo shard, ender eye, slime) |
| Hyperscaler: chiller, aisles, tape, SAN, NOC | Sim | Painéis de contenção: vidro + ferro, fácil. A fita LTO pede corante preto (tinta) |
| Hyperscaler: imersão | Possível depois do cap. 3 | Pede aço, `heatsink` e `fan_module` (alumínio, assembler) |
| Hyperscaler: hypervisor | **Impossível sem endermen** | Ender pearl nas duas receitas |
| Hyperscaler: computers (CC:Tweaked) | Feito parcialmente | O mod não tem periférico CC próprio; a quest refere o Advanced Peripherals. O bot não escreve programas Lua |
| Hyperscaler: contratos Storage/Burst/Enterprise | Possível | Mais tinta, penas, papel, e para o Enterprise um bloco de esmeralda |
| Energia: wheel → coil → steam | Sim, mas engana | A bobina deu 0 FE com ímanes de redstone; o texto não fala dos ímanes nem das escovas |
| Energia: Powah | Possível | A pasta dielétrica pede lava ou blaze powder; o solar básico dá 60 FE/t |
| Espaço | Não testado | O foguete Tier 1 não aparece nas receitas |

## 6. Receitas novas do playtest 1

| Receita | Resolveu? | Nota |
|---|---|---|
| Fibra com cobre (vidraça + cobre + linha) | Sim | A linha é o novo gargalo: aranhas (de noite) ou lã na millstone do Create. Sem monstros, só a millstone |
| Cabo de energia com lã | Sim | 6 lã → 12 cabos, ovelhas perto do spawn |
| Board de cobre | Sim | Com metade do rendimento, mas evita o Nether no início |
| CPU de ametista | Sim | Um geodo (5 clusters → 20 fragmentos) chega para 5 CPUs |

O arranque (cap. 1) ficou muito mais curto do que no playtest 1. O gargalo mudou para o carvão e para os itens de animais dos contratos.

## 7. Bot e MCP

Correções feitas ao bot (permitidas pelo brief, porque impediam ações que um jogador consegue fazer):

1. **`mobs`, `attack`, `useon`:** o bot não via nem atacava mobs. O `attack` aplica o dano da arma (o FakePlayer não faz tick dos atributos) e o `useon` usa um item num mob (tesoura numa ovelha).
2. **`take`/`store` num terminal aberto**, e o `menu` do terminal mostra `stored` e o `warning` que o jogador leria. Para isso há 2 acessores dev em `TerminalMenu` (`botContents`, `botProblem`).
3. **`pickup` com raio de 3,5 blocos:** os itens de um craft com o inventário cheio saltam ~3 blocos.
4. **`place ... <direção>` clica a face desse lado:** os buses e o Pattern Provider ficavam virados ao contrário.
5. **`san action x y z slot value [text]`:** o ecrã SAN só funciona com pacotes. Há um acessor `SanMenu.botState()`, e o `menu` lista os LUNs, os dispositivos e os hosts.
6. A ajuda do mcplay (`server.js`) foi atualizada para todas as ações novas.

O que ainda falta ao bot:

- **`use` com balde mira mal:** a água foi despejada à altura dos olhos do bot e perdi a fonte (plantação de cana abandonada).
- **`craft` diz `made` quando o item cai no chão** com o inventário cheio, e às vezes o `pickup` não o apanha logo (pepitas de ferro).
- **Não há forma de escrever programas no CC:Tweaked.**
- **O FakePlayer não faz nascer mobs.** Sem lulas, endermen, slimes ou aranhas, há receitas impossíveis.
- **Os chunks só carregam à volta do bot,** por isso os fornos e os geradores param quando ele sai. É realista, mas obriga a jogar "parado" durante o sprint.

Nos meus scripts:

- O `vein.js` ficou preso a oscilar e inflacionou o `travelled` em ~5000. Acrescentei uma guarda contra isso.
- O `vein.js` protegia o minério de estanho como bloco da base; corrigido.

## 8. Uptime Advanced

Não joguei. O Uptime não chegou ao fim (o cap. 3 ficou por testar, e os caps. 4-6 só em parte).
