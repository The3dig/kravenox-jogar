# Kit mvps

Figuras em pé para o jogo, uma por vez. Cada uma tem três arquivos:

| Arquivo | O que é |
|---|---|
| `<nome>.glb` | malha única (`corpo`), sem osso, sem animação e sem imagem dentro. Metros, Y para cima, frente em +Z, pés em y = 0, centro em x = z = 0 |
| `<nome>_cor.webp` | cor, 1024 × 1024, sRGB, `flipY = false` |
| `<nome>_brilho.webp` | só o que acende, 512 × 512, sRGB, `flipY = false` |

## Como usar

- Material: o mesmo das criaturas (`MeshLambertMaterial` com `map`, `emissiveMap`, `emissive` branco e dois lados). As cores foram calibradas com a cor × 1,45 e a saturação em 0,82 que o jogo já usa.
- Para pulsar, basta variar `emissiveIntensity`: o brilho só tem o que deve acender.
- A sombra de contato já está pintada na cor.

## Figuras

| Nome | Altura | Pontos | O que pode mexer |
|---|---|---|---|
| `mvp_sentinela` | 3,4 m | 12.067 | o cristal no lugar do rosto pulsa (violeta); a capa e a tira da frente balançam; a mão esquerda segura o elmo e a direita a espada fincada: se mexer o braço, leve o objeto junto |
| `mvp_futuro` | 3,6 m | 12.788 | braços soltos do corpo, cauda para trás, pano na frente; a prata do peito e os olhos brancos acendem |
| `mvp_arauto` | 4 m | 9.923 | os quatro braços são soltos do tronco (dois para cima, dois para baixo); olhos, marca do peito e a raiz das placas acendem em vermelho |
| `mvp_ondas` | 6 m (5,9 de comprimento) | 11.239 | pescoço e dorso em arco saem da água: a base é cortada reta em y = 0; cabeça e pescoço balançam, o dorso sobe e desce; cristais (azul) e olhos (dourado) acendem |
| `mvp_ceifador` | 4,2 m | 12.902 | a sombra no peito aberto pulsa (vermelho); as correntes saem dos pulsos e as duas foices ficam na ponta dos braços de sombra, acima dos ombros: se mexer o braço, leve a corrente junto |
| `mvp_reipedra` | 4,4 m | 11.128 | lento e pesado: os quatro braços são soltos do tronco; só os olhos acendem (vermelho) |
| `mvp_primeirorei` | 3,8 m | 11.260 | cabelo, capa e túnica balançam; a espada está atravessada no peito e anda junto com o tronco; quase nada acende (um ponto mínimo nos olhos, que são pretos) |
| `mvp_ossos` | 3,6 m | 12.338 | braços soltos do corpo, mãos abertas; manto e saia balançam; só os olhos têm um fio de luz fria |
| `mvp_mao` | 6 m | 8.580 | os quatro dedos tocam o chão em y = 0 e a rachadura fica no alto, inclinada para a frente; os pedaços que faltam são de propósito; a beira da rachadura e dos cortes acende (violeta) |
| `mvp_ausencia` | 3,5 m | 8.238 | falta o antebraço esquerdo dele de propósito: a mão flutua, e deve andar junto com o braço; as lascas pretas em volta também são dele; só os olhos acendem (branco) |

## Fonte

`fonte/figura.py` é a base (tronco, chapas, pedra, cristal, mãos, panos) e cada figura tem o arquivo dela. O assado e a malha leve vêm de `../montarias/fonte/monta.py`.

    python fonte/sentinela.py --ver=foto.png        # quatro ângulos
    python fonte/sentinela.py --glb=PASTA           # os três arquivos
