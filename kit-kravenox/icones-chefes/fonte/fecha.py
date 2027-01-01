# Da escultura ao ícone da janela de chefes: enquadra (o objeto enche 88% do quadro), dá contraste, põe um fio escuro fino e um halo discreto, e grava .webp.
#   python3 fecha.py PASTA_DOS_PNG PASTA_DE_SAIDA [nome ...]        abas em 512 x 512, blocos em 256 x 256
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage
P, S, SO = sys.argv[1], sys.argv[2], sys.argv[3:]
HALO = dict(mvp='ffa838', mini='ff5a20', alfas='7a94d8', silencio='48e8d0', noite='ff3018', cratera='e0864a', catacumba='4cff8a', historia='ffc890', saque='ffb040', missao='e0604a'); BLOCOS = 'historia saque missao'.split()
def le(f): a = np.asarray(Image.open(f)).astype(np.float32); return a / (65535 if a.max() > 255 else 255)
def menor(a, n): p = np.dstack([a[..., :3] * a[..., 3:], a[..., 3]]); r = np.dstack([np.asarray(Image.fromarray(p[..., k]).resize((n, n), Image.LANCZOS)) for k in range(4)]); q = np.clip(r[..., 3:], 0, 1); return np.dstack([np.where(q > .003, r[..., :3] / np.maximum(q, 1e-4), 0), q[..., 0]])
def nitido(a, raio, f): al = a[..., 3]; w = ndimage.gaussian_filter(al, raio) + 1e-4; b = np.dstack([ndimage.gaussian_filter(a[..., k] * al, raio) / w for k in range(3)]); return np.dstack([np.clip(a[..., :3] + (a[..., :3] - b) * f, 0, 1), al])
def icone(f, halo, enche=.88, forca=.20):
    a = le(f); ys, xs = np.nonzero(a[..., 3] > .12); cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2; L = max(np.ptp(xs), np.ptp(ys)) / 2 / enche; N = int(2 * L); q = np.zeros((N, N, 4), np.float32); x0, y0 = int(cx - L), int(cy - L); sx, sy, ex, ey = max(0, x0), max(0, y0), min(a.shape[1], x0 + N), min(a.shape[0], y0 + N); q[sy - y0:ey - y0, sx - x0:ex - x0] = a[sy:ey, sx:ex]; a = menor(q, 512)
    c = a[..., :3]; g = (c @ np.array((.3, .59, .11), np.float32))[..., None]; c = np.clip(g + (c - g) * 1.12, 0, 1); c = np.clip(c * 1.10, 0, 1) ** .92; c = c * (1 - .24 * (1 - c) * (1 - g)); a = nitido(nitido(np.dstack([np.clip(c, 0, 1), a[..., 3]]), 16, .24), 2.0, .22); al = a[..., 3]
    fum = ndimage.zoom(np.random.RandomState(3).uniform(0, 1, (9, 9)), 512 / 9, order=3)[:512, :512]; h = np.clip((ndimage.gaussian_filter(al, 17) * .75 + ndimage.gaussian_filter(al, 6) * .55) * (.60 + .65 * fum), 0, 1) * forca * 1.6; b = np.minimum.outer(np.minimum(np.arange(512), 511 - np.arange(512)), np.full(512, 999)); h = h * np.clip(np.minimum(b, b.T) / 26, 0, 1); fio = np.clip(ndimage.gaussian_filter(ndimage.grey_dilation(al, 5), 1.4), 0, 1) * .70; ch = np.array([int(halo[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32); al2 = fio + h * (1 - fio)
    base = (ch[None, None] * (h * (1 - fio))[..., None] + np.array((.015, .012, .02), np.float32) * fio[..., None]) / np.maximum(al2, 1e-4)[..., None]; A = al + al2 * (1 - al); return np.dstack([(a[..., :3] * al[..., None] + base * (al2 * (1 - al))[..., None]) / np.maximum(A, 1e-4)[..., None], A])
if __name__ == '__main__':
    for n in HALO:
        f = '%s/chefes_%s.png' % (P, n)
        if not os.path.exists(f) or SO and n not in SO and 'chefes_' + n not in SO: continue
        t = 256 if n in BLOCOS else 512; a = icone(f, HALO[n]); b = nitido(menor(a, t), .9, .12 if t == 512 else .18); d = '%s/chefes_%s.webp' % (S, n); Image.fromarray((np.clip(b, 0, 1) * 255 + .5).astype(np.uint8), 'RGBA').save(d, quality=92, method=6); print(n, t, os.path.getsize(d) // 1024, 'KB')
