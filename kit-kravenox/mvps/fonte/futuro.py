# O nosso Kravenox muito mais velho: a mesma cara, as mesmas garras e a mesma coroa de espinhos (kravenox3d.py), num corpo que cresceu e se curvou.
# Armadura que parece pedra negra, espinhos dos ombros longos e retorcidos, olhos brancos, e no peito a marca preta de quatro espinhos, rachada em prata.
#   $PY futuro.py --ver=/tmp/f.png [--px=420 --am=8 --passo=.045]        $PY futuro.py --glb=PASTA
# Esculpido na medida da figura original (pés em z = 0) e posto em metros no fim.
import functools
from figura import *; from monta import _co
h = float(arg('passo', '.030')); limpa(); rs = np.random.RandomState(5); rot_y = lambda g: np.array(mathutils.Matrix.Rotation(math.radians(g), 3, 'Y')); ALT = 3.6
def pele_em(V, x, z, atras=False): i, k = int(round((x - V.lo[0]) / V.h)), int(round((z - V.lo[2]) / V.h)); d = V.D[i, :, k]; j = np.nonzero(d < 0)[0]; return V.eixos[1][(j[-1] if atras else j[0])] if len(j) else 0.0

# ---------------------------------------------------------------- a cabeça: a do jogo, medida por medida, com o tempo por cima
V = vol((-1.75, -1.60, 2.70), (1.75, 1.60, 5.75), h * .80); V.bola((0, -.04, 4.25), (1.41, 1.27, 1.23), 0); V.bola((0, -.22, 3.62), (1.15, 1.02, .62), .22); V.bola((0, -1.02, 3.86), (.50, .36, .26), .22); V.cone((0, .25, 3.6), (0, .45, 2.75), .80, .86, .2)
for l in (-1, 1): V.tubo([(1.26 * l, -.46, 4.52), (.95 * l, -.88, 4.50), (.56 * l, -1.14, 4.34), (.25 * l, -1.25, 4.12)], [.08, .18, .22, .15], .15); V.bola((.98 * l, -.78, 3.86), (.30, .24, .20), .14)
V.tubo([(-.22, -1.18, 4.30), (0, -1.20, 4.42), (.22, -1.18, 4.30)], [.05, .08, .05], .10)
for l in (-1, 1): V.bola((.70 * l, -1.14, 4.07), (.335, .27, .215), .04, tira=True, giro=rot_y(-27 * l)); V.bola((.125 * l, pele_em(V, .125 * l, 3.77) + .01, 3.77), (.035, .05, .06), .02, tira=True, giro=rot_y(32 * l))
boca = [(-1.13, 3.76), (-.95, 3.59), (-.55, 3.45), (0, 3.41), (.55, 3.45), (.95, 3.59), (1.13, 3.76)]; V.tubo([(x, pele_em(V, x, z) + .03, z) for x, z in boca], [.03, .13, .175, .185, .175, .13, .03], .03, 10, tira=True); V.bola((0, -.86, 3.45), (.86, .42, .13), .04, tira=True)
for l in (-1, 1): V.tubo([(1.11 * l, pele_em(V, 1.11 * l, 3.76), 3.76), (1.22 * l, pele_em(V, 1.22 * l, 3.92), 3.92)], [.03, .015], .02, 6, tira=True)
V.tubo([(x, pele_em(V, x, z) + .02, z) for x, z in ((-1.0, 3.50), (-.55, 3.27), (0, 3.20), (.55, 3.27), (1.0, 3.50))], [.03, .060, .065, .060, .03], .05, 8); dentes_y = {x: pele_em(V, x, z + .05) + .10 for x, z in ((-.93, 3.75), (-.70, 3.68), (-.43, 3.62), (-.145, 3.59), (.145, 3.59), (.43, 3.62), (.70, 3.68), (.93, 3.75))}
risco = lambda P, r, sobe=0.0: V.tubo([(x, pele_em(V, x, z) + .012 - sobe, z) for x, z in P], r, .012, 6, tira=True)
for l in (-1, 1): [risco([(l * a, b) for a, b in P], [.010, .030, .010]) for P in ([(.40, 3.84), (.72, 3.79), (1.04, 3.88)], [(.48, 3.74), (.78, 3.68), (1.02, 3.74)], [(.30, 4.60), (.62, 4.76), (1.02, 4.74)], [(.16, 4.74), (.52, 4.93), (.92, 4.92)])]      # rugas: bolsa do olho e testa
FD = np.zeros(V.n, F); X, Y, Z = np.meshgrid(*V.eixos, indexing='ij', sparse=True)
CORTES = [[(-1.10, 4.72), (-.86, 4.42), (-.70, 4.02), (-.74, 3.62), (-.62, 3.30)], [(.22, 5.06), (.40, 4.70), (.36, 4.44)], [(1.10, 4.02), (.90, 3.74), (.94, 3.46)], [(-.34, 4.98), (-.10, 4.74), (-.14, 4.52)], [(.62, 3.34), (.50, 3.12), (.52, 2.98)], [(-1.24, 4.22), (-1.04, 4.06)]]
for P in CORTES:      # as cicatrizes: fundas, com a beirada levantada
    c = curva([(x, pele_em(V, x, z), z) for x, z in P], 8); r = .030 * np.sin(np.linspace(.25, PI - .25, len(c))) + .012; [V.cone(c[i] - (0, .012, 0), c[i + 1] - (0, .012, 0), r[i] * 2.0, r[i + 1] * 2.0, .03) for i in range(len(c) - 1)]; [V.cone(c[i] - (0, .030, 0), c[i + 1] - (0, .030, 0), r[i] * 1.05, r[i + 1] * 1.05, .010, tira=True) for i in range(len(c) - 1)]
    for i in range(0, len(c)): FD = np.maximum(FD, np.clip(1.25 - np.sqrt((X - c[i, 0]) ** 2 + (Y - c[i, 1]) ** 2 + (Z - c[i, 2]) ** 2) / (r[i] * 2.0), 0, 1)).astype(F)
