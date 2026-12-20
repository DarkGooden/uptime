# Playtest 6 do Uptime: até ao fim (modo simples)

20 de dezembro de 2026 · ClaudeBot via mcplay + /dcbot · Advanced Datacenter 0.10.0 → 0.10.1 (código-fonte) · CASUAL + SIMPLE · mundo novo

O objetivo era jogar o Uptime de raiz, em survival honesto, até ao objetivo final da 0.10.0. Esse objetivo é o **Exascale Mainframe** online, com 3 contratos Enterprise, durante 20 minutos seguidos sem falhas (as "cinco noves de um dia inteiro").

O registo minuto a minuto está em `progress-6.md`.

## 1. Resumo

**Cumprido.** Às 09:03 o Mainframe ficou com `reached=1`. A contagem chegou a 20:00/20:00 com 656/640 núcleos e 3/3 Enterprise, sem nenhuma falha (streak de 1248 s). Foram cerca de 6 horas reais, das 03:06 às 09:03.

| Etapa (capítulo) | Resultado |
|---|---|
| 1 · Garagem | ✔ 03:42 |
| 2 · Startup (faturação, contratos, autocrafting) | ✔ 04:37 |
| 3 · Fab (aço, forno de arco, silício, litografia DUV/EUV, chips) | ✔ 06:18 |
| Ad Astra (foguetão, petróleo, Lua) | ✔ 07:25 (com 2 crashes do bot, ver §3) |
| 4 · Hyperscaler (chiller, contenção, fitas, SAN, hipervisor, NOC, contratos) | ✔ 07:42 |
| 6 · Fim de jogo: Cinco Noves, Tesouraria, Hyperscaler (20 racks + 8 Extreme) | ✔ 08:33 |
| Mainframe (4 racks, 2 Extreme, 2 GPU Pro, netherite) | ✔ 08:36 feito, 09:00 online |
| **Cinco Noves a Sério** (20:00 seguidos) | **✔ 09:03** |

O bot é um FakePlayer: as quests e as conquistas não lhe chegam. Cada quest foi validada à mão, pelos itens na mochila ou pelo estado dos blocos. O fim foi validado pelo NBT do Mainframe.

## 2. Problemas do mod encontrados e corrigidos (0.10.1)

1. **Cabos não aceitavam FE de outros mods.** O Furnator do Powah enchia-se e não dava nada. Agora os cabos aceitam FE de fora (`cableAcceptsForeign`).
2. **As máquinas do Fab esvaziavam a rede.** O forno de arco gasta 120 FE/t e os contratos caíam: o Empresarial foi cancelado. Agora a carga de TI tem prioridade (`gridItPriority`).
3. **O montador fazia fotomáscaras em branco com os ingredientes da lente DUV**, por isso a lente era impossível. Agora uma receita só arranca sem itens estranhos, e ganha a mais completa.
4. **O fotorresiste e o fluido dielétrico tinham os mesmos ingredientes** e o reator fazia fluido. O fluido passa a 2 pó de carvão + 2 frascos (wiki corrigida nas duas línguas).
5. **O instalador do SO dizia "The rack is offline" num rack crítico.** Agora diz que está sobreaquecido e que tem de arrefecer abaixo de 70 °C (nova mensagem `os.overheated`).
6. Wiki: o forno de arco leva 22 carcaças, não 20.

## 3. Ferramentas de teste (bot e mcplay)

O bot foi corrigido sempre que impedia algo que um jogador faria:

- `break` recusa fluidos e blocos duros sem a ferramenta certa. Uma obsidiana perdeu-se antes desta correção.
- `goto` entra na água.
- Os chunks à volta do bot recebem ticks (as plantas crescem).
- O excedente dos crafts cai aos pés do bot.
- `useon` já não rebenta quando o item se gasta, e aceita qualquer entidade.
- **Veículos.** O FakePlayer recusava montar. Agora há `startRiding` por reflexão, `rideTick` sem pacotes (o AppleSkin rebentava, crash 1) e `isLocalPlayer`, para o servidor mover o foguetão.
- **`land <dim>`** faz a escolha do planeta. O pouso do Ad Astra teleportava o bot como um jogador real (crash 2).
- `jump` e `sneakon` (shift+clique, que abre o menu do foguetão).
- `store.js` corrigido.
- Novas ferramentas: `smelt.js`, `gather.js` (abre túnel até ao minério), `dig.js` (tapa a lava), `assemble.sh` e **`rackserver.js`**. Esta última monta um servidor pelos menus e instala o SO, com o modo `install` para reinstalar.

