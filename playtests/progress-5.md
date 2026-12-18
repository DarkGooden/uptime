03:32 arranque: a ligar o servidor com o mundo do playtest 4
03:34 base: apagão (controlador 40 FE, banco 0, rack 20,0 °C, chiller 2662 mB); a minerar carvão
03:35 carvão: 20 minerados; a voltar à base
03:37 energia: 3 carvões em cada gerador; controlador sobe até 19 985 FE (10 %) e fica; banco a 0 — com o chiller a trabalhar não sobra energia (120 FE/t contra ~160)
03:38 energia: 2 geradores não chegam para a carga (banco continua a 0); fiz um 3.º gerador (6 70 7) e pus mais carvão
03:38 banco: com 3 geradores carrega (0 → 7 340 FE em 20 s) com o controlador nos 20 000 FE (10 %) → passa
03:38 chiller: rack sob carga aquece ~0,11 °C/tick, por isso o chiller trabalha sempre (active=true em 4 leituras, rack nos 20,0 °C) → estável
03:39 banco: 46 415 FE após +1200 ticks (~32 FE/t de excedente), controlador fixo nos 20 000 FE; chiller a 1521 mB → vou fazer a fonte infinita junto ao chiller
03:40 água: 2 baldes do rio; o bot despeja-os com place (passa); buraco 3×1 debaixo do chiller → o do meio virou fonte e o chiller enche sozinho (1366 → 13 234 mB em ~10 s) → dica da quest certa
03:40 apagão: a deixar o carvão acabar para ver o banco a segurar o controlador
03:40 apagão: com sprint de 6000 ticks passei o momento; tudo a 0 (banco 0, controlador 30 FE). Repito com 1 carvão por gerador e leituras a cada 600 ticks
03:40 banco: com carvão, controlador fixo nos 20 000 FE e banco 4 645 → 22 220 FE (+600 ticks); o carvão acabou e em <400 ticks o banco deu os 22 k FE (controlador + chiller a ~160 FE/t) e o controlador desceu para 10 050 → o banco segura a rede, mas só ~140 ticks
03:41 No Break: controlador a 0 FE → terminal diz 'not connected to an online network' e não abre → aviso da quest certo
03:41 banco: a minerar mais carvão para medir a descarga com mais detalhe
03:41 banco: carregou até 63 860 FE; sem carvão, descarrega (active=true) e segura o controlador nos 20 000 e o chiller nos 5000 → passa. Mas descarregou a ~320 FE/t (41 545 → 9460 em 100 ticks): a medir o consumo real
03:43 chiller: com 2 geradores o controlador abaixo dos 10 % fica com toda a energia; o chiller não recebe nada (45 FE) e o rack sobe a 33,6 °C → problema novo (prioridade por ordem)
03:43 chiller: sem FE suficiente liga/desliga pela energia (a margem perde-se quando fica sem FE)
03:43 fim: a parar o servidor e a escrever o relatório
03:44 relatório escrito: playtests/playtest-5-uptime-2026-12-18.md
