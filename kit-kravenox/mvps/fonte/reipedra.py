# O Rei de Pedra: armadura de pedra, quatro braços, olhos vermelhos, lento e pesado; a coroa é a própria rocha (colunas de basalto que crescem do crânio e dos ombros).
#   $PY reipedra.py --ver=/tmp/r.png [--px=420 --am=8 --passo=.022]        $PY reipedra.py --glb=PASTA
import functools
from figura import *; from monta import _co
h = float(arg('passo', '.0150')); limpa(); rs = np.random.RandomState(31); ALT = 4.4; M_ = lambda q, l: p3(*q) * p3(l, 1, 1); rot = lambda *g: np.array(mathutils.Euler([math.radians(x) for x in g]).to_matrix())
ROCHA = m_rocha('#17171a', '#403f3f', '#85817a', '#070708', po='#4f4c43', musgo='#232a19'); CLARA = m_rocha('#282725', '#58544d', '#a09888', '#0a0908', po='#625d50', musgo='#2a311d'); BASALTO = m_rocha('#0e0e11', '#2b2b31', '#77757c', '#040405', po='#3f3e3b', trinca=.010)
S1, E1, W1 = p3(1.14, .06, 3.06), p3(1.74, .18, 2.42), p3(1.80, -.34, 1.86); S2, E2, W2 = p3(.80, .06, 2.36), p3(1.24, .22, 1.78), p3(1.20, -.40, 1.44); QU, JO, TO = p3(.40, .05, 1.52), p3(.52, -.08, .88), p3(.54, .06, .30)

# ---------------------------------------------------------------- o corpo: blocos talhados que o tempo arredondou
V = vol((-2.30, -1.72, -.02), (2.30, .78, 3.75), h); V.caixa((0, .05, 3.00), (.98, .50, .40), .20, .0); V.caixa((0, .06, 2.52), (.74, .42, .34), .16, .14); V.caixa((0, .05, 2.02), (.54, .36, .26), .13, .10); V.caixa((0, .05, 1.66), (.58, .36, .18), .11, .08); V.caixa((0, .22, 3.30), (.62, .36, .24), .18, .16); V.cone((0, .04, 3.25), (0, -.14, 3.56), .26, .24, .10)
for l in (1, -1):
    V.caixa(M_((.44, -.34, 2.98), l), (.40, .20, .30), .13, .07, rot(-6, 0, 7 * l)); V.caixa(M_((.33, -.28, 2.52), l), (.28, .18, .20), .10, .06, rot(6, 0, 6 * l))
    for a, b, la, lb, r in ((S1, E1, .27, .26, .12), (S2, E2, .215, .21, .10)): V.viga(M_(a, l), M_(b, l), la, lb, r, .06, .06)
    for a, b, la, lb, r in ((E1, W1, .315, .30, .13), (E2, W2, .245, .235, .10)): a, b = M_(a, l), M_(b, l); V.viga(a + (b - a) * .08, b - (b - a) * .02, la, lb, r, .03)
    for e, r in ((E1, .235), (E2, .185)): V.bola(M_(e, l) + (0, .03, 0), r, .04)
    V.viga(M_(QU, l), M_(JO, l), .32, .31, .13, .06, .08); V.viga(M_(JO, l), M_(TO, l), .325, .33, .13, .03, .06); V.caixa(M_((.56, -.16, .15), l), (.36, .50, .16), .09, .04, rot(0, 0, -7 * l)); [V.caixa(M_((.56 + dx, -.64, .11), l), (.105, .13, .11), .05, .02, rot(0, 0, (-7 + gz) * l)) for dx, gz in ((-.20, 6), (.03, 0), (.26, -8))]
