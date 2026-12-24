# As dez evoluções da Mãe

> Feita em 24/12/2026. O Rone liberou seguir sem parar para aprovar ("Pode fazer não precisa mais pedir
> autorização", "Pode fazer tudo"); a folha foi mostrada a ele no mesmo dia. Liberada para o jogo.

`folha.jpg` mostra as dez lado a lado.

A ideia: no livro ela passou milênios presa, na árvore de cristal branco e nas correntes do Entre, que "ficaram
brancas" quando ela escolheu. Aqui **tudo o que a prendia passa a lutar com ela**, até o tronco se abrir ao meio
e ela sair de dentro.

| Nº | Nome | Quando (MMO) | Tamanho | O que mudou em relação à anterior |
|---|---|---|---|---|
| 01 | Lâmina de Auren | nível 20 | 0,92 | Vestido creme, trança no ombro, diadema, a lâmina antiga e o resto das correntes nos pulsos |
| 02 | Guardiã do Entre | nível 40 | 0,93 | Peitoral de aço claro, uma ombreira e as letras da lâmina acesas |
| 03 | Correntes Brancas | renascimento | 0,94 | As correntes voam em volta dela, com ponta de lâmina (é quando ela devolve o golpe) |
| 04 | Mãe do Recomeço | 4ª classe | 0,955 | Capa lilás com forro cor de manhã, a segunda ombreira e os cristais da árvore nos ombros |
| 05 | Promessa | nível 140 | 0,965 | Doze estrelas em volta da cabeça e luz nos fios da lâmina |
| 06 | De Pé | nível 170 | 0,975 | Os cristais da árvore sobem do chão atrás dela |
| 07 | Estilhaços de Auren | nível 200 | 0,99 | Seis lâminas menores no ar (elas atacam junto) |
| 08 | Asas de Mãe | nível 230 | 1,01 | Asas de penas, em arco, que abraçam |
| 09 | Por Meus Filhos | nível 260 | 1,03 | Coroa, asas maiores e as quatro luzes dos filhos na mão estendida |
| 10 | A Primeira Mãe | nível 300 | 1,05 | O tronco de cristal aberto ao meio, com ela saindo de dentro |

Luz das dez: `#a03c28` na raiz, `#ff8a62` no meio, `#ffe4d6` na ponta. Olhos: `#ffc24a`. As luzes dos filhos têm as
cores das marcas: Thornox `#ffb52e`, Kravenox `#ff2a1c`, Lyra `#2ea4ff`, Seraphyne `#9a3cff`.

## De onde veio cada coisa

- **Do livro:** "cabelos longos, olhos cansados e um sorriso triste" (Livro II, cap. 11); a "árvore de tronco de
  cristal branco" com ela dentro (Livro I, cap. 23); as correntes que "ficaram brancas" (II-12); "a mãe pegou uma
  antiga lâmina" (II-13); "A mãe permaneceu de pé" (II-13); a mão estendida é o "Venha" (I-13); "a primeira mãe" é
  como ela se apresenta (I-12).
- **Do RPG do livro:** cabelo lilás, diadema de ouro, olhos dourados e vestido creme.
- **Do MMO:** Lâmina de Auren, Guardiã do Entre, Mãe do Recomeço, De Pé, Estilhaços de Auren, Por Meus Filhos.
- **Criado agora:** a trança, a armadura, as doze estrelas, as asas e a coroa. Se uma cena do livro descrever a
  Mãe de outro jeito, vale o livro.

## O modelo

Mesmas regras do Kravenox (`../../evolucoes/LEIA-ME.md`): glTF sem extensões, Y para cima, frente para
+Z, pés em y = 0, a mesma escala nas dez (para crescer, multiplique pela coluna "Tamanho"), os mesmos 18
ossos e as animações `parado` (2,4 s), `andando` (1,0 s) e `atacando` (0,9 s).

- **Malhas:** `corpo` (11,3 mil triângulos), `lamina` (a espada, no osso `mao_d`: é a arma), `adornos` (diadema,
  armadura, correntes, capa, estilhaços), `asas` (da 05 em diante: estrelas, cristais, asas e o tronco) e `filhos`
  (as quatro luzes, no osso `mao_e`, só na 09 e na 10). As peças fora do corpo têm de 1,0 mil (01) a 10,3 mil
  triângulos (10); o arquivo mais pesado tem 2,5 MB.
- **Ossos com outro papel:** `cauda1`, `cauda2` e `cauda3` são o cabelo comprido e saem da `cabeca`; `saia` gira as
  correntes e os estilhaços; `asa_e` e `asa_d` são as asas. Os cristais e o tronco ficam no osso `raiz`.
- `atacando` ergue a lâmina, avança um passo e corta de cima para baixo. O corte passa perto de 0,47 s.

As figuras `frente.png`, `lado.png` e `costas.png` têm 1280 x 1280, fundo transparente e a mesma escala
das do Kravenox, com os pés em y = 1173.

## Como refazer ou mudar

```
python mae_formas.py --forma=9 --saida=fotos/9 --vistas=frente,lado,costas --w=1280
PY=python ./faz_heroi.sh mae fotos "0 3 6 9" "0 1 2 3 4 5 6 7 8 9"     # os dez .glb, cerca de 4 minutos
python folha_heroi.py fotos "A Mãe" folha.jpg
python kit_heroi.py fotos "A Mãe" ../mae
```

`../fonte/mae.py` tem o corpo, o cabelo e o vestido; `../fonte/mae_formas.py`, o que cada forma acrescenta.
