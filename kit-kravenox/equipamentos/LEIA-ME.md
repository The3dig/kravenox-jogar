# Equipamentos do MMO, esculpidos

Pedido do Rone em 25/12/2026. Sobre os desenhos anteriores: "não tá muito infantil isso". A régua são os ícones antigos do jogo (metal gravado,
couro, osso velho) e as criaturas do kit. A lista completa das peças está em `mmo/PEDIDO_ARTE.md`, no ramo `main`.

| Pasta | O que tem |
|---|---|
| `512/` | a peça com fundo transparente, 512 x 512 WebP, com um halo discreto da cor do conjunto |
| `128/` | a mesma, já reduzida e com a nitidez certa para a mochila |
| `fonte/` | o programa que esculpe (Blender por Python) |

O nome do arquivo é o `id` da peça no jogo. **As 69 peças do pedido estão prontas** (25/12/2026). `folha-*.jpg` mostra cada conjunto: antes, agora e no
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
