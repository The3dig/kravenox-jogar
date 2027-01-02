# Equipamentos do MMO, esculpidos

Pedido do Rone em 25/12/2026. Sobre os desenhos anteriores: "não tá muito infantil isso". A régua são os ícones antigos do jogo (metal gravado,
couro, osso velho) e as criaturas do kit. A lista completa das peças está em `mmo/PEDIDO_ARTE.md`, no ramo `main`.

| Pasta | O que tem |
|---|---|
| `512/` | a peça com fundo transparente, 512 x 512 WebP, com um halo discreto da cor do conjunto |
| `128/` | a mesma, já reduzida e com a nitidez certa para a mochila |
| `fonte/` | o programa que esculpe (Blender por Python) |

O nome do arquivo é o `id` da peça no jogo. **As 69 peças do primeiro pedido estão prontas** (25/12/2026), e as **27 que faltavam até o nível 300** também (26/12/2026,
no fim deste guia). `folha-*.jpg` mostra cada conjunto: antes, agora e no
tamanho da mochila.

Nos nove colares, o `128` chega mais perto do pingente que o `512`: com a corrente inteira, ele sumia na mochila.

## O que não fazer (foi o que deixou os primeiros com cara de brinquedo)

- Forma lisa e gordinha, cor viva chapada, contorno preto grosso, faísca em volta, carinha nos elmos.
- A mesma peça repintada para cada conjunto: a silhueta tem de mudar, porque na mochila ela aparece com 26 a 44 pontos.

## Como é feito

- `fonte/forja.py`: os materiais e a luz. Todo metal tem risco fino, sujeira na dobra, quina gasta e um fio de outro metal na beirada. `vitrine()` é a luz: uma
  janela quente em cima à esquerda, um fio frio atrás à direita e outro, da cor do conjunto, atrás à esquerda. O metal precisa ter o que refletir.
- `fonte/bases.py`: o que serve a todos (caveira, coroa, tronco, mão, bota, elmo, lâmina, cota de malha, corrente, cadeado).
- `fonte/c_*.py`: um arquivo por conjunto, uma função por peça.
- `fonte/acabamento.py`: enquadra, dá contraste e grava em 512 e 128.

```
cd fonte
$PY fazer.py                                                                    # lista as peças
$PY fazer.py --peca=coroa_sepulcral --saida=/tmp/e/coroa_sepulcral.png --px=400 --am=12      # rascunho, uns 25 s
$PY fazer.py --peca=coroa_sepulcral --saida=/tmp/e/coroa_sepulcral.png --px=720 --am=30      # final, uns 2 min
python3 acabamento.py /tmp/e ..
```

`$PY` é um Python 3.13 com `bpy numpy scipy scikit-image pillow`.

## As 27 que faltavam até o nível 300 (26/12/2026)

Pedido da conversa do MMO: a escada de 90 a 280 estava certa, mas havia níveis sem peça. Mesmo padrão e mesmas regras das 69.

| Conjunto | Nível | Peças | Arquivo |
|---|---|---|---|
| Valdora | 28 | `anel_valdora28` `colar_valdora28` | `fonte/c_regioes.py` |
| Floresta Morta | 40 | `arma_floresta40` `anel_floresta40` `colar_floresta40` | `fonte/c_regioes.py` |
| Vale dos Mortos | 55 | `anel_vale55` `colar_vale55` | `fonte/c_regioes.py` |
| Cidade Submersa | 70 | `arma_cidade70` `anel_cidade70` `colar_cidade70` | `fonte/c_regioes.py` |
| Rio das Memórias | 86 | `arma_memorias86` `anel_memorias86` `colar_memorias86` | `fonte/c_regioes.py` |
| Abismo Carmesim | 180 | `arma_` `elmo_` `couraca_` `luvas_` `botas_` `anel_` `colar_abismo180` | `fonte/c_abismo.py` |
| Rei do Vazio | 300 | `arma_` `elmo_` `couraca_` `luvas_` `botas_` `anel_` `colar_rei300` | `fonte/c_rei.py` |

