# Do desenho grande ao ícone: enquadra, dá contraste e nitidez, põe um fio escuro em volta e um halo discreto (que some antes da borda), e grava 512 e 128.
#   python3 acabamento.py PASTA_DOS_PNG PASTA_DE_SAIDA [nome ...]
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage
P, S, SO = sys.argv[1], sys.argv[2], sys.argv[3:]
CORRENTES, SEPULCRAL = 'lamina_elo elmo_entre couraca_elos grilhoes_entre passos_nada anel_elo chave_entre'.split(), 'foice_sepulcral coroa_sepulcral couraca_sepulcral manoplas_sepulcrais grevas_sepulcrais anel_sepulcral relicario_sepulcral'.split()
CONJUNTOS = {'3f9d72': SEPULCRAL, '3f7fc0': CORRENTES,
    'b8553c': 'lamina_montanha coroa_templo couraca_estatua garras_devoto grevas_escadaria anel_simbolo colar_livro_vazio'.split(),
    'b08a48': 'pena_fim capuz_leitor manto_paginas luvas_tinta botas_corredor anel_marcador relogio_estante pagina_livro'.split(),
    '5f7ce0': 'cetro_ultimo elmo_semrosto manto_ceu maos_estrela passos_estrada anel_orbita espelho_portador'.split(),
    'd8b468': 'lamina_sem_historia elmo_escolha couraca_branco maos_escolhem botas_primeiro_passo anel_sem_nome pingente_porta'.split(),
    '9aa2b0': 'lamina_muda elmo_sem_boca couraca_primeira_noite maos_calam passos_sem_eco anel_intervalo sino_sem_badalo'.split(),
    'c0281c': 'presa_noite elmo_eclipse carapaca_devorada garras_fome grevas_ceu_partido anel_lua_rubra memoria_engolida'.split(),
    '7a4cd8': 'lamina_rei_vazio elmo_gigante_cinzas couraca_brasas manoplas_cinzas_vivas grevas_sentinela_vazio anel_setimo_sino badalo_silencio frag_fenda'.split(),
    '4a78c8': 'anel_valdora28 colar_valdora28'.split(), '3f8a58': 'arma_floresta40 anel_floresta40 colar_floresta40'.split(), '8494a0': 'anel_vale55 colar_vale55'.split(),
    '2fa898': 'arma_cidade70 anel_cidade70 colar_cidade70'.split(), '4a9ae0': 'arma_memorias86 anel_memorias86 colar_memorias86'.split(),
    'c83420': 'arma_abismo180 elmo_abismo180 couraca_abismo180 luvas_abismo180 botas_abismo180 anel_abismo180 colar_abismo180'.split(),
    **{c: [f'{h}{n}_{q}' for n in (20, 40, 60, 85) for q in 'arma capacete armadura luvas botas anel colar'.split()] for c, h in (('d8301c', 'krav'), ('ffc05a', 'thor'), ('6aa4e6', 'lyra'), ('7c56e8', 'sera'), ('7cc060', 'erya'), ('c08ca8', 'mae'))},      # os seis heróis
    'c4cce8': 'arma_rei300 elmo_rei300 couraca_rei300 luvas_rei300 botas_rei300 anel_rei300 colar_rei300'.split(),
    # 2/1/2027: os dois melhores conjuntos (batalha das facções) e os dos dez chefes novos
    **{c: [f'{h}_{q}' for q in 'arma capacete armadura luvas botas anel colar'.split()] for c, h in (('ffb43c', 'vth'), ('d8281c', 'vkr'), ('8a5cf0', 'gsn'), ('a9a6c8', 'rqn'), ('9a4ce8', 'qmn'), ('3cc0c8', 'mtl'), ('c83a20', 'ufi'), ('8c9c5c', 'pdp'), ('d8a83c', 'tva'), ('d8c48c', 'ubi'), ('5c4ce0', 'bes'), ('a4c4ff', 'qnv'))},
    'd09a3c': 'elmo_guardiao anel_meiodia'.split(), '6a78e0': ['anel_meianoite'], 'd0581c': ['brasa_ancestral']}
