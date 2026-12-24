# A folha das dez formas de um herói, no jeito da folha do Kravenox.
# python3 folha_heroi.py FOTOS TITULO SAIDA.jpg   (FOTOS/0..9/tres.png, feitas por thornox_formas.py)
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage as nd
P, TIT, O = sys.argv[1:4]; AQUI = os.path.dirname(os.path.abspath(__file__)); L = next(d for d in (AQUI + '/letras/', '/home/user/kravenox-jogo-casual/godot/fontes/') if os.path.isdir(d)); fc = lambda t: ImageFont.truetype(L + 'cinzel.ttf', t); fa = lambda t: ImageFont.truetype(L + 'alegreya-sans-bold.ttf', t)
import re
NOMES = eval(re.search(r"NOMES = (\[.*?\])\n", open(AQUI + '/' + {'A Mãe': 'mae'}.get(TIT, TIT.lower()) + '_formas.py').read(), re.S)[1]); W, H = 3200, 1840
TEMA = {'Thornox': dict(luz='ouro', fundo=(9, 12, 24), centro=(12, 22, 44), moldura=(110, 92, 44), titulo=(255, 196, 74), sub=(150, 184, 240), nivel=(255, 206, 110), clarao=((60, 110, 230), (222, 150, 40))),
        'Lyra': dict(luz='azul', fundo=(10, 11, 22), centro=(16, 24, 46), moldura=(92, 112, 150), titulo=(206, 236, 255), sub=(222, 190, 120), nivel=(150, 214, 255), clarao=((150, 120, 84), (60, 150, 235))),
        'Seraphyne': dict(luz='roxo', fundo=(12, 9, 21), centro=(27, 17, 46), moldura=(112, 98, 150), titulo=(238, 226, 255), sub=(214, 150, 170), nivel=(206, 170, 255), clarao=((140, 30, 62), (120, 62, 235))),
        'Erya': dict(luz='verde', fundo=(8, 14, 13), centro=(12, 36, 28), moldura=(96, 118, 88), titulo=(210, 255, 228), sub=(232, 214, 150), nivel=(160, 240, 196), clarao=((26, 112, 74), (206, 170, 80)), zoom=1.14),
        'A Mãe': dict(luz='rosa', fundo=(16, 11, 17), centro=(44, 26, 36), moldura=(140, 108, 112), titulo=(255, 236, 226), sub=(214, 190, 240), nivel=(255, 206, 190), clarao=((150, 104, 160), (240, 150, 120)))}[TIT]      # as cores da folha de cada herói
def foto(f):
    """contraste local e o clarão das partes acesas"""
    a = np.asarray(Image.open(f).convert('RGBA')).astype(np.float32) / 255; a[..., :3] *= a[..., 3:]; al, c = a[..., 3:], a[..., :3]; z = a.shape[1] / 1000; viva = c.max(2) - c.min(2); lum = c @ np.array([.3, .59, .11], np.float32); quente = np.clip((c[..., 1] - c[..., 0] - .24) / .22, 0, 1) * np.clip((lum - .26) / .16, 0, 1) if TEMA['luz'] == 'verde' else np.clip((c[..., 0] - c[..., 1] - .12) / .16, 0, 1) * np.clip((lum - .50) / .16, 0, 1) if TEMA['luz'] == 'rosa' else np.clip((c[..., 0] - c[..., 2] - .22) / .25, 0, 1) if TEMA['luz'] == 'ouro' else np.clip((c[..., 2] - c[..., 1] - .30) / .22, 0, 1) * np.clip((lum - .20) / .16, 0, 1) if TEMA['luz'] == 'roxo' else np.clip((c[..., 2] - c[..., 0] - .26) / .22, 0, 1) * np.clip((lum - .34) / .16, 0, 1); ac = c * (np.clip((lum - .30) / .22, 0, 1) * np.clip((viva - .25) / .2, 0, 1) * quente)[..., None]
    halo = sum(nd.gaussian_filter(ac, (s * z, s * z, 0)) * g for s, g in ((4, .30), (13, .34), (30, .34))); A = al + np.clip(halo.max(2, keepdims=True), 0, .7) * (1 - al); med = nd.gaussian_filter(c, (14 * z, 14 * z, 0)) / np.maximum(nd.gaussian_filter(al, (14 * z, 14 * z, 0)), .05) * al; C = np.minimum(c + (c - med) * .22 + halo * (.22 + .78 * (1 - al)), A); o = np.dstack([np.where(A > 1e-3, C / np.maximum(A, 1e-3), 0), A]); return Image.fromarray((o.clip(0, 1) * 255 + .5).astype(np.uint8), 'RGBA')