V.D += (.0036 * V.ruido(.09, 3, 2) + .010 * V.ruido(.5, 9, 1)).astype(F); CAB = V.malha({'fenda': FD}); CC = p3(0, -.04, 4.25); KC = .80; GC = np.array(mathutils.Matrix.Rotation(math.radians(7), 3, 'X')); PC = p3(0, -.74, 6.30)
na_cabeca = lambda v: ((np.asarray(v, float) - CC) * KC) @ GC.T + PC; cb = lambda m: (na_cabeca(m[0]), *m[1:])
objeto('cabeca', cb(CAB), m_couraca(corte='#8c7f84'))
D = [espinho((x, y, z + .03), (x * .985, y - .02, z - c), .085, (0, -.01, 0), 10, 6) for (x, z, c), y in zip(((-.93, 3.75, .20), (-.70, 3.68, .25), (-.43, 3.62, .10), (-.145, 3.59, .26), (.145, 3.59, .25), (.43, 3.62, .27), (.70, 3.68, .13), (.93, 3.75, .21)), dentes_y.values())] + [espinho((x, -1.16 + .25 * x * x, 3.30 + .10 * x * x), (x, -1.20 + .25 * x * x, 3.30 + .10 * x * x + c), .070, (0, 0, 0), 9, 5) for x, c in ((-.60, .17), (-.24, .20), (.30, .18), (.66, .16))]; objeto('dentes', cb(junta(D)), m_osso('#4a423e', '#cfc6b4')); OL = []
for l in (-1, 1): a = np.linspace(0, PI, 13); b = np.linspace(0, 2 * PI, 24, endpoint=False); P = np.array([[(.285 * math.sin(i) * math.cos(j), -.10 * math.cos(i), .180 * math.sin(i) * math.sin(j)) for j in b] for i in a]) @ rot_y(-27 * l).T + np.array((.705 * l, -1.050, 4.095)); P[..., 2] = np.minimum(P[..., 2], 4.030 + (np.abs(P[..., 0]) - .44) * .62); OL.append(pano(P, fecha=True))
objeto('olhos', cb(junta(OL)), m_luz('#eef2ff', 2.2))
# a coroa de espinhos da arte; o tempo alongou uns e quebrou outros
E = [((0, -.02, 5.36), (0, .05, 6.10), .21, 1), ((-.76, 0, 5.24), (-1.06, .05, 5.90), .20, 1), ((-.42, .12, 5.36), (-.52, .2, 5.78), .11, 1), ((-1.10, 0, 4.98), (-1.68, .05, 5.38), .20, .55), ((-1.28, .02, 4.62), (-1.96, .05, 4.74), .17, 1), ((-1.34, .02, 4.12), (-1.96, .05, 4.00), .16, 1), ((-1.16, .05, 3.66), (-1.72, .1, 3.36), .15, 1), ((.64, 0, 5.28), (.84, .05, 5.96), .20, .50), ((.98, 0, 5.10), (1.38, .05, 5.64), .19, 1), ((1.22, .02, 4.80), (1.78, .05, 5.04), .17, 1), ((1.34, .02, 4.38), (1.94, .05, 4.40), .16, 1), ((1.32, .02, 3.98), (1.86, .05, 3.76), .15, .6), ((1.12, .05, 3.58), (1.50, .1, 3.20), .14, 1)]; R0 = p3(1.41, 1.27, 1.23)
for fi, n, a0, a1, c, r in ((34, 8, -16, 196, .52, .165), (62, 6, -14, 194, .48, .155), (88, 1, 90, 90, .46, .15)):
    for i in range(n): t = math.radians(a0 + (a1 - a0) * (i + .5) / n if n > 1 else a0); f = math.radians(fi); v = np.array((math.cos(t) * math.cos(f), math.sin(f), math.sin(t) * math.cos(f))) if n > 1 else p3(0, .95, .30); b = CC + v * R0 * .93; E.append((b, b + v * (c + .09) + p3(0, .10, .10), r, 1 if (i + n) % 5 else .55))
