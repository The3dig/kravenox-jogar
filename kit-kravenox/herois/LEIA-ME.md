# Heróis do Reino Quebrado Online em 3D

Pedido do Rone em 23/12/2026: os cinco heróis do MMO no mesmo molde do Kravenox (`../evolucoes`), cada um
com dez evoluções e do seu jeito. Desde 24/12/2026 o Quadros do Cisma também usa as figuras ("pode juntar
os jogos, quem manda é o livro").

| Herói | Pasta | Como está |
|---|---|---|
| Thornox | `thornox/` | dez formas prontas e **aprovadas pelo Rone** em 23/12/2026 |
| Lyra | `lyra/` | dez formas prontas e **aprovadas pelo Rone** em 24/12/2026 |
| Seraphyne | `seraphyne/` | dez formas prontas e **aprovadas pelo Rone** em 24/12/2026 |
| Erya | `erya/` | dez formas prontas em 24/12/2026; o Rone liberou seguir sem parar para aprovar |
| A Mãe | `mae/` | dez formas prontas em 24/12/2026; o Rone liberou seguir sem parar para aprovar |

As dez evoluções seguem as missões do MMO: níveis 20 e 40, renascimento, 4ª classe e níveis 140, 170,
200, 230, 260 e 300.

- `fonte/`: os programas que fazem tudo. `esqueleto_kravenox.py` é a cópia do esqueleto do Kravenox.
- **O clipe `andando` balança demais, "igual João bobo" (Rone, 25/12).** O MMO calcula um andar e uma corrida melhores por cima do
  mesmo esqueleto, em `mmo/3d/andar.js` (na `main` deste repositório). Prefira esse caminho ao clipe que vem no `.glb`.
- `antes/`: a primeira versão do Thornox, copiada da estátua (rosto claro e sorriso). O Rone não gostou:
  "tem muito cara de bobão". Fica guardada, não é para usar. As letras em `fonte/letras` têm licença livre (`OFL.txt`).
