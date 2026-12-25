# O Guardião do Limiar e os bichos do céu

Pedidos do Rone à conversa do MMO em 25/12/2026. **Criados para o jogo, não estão no livro.** Mesmo formato das outras criaturas: glTF binário sem
extensões, uma malha (`corpo`), um material, Y para cima, frente para +Z, base em y = 0, centro em x = z = 0.

## `guardiao.glb`

"Quando a pessoa entra no limiar aparece um guardião falando 'sou o guardião do limiar, o que querem aqui??'"

Ele é um portal com corpo de gente. O rosto e o peito são folhas de porta quase fechadas, com luz do outro lado; as ombreiras e a coroa são pedras de um
arco que se partiu, com a pedra do meio solta no ar; da cintura para baixo é um muro de portal quebrado, que some na névoa. As chaves estão no cinto. As
runas são inventadas (portas, chaves e degraus): nenhum alfabeto de verdade. O ombro esquerdo dele perdeu a última pedra, de propósito.

O arquivo tem **14 de altura**, 13,6 mil triângulos, cor e relevo de 1024 e brilho de 1024. No brilho estão a fresta do rosto (azul fria), a fechadura (violeta), a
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

Entre o braço e o tronco há um vão de verdade abaixo de y = 6,9 (o tronco termina em x = 2,7; o braço começa em 3,6).

## Os bichos do céu: `dragao.glb`, `grifo.glb`, `aguia.glb`, `gargula.glb`

Só de enfeite: passam voando no alto, brigam entre si e rugem. Até 6 mil triângulos, cor de 512, sem relevo; brilho de verdade só no dragão (olhos, boca
e a garganta em brasa entre as escamas), nos outros ele é preto. Asas abertas na horizontal, pernas recolhidas, cauda reta.
