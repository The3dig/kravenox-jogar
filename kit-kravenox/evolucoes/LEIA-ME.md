# As dez evoluções do Kravenox

Feitas no **Quadros do Cisma** (dezembro de 2026) para uso no **Reino Quebrado Online** e em
qualquer outro projeto do universo Kravenox. Uma pasta por evolução, na ordem. `folha.jpg` mostra as
dez lado a lado.

## O que tem em cada pasta

| Arquivo | O que é |
|---|---|
| `frente.png` | corpo inteiro de frente, com a arte oficial do jogo, 1280 x 1280, fundo transparente |
| `lado.png`, `costas.png` | fotos do modelo 3D, na mesma pose, no mesmo quadro e na mesma escala |
| `modelo.glb` | o Kravenox em 3D, com textura, esqueleto e três animações (0,6 a 0,8 MB) |
| `andando-2d.png` | folha com os 4 quadros de passo, de lado, usados na luta do Quadros do Cisma |

As três figuras têm a mesma escala nas dez formas (108 pixels por unidade; o boneco no tamanho
1,00 tem 6 unidades de altura) e os pés ficam sempre na mesma linha, y = 1173. Por isso o
crescimento de uma forma para a outra aparece nelas, e dá para trocar uma pela outra sem o boneco pular.

## As evoluções

No Quadros do Cisma, o **nível** é 1 mais o número de melhorias compradas. A coluna "folha
original" é o nível que o Rone escreveu na folha de sprites dele.

| Nº | Nome | Libera no nível | Folha original | Rachaduras | Lâminas (meio e ponta) | Tamanho | O que mudou em relação à anterior |
|---|---|---|---|---|---|---|---|
| 01 | Despertar Frágil | 1 | Lv 1 | nenhuma | nenhuma | 0,88 | O ponto de partida: menor, sem brasa e sem lâminas |
| 02 | Essência Retornando | 3 | Lv 2 | `#ff3c1e` | nenhuma | 0,90 | A casca do peito racha e a brasa aparece; os olhos brilham mais |
| 03 | Espinhos Aflorados | 6 | Lv 3 | `#ff541c` | `#ff1a08` e `#ff5a18` | 0,92 | Brotam as primeiras lâminas: duas em cada ombro |
| 04 | Sede de Poder | 10 | Lv 5 | `#ff3c22` | `#ff1808` e `#ff6a1c` | 0,94 | As dos ombros crescem e nasce uma de cada lado do quadril |
| 05 | Corrupção Crescente | 15 | Lv 7 | `#ff2c4a` | `#ff0c24` e `#ff3c58` | 0,95 | Três lâminas por ombro e duas no quadril; as rachaduras chegam aos ombros e à testa |
| 06 | Vontade do Abismo | 21 | Lv 10 | `#fa3296` | `#e80c50` e `#ff38a8` | 0,96 | Quatro por ombro; o vermelho vira magenta |
| 07 | Forma Corrompida | 28 | Lv 12 | `#be46ff` | `#c80c90` e `#b048ff` | 0,98 | Cinco por ombro e três no quadril, em leque; lascas soltas no ar; rachaduras até os pés; roxo |
| 08 | Asas do Cisma | 36 | Lv 15 | `#786eff` | `#9a18e8` e `#6a7cff` | 1,00 | As lâminas dos ombros viram asas, com braço e cinco penas |
| 09 | Poder Terrível | 46 | Lv 18 | `#ff7022` | `#ff2006` e `#ff8a20` | 1,02 | Asas maiores, com seis penas, e uma lâmina alta de cada lado da cabeça; cor de fogo |
| 10 | Soberano do Reino Quebrado | 58 | Lv 20 | `#ffb03c` | `#ff1a04` e `#ffb030` | 1,04 | Asas com sete penas, duas lâminas altas de cada lado e mais lascas; a brasa vira ouro |

Iguais nas dez: corpo preto-carvão `#1b1a1e`, olhos `#ff0500`, dentes `#77727a`. Raiz das lâminas:
obsidiana `#150f18`.

## De onde veio cada coisa

- **Do universo do Rone (já existia antes do jogo):**
  - os dez nomes e a ordem, da folha `arte/sprites/2026-09-23-lote-1/folha-humanoide-completa-evolucao-hud.jpg`
    (repositório `kravenox`), quadro "14. Evolução visual por níveis". Dela vêm também o corpo que
    cresce, os espinhos que brotam das costas e as asas enormes de espinhos na forma final;
  - o arco dele: desperta enfraquecido e recupera o poder que foi tomado (documento mestre);
  - a regra "a silhueta principal é fixa; a evolução acrescenta espinhos, marcas, olhos, aura e
    corrupção", do documento mestre (seções 3 e 15);
  - o corpo: a criatura de espinhos do desenho de infância do Rone. Lado, costas e cauda seguem a
    folha `folha-criatura-espinhos-pacote-completo.jpg`.
