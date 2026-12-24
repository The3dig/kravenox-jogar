# As dez evoluções do Thornox

> **Aprovado pelo Rone em 23/12/2026** ("com luz é melhor, pode fazer tudo"). Liberado para o jogo.

Feito para o **Reino Quebrado Online**. O Rone aprovou o mesmo visual também para o chefe do Quadros do
Cisma, que usa fotos destes modelos. `folha.jpg` mostra as dez lado a lado.

Onde o Kravenox ganha lâminas rasgadas em brasa, o irmão ganha **luz lisa e dourada**. Cada forma
guarda o que a anterior ganhou.

| Nº | Nome | Quando (MMO) | Corpo | Placas | Tamanho | O que mudou em relação à anterior |
|---|---|---|---|---|---|---|
| 01 | Guardião da Luz | nível 20 | `#122a6c` a `#2a55ae` | `#3563b8` a `#6f9fe6` | 0,88 | O ponto de partida: juba de espinhos, runa apagada na testa, cajado de raiz |
| 02 | Thornox Coroado | nível 40 | igual | igual | 0,90 | Tiara de ouro; a runa acende e a luz começa a vazar entre as placas do peito |
| 03 | Luz Renascida | renascimento | igual | igual | 0,92 | A luz toma as placas; dois espinhos de luz em cada ombro, saindo das costas |
| 04 | Thornox Eterno | 4ª classe | `#0f2c86` a `#255fcc` | `#3d74d2` a `#80b4f6` | 0,94 | Ombreiras de marfim, emblema do sol no peito, cajado de marfim e ouro; azul mais vivo |
| 05 | Coroa do Sol | nível 140 | igual | igual | 0,95 | Coroa de luz pairando sobre a cabeça e braceletes; três espinhos por ombro |
| 06 | Aurora | nível 170 | igual | igual | 0,96 | Meia auréola com raios atrás da cabeça |
| 07 | Guarda das Pedras | nível 200 | `#0b2272` a `#1d4fc0` | `#7f9fd8` a `#cddff8` | 0,98 | Cinco pedras com aro de ouro flutuam em volta dele; auréola inteira, cajado do sol, placas claras |
| 08 | Asas da Aurora | nível 230 | igual | igual | 1,00 | Os espinhos dos ombros viram asas de cristal, com cinco penas de cada lado |
| 09 | Muralha de Luz | nível 260 | igual | igual | 1,02 | Asas maiores, com seis penas, lâminas de luz no quadril e seis pedras |
| 10 | Sol da Primeira Cidade | nível 300 | `#2b5fc2` a `#62a2f6` | `#d3e0f4` a `#ffffff` | 1,04 | Azul celeste e placas brancas, auréola dupla, sete penas, oito pedras, cajado da estrela |

O desenho acompanha os poderes combinados no MMO: na 03 ele devolve parte do golpe, e nascem os
espinhos de luz; na 06 um golpe fatal não o mata, e a aurora se abre atrás dele; na 07 os fragmentos
atacam junto, e chegam as pedras; na 08 ele plana, e vêm as asas.

Luz das formas 01 a 09: `#a14a06` na raiz, `#ff9d14` no meio, `#ffe48a` na ponta. Na 10: `#d07a12`,
`#ffc23a` e `#fffbe0`. Olhos: `#ff9a08` com o miolo `#fff0a0`; na 10, `#ffd860` com o miolo branco.

## De onde veio cada coisa

- **Do universo do Rone** (`universo/personagens/thornox.md`, repositório `kravenox`): "contraponto de
  Kravenox, ligado à luz, à proteção e à cura" e "Kravenox e Thornox têm o mesmo corpo: um é a sombra,
  o outro é a luz". Por isso o corpo, as medidas e o esqueleto são os do Kravenox.
- **Do RPG do livro:** o azul com olhos dourados do herói jogável; o cajado de raiz com a chama
  dourada; as Pedras Flutuantes, a Aurora e a Muralha de Luz, que são golpes dele; e a Primeira
  Cidade, sobre a qual ele ergue uma muralha de luz.
- **Do MMO:** os nomes Guardião da Luz, Thornox Coroado e Thornox Eterno.
- **Criado agora:** a runa da testa, a tiara, as ombreiras, o emblema, a auréola, a coroa de luz, as
  asas de cristal e os outros nomes. Se uma cena do livro descrever o Thornox de outro jeito, vale o livro.
- **Mudança de rumo:** a ficha e a estátua mostram o Thornox de rosto claro, olhos pretos e sorriso
  aberto. Fiz primeiro assim e o Rone não gostou: "tem muito cara de bobão". A versão recusada está
  guardada em `../antes`. No Livro 2 há um Thornox Coroado de roupa negra e sem luz; o
  Rone escolheu o de luz para os jogos.

## O modelo

Mesmas regras do Kravenox (`../../evolucoes/LEIA-ME.md`): glTF sem extensões, Y para cima, frente para
+Z, pés em y = 0, altura do corpo 1,8 nas dez (para crescer, multiplique pela coluna "Tamanho"), os
mesmos 18 ossos e as animações `parado` (2,4 s), `andando` (1,0 s) e `atacando` (0,9 s).

- **Malhas:** `corpo` (11,3 mil triângulos), `asas` (espinhos de luz, asas e auréola), `adornos`
  (tiara, ombreiras, braceletes, emblema, pedras, coroa) e `cajado`. Esconda o `cajado` se o jogo já
  põe a arma na mão: ele é preso no osso `mao_d`.
- **Materiais:** `corpo` (cor, brilho e relevo, 1024) e `luz` (duas réguas de cor de 256 x 64).
- O osso `saia` gira e sobe as pedras; a auréola segue o `tronco`; a tiara e a coroa, a `cabeca`.
- `atacando` é a Lança de Luz: ergue o cajado e aponta para a frente. A ponta chega perto de 0,47 s.
- As cores foram acertadas com a luz do MMO (hemisfério 0,6, sol 1,7, ACES, exposição 1).

As figuras `frente.png`, `lado.png` e `costas.png` têm 1280 x 1280, fundo transparente e a mesma escala
das do Kravenox, com os pés em y = 1173.

## Como refazer ou mudar

Os programas estão em `../fonte` (Blender por código, Python 3.13 com `bpy numpy scipy scikit-image pillow`):

```
python thornox_formas.py --forma=9 --saida=fotos/9 --vistas=frente,lado,costas --w=1280 --passo=0.026
python heroi_glb.py --forma=0,1,2 --saida=fotos --passo=0.026
python folha_heroi.py fotos Thornox folha.jpg
python kit_heroi.py fotos Thornox ../thornox
```

O corpo está em `thornox.py`; o que cada forma acrescenta, em `pecas()` e `cajado()` de `thornox_formas.py`.