def quebrado(a, b, r, ate=1.0, m=12):
    """espinho; ate < 1 = partido: termina numa quina torta"""
    a, b = p3(*a), p3(*b)
    if ate >= 1: return espinho(tuple(a), tuple(b), r, (0, 0, .03), m, 7)
    q = a + (b - a) * ate; e = unit(b - a); s_ = unit(np.cross(e, (.3, 1, .2))); c = [tuple(a), tuple((a + q) / 2), tuple(q), tuple(q + e * r * .16 + s_ * r * .2)]; t = tubo_malha_(np.array(c), [r, r * (1 - ate * .45), r * (1 - ate * .88), r * .05], m); d = ((np.asarray(t[0]) - a) @ e) / np.linalg.norm(b - a); return t[0], t[1], {'comp': np.clip(d, 0, 1)}
objeto('coroa', cb(junta([quebrado(a, b, r, k) for a, b, r, k in E])), m_chifre('#0c0b10', '#35323d', '#98949f', .3))

# ---------------------------------------------------------------- o corpo que cresceu: costas curvas, braço comprido, as mesmas garras de pinça
V = vol((-3.50, -1.75, -.06), (3.50, 4.30, 6.80), h); V.bola((0, .25, 4.78), (1.70, 1.05, 1.18), 0); V.bola((0, .78, 5.05), (1.42, .86, .95), .35); V.bola((0, .05, 3.55), (1.22, .92, .95), .35); V.bola((0, .12, 2.80), (1.08, .82, .62), .30); V.cone((0, .15, 5.3), (0, -.45, 6.05), .84, .74, .30); OMB, COT, PUL = p3(1.74, .22, 5.22), p3(2.44, .46, 3.92), p3(2.52, -.28, 2.78); QUA, JOE, TOR = p3(.70, .12, 2.72), p3(1.02, -.30, 1.52), p3(.98, .14, .52); MAO = p3(2.52, -.44, 2.46)
for l in (-1, 1):
    e = p3(l, 1, 1); V.tubo([(1.25 * l, .28, 5.30), OMB * e, COT * e, PUL * e], [.56, .62, .48, .44], .24); V.bola(p3(2.06 * l, .24, 4.72), (.50, .54, .64), .20); V.bola(p3(2.50 * l, .14, 3.44), (.50, .52, .58), .18); V.bola(MAO * e, (.47, .44, .45), .12); ga = lambda P, r, k=1.55: V.tubo([tuple((MAO + p3(*q) * k) * e) for q in P], [x * k for x in r], .07)
    ga([(.16, -.09, -.07), (.21, -.21, -.33), (.05, -.30, -.50), (-.27, -.33, -.60)], [.20, .17, .11, .006]); ga([(.16, .17, -.11), (.23, .13, -.37), (.12, .09, -.54), (-.08, .05, -.64)], [.18, .15, .10, .006]); ga([(-.20, -.15, .07), (-.42, -.25, 0), (-.47, -.27, -.18), (-.36, -.27, -.40)], [.17, .13, .09, .006])
    V.tubo([QUA * e, JOE * e, TOR * e], [.68, .55, .44], .16); V.bola(p3(.90 * l, -.06, 2.20), (.58, .62, .66), .2); V.bola(p3(1.02 * l, -.18, .30), (.54, .72, .32), .12)
    for a, b in (((1.28, -.24, .28), (1.90, -.66, .06)), ((1.14, -.66, .27), (1.56, -1.26, .05)), ((.86, -.74, .27), (1.02, -1.44, .05))): V.cone((a[0] * l, *a[1:]), (b[0] * l, *b[1:]), .20, .012, .06)
    V.tubo([(.10 * l, -.75, 4.95), (.62 * l, -.86, 4.72), (1.20 * l, -.62, 4.80)], [.10, .30, .12], .2)