**Reposições por bug da ferramenta.** O foguetão foi reposto 3 vezes com `/summon`, no estado de antes do lançamento (3000 mB). Um veículo com um jogador grava-se com o jogador, e o bot não é gravado, por isso o foguetão perdia-se num crash ou reinício com o bot a bordo.

**Morte equivalente.** Na Lua fiquei preso: não levei plataforma, e sem carvão não havia aço para fazer outra. Usei `/dcbot reset`, o equivalente a morrer com keepInventory=false. Perdi o foguetão, o fato, o capacete, 2 baldes de combustível, as picaretas de diamante e a espada.

**Summons de mobs** (sem spawn natural perto do bot; regra do playtest):

- 13 blazes
- 19 squid
- 21 chickens
- 9 spiders: entravam no portal do Nether ao lado do sítio do summon, e por isso pareciam desaparecer
- 4 witches
- 4 slimes
- 15 sheep
- 3 skeletons
- 18 endermen

## 4. Dicas acrescentadas às quests

| Quest | Dica |
|---|---|
| Combustível (Ad Astra) | O petróleo está no oceano e o balde apanha água primeiro. Faz uma coluna ao lado e enche de cima |
| Fato Espacial | Enche o fato num Oxygen Loader, e veste também as calças e as botas |
| Descolagem | Cada viagem gasta 3000 mB. Leva uma plataforma e combustível para a volta |
| Redundância | O RAID5 pede 3 discos. Os discos novos num volume com dados ficam como hot spares, por isso monta outro array |
| Cinco Noves | Os contratos só contam núcleos Compute (hipervisores a 75%). 3 Enterprise + Mainframe = 640 núcleos |
| Hyperscaler | Os picos das montanhas têm muito carvão e o triturador duplica o minério. Os racks com CPUs Extreme precisam de chiller e imersão |

Já estavam nas quests deste ciclo: a placa-mãe na quest "Peças", as engrenagens do Create (≥30 RPM) e a fonte infinita do chiller.

## 5. Notas de equilíbrio

- **O carvão é o gargalo.** Alimenta os geradores (1 carvão a cada 80 s, 60 FE/t) e todas as fornalhas, porque não há fundição elétrica. Minei uns 650 carvões no total. Os picos (jagged_peaks) deram 256 em 4 recolhas. Sugestão para o futuro: uma fornalha elétrica no Fab, ou uma dica mais cedo para o Magmator ou para o vapor.
- **O fim pede 640 núcleos.** Fiz 11 servidores dual novos (6 Extreme, 13 Pro, 3 Basic) mais os 5 antigos, para um total de 656. Gastou ~110 placas, ~250 ferro e ~150 redstone. É um fim de jogo exigente mas justo, porque os chips do testador dão Extreme a ~19 % com qualidade 85.
- **Calor.** Um rack com 8 servidores dual (6 Extreme + 10 Pro) foi a 76 °C e ficou crítico sem arrefecimento. Com o chiller e um tanque de imersão estabilizou em 62 °C. Isto está bem, mas o jogador só percebe pela mensagem nova (§2.5).
- **Energia.** No fim havia 7 geradores e o Furnator: o controlador ficou nos 19K/200K a ~334 FE/t de TI, com pouca margem. O jogador vai precisar de energia melhor (Powah ou reatores) antes do fim.
- **Lista do terminal.** A resposta do `use` no terminal corta a lista de tipos guardados. Por isso o chiller e o tanque pareciam perdidos, mas estavam guardados. Isto é um limite da ferramenta, não do mod.
- A cana-de-açúcar é rara neste seed (-195 63 -206, -240 63 -261). O vidro faz-se de pedra → cascalho → areia no triturador.

## 6. Números

- O bot viajou ~66 600 blocos antes do reset da Lua e ~11 300 depois.
- Os contratos pagaram 462 esmeraldas até à Tesouraria.
- Infraestrutura final:
  - 3 racks com 16 servidores (5 antigos de 8 núcleos + 11 dual novos)
  - 2 storage arrays (RAID5)
  - 7 geradores a combustão + Furnator
  - chiller (4 67 29) e tanque de imersão (2 67 29)
  - Mainframe em 1 67 33
