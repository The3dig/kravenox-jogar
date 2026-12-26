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

O lote grande (as sete peças de cada um, e as faixas 40, 60 e 85) só depois que o Rone aprovar a amostra.
