# Os desenhos que vão na superfície das relíquias: a última linha (letra inventada, que não se lê) e o verso das cartas da Cripta.   python3 desenhos.py
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
P = os.path.dirname(os.path.abspath(__file__)) + '/desenhos/'
def linha():
    rs = np.random.RandomState(12); W, H = 2400, 200; im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im); x = 90.0; y0 = 118
    while x < W - 130:
        n = rs.randint(3, 8); pts = []
        for k in range(n):      # uma palavra: laços e hastes ligados, sem letra de alfabeto nenhum
            w, h = rs.uniform(20, 34), rs.choice([34, 38, 74, -46], p=[.4, .3, .2, .1]); t = np.linspace(0, 1, 16); pts += [(x + w * a + 9 * math.sin(a * 6.28 + k), y0 - h * math.sin(a * math.pi) ** 1.3 + 4 * math.sin(k * 2)) for a in t]; x += w
        q = np.array(pts); s = np.linalg.norm(np.diff(q, axis=0), axis=1); g = np.arctan2(np.diff(q[:, 1]), np.diff(q[:, 0]))
        for a, b, an in zip(q[:-1], q[1:], g): r = 1.6 + 4.4 * abs(math.sin(an - .7)); [d.ellipse([*(a + (b - a) * u - r), *(a + (b - a) * u + r)], fill=255) for u in np.linspace(0, 1, 6)]
        x += rs.uniform(26, 40)
    im.filter(ImageFilter.GaussianBlur(.8)).save(P + 'linha.png')
def carta():
    W, H = 500, 760; im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im); [d.rounded_rectangle([a, a, W - a, H - a], 34 - a // 3, outline=255, width=w) for a, w in ((26, 9), (44, 3))]; c = (W / 2, H / 2)
    for k in range(16): a = k * math.pi / 8; r = 150 if k % 2 else 200; d.line([(c[0] + 62 * math.cos(a), c[1] + 62 * math.sin(a)), (c[0] + r * math.cos(a), c[1] + r * math.sin(a) * 1.25)], fill=255, width=6)
    d.ellipse([c[0] - 58, c[1] - 36, c[0] + 58, c[1] + 36], outline=255, width=8); d.ellipse([c[0] - 20, c[1] - 20, c[0] + 20, c[1] + 20], fill=255)
    for sx in (0, 1):
        for sy in (0, 1): x, y = (88 if sx == 0 else W - 88), (96 if sy == 0 else H - 96); d.polygon([(x, y - 26), (x + 20, y), (x, y + 26), (x - 20, y)], outline=255, width=5)
    im.filter(ImageFilter.GaussianBlur(.6)).save(P + 'carta.png')
if __name__ == '__main__': os.makedirs(P, exist_ok=True); linha(); carta(); print(os.listdir(P))
