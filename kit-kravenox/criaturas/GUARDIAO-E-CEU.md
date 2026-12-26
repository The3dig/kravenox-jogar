# O Guardião do Limiar e os bichos do céu

Pedidos do Rone à conversa do MMO em 25/12/2026. **Criados para o jogo, não estão no livro.** Mesmo formato das outras criaturas: glTF binário sem
extensões, uma malha (`corpo`), um material, Y para cima, frente para +Z, base em y = 0, centro em x = z = 0.

## `guardiao.glb`

"Quando a pessoa entra no limiar aparece um guardião falando 'sou o guardião do limiar, o que querem aqui??'"

Ele é um portal com corpo de gente. O rosto e o peito são folhas de porta quase fechadas, com luz do outro lado; as ombreiras e a coroa são pedras de um
arco que se partiu, com a pedra do meio solta no ar; da cintura para baixo é um muro de portal quebrado, que some na névoa. As chaves estão no cinto. As
runas são inventadas (portas, chaves e degraus): nenhum alfabeto de verdade. O ombro esquerdo dele perdeu a última pedra, de propósito.

O arquivo tem **14 de altura**, 14,2 mil triângulos, cor e relevo de 1024 e brilho de 1024. No brilho estão a fresta do rosto (azul fria), a fechadura (violeta), a
fresta das portas do peito e as runas (coroa azul-violeta, ombros violeta).

### As regiões, medidas na altura 14 (x para os lados, y para cima, z para a frente)

| Parte | x | y | z | Para mexer |
|---|---|---|---|---|
| Queixo | ±0,64 | 9,24 a 9,99 | -0,73 a 0,29 | é solto da máscara: desce uns 0,35 girando em volta de (y 9,95, z -0,6); por trás dele já há luz |
| Máscara e elmo | ±1,07 | 9,1 a 12,3 | -2,1 a 0,4 | a cabeça inteira gira em volta de (y 9,3, z -0,9) |
| Coroa | ±2,5 | 9,7 a 14 | -1,9 a -0,9 | fica atrás do elmo; vai junto com a cabeça ou parada. A pedra solta e as lascas: y acima de 12,9 e x até 1,1 |
| Tronco | ±3 | 4,1 a 9,7 | -2,1 a 1,5 | |
| Fechadura | ±0,93 | 6,1 a 8,0 | 0,9 a 1,5 | o brilho dela está no centro (0; 7,05; 1,2) |
| Ombreiras | 2,5 a 5,7 | 7,0 a 9,9 | -2,3 a 0,3 | presas ao corpo; se o braço subir muito, podem girar um terço junto |
| Braço | 3 a 6,2 | 4,5 a 8,0 | -3,2 a 1,3 | eixo do ombro em (±3,6; 7,3; -1,0) |
| Antebraço e mão | 4,2 a 6,8 | 2,2 a 6,9 | -0,9 a 4,0 | eixo do cotovelo em (±4,9; 5,8; -1,3) e do punho em (±5,1; 5,5; 0,7) |
| Dedos | 4,2 a 6,8 | 2,2 a 4,6 | 1,6 a 4,0 | as pontas ficam a 2,2 do chão: girando o ombro uns 20 graus elas encostam |
| Muro | ±4,2 | 0 a 4,2 | -4,0 a 2,9 | parado, dentro da névoa |
| Manto | ±4,8 | 0,7 a 9,4 | -3,5 a -1,3 | só atrás: pode ondular pela altura |

### Os pesos já testados

Rodei isto no three.js r149, com o queixo abrindo, as mãos no chão e o braço direito apontando, visto de frente, de lado e por trás: nada do tronco, do muro ou do
manto é puxado junto. `rx(p, n, eixo, ângulo)` é a sua função; ângulo positivo leva a mão para baixo.

```glsl
float ab = abs(p.x), ld = sign(p.x), lim = 3.95 + .2 * (6.8 - p.y);
float capa = (p.z < -1.2 ? 1. : 0.) * (1. - smoothstep(lim, lim + .2, ab) * step(4.5, p.y));
float br = smoothstep(2.95, 3.2, ab) * smoothstep(7.05, 6.5, p.y) * (1. - capa) * max(step(4.3, p.y), step(.6, p.z)) * step(2., p.y);   /* braço e mão */
float co = (p.z < -.85 && p.z > -2. && p.y > 9.6 && ab < 2.55) ? 1. : 0.;                                                              /* coroa */
float cb = max(smoothstep(1.75, 1.45, ab) * smoothstep(9., 9.3, p.y) * step(-2.2, p.z), co);                                           /* cabeça com a coroa */
float qx = step(ab, .70) * smoothstep(10.02, 9.96, p.y) * step(9.2, p.y) * step(-.78, p.z);                                            /* queixo */
rx(p, n, vec3(0., 9.95, -.6), qx * .30 * uFala);          /* fala: 0 a 1 */
rx(p, n, vec3(0., 9.3, -.9), cb * .12);                   /* olha para baixo, para o jogador */
rx(p, n, vec3(ld * 4., 7., -1.), br * .5);                /* .5 = mãos no chão; -.75 = braço erguido, apontando */
```

Entre o braço e o tronco há um vão de verdade abaixo de y = 6,9 (o tronco termina em x = 2,7; o braço começa em 3,6).

## Os bichos do céu: `dragao.glb`, `gargula.glb`, `aguia.glb`, `grifo.glb`

Só de enfeite: passam voando no alto, brigam entre si e rugem. Cor de 512, sem relevo, de 5,2 a 5,7 mil triângulos e uns 270 KB cada. Brilho só no dragão
(olhos, boca e a garganta em brasa entre as escamas); nos outros a imagem de brilho é preta. Asas abertas na horizontal, pernas recolhidas, cauda reta para trás.

| Arquivo | Tamanho (x, y, z) | Meia envergadura | Peso da asa (o corpo fica de fora) |
|---|---|---|---|
| `dragao.glb` | 10,8 x 2,2 x 9,1 | 5,41 | `smoothstep(.36, .75, ab) * smoothstep(.80, .95, p.y)` |
| `gargula.glb` | 9,9 x 2,2 x 6,6 | 4,95 | `smoothstep(.34, .75, ab) * smoothstep(1.0, 1.1, p.y)` (os braços ficam abaixo disso) |
| `aguia.glb` | 12,9 x 1,6 x 5,4 | 6,45 | `smoothstep(.28, .62, ab) * step(-1.5, p.z) * smoothstep(.55, .75, p.y)` (atrás de z = -1,5 é o leque da cauda) |
| `grifo.glb` | 10,9 x 2,2 x 6,7 | 5,46 | `smoothstep(.32, .70, ab) * smoothstep(.85, 1.0, p.y)` |

Testados com a asa dobrando no ombro (12%), em 42% e em 62% da meia envergadura, para cima e para baixo: a membrana e as penas acompanham sem rasgar. O fogo do
dragão sai de (0; 1,25; 4,3), entre as duas mandíbulas. O chifre direito da gárgula é lascado de propósito.

## Como refazer

`fonte/guardiao.py` e `fonte/ceu.py` esculpem; `fonte/leve.py` acerta as faces e reduz as peças miúdas; `fonte/criatura_glb.py` assa e grava. O comando de cada um
está no começo do arquivo. O Guardião saiu com `--altura=14 --tri=14000 --passo=0.0145 --costas=.5 --angulo=78`; os do céu, com `--textura=512 --relevo=0 --passo=0.018
--angulo=75`, altura 2,2 (a águia, 1,6).
