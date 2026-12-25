# Skins, mascotes, caminhos e trajes do Quadros do Cisma

Feitos em 25/12/2026 para a loja do **Quadros do Cisma**, a partir da mesma escultura do Kravenox que está em `../herois` e `../evolucoes`.
`folha.jpg` mostra as 35 skins. Se o MMO quiser alguma, use a daqui em vez de fazer outra.

| Pasta | O que tem |
|---|---|
| `figuras/` | 35 skins de frente, fundo transparente, uns 480 x 600. O pé fica no meio da borda de baixo |
| `passos/` | as mesmas skins andando: nove quadros lado a lado (0 a 7 = uma volta de dois passos; 8 = parado), vistas em três quartos, olhando para a direita |
| `trajes/` | outra roupa para o Thornox, a Lyra, a Seraphyne, a Erya e a Mãe |
| `mascotes/` | seis mascotes, para flutuar ao lado do herói |
| `caminhos/` | quatro pisos |
| `medidas.json` | nome em português e inglês, o que é cada um, tamanho e onde fica o pé |

**Como usar os passos:** cada quadro tem `largura` x `altura`, com o pé em `pe` (contado do canto de cima, à esquerda, do quadro). Uma volta completa
são oito quadros. No Quadros do Cisma o quadro muda a cada 4 pontos de tela andados, com o boneco de uns 68 pontos de altura. Para olhar para o outro lado, espelhe.

**O que veio do livro:** Rei dos Espinhos (I-33), Kravenox do Futuro (I-19), Rei do Último Mundo (II-18), O Silêncio (II-37), o Primeiro Rei (II-6), o Último Rei
(II-3), o Rei das Asas (II-4), Thornox da Ausência (II-34), Thornox da Coroa de Ossos (II-2) e os mascotes. As outras skins e os trajes das irmãs são só visual:
não valem como fato da história.

**Letras e símbolos gravados são inventados.** Não troque por alfabeto que existe nem por sol de raios quebrados, que lembra um emblema de ódio.

As versões grandes e o programa que esculpe estão em `kravenox-jogo-casual/godot/ferramentas/esculpir` (`skins3d.py`, `desenhos.py`, `mascotes.py`,
`caminhos.py`, `trajes_familia.py`). Para atualizar esta pasta: `kit_skins.py`.