CAU = [(0, .62, 2.70), (0, 1.40, 1.95), (0, 2.20, 1.10), (0, 3.05, .50), (0, 3.95, .36)]; V.tubo(CAU, [.74, .56, .38, .23, .02], .24); X, Y, Z = np.meshgrid(*V.eixos, indexing='ij', sparse=True); A = np.abs(X); V.D = np.maximum(V.D, -Z * np.ones_like(V.D)).astype(F); LISO_ = V.D.copy()
for z in (3.86, 3.46, 3.08): V.tubo([(x, pele_em(V, x, z + .05 * abs(x)) + .006, z + .05 * abs(x)) for x in (-1.0, -.5, 0, .5, 1.0)], [.030] * 2, .015, 3, tira=True)
FD = np.zeros(V.n, F)
def na_pele(c, d):
    """do ponto de dentro c, anda na direção d até sair da pele"""
    c, d = p3(*c), unit(d); q = np.linspace(0, 1.4, 120); P = c + d * q[:, None]; v = ndimage.map_coordinates(LISO_, ((P - BL) / V.h).T, order=1, mode='nearest'); j = int(np.nonzero(v > 0)[0][0]); return P[j]
BL = np.array(V.lo, float)
def corte(A_, B_, angs, ts, r):      # cicatriz num membro: A_ e B_ são as pontas do osso; angs em graus em volta dele (0 = frente, 90 = fora)
    a, b = p3(*A_), p3(*B_); e = unit(b - a); f_ = unit(p3(0, -1, 0) - e * (p3(0, -1, 0) @ e)); l = np.sign(a[0]) or 1; g = np.cross(e, f_); g = g * np.sign(g[0]) * l; c = curva([tuple(na_pele(a + (b - a) * t, f_ * math.cos(math.radians(q)) + g * math.sin(math.radians(q)))) for q, t in zip(angs, ts)], 6); rr = r * np.sin(np.linspace(.3, PI - .3, len(c))) + .01
    for i in range(len(c) - 1): V.cone(c[i], c[i + 1], rr[i] * 1.9, rr[i + 1] * 1.9, .03)
    for i in range(len(c) - 1): V.cone(c[i], c[i + 1], rr[i] * .95, rr[i + 1] * .95, .010, tira=True)
    for q, k in zip(c, rr): s_, x, y, z = V._bloco(q - .2, q + .2); FD[s_] = np.maximum(FD[s_], np.clip(1.3 - np.sqrt((x - q[0]) ** 2 + (y - q[1]) ** 2 + (z - q[2]) ** 2) / (k * 2.0), 0, 1))
e_ = p3(-1, 1, 1)
for A_, B_, an, ts, r in ((OMB, COT, (20, 55, 80), (.42, .60, .86), .035), (OMB, COT, (45, 70), (.50, .72), .026), (OMB * e_, COT * e_, (10, 40, 90), (.80, .62, .55), .038), (OMB * e_, COT * e_, (30, 62), (.92, .78), .026), (PUL, MAO, (30, 80), (.1, .9), .028), (QUA * e_, JOE * e_, (0, 40, 80), (.25, .45, .55), .035), (QUA, JOE, (70, 20), (.70, .88), .030)): corte(A_, B_, an, ts, r)
for l in (1, -1):      # dobras do cotovelo e do pulso, e os tendões da mão
    for t_ in (.90, 1.0): c = [na_pele(OMB * (l, 1, 1) + (COT - OMB) * (l, 1, 1) * t_, unit((math.cos(q) * l * .3, -1, math.sin(q) * .0))) for q in (0, 1)]; V.tubo([tuple(na_pele(OMB * (l, 1, 1) + (COT - OMB) * (l, 1, 1) * t_, (math.sin(q), -math.cos(q), 0))) for q in np.linspace(-1.2, 1.2, 6)], [.006, .022, .022, .006], .012, 3, tira=True)
