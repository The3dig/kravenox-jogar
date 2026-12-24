# As dez evoluções da Erya

> Feita em 24/12/2026. O Rone liberou seguir sem parar para aprovar ("Pode fazer não precisa mais pedir
> autorização", "Pode fazer tudo"); a folha foi mostrada a ele no mesmo dia. Liberada para o jogo.

`folha.jpg` mostra as dez lado a lado.

A ideia: no livro ela é a quinta marca, a **escolha**. O fio da evolução é o livro dela e as portas: primeiro
fechados, depois abertos, até a árvore que ninguém plantou, com as marcas dos quatro irmãos e, **no centro
delas, a quinta**.

| Nº | Nome | Quando (MMO) | Tamanho | O que mudou em relação à anterior |
|---|---|---|---|---|
| 01 | Quinta Marca | nível 20 | 0,80 | Vestido verde-escuro, cabelo preto até os pés, olhos brancos, o livro fechado e a marca na palma |
| 02 | Escolha Livre | nível 40 | 0,815 | O livro abre e as frases acendem; tiara fina, cinto e barra de ouro |
| 03 | E se Fosse Você? | renascimento | 0,83 | As quatro marcas em volta dela: a quinta é ela. Lascas nos ombros (é quando ela devolve o golpe) |
| 04 | Erya Renascida | 4ª classe | 0,845 | Manto com barra de ouro e os primeiros ramos da árvore subindo pelo vestido |
| 05 | Consequência | nível 140 | 0,855 | Páginas soltas no ar e os caminhos que se dividem no chão |
| 06 | Outro Caminho | nível 170 | 0,865 | A porta grande, aberta atrás dela |
| 07 | Mil Possibilidades | nível 200 | 0,88 | Portas pequenas em volta, cada uma com luz do outro lado (elas atacam junto) |
| 08 | Asas do Talvez | nível 230 | 0,90 | Asas feitas de páginas |
| 09 | Página em Branco | nível 260 | 0,92 | Coroa, asas maiores e o livro numa página em branco, que acende |
| 10 | A Escolha que Faltava | nível 300 | 0,94 | A árvore das portas atrás dela, com as quatro marcas nas cores dos irmãos e a dela no centro |

Luz das dez: `#023a1e` na raiz, `#04b45e` no meio, `#8dffc6` na ponta; atrás das portas, `#f4be5a`. Olhos:
`#e4fff5`. As quatro marcas: luz `#ffb52e`, sombra `#ff2a1c`, memória `#2ea4ff`, Vazio `#9a3cff`.

## De onde veio cada coisa

- **Do livro:** "Teria uns oito anos, cabelos escuros e olhos brancos" (Livro II, cap. 1). As quatro marcas "e, no
  centro delas, uma quinta marca" numa "árvore que ninguém havia plantado" (Livro I, cap. 35). O livro onde as
  frases aparecem sozinhas (II-32). "A Escolha que Faltava" é o título do cap. 38, quando a árvore brilha e "milhares
  de portas começaram a aparecer". A página em branco, "sem nenhuma frase", é do cap. 40 (II-40).
- **Do RPG do livro:** o vestido verde-escuro, a marca verde em cruz, Mil Possibilidades.
- **Do MMO:** Quinta Marca, Escolha Livre, E se Fosse Você?, Erya Renascida, Consequência, Outro Caminho, Asas do Talvez.
- **Criado agora:** a tiara, o halo, as portas em volta, as asas de páginas e a coroa. Se uma cena do livro
  descrever a Erya de outro jeito, vale o livro.
- Ela é uma **criança** de uns oito anos: vestido longo e largo até o chão, gola alta, mangas largas e nada justo,
  em todas as formas. Por favor, mantenha assim em trajes e efeitos.

## O modelo

Mesmas regras do Kravenox (`../../evolucoes/LEIA-ME.md`): glTF sem extensões, Y para cima, frente para
+Z, pés em y = 0, a mesma escala nas dez (para crescer, multiplique pela coluna "Tamanho"), os mesmos 18
ossos e as animações `parado` (2,4 s), `andando` (1,0 s) e `atacando` (0,9 s).

- **Malhas:** `corpo` (11,1 mil triângulos), `adornos` (faixa, manto, ramos, páginas, portas pequenas, caminhos),
  `marca` (a quinta marca da mão direita), `livro` (na mão esquerda) e, da 03 em diante, `asas` (halo, porta grande,
  asas e a árvore). As peças fora do corpo têm de 0,6 mil (01) a 9,1 mil triângulos (10); o arquivo mais
  pesado tem 2,1 MB.
- **As mãos:** `marca` no osso `mao_d` (é a arma) e `livro` no osso `mao_e`.
- **Ossos com outro papel:** `cauda1`, `cauda2` e `cauda3` são o cabelo comprido e saem da `cabeca`; `saia` gira as
  páginas e as portas pequenas; `asa_e` e `asa_d` são as asas. A porta grande e a árvore ficam no osso `raiz`.
- **De costas**, na 06 e na 07 a porta grande é só o batente e as folhas abertas: dá para ver a Erya através dela.
- `atacando` recolhe a marca e a empurra para a frente, com o livro firme. A mão chega na ponta perto de 0,47 s.

As figuras `frente.png`, `lado.png` e `costas.png` têm 1280 x 1280, fundo transparente e a mesma escala
das do Kravenox, com os pés em y = 1173.

## Como refazer ou mudar

```
python erya_formas.py --forma=9 --saida=fotos/9 --vistas=frente,lado,costas --w=1280
PY=python ./faz_heroi.sh erya fotos "0 3 6 9" "0 1 2 3 4 5 6 7 8 9"     # os dez .glb, cerca de 4 minutos
python folha_heroi.py fotos Erya folha.jpg
python kit_heroi.py fotos Erya ../erya
```

`../fonte/erya.py` tem o corpo, o cabelo e o vestido; `../fonte/erya_formas.py`, o que cada forma acrescenta.