def punhao(w, rumo, t, l, fecha):      # mão de pedra: palma em bloco, quatro dedos em duas falanges, polegar
    w, e = np.array(w, float), unit(rumo); n = unit(p3(-l * .55, -.80, .0) - e * (p3(-l * .55, -.80, 0) @ e)); s = np.cross(e, n); B = np.stack([s, n, e], 1); V.caixa(w + e * .20 * t, (.235 * t, .115 * t, .20 * t), .065 * t, .03, B)
    def falange(b, d, sd, comp, larg, fundo, k): d = unit(d); V.caixa(b + d * comp / 2 * t, (larg * t, fundo * t, comp / 2 * t + .02), .026 * t, k, np.stack([sd, np.cross(d, sd), d], 1))
    for i in range(4): o = s * (i - 1.5) * .122 * t; a, a2 = math.radians(fecha * .5), math.radians(fecha * 1.45); d1 = e * math.cos(a) + n * math.sin(a); d2 = e * math.cos(a2) + n * math.sin(a2); k = (.94, 1.0, .98, .86)[i if l > 0 else 3 - i]; b0 = w + e * .37 * t + o + n * .010 * t; falange(b0, d1, s, .205 * k, .057, .070, .014); falange(b0 + d1 * .215 * k * t, d2, s, .19 * k, .053, .062, .010)
    sg = 1 if (s @ p3(-l, -.3, 0)) > 0 else -1; q = w + e * .10 * t + s * sg * .20 * t + n * .05 * t; d = unit(s * sg * .50 + e * .75 + n * .42); sd = unit(np.cross(d, n)); falange(q, d, sd, .24, .066, .072, .03); falange(q + d * .25 * t, d + n * .6 - s * sg * .55, sd, .16, .058, .062, .012)
for l in (1, -1): punhao(M_(W1, l), (.08 * l, -.50, -1), 1.38, l, 62); punhao(M_(W2, l), (.10 * l, -1, -.50), 1.14, l, 24)
# a cabeça: testa em viga, olho no fundo, nariz em cunha, barba que escorreu e virou pedra
HC = p3(0, -.42, 3.66); V.caixa(HC + (0, .06, .06), (.285, .30, .27), .11, .05); V.viga(HC + (-.25, -.22, .10), HC + (.25, -.22, .10), .070, .085, .035, .03); V.caixa(HC + (0, -.27, -.06), (.065, .085, .115), .03, .03, rot(-14, 0, 0)); [V.caixa(HC + p3(.17 * l, -.19, -.08), (.095, .085, .075), .035, .03, rot(0, 0, 18 * l)) for l in (1, -1)]; V.caixa(HC + (0, -.12, -.24), (.225, .20, .11), .05, .04)
for l in (1, -1): V.bola(HC + p3(.128 * l, -.275, .005), (.082, .085, .050), .015, True); V.tubo([HC + p3(.25 * l, -.30, .125), HC + p3(.13 * l, -.335, .100), HC + p3(.03 * l, -.33, .060)], [.030, .045, .030], .02)
V.caixa(HC + (0, -.335, -.178), (.125, .05, .012), .006, .006, tira=True)
X, Y, Z = np.meshgrid(*V.eixos, indexing='ij', sparse=True); A = np.abs(X); um = np.ones(V.n, F); V.D = np.maximum(V.D, -Z * um).astype(F); BASE = Volume.__new__(Volume); BASE.lo, BASE.h, BASE.n, BASE.eixos, BASE.D = V.lo, V.h, V.n, V.eixos, V.D.copy(); PE = Pele(BASE); LISAS['corpo'] = [V.malha()[:2]]; FR = np.ones(V.n, F)      # onde a trinca não pode comer: rosto, mãos e pés
for c, r, q in [(HC + (0, -.10, -.12), .62, .16)] + [(M_(p3(*w) + p3(*d), l), r, .14) for l in (1, -1) for w, d, r in ((W1, (.0, -.18, -.34), .62), (W2, (.0, -.34, -.20), .50))]: FR = np.minimum(FR, q + (1 - q) * np.clip((np.sqrt((X - c[0]) ** 2 + (Y - c[1]) ** 2 + (Z - c[2]) ** 2) - r * .72) / (r * .28), 0, 1)).astype(F)
FR = np.minimum(FR, .25 + .75 * np.clip((Z - .30) / .12, 0, 1) * um).astype(F); V.rocha(.62, .030, .045, .028, 5, .30, .10, FR); V.D += (.0055 * V.ruido(.085, 3, 3) + FR * .050 * np.clip(V.ruido(.24, 8, 2) - .36, 0, 1)).astype(F); objeto('corpo', V.malha(), ROCHA)