y, x = np.mgrid[0:H, 0:W]; b = np.zeros((H, W, 3), np.float32) + np.array(TEMA['fundo']); b += np.exp(-((x - W / 2) / 2000) ** 2 - ((y - H * .45) / (H * .55)) ** 2)[..., None] * np.array(TEMA['centro']); b += np.random.default_rng(3).normal(0, 1.2, (H, W, 1)); im = Image.fromarray(b.clip(0, 255).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(im)
for q in ((40, 40, W - 40, H - 40), (50, 50, W - 50, H - 50)): d.rectangle(q, outline=TEMA['moldura'], width=2)
d.text((W / 2, 138), TIT.upper(), font=fc(112), fill=TEMA['titulo'], anchor='mm', stroke_width=3, stroke_fill=(8, 8, 16)); d.text((W / 2, 232), 'EVOLUÇÃO NO REINO QUEBRADO ONLINE', font=fc(44), fill=TEMA['sub'], anchor='mm')
z_ = int(800 * TEMA.get('zoom', 1))
for lin, (base, lado) in enumerate(((880, z_), (1650, z_))):
    for k in range(5):
        n = lin * 5 + k; cx = 60 + (W - 120) * (k + .5) / 5; m = foto(f'{P}/{n}/tres.png'); m = m.resize((lado, lado), Image.LANCZOS); pe = int(lado * (.5 + 4.60 / 11.2))      # onde ficam os pés na foto
        g = Image.new('L', (1000, 920), 0); ImageDraw.Draw(g).ellipse((290, 270, 710, 650), fill=52 + 8 * n); g = g.filter(ImageFilter.GaussianBlur(66)); im.paste(Image.new('RGBA', g.size, TEMA['clarao'][n // 5] + (255,)), (int(cx - 500), int(base - 760)), g)
        s = Image.new('L', (380, 60), 0); ImageDraw.Draw(s).ellipse((40, 16, 340, 44), fill=200); s = s.filter(ImageFilter.GaussianBlur(9)); im.paste(Image.new('RGBA', s.size, (0, 0, 0, 255)), (int(cx - 190), int(base - 36)), s); im.alpha_composite(m, (int(cx - lado / 2), int(base - pe))) if cx - lado / 2 >= 0 and cx + lado / 2 <= W else im.alpha_composite(m.crop((max(0, int(lado / 2 - cx)), 0, min(lado, int(W - cx + lado / 2)), lado)), (max(0, int(cx - lado / 2)), int(base - pe)))
for n in range(10):
    k, base = n % 5, (880, 1650)[n // 5]; cx = 60 + (W - 120) * (k + .5) / 5; d = ImageDraw.Draw(im); d.text((cx, base + 46), NOMES[n][0], font=fa(42), fill=(248, 242, 230), anchor='mm', stroke_width=3, stroke_fill=(6, 8, 16)); d.text((cx, base + 94), NOMES[n][1], font=fa(33), fill=TEMA['nivel'], anchor='mm', stroke_width=2, stroke_fill=(6, 8, 16))
im.convert('RGB').save(O, quality=93); print(im.size, os.path.getsize(O) // 1024, 'KB')