- **Abismo Carmesim:** vidro negro com brasa só dentro das rachaduras, e tudo em lasca de quina reta. A Noite Vermelha também é preta e vermelha, mas é bicho
  (casca, chifre, dente): foi assim que os dois conjuntos ficaram diferentes. As botas trazem uma escada de verdade, do bico do pé ao joelho.
- **Rei do Vazio:** a peça é um buraco com forma de peça. Só a beirada tem luz, e o que falta flutua. Combina com a `lamina_rei_vazio`.
- Nome e frase de cada uma:

| Id | Nome | Frase |
|---|---|---|
| `anel_valdora28` | Anel do Portão | a entrada de Valdora, com a grade descida e as marcas do cerco |
| `colar_valdora28` | Medalhão da Guarda | a torre de vigia em relevo, no azul de Valdora |
| `arma_floresta40` | Galho que Não Morreu | madeira morta torcida até virar lâmina, e um só broto na ponta |
| `anel_floresta40` | Anel de Casca Negra | a raiz deu a volta no dedo e fechou |
| `colar_floresta40` | Pingente de Cristal Escuro | a árvore morreu segurando ele |
| `anel_vale55` | Anel do Coveiro | uma lápide de osso, com a pazinha gravada |
| `colar_vale55` | Colar de Ossos da Ponte | as tábuas da ponte do Vale nunca foram de madeira |
| `arma_cidade70` | Lâmina das Torres Suspensas | na guarda, a cidade de cabeça para baixo |
| `anel_cidade70` | Anel da Corrente Funda | três correntes deram a volta e se fecharam num redemoinho; o fundo ainda puxa |
| `colar_cidade70` | Pérola da Cidade Submersa | a concha ainda abre quando a maré sobe |
| `arma_memorias86` | Lança da Margem | fincada na beira do rio, ela lembra de quem passou |
| `anel_memorias86` | Anel dos Três Espinhos | um para cada irmão que o rio ainda lembra |
| `colar_memorias86` | Lágrima do Rio | a luz de uma lembrança que não terminou de cair |
| `arma_abismo180` | Presa do Abismo | uma lasca só, arrancada da parede; ela ainda está quente |
| `elmo_abismo180` | Elmo do Cristal Negro | o cristal cresceu na cabeça de quem não saiu a tempo |
| `couraca_abismo180` | Couraça Carmesim | o peito rachou por dentro e ninguém conseguiu apagar |
| `luvas_abismo180` | Garras do Cristal Rachado | cada dedo termina numa lasca do poço |
| `botas_abismo180` | Passos da Escadaria | a cada degrau o Abismo fica mais fundo; estas já desceram todos |
| `anel_abismo180` | Anel da Brasa Antiga | um carvão do fundo, que já estava aceso quando a primeira cidade foi feita |
| `colar_abismo180` | Coração do Cristal Negro | ele bate uma vez por século |
| `arma_rei300` | Cetro do Rei do Vazio | no alto, o buraco que ele deixou no lugar do sol |
| `elmo_rei300` | Coroa do Rei do Vazio | a coroa ficou; a cabeça, não |
| `couraca_rei300` | Manto do Rei do Vazio | ninguém o veste; ele só guarda o formato de quem vestiu |
| `luvas_rei300` | Mãos do Rei do Vazio | o que elas tocaram ainda está faltando |
| `botas_rei300` | Passos do Rei do Vazio | o chão se lembra delas e recua |
| `anel_rei300` | Anel do Rei do Vazio | em volta do dedo fica o que o dedo não pode mais tocar |
| `colar_rei300` | Olhos do Rei do Vazio | dois olhos brancos, sem pupila; não piscam |

- Folhas para olhar: `folha-regioes.jpg`, `folha-abismo.jpg`, `folha-rei.jpg` (cada peça em 512 e no tamanho da mochila).