# ---------------------------------------------------------------- a armadura: lajes claras, com friso e runas talhadas
mx = lambda *a: functools.reduce(np.maximum, a) * um; PL = []
VE = lambda nome, m, o0, o1, sem, **k: veste(BASE, m, o0, o1, sem, **{**dict(tam=.9, racha=(.012, .030, .022), lasca=.012, grao=.005, aro=(.062, .030), lascado=.02, nome=nome, cheio=.13), **k})[0].malha()
objeto('peito', VE('peito', mx(A - (.80 - .24 * np.clip((2.75 - Z) / .5, 0, 1)), Y + .05, Z - (3.22 - .10 * A), 2.44 + .10 * A - Z, -(A - .020)), .01, .085, 11), CLARA)
objeto('barriga', solta([VE('barriga', mx(A - .50, Y + .02, Z - z1, z0 - Z), .0, o, 15 + i) for i, (z0, z1, o) in enumerate(((2.19, 2.38, .060), (1.97, 2.16, .078), (1.76, 1.94, .095)))]), CLARA); objeto('costas', VE('costas', mx(A - .74, .16 - Y, Z - 3.16, 2.10 - Z), .01, .080, 19), CLARA)
def no_osso(a, b): a, b = np.array(a, F), np.array(b, F); ab = b - a; t = ((A - a[0]) * ab[0] + (Y - a[1]) * ab[1] + (Z - a[2]) * ab[2]) / float(ab @ ab); return t.astype(F), float(np.linalg.norm(ab))
ME = []
for (a, b, t0, t1, o, fora) in ((E1, W1, .20, .60, .075, .55), (E1, W1, .64, .95, .060, .55), (E2, W2, .18, .74, .055, .40)): t, L_ = no_osso(a, b); d2 = np.sqrt((A - a[0] - (b - a)[0] * t) ** 2 + (Y - a[1] - (b - a)[1] * t) ** 2 + (Z - a[2] - (b - a)[2] * t) ** 2) - fora; ME.append(VE('membros', mx((t0 - t) * L_, (t - t1) * L_, d2, (.66 if a[0] > 1.5 else .97) - A), .0, o, 31 + len(ME)))
t, L_ = no_osso(JO, TO); ME += [VE('membros', mx((.02 - t) * L_, .40 - Z, Y - .20, A - 1.0), .0, .070, 41), VE('membros', mx(Z - 1.44, 1.06 - Z, Y - .25, -.46 - Y, A - .84, .10 - A), .0, .065, 43)]; objeto('membros', solta(ME), CLARA); R_ = []
for i, z in enumerate((3.00, 2.84, 2.68)):
    for l in (1, -1): R_ += runa(i + (2 if l < 0 else 0), lambda x, w, z=z, l=l: PE.sai((.42 * l + x, -.1, z + w), (0, -1, 0), o=.088), 1.05, .0085)
objeto('runas', solta(R_), m_liso('#15130f', .9))

# ---------------------------------------------------------------- cinto, lajes do quadril
C = vol((-1.10, -.85, .70), (1.10, .85, 1.95), h * .9); C.caixa((0, .05, 1.70), (.64, .42, .085), .035, .0); C.caixa((0, -.40, 1.70), (.17, .10, .15), .04, .01); C.caixa((0, -.50, 1.70), (.085, .05, .085), .02, .0, rot(0, 45, 0), True)
for a, w, k in ((-34, .21, .44), (0, .17, .70), (34, .21, .44), (-76, .20, .40), (76, .20, .40), (-122, .22, .44), (122, .22, .44), (180, .30, .56)): q = math.radians(a); d = p3(math.sin(q), -math.cos(q), 0); c = p3(0, .05, 1.62) + d * p3(.64, .44, 0) + d * .03 - p3(0, 0, k / 2); C.caixa(c, (w, .055, k / 2), .030, .0, np.stack([p3(math.cos(q), math.sin(q), 0), -d, p3(0, 0, 1)], 1) @ rot(-9, 0, 0))
LISAS['cinto'] = [C.malha(solta=.002)[:2]]; C.rocha(.6, .014, .034, .024, 25); C.D += (.005 * C.ruido(.085, 5, 3) + .05 * np.clip(C.ruido(.20, 8, 2) - .34, 0, 1)).astype(F); objeto('cinto', C.malha(solta=.002), CLARA)