HALO = {k: c for c, L in CONJUNTOS.items() for k in L}      # a cor do halo de cada peça
def le(f): a = np.asarray(Image.open(f)).astype(np.float32); return a / (65535 if a.max() > 255 else 255)
def menor(a, n): p = np.dstack([a[..., :3] * a[..., 3:], a[..., 3]]); r = np.dstack([np.asarray(Image.fromarray(p[..., k]).resize((n, n), Image.LANCZOS)) for k in range(4)]); q = np.clip(r[..., 3:], 0, 1); return np.dstack([np.where(q > .003, r[..., :3] / np.maximum(q, 1e-4), 0), q[..., 0]])
def nitido(a, raio, f): al = a[..., 3]; w = ndimage.gaussian_filter(al, raio) + 1e-4; b = np.dstack([ndimage.gaussian_filter(a[..., k] * al, raio) / w for k in range(3)]); return np.dstack([np.clip(a[..., :3] + (a[..., :3] - b) * f, 0, 1), al])
# nos colares, o ícone de 128 chega mais perto do pingente: na mochila ele aparece com 26 a 44 pontos, e a corrente comprida o deixava miúdo
PERTO = {'krav20_colar': .28, 'thor20_colar': .26, 'lyra20_colar': .24, 'sera20_colar': .26, 'erya20_colar': .27, 'mae20_colar': .26, 'colar_valdora28': .22, 'colar_floresta40': .26, 'colar_vale55': .0, 'colar_cidade70': .24, 'colar_memorias86': .24, 'colar_abismo180': .24, 'colar_rei300': .28, 'relicario_sepulcral': .27, 'chave_entre': .24, 'colar_livro_vazio': .27, 'relogio_estante': .14, 'espelho_portador': .25, 'pingente_porta': .24, 'sino_sem_badalo': .30, 'memoria_engolida': .22, 'badalo_silencio': .24, 'vth_colar': .30, 'vkr_colar': .30, 'qmn_colar': .24, 'mtl_colar': .24, 'pdp_colar': .24, 'tva_colar': .24, 'bes_colar': .24, 'qnv_colar': .24}
def icone(f, cor_halo, forca=.26, corta=0.0):
    a = le(f); ys, xs = np.nonzero(a[..., 3] > .04)
    if corta: y0 = ys.min() + np.ptp(ys) * corta; a[..., 3] *= np.clip((np.arange(a.shape[0]) - y0) / (np.ptp(ys) * .10), 0, 1)[:, None].astype(np.float32); ys, xs = np.nonzero(a[..., 3] > .04)
    cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2; L = max(np.ptp(xs), np.ptp(ys)) / 2 * 1.085; N = int(2 * L); q = np.zeros((N, N, 4), np.float32); x0, y0 = int(cx - L), int(cy - L); sx, sy = max(0, x0), max(0, y0); ex, ey = min(a.shape[1], x0 + N), min(a.shape[0], y0 + N); q[sy - y0:ey - y0, sx - x0:ex - x0] = a[sy:ey, sx:ex]
    a = menor(q, 512) if N >= 512 else menor(q, 512); c = a[..., :3]; g = (c @ np.array((.3, .59, .11), np.float32))[..., None]; c = np.clip(g + (c - g) * 1.14, 0, 1); c = np.clip(c * 1.10, 0, 1); c = c ** .94; c = c * (1 - .30 * (1 - c) * (1 - g)) ; a = np.dstack([np.clip(c, 0, 1), a[..., 3]]); a = nitido(a, 16, .22); a = nitido(a, 2.0, .22)
    al = a[..., 3]; rs = np.random.RandomState(3); fum = ndimage.zoom(rs.uniform(0, 1, (9, 9)), 512 / 9, order=3)[:512, :512]; h = (ndimage.gaussian_filter(al, 20) * .75 + ndimage.gaussian_filter(al, 7) * .55) * (.55 + .75 * fum); h = np.clip(h, 0, 1) * forca * 1.6; bd = np.clip(np.minimum(np.arange(512), 511 - np.arange(512)) / 26.0, 0, 1); bd = (bd * bd * (3 - 2 * bd)).astype(np.float32); h = h * np.minimum(bd[None], bd[:, None]); fio = np.clip(ndimage.gaussian_filter(ndimage.grey_dilation(al, 5), 1.4), 0, 1) * .72; ch = np.array([int(cor_halo[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32); al2 = fio + h * (1 - fio); base = (ch[None, None] * (h * (1 - fio))[..., None] + np.array((.015, .012, .02), np.float32) * fio[..., None]) / np.maximum(al2, 1e-4)[..., None]; A = al + al2 * (1 - al); C = (a[..., :3] * al[..., None] + base * (al2 * (1 - al))[..., None]) / np.maximum(A, 1e-4)[..., None]; return np.dstack([C, A])
if __name__ == '__main__':
    os.makedirs(S + '/512', exist_ok=True); os.makedirs(S + '/128', exist_ok=True)
    for f in sorted(os.listdir(P)):
        n = f[:-4]
        if not f.endswith('.png') or SO and n not in SO: continue
        a = icone(P + '/' + f, HALO.get(n, '6a7690'))
        for t, r, k in ((512, .9, .10), (128, .6, .18)): b = nitido(menor(icone(P + '/' + f, HALO.get(n, '6a7690'), corta=PERTO[n]) if t == 128 and n in PERTO else a, t), r, k); Image.fromarray((np.clip(b, 0, 1) * 255 + .5).astype(np.uint8), 'RGBA').save('%s/%d/%s.webp' % (S, t, n), quality=92, method=6)
        print(n, os.path.getsize('%s/128/%s.webp' % (S, n)) // 1024, 'KB')