V.D += (.0040 * V.ruido(.11, 3, 2) + .014 * V.ruido(.6, 9, 1)).astype(F); objeto('corpo', V.malha({'fenda': FD}), m_couraca(corte='#857a80')); BASE = Volume.__new__(Volume); BASE.lo, BASE.h, BASE.n, BASE.eixos, BASE.D = V.lo, V.h, V.n, V.eixos, LISO_

# ---------------------------------------------------------------- a armadura de pedra negra: lajes talhadas, com friso na beirada
um = np.ones(V.n, F); ROCHA = m_rocha('#0c0c11', '#2c2b35', '#6f6d7e', po='#3d3b46'); PL = []
def eixo_(a, b): a, b = np.array(a, F), np.array(b, F); ab = b - a; t = ((A - a[0]) * ab[0] + (Y - a[1]) * ab[1] + (Z - a[2]) * ab[2]) / float(ab @ ab); return t.astype(F), float(np.linalg.norm(ab))
def mx(*a): return functools.reduce(np.maximum, a) * um
LOS = (A / .98 + np.abs(Z - 4.88) / .88 - 1) * .65      # o losango da marca, no meio do peito
W, _ = veste(BASE, mx(A - (1.24 + .16 * (Z - 4.2)), Y - .10, Z - (5.66 - .16 * A), (4.06 + .16 * A) - Z), .02, .17, 11, 1.1, (.02, .05, .04), lascado=.05, nome='peito'); objeto('peito', W.malha(), ROCHA); W, _ = veste(BASE, mx(LOS, Y - .10), .02, .285, 12, 3.0, (.0, .0, .01), .008, .004, (.085, .045), nome='losango'); objeto('losango', W.malha(), m_rocha('#34333c', '#5c5a66', '#9a97a3', '#0a0a0e'))
for k, (z0, z1, o) in enumerate(((3.99, 3.58, .13), (3.55, 3.17, .17))): W, _ = veste(BASE, mx(A - 1.06, Y - .05, Z - (z0 + .10 * A), (z1 + .08 * A) - Z), .01, o, 21 + k, .9, (.018, .045, .035), aro=(.085, .04), lascado=.04, nome='barriga'); PL.append(W.malha())
objeto('barriga', junta(PL), ROCHA); W, _ = veste(BASE, mx(A - .80, .42 - Y, Z - 5.86, 3.30 - Z), .02, .15, 31, .80, (.03, .055, .042), lascado=.05, nome='costas'); objeto('costas', W.malha(), ROCHA)
t, L_ = eixo_(COT, PUL); BR = [veste(BASE, mx((a - t) * L_, (t - b) * L_, 1.9 - A), .02, o, 41 + k, .8, (.02, .045, .035), aro=(.09, .05), lascado=.03, nome='membros')[0].malha() for k, (a, b, o) in enumerate(((.08, .56, .15), (.53, .98, .11)))]; t, L_ = eixo_(JOE, TOR); GR = veste(BASE, mx((.20 - t) * L_, Y - .26, .62 - Z, Z - 1.42), .02, .14, 51, .8, (.02, .045, .035), aro=(.08, .05), lascado=.03, nome='membros')[0].malha(); CX = veste(BASE, mx(Z - 2.62, 1.96 - Z, .80 - A, Y - .60, A - 1.9), .02, .14, 61, .8, (.02, .045, .035), aro=(.08, .05), lascado=.03, nome='membros')[0].malha(); objeto('membros', junta(BR + [GR, CX]), ROCHA)
J = vol((-1.75, -1.45, 1.05), (1.75, .25, 2.15), h * .8); [J.bola((1.03 * l, -.62, 1.60), (.43, .42, .44), .02) for l in (1, -1)]; [J.bola((1.03 * l, -.30, 1.52), (.50, .42, .42), .02, True) for l in (1, -1)]; lisa('joelhos', J); J.rocha(.50, .03, .05, .04, 9); J.D += (.007 * J.ruido(.09, 2, 2)).astype(F); objeto('joelhos', J.malha(), ROCHA)

