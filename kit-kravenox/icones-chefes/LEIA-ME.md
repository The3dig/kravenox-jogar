# Ícones da janela de chefes do MMO (1/1/2027)

O Rone achou os ícones da janela de chefes "bem simples". Estes dez entram no lugar: sete abas e três blocos, esculpidos na mesma oficina das relíquias e dos equipamentos.

| Arquivo | Tamanho | O que é |
|---|---|---|
| `chefes_mvp.webp` | 512 | coroa de ouro velho agarrada com garras num elmo rachado; a brasa aparece pela fenda |
| `chefes_mini.webp` | 512 | caveira de um chifre quebrado, testa trincada até o olho, brasa nas órbitas |
| `chefes_alfas.webp` | 512 | lobo alfa de frente, pelo em pé, cicatriz do olho ao focinho, presas à mostra |
| `chefes_silencio.webp` | 512 | o Primeiro Silêncio como ele é no jogo: capuz de breu, máscara lisa, auréola partida, verde-água na ponta do manto |
| `chefes_noite.webp` | 512 | a lua vermelha rachada, com um pedaço solto, e o Primeiro Devorador na frente (é o modelo `criaturas/devorador.glb`, o mesmo do jogo) |
| `chefes_cratera.webp` | 512 | a boca do Verme Colossal saindo da terra, quatro anéis de dentes, os quatro olhos amarelos |
| `chefes_catacumba.webp` | 512 | portão de ossos com a lanterna verde acesa |
| `chefes_historia.webp` | 256 | livro antigo aberto, com a fita marcando a página |
| `chefes_saque.webp` | 256 | baú pequeno aberto, com brilho de dentro |
| `chefes_missao.webp` | 256 | pergaminho com lacre de cera e uma adaga cravada |

## Como usar

- Fundo transparente. O objeto ocupa cerca de 88% do quadro e a luz vem de cima, à esquerda. A folha com os dez juntos é `icones-chefes.jpg`.
- Já vêm com um fio escuro fino e um halo discreto: não precisa de sombra nem de contorno no CSS.
- Foram conferidos a 90 e a 64 px, na plaquinha azul e no fundo escuro. Abaixo de uns 48 px os detalhes somem.
- Não há letra nenhuma: a escrita do livro e a do pergaminho são rabiscos.

## Como refazer

As esculturas estão em `fonte/chefes.py` e o acabamento em `fonte/fecha.py` (o modo de usar está no começo de cada um). O lobo usa pelo de verdade, fio a fio; para mudar o tamanho da juba, mexa em `h * .76` dentro de `alfas`.
