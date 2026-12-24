# Os nove monstros comuns e os dois chefes do Livro II, em versão leve

> **Refeitos em 24/12/2026, à tarde:** braços, mãos, cabeças e lâminas saíam quase pretos por um erro na sombra dos cantos.
> Nomes, medidas e a frente são os mesmos: é só trocar os arquivos. O Caos e o Primeiro Irmão são novos.

Pedido da conversa do MMO em 24/12/2026: aparecem de 20 a 30 na tela do iPhone ao mesmo tempo. Mesma escultura,
corpo do mesmo tamanho, mesma origem e mesma frente (+Z) das completas, que continuam em `../`. Texturas de cor e de brilho
de 512, sem relevo e sem extensões; uma malha (`corpo`) e um material cada.

| Arquivo | Nome | Altura | Triângulos | Peso | Na completa | Peso da completa |
|---|---|---|---|---|---|---|
| `larva.glb` | Larva da Essência | 1,16 | 2.481 | 265 KB | 9.983 | 1040 KB |
| `esfera.glb` | Sentinela Esférica | 1,43 | 2.495 | 207 KB | 9.998 | 809 KB |
| `verme.glb` | Verme de Dentes | 1,43 | 2.491 | 194 KB | 9.982 | 903 KB |
| `sentinela.glb` | Sentinela do Vazio | 2,46 | 2.577 | 270 KB | 9.679 | 1071 KB |
| `raiz.glb` | Raiz Rastejante | 1,91 | 2.979 | 261 KB | 9.994 | 1255 KB |
| `eco.glb` | Eco Faminto | 1,96 | 2.491 | 192 KB | 9.987 | 714 KB |
| `fragmento.glb` | Fragmento Errante | 1,64 | 1.592 | 230 KB | 1.592 | 913 KB |
| `soldado.glb` | Soldado de Pedra | 2,57 | 2.996 | 248 KB | 9.996 | 1104 KB |
| `servo.glb` | Servo do Primeiro | 1,89 | 2.490 | 204 KB | 9.929 | 832 KB |
| `caos.glb` | Caos | 4,00 | 3.471 | 337 KB | 11.037 | 1327 KB |
| `primeiro.glb` | O Primeiro Irmão | 4,23 | 3.892 | 303 KB | 10.992 | 1013 KB |

A altura da Sentinela, do Soldado, do Servo e do Primeiro Irmão muda um pouco porque a malha leve encurta a ponta da espada e das asas;
o corpo é do mesmo tamanho (conferido pela superfície inteira, `leves_escala.py`).

O Fragmento já era leve de malha; nele só as texturas diminuíram.

Para refazer: `PY=python ./leves.sh PASTA` em `kravenox-jogo-casual/godot/ferramentas/esculpir` (uns 6 minutos).