# ---------------------------------------------------------------- o basalto: a coroa, os ombros e o dorso
O = vol((-2.00, -1.00, 2.70), (2.00, 1.20, 4.60), h * .85)
for l in (1, -1):
    for i, (x, y, z, k, r, ix, iy) in enumerate(((1.06, -.20, 3.28, .46, .125, .10, -.10), (1.30, -.16, 3.24, .40, .120, .28, -.08), (1.50, -.06, 3.12, .32, .110, .50, -.05), (1.16, .04, 3.30, .74, .135, .14, .04), (1.40, .10, 3.24, .58, .125, .34, .06), (1.60, .14, 3.08, .36, .110, .58, .06), (1.02, .22, 3.28, .62, .125, .06, .20), (1.26, .28, 3.24, .66, .125, .22, .24), (1.48, .30, 3.12, .42, .110, .46, .24), (.84, -.04, 3.32, .36, .110, .0, -.02), (.82, .20, 3.34, .48, .115, .0, .14), (1.10, .44, 3.16, .44, .115, .10, .46), (1.36, .46, 3.08, .36, .105, .36, .46), (1.34, -.34, 3.06, .22, .105, .30, -.50), (1.08, -.38, 3.12, .24, .105, .08, -.50))): d = unit(p3(ix * l, iy, 1)); prisma(O, M_((x, y, z), l) - d * .34, M_((x, y, z), l) + d * k, r, 30 + 11 * i, .016, .25 * math.sin(i * 2.3))
    for i, (x, y, z, k, r) in enumerate(((.20, .46, 3.24, .62, .12), (.46, .48, 3.10, .48, .115), (.18, .52, 2.94, .44, .11), (.44, .50, 2.78, .34, .10))): d = unit(p3(.20 * l, .80, .75)); prisma(O, M_((x, y, z), l) - d * .25, M_((x, y, z), l) + d * k, r, 17 * i, .015, .2)
for i, a in enumerate(np.linspace(-152, 152, 13)):
    q = math.radians(a); d = p3(math.sin(q), -math.cos(q), 0); k = (.58, .43, .66, .40, .55, .33, .44)[abs(i - 6)]; b = HC + p3(0, .06, .20) + d * p3(.235, .255, 0); u = unit(d * .46 + p3(0, 0, 1)); prisma(O, b - u * .12, b + u * k, .086 if i % 2 == 0 else .072, 13 * i, .012, .55 * math.sin(i * 1.7))
for i, (x, y) in enumerate(((.09, .02), (-.09, .04), (.0, .18))): prisma(O, HC + p3(x, y, .15), HC + p3(x * 1.3, y * 1.2, .36 + .05 * i), .085, 21 * i, .012, .2)
LISAS['basalto'] = [O.malha(solta=.002)[:2]]; O.D += (.006 * O.ruido(.09, 7, 3) + .045 * np.clip(O.ruido(.20, 12, 2) - .38, 0, 1)).astype(F); objeto('basalto', O.malha(solta=.002), BASALTO)
for l in (1, -1): esfera(HC + p3(.128 * l, -.262, .004), (.056, .030, .024), m_luz('#ff1408', 2.0), giro=(0, -12 * l, 10 * l))

P = np.concatenate([_co(o) for o in bpy.data.objects if o.type == 'MESH']); K = ALT / P[:, 2].max(); arruma(lambda v, n: v * K)
if __name__ == '__main__':
    print('peças', len(bpy.data.objects), 'escala', round(K, 4), 'caixa', (P.min(0) * K).round(2), (P.max(0) * K).round(2))
    if arg('glb'):
        exporta('mvp_reipedra', arg('glb'), None, dict(corpo=2150, peito=170, barriga=150, costas=70, membros=620, cinto=260, basalto=1200, olhos=24), [(('corpo',), .035), (('olhos',), .008), (('peito', 'runas', 'barriga', 'costas', 'membros'), .030), (('cinto', 'basalto'), .020)], (), dict(corpo=1.0, peito=1.3, olhos=1.5, basalto=.85, costas=.6), ('runas',), int(arg('tex', '1024')), {}, None, 1.0, fundo=.34, foco=dict(corpo=lambda v: (v[:, 2] > 2.95 * K) * (v[:, 1] < -.42 * K)))
    if arg('ver'): confere_e_mostra(arg('ver'), int(arg('px', '420')), int(arg('am', '8')))