# ---------------------------------------------------------------- ombreiras: três lajes, uma por cima da outra, a da esquerda com um pedaço a menos
O = vol((-3.35, -1.15, 4.10), (3.35, 1.65, 6.75), h * .8); Xo, Yo, Zo = np.meshgrid(*O.eixos, indexing='ij', sparse=True); uo = np.ones(O.n, F); BUR = .07 * O.ruido(.5, 17, 2)
for l in (1, -1):
    for k, (c, r, corta) in enumerate((((2.04, .24, 5.26), (1.02, 1.00, .80), 4.84), ((1.98, .26, 5.50), (.97, 1.00, .76), 5.26), ((1.88, .28, 5.74), (.84, .92, .66), 5.70))): Q = Volume.__new__(Volume); Q.lo, Q.h, Q.n, Q.eixos = O.lo, O.h, O.n, O.eixos; Q.D = np.full(O.n, 9.0, F); Q.bola((c[0] * l, c[1], c[2]), r, 0); pl = (corta - .26 * (np.abs(Xo) - 1.9) + .10 * ((Yo - .25) / .9) ** 2 - Zo) * uo; O.D = np.minimum(O.D, np.maximum(Q.D - .055 * np.clip((pl + .13) / .03, 0, 1), pl)).astype(F)
for l in (1, -1): O.bola((1.60 * l, .24, 4.78), (.92, .78, .72), .03, True)
[O.caixa(c_, t_, .01, .0, np.array(mathutils.Euler(g_).to_matrix()), True) for c_, t_, g_ in (((-2.86, -.58, 4.78), (.40, .50, .30), (.2, .5, .3)), ((-2.50, -.86, 4.72), (.30, .34, .22), (-.3, -.35, .5)), ((-3.02, .05, 4.86), (.26, .34, .20), (.4, .6, -.2)))]; lisa('ombreiras', O); O.rocha(.95, .025, .06, .045, 15); O.D += (.008 * O.ruido(.10, 7, 3)).astype(F); objeto('ombreiras', O.malha(), ROCHA)
# os espinhos dos ombros: longos e retorcidos, um deles partido
def torto(P, r, sem, par=1, ate=1.0):
    P = [(x * par, y, z) for x, y, z in P]; c = curva(P, 12); n = len(c)
    if ate < 1: k = int(n * ate); rr = np.interp(np.linspace(0, ate, 5), np.linspace(0, 1, len(r)), r); P = [tuple(c[i]) for i in np.linspace(0, k, 4).astype(int)] + [tuple(c[k] + (c[k] - c[k - 2]) * .25 + p3(.06 * par, 0, .02))]; r = list(rr) + [.02]
    g = raiz(P, r, sem, 3, .30, 9.0 * par, .10, 12, 16); v = np.asarray(g[0]); from scipy.spatial import cKDTree; i = cKDTree(c).query(v)[1]; return v, g[1], {'comp': np.clip(i / (n - 1) + (.25 if ate < 1 else 0) * (i / (n - 1) > ate * .93), 0, 1)}
LO = []
for l in (1, -1): LO += [torto([(1.88, .25, 6.10), (2.20, .18, 6.95), (2.62, .36, 7.65), (2.52, .78, 8.40)], [.31, .24, .145, .010], 3, l), torto([(2.45, .22, 5.90), (3.12, .14, 6.42), (3.56, .42, 7.05), (3.50, .88, 7.76)], [.28, .215, .13, .010], 5, l, 1 if l > 0 else .50), torto([(2.78, .20, 5.45), (3.46, .08, 5.66), (3.98, .32, 6.08), (4.10, .74, 6.66)], [.235, .18, .105, .008], 7, l), torto([(1.90, .82, 5.92), (2.18, 1.42, 6.52), (2.20, 2.02, 6.98), (1.94, 2.60, 7.30)], [.25, .19, .115, .008], 9, l)]
objeto('longos', junta(LO), m_chifre('#070609', '#24222b', '#8b8795', .12))
# costas, cauda e braços: os de sempre
E = [((0, pele_em(BASE, 0, z, True) - .06, z), (0, pele_em(BASE, 0, z, True) + d, z + s), r) for z, d, s, r in ((5.72, .62, .52, .21), (5.18, .78, .42, .23), (4.58, .80, .34, .22), (3.98, .70, .28, .20), (3.44, .56, .22, .17))]
c = curva(CAU, 10); rc = np.interp(np.linspace(0, 1, len(c)), np.linspace(0, 1, 5), [.74, .56, .38, .23, .02]); E += [((0, c[i][1], c[i][2] + rc[i] * .85), (0, c[i][1] + .30 * k, c[i][2] + rc[i] + .44 * k), .15 * k + .02) for i in range(9, 37, 5) for k in (1 - (i - 9) / 42,)]; E += [((l * rc[i] * .75, c[i][1], c[i][2] + rc[i] * .5), (l * (rc[i] * .95 + .26 * k), c[i][1] + .24 * k, c[i][2] + rc[i] * .7 + .2 * k), .10 * k + .02) for l in (1, -1) for i in range(12, 32, 6) for k in (1 - (i - 9) / 42,)]
for l in (1, -1): E += [((2.72 * l, .56, 4.02), (3.14 * l, .98, 4.22), .16), ((2.88 * l, .26, 3.50), (3.34 * l, .36, 3.62), .14), ((2.84 * l, .0, 3.05), (3.22 * l, .06, 3.10), .12), ((1.03 * l, -.96, 1.66), (1.06 * l, -1.40, 2.02), .15)]
objeto('espinhos', junta([espinho(a, b, r, (0, 0, .04), 12, 7) for a, b, r in E]), m_chifre('#0b0a0f', '#2c2a34', '#7e7a88', .3))

