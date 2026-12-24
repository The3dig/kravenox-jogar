# As dez evoluções da Seraphyne

> **Aprovada pelo Rone em 24/12/2026** ("Pode fazer não precisa mais pedir autorização"). Liberada para o jogo.

`folha.jpg` mostra as dez lado a lado.

A ideia: no livro ela foi criada para ser a chave e tomar o lugar dos irmãos, e carrega o Vazio. Aqui a
**marca vermelha, que é a ordem que lhe deram, vai virando violeta e depois branca**, enquanto a pequena
escuridão da palma cresce até virar um eclipse inteiro atrás dela.

| Nº | Nome | Quando (MMO) | Tamanho | O que mudou em relação à anterior |
|---|---|---|---|---|
| 01 | Mãos do Vazio | nível 20 | 0,90 | Armadura negra com fio de prata, a marca vermelha e a escuridão na palma |
| 02 | Espelho do Vazio | nível 40 | 0,915 | Diadema de prata, um aro na escuridão e cacos de espelho em volta |
| 03 | Fronteira | renascimento | 0,93 | Cristais nos ombros e a barreira de placas do lado (é quando ela devolve o golpe) |
| 04 | Seraphyne do Ciclo | 4ª classe | 0,945 | Capa longa, lua de prata na testa e três lâminas curvas; a armadura acende nas gravações |
| 05 | Correntes do Vazio | nível 140 | 0,955 | Correntes de luz no braço e na cintura, círculo no chão |
| 06 | Silêncio | nível 170 | 0,965 | Lua negra atrás da cabeça |
| 07 | Mil Reflexos | nível 200 | 0,98 | Cacos de espelho girando em volta (eles atacam junto) |
| 08 | Asas de Cristal | nível 230 | 1,00 | Asas de lâminas de cristal, soltas do corpo |
| 09 | Fome do Vazio | nível 260 | 1,02 | Coroa de espinhos negros, asas maiores e a sombra viva subindo do chão |
| 10 | A Última Filha | nível 300 | 1,04 | O eclipse inteiro atrás dela; a marca fica branca |

## De onde veio cada coisa

- **Do livro** (`biblia/personagens.md`, repositório `Gibi-kravenox-`): a "Mulher de Armadura Negra", com
  longos cabelos prateados e a marca do Kravenox na testa (I-14); feita para substituir os irmãos (I-18);
  carrega o Vazio e parte para segurar a fronteira (II-20). Mãos do Vazio e Espelho do Vazio são técnicas dela.
- **Do RPG do livro:** olhos roxos, marca vermelha, a "pequena escuridão" que gira na palma, "e você é a última".
- **Do MMO:** os nomes Mãos do Vazio, Espelho do Vazio, Seraphyne do Ciclo, Correntes do Vazio, Asas de
  Cristal e Fome do Vazio.
- **Criado agora:** o diadema, a barreira, a lua, as lâminas, a coroa, o eclipse e a marca que muda de cor.

## O modelo

Mesmas regras do Kravenox (`../../evolucoes/LEIA-ME.md`): glTF sem extensões, Y para cima, frente para
+Z, pés em y = 0, a mesma escala nas dez (para crescer, multiplique pela coluna "Tamanho"), os mesmos 18
ossos e as animações `parado` (2,4 s), `andando` (1,0 s) e `atacando` (0,9 s).

- **Malhas:** `corpo` (11,3 mil triângulos: cabeça, cabelo, malha escura, armadura e saia), `adornos`
  (diadema, cristais, capa, lâminas, correntes, cacos), `esfera` (a escuridão da palma), `barreira` (as
  placas do lado, só da 03 à 06) e, da 04 em diante, `asas` (lâminas, lua, asas e o eclipse). As peças fora do
  corpo têm de 0,4 mil (01) a 7,5 mil triângulos (10); o arquivo mais pesado tem 2,2 MB.
- **A arma é a `esfera`:** malha separada, presa no osso `mao_d`. Esconda se o jogo já põe a arma na mão. A
  `barreira` fica no osso `mao_e`.
- **Ossos com outro papel:** `cauda1`, `cauda2` e `cauda3` são o cabelo comprido e saem da `cabeca`; `saia`
  gira os cacos soltos; `asa_e` e `asa_d` são as asas de cristal.
- **Materiais:** `corpo` (cor, brilho e relevo, 1024) e `luz` (duas réguas de cor de 256 x 64).
- `atacando` recolhe a escuridão junto ao peito, avança um passo e a lança com a palma aberta. A mão chega
  na ponta perto de 0,50 s.
- As cores foram acertadas com a luz do MMO (hemisfério 0,6, sol 1,7, ACES, exposição 1).

Luz das dez: `#22085e` na raiz, `#7a22f0` no meio, `#dcb8ff` na ponta. Olhos: `#a04cff`.

As figuras `frente.png`, `lado.png` e `costas.png` têm 1280 x 1280, fundo transparente e a mesma escala
das do Kravenox, com os pés em y = 1173.

## Como refazer ou mudar

```
python seraphyne_formas.py --forma=9 --saida=fotos/9 --vistas=frente,lado,costas --w=1280
PY=python ./faz_heroi.sh seraphyne fotos "0 3 6 9" "0 1 2 3 4 5 6 7 8 9"     # os dez .glb, cerca de 4 minutos
python folha_heroi.py fotos Seraphyne folha.jpg
python kit_heroi.py fotos Seraphyne ../seraphyne
```

Os programas estão em `../fonte`: `seraphyne.py` (corpo, cabelo, armadura), `seraphyne_formas.py` (o que cada
forma acrescenta), `placas.py` (chapas de armadura), `rosto.py` (o rosto pintado) e `menina_glb.py` (o exportador).
