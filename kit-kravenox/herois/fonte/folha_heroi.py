# A folha das dez formas de um herói, no jeito da folha do Kravenox.
# python3 folha_heroi.py FOTOS TITULO SAIDA.jpg   (FOTOS/0..9/tres.png, feitas por thornox_formas.py)
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage as nd
P, TIT, O = sys.argv[1:4]; AQUI = os.path.dirname(os.path.abspath(__file__)); L = next(d for d in (AQUI + '/letras/', '/home/user/kravenox-jogo-casual/godot/fontes/') if os.path.isdir(d)); fc = lambda t: ImageFont.truetype(L + 'cinzel.ttf', t); fa = lambda t: ImageFont.truetype(L + 'alegreya-sans-bold.ttf', t)
import re
NOMES = eval(re.search(r"NOMES = (\[.*?\])\n", open(AQUI + '/' + TIT.lower() + '_formas.py').read(), re.S)[1]); W, H = 3200, 1840
def foto(f):
    """contraste local e o clarão das partes acesas"""
    a = np.asarray(Image.open(f).convert('RGBA')).astype(np.float32) / 255; a[..., :3] *= a[..., 3:]; al, c = a[..., 3:], a[..., :3]; z = a.shape[1] / 1000; viva = c.max(2) - c.min(2); lum = c @ np.array([.3, .59, .11], np.float32); quente = np.clip((c[..., 0] - c[..., 2] - .22) / .25, 0, 1); ac = c * (np.clip((lum - .30) / .22, 0, 1) * np.clip((viva - .25) / .2, 0, 1) * quente)[..., None]
    halo = sum(nd.gaussian_filter(ac, (s * z, s * z, 0)) * g for s, g in ((4, .30), (13, .34), (30, .34))); A = al + np.clip(halo.max(2, keepdims=True), 0, .7) * (1 - al); med = nd.gaussian_filter(c, (14 * z, 14 * z, 0)) / np.maximum(nd.gaussian_filter(al, (14 * z, 14 * z, 0)), .05) * al; C = np.minimum(c + (c - med) * .22 + halo * (.22 + .78 * (1 - al)), A); o = np.dstack([np.where(A > 1e-3, C / np.maximum(A, 1e-3), 0), A]); return Image.fromarray((o.clip(0, 1) * 255 + .5).astype(np.uint8), 'RGBA')
y, x = np.mgrid[0:H, 0:W]; b = np.zeros((H, W, 3), np.float32) + np.array((9, 12, 24)); b += np.exp(-((x - W / 2) / 2000) ** 2 - ((y - H * .45) / (H * .55)) ** 2)[..., None] * np.array((12, 22, 44)); b += np.random.default_rng(3).normal(0, 1.2, (H, W, 1)); im = Image.fromarray(b.clip(0, 255).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(im)
for q in ((40, 40, W - 40, H - 40), (50, 50, W - 50, H - 50)): d.rectangle(q, outline=(110, 92, 44), width=2)
d.text((W / 2, 138), TIT.upper(), font=fc(112), fill=(255, 196, 74), anchor='mm', stroke_width=3, stroke_fill=(30, 16, 2)); d.text((W / 2, 232), 'EVOLUÇÃO NO REINO QUEBRADO ONLINE', font=fc(44), fill=(150, 184, 240), anchor='mm')
for lin, (base, lado) in enumerate(((880, 800), (1650, 800))):
    for k in range(5):
        n = lin * 5 + k; cx = 60 + (W - 120) * (k + .5) / 5; m = foto(f'{P}/{n}/tres.png'); m = m.resize((lado, lado), Image.LANCZOS); pe = int(lado * (.5 + 4.60 / 11.2))      # onde ficam os pés na foto
        g = Image.new('L', (1000, 920), 0); ImageDraw.Draw(g).ellipse((290, 270, 710, 650), fill=52 + 8 * n); g = g.filter(ImageFilter.GaussianBlur(66)); im.paste(Image.new('RGBA', g.size, (60, 110, 230, 255) if n < 5 else (222, 150, 40, 255)), (int(cx - 500), int(base - 760)), g)
        s = Image.new('L', (380, 60), 0); ImageDraw.Draw(s).ellipse((40, 16, 340, 44), fill=200); s = s.filter(ImageFilter.GaussianBlur(9)); im.paste(Image.new('RGBA', s.size, (0, 0, 0, 255)), (int(cx - 190), int(base - 36)), s); im.alpha_composite(m, (int(cx - lado / 2), int(base - pe))) if cx - lado / 2 >= 0 and cx + lado / 2 <= W else im.alpha_composite(m.crop((max(0, int(lado / 2 - cx)), 0, min(lado, int(W - cx + lado / 2)), lado)), (max(0, int(cx - lado / 2)), int(base - pe)))
for n in range(10):
    k, base = n % 5, (880, 1650)[n // 5]; cx = 60 + (W - 120) * (k + .5) / 5; d = ImageDraw.Draw(im); d.text((cx, base + 46), NOMES[n][0], font=fa(42), fill=(248, 242, 230), anchor='mm', stroke_width=3, stroke_fill=(6, 8, 16)); d.text((cx, base + 94), NOMES[n][1], font=fa(33), fill=(255, 206, 110), anchor='mm', stroke_width=2, stroke_fill=(6, 8, 16))
im.convert('RGB').save(O, quality=93); print(im.size, os.path.getsize(O) // 1024, 'KB')
