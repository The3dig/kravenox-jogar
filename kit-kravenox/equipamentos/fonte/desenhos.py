# As folhas de papel dos equipamentos: páginas escritas à mão, com letra grande, borrão e linha riscada. python3 desenhos.py
# O texto é do começo do livro do Rone.
import os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); W, H = 1000, 1400
TXT = ('Thornox e Kravenox nasceram ligados por uma força que nenhum dos dois compreendia. Foram irmãos, companheiros e, segundo as lendas, os maiores guardiões que aquele mundo já conheceu, até o dia em que tudo mudou. '
       'O Grande Cisma dividiu o Reino, rompeu a Essência e deixou para trás um mundo que jamais voltou a ser inteiro. Séculos depois, um cristal negro rachou no fundo do Abismo Carmesim. '
       'Os dois cresceram juntos. Thornox aprendeu a proteger. Kravenox aprendeu a questionar. Foi a primeira rachadura. Depois vieram outras. Uma acusação. Uma batalha. Uma escolha. O céu se abriu naquela noite. ').split()
def pagina(sem, saida, corpo=54, capital=True):
    rs = random.Random(sem); a = Image.new('L', (W, H), 0); d = ImageDraw.Draw(a); f = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf', corpo); y, i = 110, rs.randrange(len(TXT))
    while y < H - 130:
        x = 95 + (190 if capital and y < 300 else 0) + rs.randint(-4, 6); fim = W - 95 - (rs.randint(150, 500) if rs.random() < .14 else 0)
        while x < fim:
            p = TXT[i % len(TXT)]; l = f.getlength(p + ' ')
            if x + l > W - 70: break
            t = Image.new('L', (int(l) + 20, corpo + 34), 0); ImageDraw.Draw(t).text((4, 4), p, font=f, fill=rs.randint(165, 255)); t = t.rotate(rs.uniform(-1.6, 1.6), Image.BICUBIC); a.paste(Image.composite(t, a.crop((x, y, x + t.width, y + t.height)), t), (x, y + rs.randint(-3, 3))); x += int(l); i += 1
        if rs.random() < .07: d.line((100, y + corpo * .62, x - 20, y + corpo * .55), fill=235, width=6)
        y += int(corpo * 1.36)
    if capital:
        g = ImageFont.truetype(AQ + '/../../../../kravenox-jogo-casual/godot/fontes/cinzel.ttf', 210); d.rectangle((92, 104, 268, 296), outline=255, width=7); b = d.textbbox((0, 0), 'K', font=g); d.text((180 - (b[0] + b[2]) / 2, 200 - (b[1] + b[3]) / 2), 'K', font=g, fill=255)
    for _ in range(5): r = rs.randint(5, 34); x, y = rs.randint(80, W - 80), rs.randint(80, H - 80); d.ellipse((x - r, y - r, x + r, y + r), fill=235); [d.ellipse((x + (dx := rs.randint(-3 * r, 3 * r)) - (q := rs.randint(2, max(3, r // 4))), y + (dy := rs.randint(-3 * r, 3 * r)) - q, x + dx + q, y + dy + q), fill=225) for _k in range(7)]
    a = a.filter(ImageFilter.GaussianBlur(.8)); os.makedirs(AQ + '/desenhos', exist_ok=True); a.save('%s/desenhos/%s' % (AQ, saida), optimize=True); print(saida, os.path.getsize('%s/desenhos/%s' % (AQ, saida)) // 1024, 'KB')
def relogio():
    """mostrador de relógio: algarismos inventados pelo traço (só riscos), marcas e o miolo aberto"""
    import math; S = 1000; a = Image.new('L', (S, S), 0); d = ImageDraw.Draw(a); c = S / 2
    for r, w in ((470, 10), (452, 4), (330, 5), (190, 4)): d.ellipse((c - r, c - r, c + r, c + r), outline=255, width=w)
    for k in range(60): g = math.radians(6 * k); r0 = 430 if k % 5 else 412; d.line((c + math.sin(g) * r0, c - math.cos(g) * r0, c + math.sin(g) * 450, c - math.cos(g) * 450), fill=255, width=4 if k % 5 else 11)
    f = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf', 96)
    for k, n in enumerate(('XII', 'I', 'II', 'III', 'IIII', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI')): g = math.radians(30 * k); t = Image.new('L', (260, 130), 0); q = ImageDraw.Draw(t); q.text((130, 62), n, font=f, fill=255, anchor='mm'); t = t.rotate(-30 * k, Image.BICUBIC, expand=True); x, y = c + math.sin(g) * 374 - t.width / 2, c - math.cos(g) * 374 - t.height / 2; a.paste(Image.composite(t, a.crop((int(x), int(y), int(x) + t.width, int(y) + t.height)), t), (int(x), int(y)))
    a.save(AQ + '/desenhos/relogio.png', optimize=True); print('relogio')
if __name__ == '__main__': pagina(3, 'pagina-1.png'); pagina(8, 'pagina-2.png', 60, False); relogio()
