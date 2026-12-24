# Chefes e monstros do Kravenox em 3D

> **Versão leve dos nove monstros comuns** (2.500 triângulos, uns 230 KB) em `leves/`, desde 24/12/2026.

As criaturas do **Quadros do Cisma**, esculpidas em dezembro de 2026, em versão leve para o **Reino
Quebrado Online** e outros projetos do universo Kravenox. `criaturas.jpg` mostra todas na mesma escala.

## Tamanhos e origem

A altura já está na proporção do Quadros do Cisma, com o Kravenox (`../evolucoes`) medindo 1,8.

| Arquivo | Nome | Papel | Altura | Largura x fundo | Triângulos | Peso | Como anda no Quadros do Cisma | De onde veio |
|---|---|---|---|---|---|---|---|---|
| `larva.glb` | Larva da Essência | monstro | 1,16 | 1,12 x 2,36 | 9.983 | 1042 KB | rasteja | Universo do Rone (`universo/inimigos`, repositório `kravenox`): "larvas grandes, cinza-arroxeadas, olhos roxos brilhando, boca cheia de dentes" |
| `esfera.glb` | Sentinela Esférica | monstro | 1,43 | 1,50 x 1,08 | 9.998 | 799 KB | flutua | Universo do Rone: o autômato redondo da arte da Cratera do Cisma (o nome é do jogo) |
| `verme.glb` | Verme de Dentes | monstro | 1,43 | 0,82 x 1,69 | 9.982 | 904 KB | avança mordendo | Universo do Rone: os vermes de dentes, que ainda não têm nome (este é provisório) |
| `sentinela.glb` | Sentinela do Vazio | monstro | 2,65 | 1,83 x 1,01 | 9.679 | 1040 KB | marcha | Universo do Rone: "guerreiros de armadura negra rachada por veios roxos" |
| `raiz.glb` | Raiz Rastejante | monstro | 1,91 | 2,55 x 1,40 | 9.994 | 1257 KB | rasteja | Nome do RPG do livro; as raízes negras são do cap. 2 |
| `eco.glb` | Eco Faminto | monstro | 1,96 | 1,25 x 1,19 | 9.987 | 690 KB | flutua | Nome do RPG do livro (lá ele "sussurra seu nome") |
| `fragmento.glb` | Fragmento Errante | monstro | 1,64 | 1,83 x 0,97 | 1.592 | 913 KB | flutua girando | Nome do RPG do livro |
| `soldado.glb` | Soldado de Pedra | monstro | 2,49 | 2,24 x 0,93 | 9.996 | 1086 KB | marcha | RPG do Livro 2: "quatro braços, quatro armas" |
| `servo.glb` | Servo do Primeiro | monstro | 1,85 | 0,92 x 2,41 | 9.929 | 814 KB | voa | Cap. 21: "corpos alongados, asas de cristal, olhos vazios"; nome do RPG |
| `larvamae.glb` | Larva-Mãe | chefe | 3,12 | 2,93 x 6,18 | 9.988 | 1130 KB | rasteja | Criada para o jogo: a larva do universo, enorme, com a ninhada nas costas |
| `semrosto.glb` | Sentinela sem Rosto | chefe | 4,45 | 3,08 x 1,70 | 9.678 | 1097 KB | marcha | Criada para o jogo, a partir da Sentinela do Vazio |
| `coisa.glb` | A Coisa que Dormia | chefe | 3,86 | 4,69 x 2,32 | 9.969 | 1363 KB | marcha | Cap. 7: "O corpo era pedra, sombra e raízes. No lugar do rosto, apenas uma abertura vertical" |
| `devorador.glb` | O Primeiro Devorador | chefe | 3,97 | 5,36 x 1,93 | 9.986 | 1019 KB | voa | Caps. 29 e 30; "a asa que cobre o céu" é o golpe dele no RPG |
| `reivazio.glb` | O Rei do Vazio | chefe | 4,55 | 3,67 x 2,93 | 9.995 | 925 KB | flutua | Cap. 34: "a primeira coisa que existiu antes da criação" |
| `gigante.glb` | O Gigante do Vazio | chefe | 6,50 | 6,82 x 2,84 | 9.996 | 1443 KB | fica no fundo do cenário | Cap. 17: "seu corpo era tão imenso que parecia parte do próprio céu" |
| `gigante-punho.glb` | Punho do Gigante | peça | 3,20 | 1,56 x 1,65 | 9.994 | 1311 KB | cai do alto | O golpe do Gigante no modo Colosso |

**O Gigante** é da cintura para cima e não tem mãos: no Quadros do Cisma ele surge do fundo do
cenário e o punho, que é outra peça, cai do alto. Ponha a base dele atrás de um muro, de montanhas ou
dentro da névoa. A bola acesa no peito é o núcleo, o ponto fraco.

As frases entre aspas são do livro (pelo RPG, que o adapta) ou das fichas do universo. Onde está
"criada para o jogo", não há nada no livro. **Thornox não está aqui**: dele só existem imagens da estátua.

## O modelo

- glTF binário **sem extensões**; uma malha (`corpo`), um material e três texturas JPG de 1024: cor,
  brilho (`emissiveMap`) e relevo (`normalMap`). Testado no three.js r149 com `GLTFLoader`.
- **Y para cima, frente para +Z, base em y = 0, centro em x = z = 0.** Quem voa ou flutua também está
  com a parte mais baixa em y = 0: levante no jogo.
- As sombras dos cantos já estão pintadas na cor. A luz, não: ela vem do jogo.
- O material é visto dos dois lados, por causa das capas, asas e mantos.
- **Não têm esqueleto nem animação.** No Quadros do Cisma elas se mexem por código, inteiras: balanço,
  passo, mordida, flutuação. A coluna "como anda" diz qual combina com cada uma.

## Como refazer ou mudar

As esculturas são feitas por código em `kravenox-jogo-casual/godot/ferramentas/esculpir` (veja o
`LEIAME.md` de lá). Exemplo, com menos triângulos:

```
python coisa.py --glb=coisa.glb --altura=3.86 --tri=5000 --passo=0.017
```
