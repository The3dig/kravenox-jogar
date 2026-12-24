# As dez evoluções da Lyra

> **Aprovada pelo Rone em 24/12/2026** ("Aprovada, pode fazer a Lyra em 3D", "está linda e fantástica").
> Liberada para o jogo.

Só para o **Reino Quebrado Online**. `folha.jpg` mostra as dez lado a lado.

A ideia: no livro ela aparece quase coberta por raízes negras. Aqui **as raízes que a prendiam viram a
força dela**: clareiam, dão cristais, viram asas de galhos e, no fim, a Árvore Branca. Cada forma guarda
o que a anterior ganhou.

| Nº | Nome | Quando (MMO) | Tamanho | O que mudou em relação à anterior |
|---|---|---|---|---|
| 01 | Guardiã da Memória | nível 20 | 0,88 | Vestido branco antigo, raízes negras do chão ao ombro, o cristal na palma da mão |
| 02 | Voz da Fonte | nível 40 | 0,90 | Diadema e cristal no peito; a luz da Fonte entra nas raízes, que começam a clarear |
| 03 | Barreira de Memórias | renascimento | 0,92 | Espinhos de cristal nascem das raízes e dos ombros (é quando ela devolve o golpe) |
| 04 | Memória Viva | 4ª classe | 0,94 | Manto azul com barra de ouro; o cristal ganha a lanterna; as raízes soltam o peito |
| 05 | Eco da Vida | nível 140 | 0,95 | Anéis de água e som se espalham do cristal e dos pés |
| 06 | Memória Coletiva | nível 170 | 0,96 | Páginas de memória flutuam atrás dela |
| 07 | Mil Memórias | nível 200 | 0,98 | Raízes brancas e fragmentos de cristal girando em volta (eles atacam junto) |
| 08 | Asas da Fonte | nível 230 | 1,00 | Asas de galhos brancos com folhas de cristal |
| 09 | Coro da Fonte | nível 260 | 1,02 | Asas maiores, coroa de galhos e cauda no manto |
| 10 | A Primeira Memória | nível 300 | 1,04 | A Árvore Branca inteira atrás dela, dentro do círculo de luz |

Luz das dez: `#052258` na raiz, `#0a84ff` no meio, `#8fdcff` na ponta. Olhos: `#ffb21c`. Da 04 em diante as
pontas do cabelo acendem em `#1f9cff`, cada vez mais.

## De onde veio cada coisa

- **Do livro** (cap. 10): "Uma menina. Parecia ter pouco mais de dez anos. Vestia um tecido branco antigo,
  quase coberto por raízes negras. Seus cabelos eram longos e prateados." Ela ergue o cristal "como
  quem segura uma lanterna". A Árvore Branca é do Livro 2.
- **Do RPG do livro:** olhos dourados, cinto e diadema de ouro, cristal azul no peito. Barreira de
  Memórias, Eco da Vida, Memória Coletiva e Mil Memórias são golpes dela.
- **Do MMO:** Guardiã da Memória, Voz da Fonte, Memória Viva, Coro da Fonte e A Primeira Memória.
- **Criado agora:** o manto azul, a lanterna, as páginas, as asas e a coroa de galhos, e a ideia de as
  raízes clarearem. Se uma cena do livro descrever a Lyra de outro jeito, vale o livro.
- Ela é uma criança: vestido longo, mangas largas e nada justo, em todas as formas. Por favor, mantenha
  assim em trajes e efeitos.

## O modelo

Mesmas regras do Kravenox (`../../evolucoes/LEIA-ME.md`): glTF sem extensões, Y para cima, frente para
+Z, pés em y = 0, a mesma escala nas dez (para crescer, multiplique pela coluna "Tamanho"), os mesmos 18
ossos e as animações `parado` (2,4 s), `andando` (1,0 s) e `atacando` (0,9 s).

- **Malhas:** `corpo` (10,9 mil triângulos: pele, cabelo, vestido e sapatos), `adornos` (raízes, diadema,
  cinto, espinhos, manto, anéis do chão, fragmentos), `cristal` (o cristal da mão com a lanterna) e, da
  06 em diante, `asas` (páginas, asas de galhos e a árvore). As peças fora do corpo
  têm de 2,2 mil (01) a 7,4 mil triângulos (10); o arquivo mais pesado tem 2,1 MB.
- **A arma é o `cristal`:** malha separada, presa no osso `mao_d`. Esconda se o jogo já põe a arma na mão.
- **Ossos com outro papel:** `cauda1`, `cauda2` e `cauda3` são o cabelo comprido e saem da `cabeca`; `saia`
  sobe e gira os fragmentos soltos; `asa_e` e `asa_d` são os galhos. As pernas movem o vestido.
- **Materiais:** `corpo` (cor, brilho e relevo, 1024) e `luz` (duas réguas de cor de 256 x 64).
- `atacando` recolhe o cristal e empurra a luz para a frente. A mão chega na ponta perto de 0,47 s.
- As cores foram acertadas com a luz do MMO (hemisfério 0,6, sol 1,7, ACES, exposição 1). O topo da
  cabeça é fechado, para a câmera de cima.

As figuras `frente.png`, `lado.png` e `costas.png` têm 1280 x 1280, fundo transparente e a mesma escala
das do Kravenox, com os pés em y = 1173.

## Como refazer ou mudar

Os programas estão em `../fonte` (Blender por código, Python 3.13 com `bpy numpy scipy scikit-image pillow`):

```
python lyra_formas.py --forma=9 --saida=fotos/9 --vistas=frente,lado,costas --w=1280
PY=python ./faz_heroi.sh lyra fotos "0 3 6 9" "0 1 2 3 4 5 6 7 8 9"     # os dez .glb, cerca de 1 minuto
python folha_heroi.py fotos Lyra folha.jpg
python kit_heroi.py fotos Lyra ../lyra
```

O corpo, o rosto, o cabelo e o vestido estão em `lyra.py`; o que cada forma acrescenta, em `pecas()` de
`lyra_formas.py`; o exportador, comum às heroínas, em `menina_glb.py`.