- **Do livro:** a imagem da casca negra que racha e mostra linhas vermelhas é a da primeira página
  (cap. 1: "um cristal negro pulsava. Ele rachou. Uma linha vermelha atravessou sua superfície").
  **As dez formas não aparecem nos trechos do livro guardados nos repositórios** (o manuscrito
  completo não está neles). Se uma cena do livro descrever uma forma, vale o livro.
- **Criado para o Quadros do Cisma:** o desenho exato das lâminas e das asas, as rachaduras de lava,
  as cores de cada forma (na folha original todas são vermelhas) e os níveis em que cada uma libera.
- **Criado para este kit:** o corpo em 3D, o esqueleto e as três animações. Não existia arquivo 3D do
  Kravenox guardado, só imagens da estátua.

## O modelo 3D

- glTF binário **sem extensões**, texturas JPG de até 1024. Testado no three.js r149 com `GLTFLoader`.
- **Y para cima, frente para +Z, pés em y = 0, centro em x = z = 0, altura 1,8** nas dez. Para ele
  crescer de uma forma para outra, multiplique a escala pela coluna "Tamanho".
- **Malhas:** `corpo` (11,5 mil triângulos), `asas` (presa só em `asa_e` e `asa_d`: dá para pôr em
  outro corpo que tenha esses ossos) e `laminas` (as do quadril e da cabeça). Juntas, `asas` e
  `laminas` têm até 3,9 mil triângulos. As formas 01 e 02 só têm `corpo`; a 03 não tem `laminas`.
- **Materiais:** `corpo` e `asas`. Olhos, rachaduras e lâminas estão no `emissiveMap`: acendem no escuro.
- **Esqueleto:** o mesmo nas dez, 18 ossos: `raiz`, `quadril`, `tronco`, `cabeca`, `braco_e`, `mao_e`,
  `braco_d`, `mao_d`, `perna_e`, `pe_e`, `perna_d`, `pe_d`, `cauda1`, `cauda2`, `cauda3`, `asa_e`,
  `asa_d`, `saia` (lâminas do quadril). `_e` é o lado esquerdo **de quem olha o boneco de frente**, e
  `_d`, o direito. Uma animação feita para uma forma serve para todas.

| Animação | Duração | Quadros (30 por segundo) | Repete |
|---|---|---|---|
| `parado` | 2,4 s | 72 | sim |
| `andando` | 1,0 s (um passo de cada perna) | 30 | sim |
| `atacando` | 0,9 s; a garra acerta perto de 0,45 s | 27 | não |

> **O `andando` balança demais (25/12/2026).** O quadril e o tronco tombam para o mesmo lado e as pernas quase não abrem. O Rone,
> vendo o trailer do MMO: "eles tão andando igual João bobo". O MMO já resolveu sem mexer nos modelos: `mmo/3d/andar.js` (no ar, na
> `main` deste repositório) calcula `andando` e `correndo` novos por cima deste mesmo esqueleto, para os seis heróis. Quem for usar
> o kit em outro lugar deve fazer o mesmo, em vez do clipe que vem no `.glb`.

`andando-2d.png` tem **4 quadros** de 352 x 336, olhando para a direita, com os pés em y = 320. Não há
folha 2D de parado nem de atacando.

## Como refazer ou mudar

`fonte/` traz os programas e a arte que geram tudo. O corpo é esculpido por código e serve para as dez.

```
python3 -m venv bl && bl/bin/pip install bpy numpy scipy scikit-image pillow     # Python 3.13
bl/bin/python fonte/evolucoes3d.py --forma=9 --saida=saida --vistas=nenhuma --glb=1      # modelo.glb (forma: 0 a 9)
bl/bin/python fonte/evolucoes3d.py --forma=9 --saida=saida --vistas=lado,costas --w=1280 --am=18
```

- Cores: `COR` em `formas.py` (lâminas) e `VIVA` em `evolucoes3d.py` (rachaduras).
- Tamanho e lugar das lâminas: `OMBRO`, `QUADRIL` e `laminas_da_forma()` em `formas.py`.
- Animações: função `exporta()` em `esqueleto.py`.
