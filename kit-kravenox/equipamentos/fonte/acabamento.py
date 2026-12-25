# Do desenho grande ao ícone: enquadra, dá contraste e nitidez, põe um fio escuro em volta e um halo discreto, e grava 256 e 128.
#   python3 acabamento.py PASTA_DOS_PNG PASTA_DE_SAIDA [nome ...]
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage
P, S, SO = sys.argv[1], sys.argv[2], sys.argv[3:]
CORRENTES, SEPULCRAL = 'lamina_elo elmo_entre couraca_elos grilhoes_entre passos_nada anel_elo chave_entre'.split(), 'foice_sepulcral coroa_sepulcral couraca_sepulcral manoplas_sepulcrais grevas_sepulcrais anel_sepulcral relicario_sepulcral'.split()
HALO = {**{k: '3f9d72' for k in SEPULCRAL}, **{k: '3f7fc0' for k in CORRENTES}}      # a cor do halo de cada peça
def le(f): a = np.asarray(Image.open(f)).astype(np.float32); return a / (65535 if a.max() > 255 else 255)
def menor(a, n): p = np.dstack([a[..., :3] * a[..., 3:], a[..., 3]]); r = np.dstack([np.asarray(Image.fromarray(p[..., k]).resize((n, n), Image.LANCZOS)) for k in range(4)]); q = np.clip(r[..., 3:], 0, 1); return np.dstack([np.where(q > .003, r[..., :3] / np.maximum(q, 1e-4), 0), q[..., 0]])
def nitido(a, raio, f): al = a[..., 3]; w = ndimage.gaussian_filter(al, raio) + 1e-4; b = np.dstack([ndimage.gaussian_filter(a[..., k] * al, raio) / w for k in range(3)]); return np.dstack([np.clip(a[..., :3] + (a[..., :3] - b) * f, 0, 1), al])
def icone(f, cor_halo, forca=.26):
    a = le(f); ys, xs = np.nonzero(a[..., 3] > .04); cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2; L = max(np.ptp(xs), np.ptp(ys)) / 2 * 1.085; N = int(2 * L); q = np.zeros((N, N, 4), np.float32); x0, y0 = int(cx - L), int(cy - L); sx, sy = max(0, x0), max(0, y0); ex, ey = min(a.shape[1], x0 + N), min(a.shape[0], y0 + N); q[sy - y0:ey - y0, sx - x0:ex - x0] = a[sy:ey, sx:ex]
    a = menor(q, 512) if N >= 512 else menor(q, 512); c = a[..., :3]; g = (c @ np.array((.3, .59, .11), np.float32))[..., None]; c = np.clip(g + (c - g) * 1.14, 0, 1); c = np.clip(c * 1.10, 0, 1); c = c ** .94; c = c * (1 - .30 * (1 - c) * (1 - g)) ; a = np.dstack([np.clip(c, 0, 1), a[..., 3]]); a = nitido(a, 16, .22); a = nitido(a, 2.0, .22)
    al = a[..., 3]; rs = np.random.RandomState(3); fum = ndimage.zoom(rs.uniform(0, 1, (9, 9)), 512 / 9, order=3)[:512, :512]; h = (ndimage.gaussian_filter(al, 20) * .75 + ndimage.gaussian_filter(al, 7) * .55) * (.55 + .75 * fum); h = np.clip(h, 0, 1) * forca * 1.6; fio = np.clip(ndimage.gaussian_filter(ndimage.grey_dilation(al, 5), 1.4), 0, 1) * .72; ch = np.array([int(cor_halo[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32); al2 = fio + h * (1 - fio); base = (ch[None, None] * (h * (1 - fio))[..., None] + np.array((.015, .012, .02), np.float32) * fio[..., None]) / np.maximum(al2, 1e-4)[..., None]; A = al + al2 * (1 - al); C = (a[..., :3] * al[..., None] + base * (al2 * (1 - al))[..., None]) / np.maximum(A, 1e-4)[..., None]; return np.dstack([C, A])
if __name__ == '__main__':
    os.makedirs(S + '/512', exist_ok=True); os.makedirs(S + '/128', exist_ok=True)
    for f in sorted(os.listdir(P)):
        n = f[:-4]
        if not f.endswith('.png') or SO and n not in SO: continue
        a = icone(P + '/' + f, HALO.get(n, '6a7690'))
        for t, r, k in ((512, .9, .10), (128, .6, .18)): b = nitido(menor(a, t), r, k); Image.fromarray((np.clip(b, 0, 1) * 255 + .5).astype(np.uint8), 'RGBA').save('%s/%d/%s.webp' % (S, t, n), quality=92, method=6)
        print(n, os.path.getsize('%s/128/%s.webp' % (S, n)) // 1024, 'KB')