## Equipamento de cada herói (a partir do nível 20)

O Rone (26/12/2026): "Equipamento não pode ser genérico senão perde a graça". Do nível 20 em diante cada herói tem o seu, e a regra é dar para saber de quem é
**só pela sombra** do ícone. Amostra pronta: um capacete por herói (`folha-herois-amostra.jpg`), em `fonte/c_h20.py`. Os ids são `<herói>20_<peça>`.

| Herói | Linguagem (para todas as peças dele) | Amostra |
|---|---|---|
| Kravenox | casca negra em lascas, espinhos tortos e sem simetria, vermelho só na rachadura | `krav20_capacete` Crista de Breu |
| Thornox | pedra talhada a goiva, ouro gasto em raios de sol, simétrico e pesado | `thor20_capacete` Elmo do Amanhecer |
| Lyra (criança) | lã, fita e laço; de metal, só um fio de prata; nomes bordados em sinais inventados | `lyra20_capacete` Laço da Memória |
| Seraphyne | penas negras para trás, meia-lua fina, vidro violeta e geada | `sera20_capacete` Tiara de Pena Negra |
| Erya (criança) | galho e folha de verdade, crescendo para os lados; nada polido | `erya20_capacete` Coroa de Folhas |
| A Mãe | pano de casa por baixo, ferro remendado por cima, costura e rebite à vista, corrente e chave | `mae20_capacete` Lenço de Ferro |

**As 42 da faixa 20 estão prontas e no jogo (31/12/2026, versão 468 do MMO).** Um arquivo por herói: `fonte/c_k20.py`, `c_t20.py`, `c_l20.py`, `c_s20.py`, `c_e20.py` e `c_m20.py` (os capacetes continuam no `c_h20.py`). Folhas: `folha-nivel20.jpg` (as 42) e `folha-<herói>20.jpg`,
feitas pelo `fonte/folha_h20.py`. Foram fotografadas com `--px=720 --am=30`. Faltam as faixas 40, 60 e 85, quando o Rone pedir; os nomes estão no `3d/linhagem.js` do MMO.

## 27/12: os elmos do jogo agora são INTEIROS (vale mais que o texto de baixo)

O Rone, vendo no jogo: "o chapéu que está na foto não fica tão parecido na cabeça deles tipo elmo do prisioneiro tinha que fechar a cabeça dele todo elmo do céu rubro também aí a pessoa pode escolher ficar sem".
A regra "rosto sempre livre" **não vale mais** para o elmo que é fechado no ícone. Coroa, turbante e capuz de couro, abertos no ícone, continuam abertos.

- `fonte/inteiro_glb.py`: a escultura do ícone inteira, na medida dela (altura -1 a 1, frente +Z), sem cortar nada para caber na cabeça. Quem acerta o tamanho é o jogo (`ENCAIXE`, `3d/chapeus.js`), e a cabeça de dentro some no shader.
  As opções de cada peça estão em `IN`: `cota` (faces por parte), `avesso` (parte com a normal virada), `tinta` e `metal` por parte, `claro`, `sat`, `tom`, `fundo` (breu atrás da fresta), `pescoco`. Objeto chamado `gravura` só entra na pintura.
- `fonte/c_antigos.py`: as 20 esculturas dos chapéus antigos do jogo, feitas pelo ícone de cada um (antes eram peças simples do `chapeus_formas.js`).
- Como refazer: `KIT=.../kit-kravenox/herois/fonte $PY fonte/inteiro_glb.py --peca=elmo_entre --saida=../3d` (1 a 2 min). `fonte/lote_inteiros.sh` faz vários.
- `lyra20`, `sera20` e `erya20` são abertos no ícone e continuam os do `capacete_glb.py`. Os cinco de herói do nível 20 seguem desligados no jogo.

## Capacete que aparece na cabeça do herói (`3d/`)

Ideia do Rone (26/12): o chapéu equipado muda a aparência. `3d/<id>.glb`, um arquivo por capacete:

- até 2.400 triângulos, **um material**, 100 a 220 KB, sem extensões; cor em JPEG de 512 e, quando tem luz própria, brilho de 256;
- **origem na barra do chapéu**, no meio da cabeça; +Y para cima, +Z para a frente; raio 1 = a volta da cabeça com o cabelo nessa altura. O jogo multiplica pelo tamanho de cada herói;
- o vão do rosto fica livre: quem aparece ali é o herói;
- os seis dos heróis (`krav20_` a `mae20_`) foram moldados na cabeça do dono; os que servem em qualquer um foram moldados na maior das seis cabeças e têm a janela do rosto mais larga que a do ícone.

Como refazer: `$PY fonte/capacete_glb.py --peca=elmo_eclipse --saida=../3d` (uns 2 min). O que é só da versão 3D está atrás de `EM_3D` em `c_h20.py` e `c_noite.py`.

### Aviso para a conversa dos desenhos (27/12/2026)

Você parou no limite às 18:51 de 26/12 com os 12 elmos "de qualquer cabeça" saindo e sem salvar no GitHub. Uma terceira conversa do Rone, a pedido dele, refez as suas edições a partir do registro da sua sessão
(p1 a p9, só `capacete_glb.py`, `c_h20.py` e `c_noite.py`) e terminou os capacetes. Está neste ramo, `claude/project-thread-9p425r`, em cima do seu `b50044b`: junte antes de mexer nestes três arquivos.

O que mudou além do que você já tinha:
- `apara()`: o corte da janela parte o triângulo na linha certa, na malha já leve. Antes a beirada saía em dente de serra. `recorta()` ficou só para o corte grosso.
- `no_casco()`: a beirada nova assenta no casco, e não na pele. Antes sobrava uma fresta na testa.
- `elmo_sem_boca`: em dois arquivos (`gente` e `_fera`), com a máscara na boca e os olhos livres (`_boca`, `barra`, `reto`).
- `capuz_leitor`: o pano de dentro encostava no de fora e a pintura saía preta (`_fora_da_pele` agora guarda a grossura).
- `tinta`: clareia só uma peça na hora de assar. `dois_lados` nas penas da Seraphyne e em todos os elmos abertos. O eclipse voltou a ser redondo (`redondo`).

**31/12: os ícones do equipamento de nível 20** (`c_k20`, `c_t20`, `c_l20`, `c_s20`, `c_e20`, `c_m20`) foram recuperados do registro da sua sessão, com todas as suas correções até 18:41 de 26/12, e estão neste ramo (`claude/equipamento-nivel-20-ymecvb`). Não refazer. `elmo_abismo180` e `elmo_rei300` estão prontos desde 1/1/2027 (`3d/`, inteiros, pelo `inteiro_glb.py`), para quando as 27 peças de `c_regioes.py`, `c_abismo.py` e `c_rei.py` entrarem no jogo: em 1/1/2027 elas ainda não estavam.

## Os dois melhores conjuntos do jogo (2/1/2027)

Prêmio da batalha das facções. São espelho um do outro: a mesma ideia em luz e em sombra, e três peças se encaixam de verdade (a coroa, o anel e o colar: o corte
do sol é o mesmo da lua). `folha-faccoes.jpg` mostra os dois.

| Id | Nome | Id | Nome |
|---|---|---|---|
| `vth_arma` | Espinho do Amanhecer | `vkr_arma` | Espinho do Anoitecer |
| `vth_capacete` | Coroa do Irmão que Ficou | `vkr_capacete` | Coroa do Irmão que Partiu |
| `vth_armadura` | Couraça do Juramento | `vkr_armadura` | Couraça da Queda |
| `vth_luvas` | Mãos que Seguram a Luz | `vkr_luvas` | Mãos que Rasgam o Céu |
| `vth_botas` | Passos do Meio-Dia | `vkr_botas` | Passos da Meia-Noite |
| `vth_anel` | Anel do Nome Dito | `vkr_anel` | Anel do Nome Calado |
| `vth_colar` | Sol Partido | `vkr_colar` | Lua Partida |

