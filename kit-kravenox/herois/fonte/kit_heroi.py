# Monta kit-kravenox/herois/NOME: uma pasta por forma, com as três figuras e o modelo.
# python3 kit_heroi.py FOTOS NOME SAIDA    (FOTOS/0..9/frente.png, lado.png, costas.png, modelo.glb)
import os, shutil, sys, unicodedata
FOT, NOME, SAI = sys.argv[1:4]; sys.argv = ['folha_heroi.py', FOT, NOME, '/dev/null']
import re, numpy as np
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); fonte = open(AQUI + '/folha_heroi.py').read(); exec(fonte[:fonte.index('y, x = np.mgrid')].replace('__file__', repr(AQUI + '/x')))
liso = lambda t: re.sub('[^a-z0-9]+', '-', unicodedata.normalize('NFD', t.lower().replace('ª', '')).encode('ascii', 'ignore').decode()).strip('-')
for n, (nome, quando) in enumerate(NOMES):
    d = f'{SAI}/{n + 1:02d}-{liso(nome)}'; os.makedirs(d, exist_ok=True); r = []
    for v in ('frente', 'lado', 'costas'):
        m = foto(f'{FOT}/{n}/{v}.png'); a = np.array(m); a[a[..., 3] < 3] = 0; m = Image.fromarray(a, 'RGBA'); b = m.getbbox(); assert b[0] > 3 and b[1] > 3 and b[2] < m.width - 3 and b[3] < m.height - 3, (n, v, 'encostou na borda', b); m.save(f'{d}/{v}.png', optimize=True); r.append(os.path.getsize(f'{d}/{v}.png') // 1024)
    shutil.copy(f'{FOT}/{n}/modelo.glb', d + '/modelo.glb'); print(n + 1, nome, '·', quando, '· figuras', r, 'KB · modelo', os.path.getsize(d + '/modelo.glb') // 1024, 'KB', flush=True)