# ---------------------------------------------------------------- cinto de pedra, lajes do quadril e o pano que sobrou
C = vol((-1.75, -1.45, 1.40), (1.75, 1.55, 3.45), h * .8)
for k in range(13):
    a = math.radians(-144 + k * 24); d = p3(math.sin(a), -math.cos(a), 0); q = p3(0, .10, 2.92) + d * (1.06, .88, 0) * p3(1.0, 1.0, 1); R_ = np.stack([p3(math.cos(a), math.sin(a), 0), -d, p3(0, 0, 1)], 1); C.caixa(tuple(q), (.225, .105, .15 + .03 * (k % 2)), .04, .01, R_)
    if k in (6,) or abs(k - 6) > 5: continue
    gi = R_ @ np.array(mathutils.Euler((math.radians(-13), 0, 0)).to_matrix()); q2 = q + d * .09 + p3(0, 0, -.52 - .10 * (k % 2)); C.caixa(tuple(q2), (.245, .085, .42 + .10 * (k % 2) + rs.uniform(-.05, .05)), .045, .0, gi)
LISAS['cinto'] = [C.malha(solta=.002)[:2]]; C.rocha(.70, .03, .05, .04, 25); C.D += (.008 * C.ruido(.10, 5, 3) + .05 * np.clip(C.ruido(.22, 8, 2) - .34, 0, 1)).astype(F); objeto('cinto', C.malha(solta=.002), ROCHA)
def farrapo(x0, x1, y, z0, z1, sem, n=40, m=22, abre=1.15): u, t = np.meshgrid(np.linspace(0, 1, m), np.linspace(0, 1, n)); w = (x0 + x1) / 2 + (u - .5) * (x1 - x0) * (1 + (abre - 1) * t); return placa(np.stack([w, y - .30 * t + .05 * np.sin(u * 9 + t * 5 + sem) * (.3 + t) + .04 * np.sin(t * 8 + sem), z0 - t * (z0 - z1) * (1 - .42 * lascas(u, sem, 3) * t ** 1.5)], 2), .022)
objeto('pano', junta([farrapo(-.36, .30, -.90, 2.96, .98, 3), farrapo(-.20, .42, -.84, 2.94, 1.34, 8, abre=1.25)]), m_tecido('#0b0304', '#230709', '#4a1a19'))

# ---------------------------------------------------------------- a marca: quatro espinhos pretos, e a rachadura de prata que passa por cima
def fundo_(x, z, o):
    """y da superfície a 'o' de distância da pele, sem degrau de grade"""
    fx, fz = (x - BASE.lo[0]) / BASE.h, (z - BASE.lo[2]) / BASE.h; i, k = int(fx), int(fz); a, b = fx - i, fz - k; R = 0.0
    for di, dk, w in ((0, 0, (1 - a) * (1 - b)), (1, 0, a * (1 - b)), (0, 1, (1 - a) * b), (1, 1, a * b)): d = BASE.D[i + di, :, k + dk] - o; j = int(np.nonzero(d < 0)[0][0]); R += w * (BASE.eixos[1][j - 1] + BASE.h * d[j - 1] / (d[j - 1] - d[j]))
    return R