- **Vitória de Thornox** (`fonte/c_vth.py`): pedra clara colada com ouro, simétrica e pesada, com a luz quente saindo só das juntas.
- **Vitória de Kravenox** (`fonte/c_vkr.py`): casca negra em lascas, espinho torto sem simetria, e o vermelho só dentro da rachadura.
- `fonte/faccoes.py` tem o que os dois dividem; `fonte/conjuntos.py`, o que os conjuntos dos dez chefes novos dividem (manto, flâmula, bloco de pedra, gota, pelo).

## As quarenta dos chefes novos (2/1/2027)

Quatro peças de cada um dos dez chefes de `../mvps/`, com o material do corpo dele: quem olha a peça sabe de quem caiu. `folha-chefes.jpg` mostra todas, com o tamanho da mochila embaixo.

| Nível | Peças | Arquivo |
|---|---|---|
| 25 | `gsn_arma` Lança do Posto · `gsn_armadura` Peitoral Vazio · `gsn_luvas` Manoplas de Seiva Negra · `gsn_botas` Botas da Última Ronda | `fonte/c_guarda.py` |
| 50 | `rqn_arma` Espada que Nunca Parou · `rqn_armadura` Manto do Trono Sozinho · `rqn_botas` Botas da Ponte Partida · `rqn_anel` Anel do Rei sem Ninguém | `fonte/c_reino.py` |
| 70 | `qmn_luvas` Mãos da Primeira Notícia · `qmn_botas` Passos da Segunda Notícia · `qmn_colar` Trombeta da Terceira Notícia · `qmn_armadura` Manto da Notícia Esquecida | `fonte/c_noticias.py` |
| 95 | `mtl_arma` Arpão da Maré Cheia · `mtl_armadura` Couraça de Caranguejo Negro · `mtl_anel` Anel da Lua do Meio · `mtl_colar` Concha do Fundo | `fonte/c_mare.py` |
| 125 | `ufi_arma` Foice da Última Fileira · `ufi_armadura` Couraça de Espinho e Trigo · `ufi_luvas` Mãos de Corrente e Sombra · `ufi_botas` Passos da Fila que Anda | `fonte/c_fileira.py` |
| 155 | `pdp_armadura` Peito de Basalto · `pdp_luvas` Mãos que Não Soltam · `pdp_botas` Passos do Reino nas Costas · `pdp_colar` Semente no Peito de Pedra | `fonte/c_povo.py` |
| 185 | `tva_arma` Espada Tirada do Rei · `tva_armadura` Manto do Trono Vago · `tva_anel` Sinete do Primeiro Dia · `tva_colar` Gota da Luz Antiga | `fonte/c_trono.py` |
| 215 | `ubi_armadura` Couraça dos Mundos Acabados · `ubi_luvas` Garras de um Bicho Manso · `ubi_botas` Patas do Mundo de Pássaros · `ubi_anel` Mundinho de Bolso | `fonte/c_bichos.py` |
| 255 | `bes_arma` Lâmina que Não Faz Barulho · `bes_armadura` Manto de Tinta Seca · `bes_anel` Anel de Quem Perdeu o Nome · `bes_colar` Sino que Perdeu a Voz | `fonte/c_barulho.py` |
| 300 | `qnv_arma` Espinho de Outra História · `qnv_armadura` Couraça sem Ninguém Dentro · `qnv_botas` Passos que Não Deixam Marca · `qnv_colar` Chama que Fugiu | `fonte/c_voltou.py` |

- As peças transparentes (`qnv_*`) são assim de propósito: o que some é vidro com a beirada acesa, para não desaparecer na mochila escura.
- O halo agora some antes da borda do ícone (`fonte/acabamento.py`): nos antigos sobrava um resto fraco cortado reto, que só aparece em fundo claro. Refazer os antigos só se alguém notar.
