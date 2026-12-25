# As folhas das relíquias, com nome, dono e lenda.   python3 folhas.py PASTA_DAS_FONTES      (lê ../512 e ../128, escreve ../folha-*.jpg)
# Nomes, donos e lendas são do pedido da conversa do MMO (mmo/PEDIDO_ARTE.md, no ramo main); ficam em reliquias.json.
import json, os, sys, textwrap
from PIL import Image, ImageDraw, ImageFont
AQUI = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(AQUI, '..'); FT = sys.argv[1]
tit, nom, tx = (ImageFont.truetype(os.path.join(FT, f), t) for f, t in (('cinzel.ttf', 40), ('cinzel.ttf', 23), ('alegreya-sans-bold.ttf', 20)))
W, H, C = 330, 520, 6
for g in json.load(open(os.path.join(AQUI, 'reliquias.json'))):
    L = g['pecas']; R = (len(L) + C - 1) // C; s = Image.new('RGB', (C * W + 40, 90 + R * H + 16), (24, 20, 33)); d = ImageDraw.Draw(s); d.text((34, 24), g['titulo'], font=tit, fill=(240, 214, 158))
    for i, p in enumerate(L):
        x, y = 20 + i % C * W, 90 + i // C * H; d.rounded_rectangle((x + 6, y + 4, x + W - 6, y + H - 8), 14, fill=(33, 28, 45), outline=(78, 64, 104)); a = Image.open(f'{K}/512/{p["id"]}.webp').convert('RGBA').resize((296, 296), 1); s.paste(a, (x + 17, y + 14), a); b = Image.open(f'{K}/128/{p["id"]}.webp').convert('RGBA').resize((44, 44), 1); s.paste(b, (x + W - 62, y + 14), b); yy = y + 316
        for l in textwrap.wrap(p['nome'], 20): d.text((x + W / 2, yy), l, font=nom, fill=(246, 232, 204), anchor='ma'); yy += 28
        for l in textwrap.wrap(p['dono'], 34): d.text((x + W / 2, yy + 2), l, font=tx, fill=(168, 150, 206), anchor='ma'); yy += 22
        yy += 8
        for l in textwrap.wrap(p['lenda'], 34): d.text((x + W / 2, yy), l, font=tx, fill=(212, 204, 224), anchor='ma'); yy += 22
    s.save(f'{K}/folha-{g["arquivo"]}.jpg', quality=88, optimize=True); print(g['arquivo'], s.size, os.path.getsize(f'{K}/folha-{g["arquivo"]}.jpg') // 1024, 'KB')