CM = p3(0, 0, 4.88); dentro = lambda x, z: np.clip(-(abs(x) / .98 + abs(z - 4.88) / .88 - 1) * .65 / .05, 0, 1); na_marca = lambda x, z, s_=0.0: p3(x, fundo_(x, z, .172 + .113 * float(dentro(x, z)) + s_), z); MK = []
for a, c in ((90, .70), (270, .72), (0, .74), (180, .74)):      # cada espinho: fino, com uma farpa de cada lado
    d = p3(math.cos(math.radians(a)), 0, math.sin(math.radians(a))); e = p3(-d[2], 0, d[0]); t = np.linspace(0, 1, 12); MK.append(tubo_malha_(np.array([na_marca(*(d * c * q + CM)[[0, 2]], -.004) for q in t]), list(np.interp(t, [0, .12, .34, 1], [.05, .100, .078, .004])), 10))
    for s_ in (1, -1): b = d * c * .34 + CM; MK.append(tubo_malha_(np.array([na_marca(*(b + (e * s_ * .21 + d * .13) * q)[[0, 2]], -.004) for q in np.linspace(0, 1, 5)]), [.046, .040, .029, .016, .003], 8))
objeto('marca', junta(MK), m_liso('#020203', .22)); RA = []
def raio(P, r, sem):
    q = np.random.RandomState(sem); c = [p3(x, 0, z) for x, z in P]; L = []
    for a, b in zip(c[:-1], c[1:]): n = max(2, int(np.linalg.norm(b - a) / .085)); L += [a + (b - a) * i / n + p3(q.uniform(-.030, .030), 0, q.uniform(-.030, .030)) * (i > 0) for i in range(n)]
    L.append(c[-1]); t = np.linspace(0, 1, len(L)); return tubo_malha_(np.array([na_marca(x[0], x[2], .006) for x in L]), list(r * (1 - t) ** .7 + .0035), 6)
for P, r, s_ in (([(.10, 4.98), (-.04, 4.90), (-.20, 5.10), (-.42, 5.24), (-.74, 5.28), (-1.18, 5.46)], .019, 1), ([(-.04, 4.90), (.12, 4.70), (.20, 4.46), (.42, 4.30), (.62, 4.16)], .018, 2), ([(-.42, 5.24), (-.40, 5.42), (-.52, 5.58)], .0095, 4), ([(.20, 4.46), (.05, 4.26), (.06, 4.10)], .0090, 5), ([(-.74, 5.28), (-.90, 5.06), (-1.20, 4.98)], .0100, 6), ([(.42, 4.30), (.66, 4.40), (.98, 4.34)], .0095, 7)): RA.append(raio(P, r, s_))
objeto('prata', junta(RA), m_luz('#c4d0ff', 2.0))

P = np.concatenate([_co(o) for o in bpy.data.objects if o.type == 'MESH']); K = ALT / P[:, 2].max(); arruma(lambda v, n: v * K)
if __name__ == '__main__':
    print('peças', len(bpy.data.objects), 'escala', round(K, 4), 'caixa', (P.min(0) * K).round(2), (P.max(0) * K).round(2))
    if arg('glb'):
        exporta('mvp_futuro', arg('glb'), None, dict(cabeca=1900, dentes=130, olhos=120, coroa=560, corpo=1900, peito=420, losango=120, barriga=260, costas=150, membros=480, joelhos=70, ombreiras=760, longos=900, espinhos=180, cinto=250, pano=220),
            [(('cabeca', 'dentes', 'olhos'), .016), (('coroa',), .012), (('corpo',), .016), (('losango', 'marca', 'prata'), .050), (('peito', 'prata'), .034), (('barriga', 'costas'), .022), (('membros', 'joelhos'), .022), (('ombreiras',), .024), (('longos', 'espinhos'), .020), (('cinto', 'pano'), .022)], (), dict(cabeca=1.55, olhos=1.2, dentes=1.3, losango=2.0, peito=1.4, corpo=.72, costas=.7, membros=1.0, longos=.9, coroa=.9, pano=.8), ('marca', 'prata'), int(arg('tex', '1024')), {}, None, 1.0, sim=('costas', 'membros', 'joelhos', 'espinhos', 'cinto'), fundo=.34, foco=dict(cabeca=lambda v: np.clip((PC[1] * K - .16 - v[:, 1]) / .10, 0, 1) * (v[:, 2] < (PC[2] + .62) * K)))
    if arg('ver'): confere_e_mostra(arg('ver'), int(arg('px', '420')), int(arg('am', '8')))
