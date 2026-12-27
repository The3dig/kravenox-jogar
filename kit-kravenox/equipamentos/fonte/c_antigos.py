# Os capacetes da arte antiga do jogo (os ícones pintados de dezembro), esculpidos inteiros para a cabeça do herói. 27/12/2026, pedido do Rone:
# "o chapéu que está na foto não fica tão parecido na cabeça deles". Cada um copia o ícone que já está no jogo; o ícone não muda.
from bases import *

EM_3D = True
U = .66      # o ângulo do elmo vezes isto dá, mais ou menos, a distância na chapa
def _sd(P, u, z):
    """distância até um contorno fechado (negativa dentro)"""
    P = np.array(P, float); x, y = np.broadcast_arrays(np.asarray(u, float), np.asarray(z, float)); d = np.full(x.shape, 1e9); den = np.zeros(x.shape, bool)
    for i in range(len(P)): a, b = P[i - 1], P[i]; e = b - a; w0, w1 = x - a[0], y - a[1]; t = np.clip((w0 * e[0] + w1 * e[1]) / max(e @ e, 1e-9), 0, 1); d = np.minimum(d, np.hypot(w0 - e[0] * t, w1 - e[1] * t)); c = (a[1] <= y) != (b[1] <= y); den ^= c & (x < a[0] + (y - a[1]) * e[0] / (e[1] if abs(e[1]) > 1e-9 else 1e-9))
    return np.where(den, -d, d)
def casco(f, o=.0, grossa=.05, z0=-1.06, z1=.985, n=170, m=260, quina=.07, sup=None, lombo=.012):
    """chapa curvada em cima da cabeça do elmo, só onde f(ângulo, altura) > 0, com a beirada cortada na linha certa e grossura de verdade"""
    sup = sup or (lambda a, z, o: no_elmo(a, z, o, quina)); A, Z = np.meshgrid(np.linspace(-np.pi, np.pi, m + 1), np.linspace(z0, z1, n)); a, z = A.ravel(), Z.ravel(); s = np.asarray(f(a, z), float); i = (np.arange(n - 1)[:, None] * (m + 1) + np.arange(m)[None]).ravel(); T = np.concatenate([np.stack([i, i + 1, i + m + 2], 1), np.stack([i, i + m + 2, i + m + 1], 1)]); k = (s > 0)[T].sum(1); L = [tuple(q) for q in T[k == 3]]; na, nz, ns, feito = list(a), list(z), list(s), {}
    def meio(p, q):
        c = (min(p, q), max(p, q))
        if c not in feito: t = s[p] / (s[p] - s[q]); feito[c] = len(na); na.append(a[p] + (a[q] - a[p]) * t); nz.append(z[p] + (z[q] - z[p]) * t); ns.append(0.0)
        return feito[c]
    for q in T[(k > 0) & (k < 3)]:
        P = []
        for j in range(3):
            p, r = q[j], q[(j + 1) % 3]
            if s[p] > 0: P.append(p)
            if (s[p] > 0) != (s[r] > 0): P.append(meio(p, r))
        L += [(P[0], P[j], P[j + 1]) for j in range(1, len(P) - 1)]
    a, z, s, T = np.array(na), np.array(nz), np.array(ns), np.array(L); us = np.unique(T); mp = np.zeros(len(a), int); mp[us] = np.arange(len(us)); a, z, s, T = a[us], z[us], s[us], mp[T]; oo = o + lombo * np.clip(1 - s / .045, 0, 1) * (s > .004); fora = sup(a, z, oo); _, ix, inv = np.unique(np.round(fora, 4), axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); a, z, s, fora = a[ix], z[ix], s[ix], fora[ix]; T = inv[T]; T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]; N = len(a); dentro = sup(a, z, o - grossa); E = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); H = set(map(tuple, E.tolist())); B = np.array([e for e in E.tolist() if (e[1], e[0]) not in H]); par = np.concatenate([np.stack([B[:, 1], B[:, 0], B[:, 0] + N], 1), np.stack([B[:, 1], B[:, 0] + N, B[:, 1] + N], 1)]) if len(B) else np.zeros((0, 3), int)
    return np.concatenate([fora, dentro]).astype(F), np.concatenate([T, T[:, ::-1] + N, par]), {'borda': np.concatenate([s, np.full(N, 9.0)]).astype(F), 'comp': np.zeros(2 * N, F)}
def _fio(P, r, o=.04, quina=.07, fecha=False, lados=(-1, 1), m=8):
    """filete em cima da chapa, seguindo pontos (distância do meio, altura), dos dois lados"""
    P = [tuple(q) for q in P] + ([tuple(P[0])] if fecha else []); R = []
    for l in lados: q = np.array(P, float); d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))]); t = np.linspace(0, d[-1], max(8, int(d[-1] / .025))); R.append(tubo_malha_(no_elmo(np.interp(t, d, q[:, 0]) / U * l, np.interp(t, d, q[:, 1]), o, quina), r if isinstance(r, (list, tuple)) else [r, r], m))
    return R
def _crista(z0=.18, z1=-.25, larg=.05, alto=.10, serra=0, n=60):
    """a crista: da testa, por cima da cabeça, até a nuca"""
    t = np.linspace(0, 1, n); c = np.array([no_elmo(0, z0 + (.99 - z0) * min(1, q * 2), 0) if q < .5 else no_elmo(np.pi, .99 + (z1 - .99) * (q * 2 - 1), 0) for q in t]); h = alto * np.clip(np.minimum(t, 1 - t) * 9, .15, 1) * (1 if not serra else .45 + .55 * np.abs(np.sin(t * np.pi * serra)) ** .7); ce = np.array((0, .02, .10)); no = c - ce; no /= np.linalg.norm(no, axis=1, keepdims=True); x = np.array((1, 0, 0)); g = [(math.sin(q), math.cos(q)) for q in np.linspace(-1.75, 1.75, 15)]; larg *= 1.25; P = np.array([[c[i] - no[i] * .02 + x * larg * a * (.45 + .55 * min(1, h[i] / alto)) + no[i] * (.02 + h[i] * b) for a, b in g] for i in range(n)]); return placa(P[:, ::-1], .012)
def _gemas(P, r, o=.06, alto=.7): return [poe(gema(r, alto, 8, .5), no_elmo(u / U, z, o), (90, 0, math.degrees(u / U))) for u, z in P]
def _losango(u, z, w, h, o): g = gema(1.0, .55, 4, .38); v = np.asarray(g[0]) @ np.array(((0, 1, 0), (-1, 0, 0), (0, 0, 1)), F); return poe((v * (w, h, w), g[1], g[2]), no_elmo(u / U, z, o), (90, 0, math.degrees(u / U)))
def _acesa(c0, c1, f=.55):
    """pedra com luz própria: cada faceta de um tom"""
    m = Material('pedra'); g = m.conta('FRACT', m.conta('ADD', m.no('VectorMath', {0: m.no('NewGeometry').outputs['True Normal'], 1: (3.1, 5.7, 2.3)}, operation='DOT_PRODUCT').outputs['Value'], 7.0)); x = m.mistura(m.faixa(m.conta('ADD', g, m.conta('MULTIPLY', m.barulho(9, 4, .6), .3)), .2, 1.1), cor(c0), cor(c1)); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': .1, 'Emission Color': x, 'Emission Strength': f}).outputs[0])
def _espiral(u, z, r, voltas=1.4, l=1, g0=0.0, n=40): t = np.linspace(0, 1, n); a = g0 + t * voltas * 2 * np.pi * l; q = r * (1 - t) ** .8; return [(u + math.cos(x) * y, z + math.sin(x) * y) for x, y in zip(a, q)]
def _luz_(c, f): return m_luz(c, f)
def _pe(a, bico=.30, alto=-.70, onde=.42, larg=.34): return alto - bico * np.exp(-((np.abs(a) - onde) / larg) ** 2)
def _breu(z=.90, o=-.095, z0=-1.0): a, h = np.meshgrid(np.linspace(0, 2 * np.pi, 60), np.linspace(z0, z, 40)); objeto('breu', pano(no_elmo(a, h, o, 0)), m_breu())

# aberturas do rosto (metade direita; u = distância do meio, z = altura): BRAVA (olho inclinado e fresta), REDONDA (olho de amêndoa, nariz comprido), TE (fresta em T)
BRAVA = [(-.3, -1.3), (-.3, -.27), (.0, -.27), (.052, -.15), (.075, .02), (.16, .085), (.34, .150), (.47, .185), (.475, .13), (.40, .03), (.27, -.055), (.185, -.13), (.15, -.40), (.19, -1.3)]
REDONDA = [(-.3, -1.3), (-.3, -.36), (.0, -.36), (.055, -.27), (.070, -.02), (.12, .10), (.26, .165), (.42, .150), (.50, .07), (.47, -.05), (.36, -.13), (.235, -.17), (.20, -.40), (.25, -1.3)]
TE = [(-.3, -1.3), (-.3, .14), (.0, .14), (.20, .12), (.44, .10), (.45, -.06), (.30, -.10), (.165, -.12), (.155, -1.3)]
TE_N = [(-.3, -1.3), (-.3, -.20), (.0, -.20), (.045, -.06), (.055, .10), (.20, .12), (.44, .10), (.45, -.06), (.30, -.10), (.165, -.12), (.155, -1.3)]
def corintio(P, mat, bico=.30, alto=-.70, onde=.42, o=.0, larg=.34, nome='chapas', extra=()): objeto(nome, solta([casco(lambda a, z: np.minimum(_sd(P, np.abs(a) * U, z), z - _pe(a, bico, alto, onde, larg)), o)] + list(extra), 0), mat); _breu()
def _beira(bico=.30, alto=-.70, onde=.42, larg=.34, u0=.17, r=.022, o=.03, quina=.07): a = np.concatenate([np.linspace(u0 / U, np.pi, 90)]); return [tubo_malha_(no_elmo(a * l, _pe(a, bico, alto, onde, larg), o, quina), [r, r], 8) for l in (-1, 1)]


def elmo_sentinela():
    """aço preto de guarda, com a luz roxa vazando pela fresta"""
    aco = m_ferro('#1a1b22', '#3c3e4c', '#a9adc4', fio='#5b5570', f_fio=.030, rug=(.24, .44)); testa = [(-.2, .60), (.05, .57), (.16, .40), (.52, .34), (.80, .30), (.80, .20), (.50, .215), (.20, .145), (.085, .07), (.060, -.13), (.012, -.27), (-.2, -.27)]
    corintio(BRAVA, aco, .34, -.66, .40, extra=[casco(lambda a, z: -_sd(testa, np.abs(a) * U, z), .045, .05), _crista(.55, -.20, .055, .085), casco(lambda a, z: np.minimum(.17 - np.abs(z - _pe(a, .0, -.60)), np.abs(a) - 1.75), .04, .04)]); r = m_luz('#8a34ff', 2.6); objeto('fresta', solta(_fio([(.085, .035), (.17, .095), (.34, .158), (.478, .192), (.485, .13), (.405, .02), (.275, -.065), (.192, -.135), (.158, -.40), (.196, -.98)], [.010, .012, .012, .009], .010)), r)


def elmo_valdora():
    """elmo da guarda de Valdora: aço gravado, filete de ouro, viseira fechada e o penacho vermelho"""
    aco, ou = m_prata('#555c66', '#a9b2bd', '#ffffff'), m_ouro('#6e420e', '#c88a2c', '#ffdf90', zinabre=.05); vis = [(-.3, -.86), (-.3, .13), (.10, .12), (.42, .175), (.44, .10), (.30, .04), (.105, .0), (.085, -.45), (.085, -.86)]; V = lambda a, z: np.minimum(_sd(vis, np.abs(a) * U, z), z + .86 + .06 * np.cos(a)); objeto('aco', solta([casco(V, 0, .05), casco(lambda a, z: np.minimum(z - .20 - .10 * np.exp(-(a / .30) ** 2), 9), .030, .05)], 0), aco); _breu()
    G = _fio([(0, .15), (.10, .135), (.43, .195), (.465, .10), (.31, .02), (.125, -.02), (.105, -.45), (.105, -.86)], .019, .035); G += [tubo_malha_(no_elmo(np.linspace(-np.pi, np.pi, 120), .215 + .10 * np.exp(-(np.linspace(-np.pi, np.pi, 120) / .30) ** 2), .055), [.022, .022], 8, )]; test = [(-.2, .56), (.0, .56), (.18, .38), (.50, .27), (.50, .235), (.16, .30), (.0, .335), (-.2, .335)]; G += [casco(lambda a, z: -_sd(test, np.abs(a) * U, z), .055, .05)] + _fio([(0, .56), (0, .75), (0, .985)], .030, .055, lados=(1,)) + [tubo_malha_(np.array([no_elmo(np.pi, z, .055) for z in np.linspace(.98, .22, 20)]), [.028, .028], 8)]
    R_ = []
    for l in (-1, 1): c = no_elmo(l * 1.45, .14, .05); G += [poe(aro((0, 0, 0), .095, .024, 'x', 40, 8), c), poe(bolota_(.060, 14, 10), c)]; R_ += _fio(_espiral(.38, -.24, .13, 1.6, 1, 1.2), .012, .010, lados=(l,)) + _fio(_espiral(.46, -.56, .12, 1.6, -1, -1.0), .012, .010, lados=(l,)) + _fio(_espiral(.80, -.36, .15, 1.7, 1, .5), .012, .010, lados=(l,)) + _fio([(.20, -.14), (.32, -.42), (.24, -.80)], .010, .010, lados=(l,)) + _fio([(.60, -.10), (.62, -.45), (.62, -.80)], .010, .010, lados=(l,)) + _fio(_espiral(.34, .50, .12, 1.6, 1, .4), .012, .040, lados=(l,)) + _fio(_espiral(.22, .36, .06, 1.4, -1, .4), .010, .066, lados=(l,))
    gola = placa(np.array([[(math.sin(a) * r * .98, -math.cos(a) * r * 1.12 - .04, z - .05 * math.cos(a)) for a in np.linspace(0, 2 * np.pi, 80, endpoint=False)] for r, z in ((.86, -1.10), (.76, -.98), (.66, -.90), (.61, -.80))][::-1]), .045, True); objeto('gola', gola, aco); G += [tubo_([(math.sin(a) * r * .98, -math.cos(a) * r * 1.12 - .04, z - .05 * math.cos(a)) for a in np.linspace(0, 2 * np.pi, 60)], [.022, .022], 8, 1) for r, z in ((.875, -1.10), (.63, -.84))] + [poe(gema(.024, .8, 7), (math.sin(a) * .80, -math.cos(a) * .91 - .04, -1.0 - .05 * math.cos(a)), (90, 0, math.degrees(a))) for a in np.linspace(-1.2, 1.2, 7)] + [poe(aro((0, 0, 0), .075, .030, 'z', 30, 8), (0, .10, 1.03)), poe(bolota_(.075, 16, 12), (0, .10, 1.06))]; objeto('ouro', solta(G), ou); objeto('gravura', solta(R_), m_ferro('#1c2026', '#3a4048', '#6a7078'))
    m = Material('pena'); t = m.atributo('comp'); n = m.barulho(20, 5, .6, .4); objeto('penacho', solta([_penacho(k) for k in range(12)]), m.liga(m.no('BsdfPrincipled', {'Base Color': m.mistura(m.faixa(m.conta('ADD', t, m.conta('MULTIPLY', n, .4)), .1, 1.1), cor('#3a0206'), cor('#b8141c')), 'Roughness': .7}).outputs[0]))
def _penacho(k):
    rs = np.random.RandomState(k); x = (k % 4 - 1.5) * .080; c = k // 4; a = np.array((x * .4, .10 + .02 * c, 1.05)); h = .62 - .16 * c + rs.uniform(-.05, .05); f = .86 - .10 * c + rs.uniform(-.06, .06); q = 1.55 - .25 * c; pts = [a, a + (x * .6, .10, h * .62), a + (x * 1.4, .42 * f, h), a + (x * 2.0, .82 * f, h * .62), a + (x * 2.3, 1.02 * f, -.05), a + (x * 2.4, 1.00 * f, -q * .55 - rs.uniform(0, .18))]; c_ = curva([tuple(p) for p in pts], 8); n = len(c_); t = np.linspace(0, 1, n); w = .135 * np.sin(np.pi * np.clip(t * .93 + .07, 0, 1)) ** .55; g = np.linspace(0, 2 * np.pi, 9)[:-1]; tg = np.gradient(c_, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); la = np.array((1, 0, 0)); up = np.cross(la, tg); P = c_[:, None] + (np.cos(g)[None, :, None] * la + np.sin(g)[None, :, None] * up[:, None] * .8) * w[:, None, None]; v, f_, at = pano(P, fecha=True); return v, f_, {'comp': np.repeat(t, len(g)).astype(F)}


def elmo_memorias():
    """aço claro das Memórias: redemoinhos gravados que ainda têm luz por dentro"""
    aco = m_prata('#2f4a62', '#8fb6d2', '#f4fbff', fio='#b9dcf2', f_fio=.028); testa = [(-.2, .66), (.03, .64), (.14, .46), (.50, .36), (.98, .30), (.98, .20), (.50, .215), (.20, .185), (.090, .08), (.062, -.20), (.012, -.37), (-.2, -.37)]; nuca = lambda a, z: np.minimum(.20 - np.abs(z + .58), np.abs(a) - 1.35)
    corintio(REDONDA, aco, .34, -.64, .48, extra=[casco(lambda a, z: -_sd(testa, np.abs(a) * U, z), .050, .05), _crista(.62, -.10, .075, .11), casco(nuca, .05, .045), casco(lambda a, z: np.minimum(z - .56 - .05 * np.cos(a * 2), 2.2 - np.abs(a)), .030, .04)]); G = []
    for l in (-1, 1):
        for u, z, r, v, s, g in ((.33, .27, .055, 1.2, 1, 2.5), (.56, .26, .07, 1.3, -1, .6), (.44, -.34, .10, 1.5, 1, 1.0), (.62, -.12, .11, 1.5, -1, 2.4), (.86, -.30, .12, 1.4, 1, .2), (.40, -.66, .08, 1.3, -1, 0), (.95, .06, .10, 1.4, 1, 2.0), (.60, .66, .11, 1.4, -1, 1.2), (1.2, .45, .12, 1.4, 1, .4)): G += _fio(_espiral(u, z, r, v, s, g), [.006, .012, .010], .060 if z > .19 and u < .8 else .008, lados=(l,))
        G += _fio([(.24, -.24), (.34, -.50), (.30, -.86)], .009, .010, lados=(l,)) + _fio([(.74, .02), (.66, -.30), (.70, -.62)], .009, .010, lados=(l,)) + _fio([(.20, .50), (.55, .55), (.95, .48), (1.5, .60)], .010, .050, lados=(l,))
    objeto('gravura', solta(G), m_luz('#7fd8ff', .75)); objeto('pedra', _losango(0, .29, .055, .115, .078), _acesa('#2aa8e0', '#e0fbff'), False)


def elmo_cidade():
    """elmo da Cidade Submersa: bronze esverdeado, coral de um lado, cracas do outro e algas escorrendo"""
    ve = m_ferro('#1c4a46', '#5f9c92', '#c8efe4', fio='#7fb8ac', f_fio=.030, ferrugem=.55, c_fer='#0f3a34', rug=(.34, .60)); testa = [(-.2, .52), (.0, .52), (.22, .36), (.60, .27), (.60, .15), (.24, .165), (.0, .185), (-.2, .185)]
    corintio(TE, ve, .26, -.68, .34, extra=[casco(lambda a, z: -_sd(testa, np.abs(a) * U, z), .060, .06), _crista(.50, -.25, .05, .085), casco(lambda a, z: np.minimum(.05 - np.abs(z - .22), np.abs(a) - .85), .030, .04)]); rs = np.random.RandomState(4); C = []
    def coral(p, d, r, k):
        q = p + d; C.append(raiz([tuple(p), tuple((p + q) / 2 + rs.uniform(-.03, .03, 3)), tuple(q)], [r, r * .9, r * .72], int(rs.randint(99)), 4, .10, 3, .10, 5, 9))
        if k: [coral(q, (d * rs.uniform(.62, .82)) @ np.array(mathutils.Euler((rs.uniform(-.35, .35), g + rs.uniform(-.15, .15), rs.uniform(-.3, .3))).to_matrix()), r * .76, k - 1) for g in ((-.55, .50) if k > 1 else (-.55, .05, .55))]
    for a, z, d, k in ((-1.0, .42, (-.24, -.06, .26), 3), (-1.35, .30, (-.30, .02, .10), 2), (-.75, .62, (-.10, -.04, .26), 2)): coral(np.array(no_elmo(a, z, .0)), np.array(d), .050, k)
    objeto('coral', solta(C), m_rocha('#0b5a5c', '#1fa39c', '#9ff0e2', '#032022')); B = [poe(aro((0, 0, 0), r, r * .55, 'y', 18, 8), no_elmo(a, z, .03), (0, 0, math.degrees(a))) for a, z, r in ((.80, .60, .060), (1.0, .50, .075), (.86, .40, .048), (1.18, .62, .055), (1.25, .38, .060), (.62, -.66, .045), (.74, -.74, .055), (.60, -.80, .038), (-.70, .33, .04))]; objeto('cracas', solta(B), m_osso_velho('#4a4436', '#a89c82', '#efe6cc', '#14100a', esc=2)); A = []
    for k, (a, z, h, s) in enumerate(((-.52, .10, .92, 1), (-.62, .12, .70, 2), (-1.05, .16, .80, 3), (-1.25, .18, 1.0, 4), (.95, .30, 1.15, 5), (1.08, .22, 1.25, 6), (1.22, .30, 1.05, 7), (1.40, .20, 1.20, 8), (1.60, .24, .95, 9), (-1.5, .22, .85, 10), (.80, .20, .70, 11), (2.2, .2, .9, 12), (-2.2, .2, .9, 13))): q = np.random.RandomState(s); p = np.array(no_elmo(a, z, .055)); f = np.array((math.sin(a), -math.cos(a), 0)); la = np.array((math.cos(a), math.sin(a), 0)); t = np.linspace(0, 1, 7); A.append(tubo_([tuple(p + f * (.03 + .05 * math.sin(x * 7 + s)) + la * .06 * math.sin(x * 6 + s * 2) - np.array((0, 0, h * x))) for x in t], [.020, .030, .026, .020, .005], 6, 5))
    objeto('algas', solta(A), m_tecido('#0a2a20', '#1f5a48', '#4f9a7c', trama=20))


def elmo_campeao():
    """o elmo do Campeão: preto polido, ouro nas beiradas, chifres de touro e rubis na testa"""
    pr, ou = m_ferro('#0c0c10', '#26262e', '#9a9aa8', rug=(.12, .30)), m_ouro('#6a3e0c', '#c4862a', '#ffdb88', zinabre=.05); corintio(REDONDA, pr, .40, -.62, .42, extra=[casco(lambda a, z: np.minimum(.18 - np.abs(z + .58), np.abs(a) - 1.55), .05, .045)])
    faixa = [(-.2, .62), (.0, .60), (.055, .42), (.20, .30), (.34, .36), (.40, .27), (.62, .32), (.66, .22), (.90, .22), (.90, .15), (.55, .165), (.30, .195), (.12, .13), (.075, .02), (.052, -.24), (.0, -.35), (-.2, -.35)]; G = [casco(lambda a, z: -_sd(faixa, np.abs(a) * U, z), .055, .05), _crista(.58, -.35, .075, .085)] + _fio([(.095, .05), (.14, .115), (.27, .18), (.43, .165), (.515, .07), (.485, -.06), (.37, -.145), (.250, -.185), (.215, -.40), (.262, -.98)], .024, .022) + _beira(.40, -.62, .42, .34, .25, .024, .02); objeto('ouro', solta(G), ou); objeto('rubis', solta(_gemas([(0, .30)], .095, .10, .8) + _gemas([(l * u, .245) for l in (-1, 1) for u in (.30, .55, .76)], .042, .085)), m_pedra('#2a0204', '#e01818', .9), False); H = []
    for l in (-1, 1): p = np.array(no_elmo(l * 1.42, .22, -.02)); H.append(raiz([tuple(p), tuple(p + (l * .26, -.04, -.02)), tuple(p + (l * .52, -.08, .18)), tuple(p + (l * .60, -.10, .52)), tuple(p + (l * .47, -.12, .86)), tuple(p + (l * .56, -.14, 1.12))], [.150, .140, .118, .090, .055, .006], 3, 3, .05, 1, .0, 8, 18)); H += [poe(aro((0, 0, 0), .135 - .012 * k, .018, 'x', 26, 7), tuple(p + (l * (.10 + .09 * k), -.02 - .012 * k, -.02 + .012 * k * k)), (0, -10 * k * l, 0)) for k in range(4)]
    objeto('chifres', solta(H), m_quitina('#0a090b', '#2c282c', '#8a8088', (.16, .36)))


def elmo_primordial():
    """a cabeça de um Primordial: osso em placas, carne roxa e dentes por fora"""
    V = Volume((-.95, -1.15, -1.12), (.95, 1.05, 1.18), .020); V.bola((0, .10, .22), (.68, .84, .76), .02); V.bola((0, -.38, .22), (.55, .58, .44), .16); V.bola((0, -.26, -.62), (.54, .66, .34), .10); V.bola((0, .30, -.40), (.58, .50, .55), .16)
    X, Y, Z = np.meshgrid(*V.eixos, indexing='ij'); boca = np.maximum(np.abs(Z + .22 - .12 * (Y + 1)) - np.clip((-Y + .32) * .34, .0, .42), Y - .30); k = .05; V.D = np.maximum(V.D, -boca); [V.bola((l * .30, -.86, .36), (.12, .16, .055), .05, True) for l in (-1, 1)]; [V.tubo([(l * .12, -.92, .40), (l * .30, -.72, .66), (l * .30, .0, .98), (l * .22, .55, .92)], [.05, .08, .07, .04], .06) for l in (-1, 1)]; V.D += .022 * V.ruido(.20, 5, 3) + .012 * np.sin(Z * 15 + 3 * np.abs(X) + Y * 5) * np.clip(Y + .5, 0, 1); osso = m_osso_velho('#6a5c42', '#b8aa86', '#f4ead0', '#1c1420', esc=1.4); objeto('osso', V.malha(), osso); P = []
    for y, z, h, a in ((-.50, .72, .20, .20), (-.18, .92, .26, .24), (.18, .98, .30, .26), (.52, .84, .30, .24), (.80, .56, .28, .20)):
        for l in (-1, 0, 1): b = np.array((l * .30, y + .06 * abs(l), z - .10 * abs(l))); P.append(ponta(tuple(b - (0, .16, .06)), tuple(b + (l * .10, .26, h)), a, .075, (0, .02, .10), (0, -.5, .8), 12, 14))
    for l in (-1, 1): P += [ponta((l * .60, y, z), (l * (.60 + h), y + .30, z + .10), .16, .07, (l * .06, 0, .04), (l, 0, .3), 12, 14) for y, z, h in ((.05, .30, .24), (.30, -.05, .26), (.10, -.55, .20), (.45, -.45, .22))]
    objeto('placas', solta(P), m_osso_velho('#7a6c50', '#b8aa86', '#f4ead0', '#3a3028', esc=4)); carne = m_quitina('#1c0626', '#5a1c78', '#b060e0', (.20, .40), 1.4); W = Volume((-.62, -.80, -.80), (.62, .60, .40), .022); W.bola((0, -.02, -.22), (.52, .62, .44), .02); W.D += .03 * W.ruido(.16, 6, 3) + .018 * np.sin(np.meshgrid(*W.eixos, indexing='ij')[0] * 24); objeto('carne', W.malha(), carne); D = []
    arco = lambda g, rx, ry: (rx * math.sin(g), -.16 - ry * math.cos(g))
    for k, g in enumerate(np.linspace(-1.35, 1.35, 13)): x, y = arco(g, .53, .74); w = .058 + .030 * (abs(abs(g) - .55) < .25); h = .22 + .20 * (abs(abs(g) - .55) < .25) + .03 * (k % 2); D.append(espinho((x * .97, y * .97, .14 + .10 * (1 - math.cos(g))), (x * 1.02, y * 1.02 - .02, .14 - h + .10 * (1 - math.cos(g))), w, (0, -.03, 0), 9, 7))
    for k, g in enumerate(np.linspace(-1.30, 1.30, 12)): x, y = arco(g, .49, .70); w = .054 + .028 * (abs(abs(g) - .35) < .2); h = .20 + .18 * (abs(abs(g) - .35) < .2) + .03 * (k % 2); D.append(espinho((x * .98, y * .98, -.60 + .06 * (1 - math.cos(g))), (x * 1.0, y * 1.0 - .02, -.60 + h + .06 * (1 - math.cos(g))), w, (0, -.03, 0), 9, 7))
    objeto('dentes', solta(D, .7), m_osso_velho('#8a7a58', '#d8caa4', '#fff8e4', '#2a1830', esc=3))


def elmo_raiz():
    """máscara de raízes da Floresta Morta: a madeira cresceu em volta de um rosto"""
    ma = m_osso_velho('#14130b', '#45422c', '#8c8660', '#040503', musgo=.6, c_musgo='#24401c', esc=1.2); fr = [(-.3, -1.3), (-.3, -.42), (.0, -.42), (.06, -.22), (.09, -.04), (.16, .02), (.33, .13), (.44, .17), (.43, .10), (.33, -.02), (.21, -.10), (.13, -.36), (.16, -1.3)]; objeto('fundo', casco(lambda a, z: np.minimum(_sd(fr, np.abs(a) * U, z), z - _pe(a, .30, -.70, .34)), -.03, .05), ma); _breu(); L = []; rs = np.random.RandomState(8)
    def r_(P, r, s, l): L.append(raiz([tuple(no_elmo(u / U * l, z, o, .05)) for u, z, o in P], r, s, 5, .22, 5, .14, 5, 11))
    for l in (-1, 1):
        r_([(.02, .30, .10), (.05, .10, .09), (.05, -.16, .10), (.02, -.44, .06)], [.050, .062, .050, .012], 1, l); r_([(.03, .60, .07), (.10, .34, .10), (.22, .20, .09), (.44, .25, .07), (.72, .30, .05), (1.1, .22, .04)], [.045, .070, .062, .056, .05, .03], 2, l); r_([(.02, .80, .05), (.16, .52, .07), (.40, .38, .06), (.80, .46, .05), (1.3, .40, .04)], [.05, .066, .06, .055, .03], 3, l); r_([(.05, .92, .04), (.30, .66, .05), (.70, .62, .05), (1.2, .66, .04), (1.8, .50, .03)], [.05, .065, .06, .055, .03], 4, l)
        r_([(.24, -.13, .06), (.18, -.40, .07), (.20, -.70, .06), (.24, -1.04, .03)], [.050, .058, .055, .010], 5, l); r_([(.47, .16, .05), (.40, -.12, .07), (.34, -.45, .07), (.34, -.78, .06), (.30, -1.08, .02)], [.044, .064, .062, .052, .010], 6, l); r_([(.70, .20, .05), (.58, -.15, .06), (.52, -.48, .06), (.44, -.82, .04), (.42, -.98, .0)], [.05, .066, .062, .046, .010], 7, l); r_([(1.0, .15, .04), (.82, -.16, .05), (.74, -.46, .05), (.62, -.76, .04), (.66, -.92, .02)], [.05, .066, .06, .045, .010], 8, l); r_([(1.4, .20, .03), (1.15, -.18, .04), (1.02, -.50, .05), (.90, -.80, .06)], [.055, .066, .055, .012], 9, l); r_([(1.95, .25, .03), (1.65, -.15, .04), (1.45, -.48, .05), (1.40, -.80, .08)], [.055, .066, .055, .012], 10, l); r_([(2.05, .70, .02), (2.0, .2, .03), (1.9, -.35, .04), (1.95, -.78, .08)], [.05, .066, .055, .012], 11, l)
        for a, z, d, r, s in ((.62, .58, (.16, -.10, .82), .066, 1), (.95, .46, (.40, -.06, .80), .074, 2), (1.35, .40, (.54, .04, .56), .068, 3), (1.15, .20, (.52, -.08, .24), .054, 4), (.35, .78, (.06, -.04, .60), .054, 5), (1.9, .50, (.34, .26, .46), .055, 6)): p = np.array(no_elmo(a * l, z, .0)); d = np.array((d[0] * l, d[1], d[2])); q = p + d * .55 + rs.uniform(-.05, .05, 3); e = p + d; L.append(raiz([tuple(p), tuple(p + d * .28 + (l * .06, 0, 0)), tuple(q), tuple(e)], [r, r * .86, r * .62, .008], s, 4, .18, 4, .14, 5, 9)); f = q + np.array((l * rs.uniform(.12, .24), rs.uniform(-.12, .02), rs.uniform(.10, .24))); L.append(raiz([tuple(q - d * .06), tuple((q + f) / 2 + (0, 0, -.02)), tuple(f)], [r * .56, r * .42, .006], s + 20, 4, .16, 4, .12, 4, 8))
    objeto('raizes', solta(L), ma); objeto('seiva', _losango(0, .42, .075, .170, .115), _acesa('#18b050', '#d8ffe0', .8), False); objeto('fresta', solta(_fio([(.20, .035), (.33, .125), (.435, .165)], [.006, .012, .005], .0) + _fio([(.20, -.10), (.13, -.36), (.15, -.60)], [.004, .010, .003], -.005)), m_luz('#3cff7a', 1.4))


def elmo_rivas():
    """o elmo dourado de Rivas: pedras de três cores na faixa e um véu de pano de ouro"""
    ou = m_ouro('#a87420', '#d8a43c', '#fff0b0', zinabre=.0, rug=(.18, .36)); corintio(REDONDA, ou, .34, -.64, .46, nome='chapas', extra=[casco(lambda a, z: .085 - np.abs(z - .30 - .06 * np.exp(-(a / .25) ** 2)), .050, .05), casco(lambda a, z: np.minimum(np.minimum(_sd([(-.2, .30), (.06, .28), (.085, .10), (.062, -.20), (.0, -.42), (-.2, -.42)], np.abs(a) * U, z) * -1, 9), 9), .055, .05), _crista(.42, -.10, .10, .07)] + _fio([(.095, .05), (.14, .115), (.27, .18), (.43, .165), (.515, .07), (.485, -.06), (.37, -.145), (.250, -.185), (.215, -.40), (.262, -.98)], .020, .018) + _beira(.34, -.64, .46, .34, .25, .020, .02))
    objeto('gravura', solta([x for l in (-1, 1) for u, z, r, s in ((.44, -.42, .13, 1), (.70, -.14, .13, -1), (.44, -.74, .10, -1), (.90, -.42, .13, 1), (.46, .58, .13, 1), (.95, .58, .13, -1), (.24, .60, .08, -1)) for x in _fio(_espiral(u, z, r, 1.6, s, 1.0), .013, .008, lados=(l,))] + _fio([(.13, .50), (.40, .74), (.70, .86)], .014, .008) + _fio([(.72, .42), (.72, .70), (.52, .90)], .014, .008)), m_ferro('#2a1604', '#4a2c0a', '#7a5216'))
    P = lambda z0: [(l * u, .30) for l in (-1, 1) for u in z0]; az, ve = m_pedra('#04103a', '#2458d8', .8), m_pedra('#2a0204', '#d81c20', .8); objeto('azul', solta(_gemas([(0, .345)], .085, .10, .8) + _gemas(P((.42, .80)), .046, .085) + [poe(gema(.05, .7, 8), (0, -.50, .905), (55, 0, 0))]), az, False); objeto('rubi', solta(_gemas(P((.21, .61, 1.02)), .046, .085) + [poe(gema(.05, .7, 8), (0, -.685, .665), (72, 0, 0))] + _gemas([(l * .70, -.38) for l in (-1, 1)], .036, .03)), ve, False)
    a = np.concatenate([np.linspace(1.15, 2 * np.pi - 1.15, 150)]); T = np.linspace(0, 1, 40)[:, None]; onda = np.sin(a * 13) * .5 + np.sin(a * 23 + 1) * .3; r = .70 + .10 * T + .34 * T ** 1.6 + .055 * onda * (T ** .6); z = .26 - 1.36 * T - .06 * np.sin(a * 5) * T; objeto('veu', placa(np.stack([np.sin(a) * r * 1.0, -np.cos(a) * r * 1.10, z * np.ones_like(a)], 2), .022), m_tecido('#7a5210', '#d8a53c', '#ffe9a8', trama=26))


# ---------------------------------------------------------------- o Ossário: um crânio dentro de cada elmo
def _no_osso(P, r, o, bv, lados=(-1, 1)):
    """filete em cima do osso de verdade (o crânio é menor que o elmo): solta cada ponto de fora para dentro"""
    R = []
    for l in lados:
        q = np.array(P, float); d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))]); t = np.linspace(0, d[-1], max(8, int(d[-1] / .025))); C = []
        for u, z in zip(np.interp(t, d, q[:, 0]) / U * l, np.interp(t, d, q[:, 1])):
            di = np.array((math.sin(u) * math.cos(z * .9), -math.cos(u) * math.cos(z * .9), math.sin(z * .9))); h = bv.ray_cast(mathutils.Vector(di * 2.4 + (0, 0, .05)), mathutils.Vector(-di))[0]
            if h is not None: C.append(np.array(h) + di * o)
        if len(C) > 3: R.append(tubo_malha_(np.array(C), r if isinstance(r, (list, tuple)) else [r, r], 8))
    return R
def _oss(face, chapa, filete, crista=0, caveirinha=None, espirais=True, esc=.90, bico=.34):
    v, f, at = cranio(.019, False, dentes=True); v = np.asarray(v) * (esc * .98, esc * .90, esc) + (0, .03, -.07); objeto('caveira', (v, f, at), face); bv = mathutils.bvhtree.BVHTree.FromPolygons(v.tolist(), np.asarray(f).tolist()); g = lambda a: np.abs(a); lado = [(.40, -1.4), (.44, -.55), (.52, -.20), (.60, .06), (.62, .20), (1.9, .20), (2.2, .2), (2.2, -1.4)]
    L = [casco(lambda a, z: np.minimum(-_sd(lado, g(a) * U, z), z - np.interp(g(a), [.5, .75, 1.1, 1.6, np.pi], [-1.02, -1.06, -.78, -.62, -.66])), .045, .05)]; objeto('chapas', solta(L, 0), chapa); G = [_crista(.34, -.30, .050, .10 if not crista else .20, crista)]
    for l in (-1, 1): G += _fio([(.62, .20), (.60, .06), (.52, -.20), (.44, -.55), (.40, -.98)], .020, .070, lados=(l,)); G += [tubo_malha_(no_elmo(np.linspace(.60, np.pi, 60) * l, np.interp(np.linspace(.60, np.pi, 60), [.5, .75, 1.1, 1.6, np.pi], [-1.02, -1.06, -.78, -.62, -.66]), .065), [.018, .018], 8)]
    if espirais: G += _no_osso([(.0, .42), (.10, .37), (.24, .40), (.42, .34), (.70, .33), (1.1, .30)], .024, .012, bv) + _no_osso([(.05, .52), (.16, .50), (.26, .58), (.30, .72)], .018, .010, bv); objeto('gravura', solta([x for l in (-1, 1) for u, z, r, s in ((.36, .60, .14, 1), (.72, .56, .14, -1), (.24, .92, .11, -1), (1.05, .62, .14, 1), (.95, .95, .12, 1)) for x in _no_osso(_espiral(u, z, r, 1.6, s, 1.0), [.012, .022, .018], .006, bv, (l,))] + [x for l in (-1, 1) for u, z, r, s, o in ((.62, -.60, .13, 1, .055), (.92, -.18, .14, -1, .055)) for x in _fio(_espiral(u, z, r, 1.6, s, 1.0), [.012, .024, .020], o, lados=(l,))]), m_ouro('#8a5612', '#e0a83a', '#ffe9a8', zinabre=.0))
    objeto('filete', solta(G), filete)
    if caveirinha: v, f, at = cranio(.030, False, dentes=False); objeto('caveirinha', (np.asarray(v) * .155 + (0, -.80, .47), f, at), caveirinha)
    a_, z_ = np.meshgrid(np.linspace(0, 2 * np.pi, 40), np.linspace(-1.0, -.35, 12)); objeto('breu', pano(no_elmo(a_, z_, -.12, 0) * (.92, .86, 1)), m_breu())
def oss_kravenox_capacete():
    """aço negro com a caveira vermelha no alto"""
    pr = m_ferro('#101013', '#34343c', '#b4b4c0', fio='#4a4a54', f_fio=.030, rug=(.26, .48)); testa = [(-.2, .56), (.04, .54), (.17, .36), (.52, .31), (.86, .25), (.86, .17), (.50, .205), (.20, .150), (.090, .07), (.062, -.16), (.012, -.32), (-.2, -.32)]
    corintio(BRAVA, pr, .38, -.60, .42, extra=[casco(lambda a, z: -_sd(testa, np.abs(a) * U, z), .050, .05), _crista(.52, -.25, .05, .08), casco(lambda a, z: np.minimum(.19 - np.abs(z + .56), np.abs(a) - 1.45), .06, .045)]); v, f, at = cranio(.024, False); ve = m_osso_velho('#4a0508', '#a01c22', '#ff8a80', '#180102', esc=1.5); objeto('caveira', (np.asarray(v) * .36 + (0, -.06, 1.18), f, at), ve); objeto('pontas', solta([espinho((l * x, .05 + y, .96), (l * (x + .20), .10 + y, .96 + h), .055, (l * .05, 0, 0), 9, 7) for l in (-1, 1) for x, y, h in ((.20, .0, .34), (.32, .10, .24), (.10, .22, .40))]), ve)
def oss_thornox_capacete(): _oss(m_osso_velho('#8c8472', '#cfc7b4', '#fffdf6', '#28221a'), m_osso_velho('#8c8472', '#cfc7b4', '#fffdf6', '#28221a'), m_ouro('#6e420e', '#d8a032', '#ffe9a8', zinabre=.02), 5, m_ouro('#7a4c10', '#d8a032', '#ffe9a8', zinabre=.02)); objeto('aureola', poe(aro((0, 0, 0), .62, .038, 'z', 70, 10), (0, .10, 1.42), (-10, 0, 0)), m_luz('#ffcf50', 2.2))
def oss_lyra_capacete(): p = m_prata('#4a5560', '#a8b4c0', '#ffffff'); _oss(p, p, m_prata('#5a6672', '#c4d0da', '#ffffff'), 0, p, False); objeto('placas', solta([casco(lambda a, z: np.minimum(z - .52 - .10 * np.abs(np.sin(a * 1.5)), np.abs(a) - .12), .020, .04), casco(lambda a, z: np.minimum(.13 - np.abs(z - .40 + .10 * np.abs(a)), np.abs(a) - .42), .035, .04)] + _fio([(.18, .70), (.45, .58), (.80, .62)], .014, .035), 0), p)
def oss_seraphyne_capacete(): p = m_osso_velho('#0c0a12', '#2c2838', '#8a80a8', '#030206'); _oss(p, m_ferro('#0e0c14', '#2c2838', '#9a90b8', rug=(.26, .46)), m_ferro('#14101c', '#3c3450', '#a89cd0', rug=(.2, .4)), 4, m_osso_velho('#141020', '#4a4260', '#b0a4d0', '#040308'), False)
def oss_mae_capacete(): _oss(m_osso_velho('#5a523c', '#a09676', '#e8e0c4', '#0e0c08', musgo=.35, c_musgo='#2c5236'), m_ouro('#3a2a10', '#8a6a34', '#e8cc88', zinabre=.35), m_ouro('#4a3410', '#a67c38', '#ffe0a0', zinabre=.30), 5, m_osso_velho('#5a4a26', '#b8a46c', '#fff0c4', '#0e0a04'), False)
def oss_erya_capacete():
    """osso branco com o símbolo aceso na testa"""
    os_ = m_osso_velho('#8c8474', '#d8d2c4', '#ffffff', '#2c2620'); ab = [(-.3, -1.3), (-.3, -.40), (.0, -.40), (.075, -.30), (.082, -.12), (.10, .03), (.20, .10), (.36, .115), (.47, .06), (.46, -.05), (.34, -.14), (.215, -.19), (.22, -.42), (.30, -1.3)]; corintio(ab, os_, .36, -.64, .50, extra=[casco(lambda a, z: -_sd([(-.2, .20), (.09, .20), (.13, .06), (.10, -.12), (.115, -.28), (.05, -.42), (-.2, -.46)], np.abs(a) * U, z), .055, .05), _crista(.70, -.20, .055, .11), casco(lambda a, z: np.minimum(.19 - np.abs(z + .56), np.abs(a) - 1.35), .06, .045)] + [x for l in (-1, 1) for x in _fio([(.10, .165), (.30, .20), (.52, .14), (.60, .0)], .028, .020, lados=(l,)) + _fio([(.62, -.10), (.50, -.30), (.46, -.60)], .022, .015, lados=(l,)) + _fio([(.70, .52), (.95, .30), (1.0, .02), (.80, -.20)], .030, .015, lados=(l,)) + _fio(_espiral(.90, .42, .10, 1.2, 1, 0), .018, .015, lados=(l,))])
    objeto('narinas', solta([poe(bolota_(1.0, 10, 8), no_elmo(l * .055, -.27, .062), (0, 0, 0)) for l in (-1, 1)][:0] + [poe(gema(.030, .5, 6), no_elmo(l * .07, -.28, .058), (90, 0, 0)) for l in (-1, 1)]), m_breu()); S = [tubo_malha_(no_elmo(np.sin(t) * .115 / U, .46 + np.cos(t) * .115, .022), [.016, .016], 7) for t in (np.linspace(.6, 2 * np.pi - .6, 40),)] + _fio([(0, .24), (0, .46)], [.016, .020, .010], .030, lados=(1,)) + _fio([(0, .40), (.06, .46), (.055, .53)], .012, .024)
    for k in range(8): g = k * np.pi / 4; S += _fio([(math.sin(g) * .15, .46 + math.cos(g) * .15), (math.sin(g) * .24, .46 + math.cos(g) * .24)], [.022, .004], .022, lados=(1,))
    objeto('simbolo', solta(S), m_luz('#f4f8ff', 2.4))


# ---------------------------------------------------------------- pano: capuzes e turbante
def capuz_couro():
    """o capuz do começo do jogo: couro cru, costura grossa e duas correias"""
    co = m_couro('#2c1a0e', '#6e4a2e', '#b58a62', rug=(.5, .8)); (m, b) = capuz(.020, sem=7, abertura=(.47, .80, .64)); objeto('capuz', m, co); objeto('costura', solta(pontos_de_costura([(0, -.46, .78), (.02, -.10, .96), (0, .30, .92), (0, .66, .66), (0, .86, .20)], 11, .13, .016, (1, 0, .1)) + pontos_de_costura([(.44, -.42, .46), (.56, -.10, .56), (.58, .30, .50)], 6, .10, .013, (.2, 0, 1))), m_couro('#120a05', '#2c1a0c', '#6a4a2a')); C = []
    for l, y in ((-1, -.72), (1, -.66)): C.append(placa(np.array([[(l * .34 + x, y - .07 - .05 * math.sin(math.pi * t) - .10 * t, -.46 - .62 * t) for x in np.linspace(-.075, .075, 5)] for t in np.linspace(0, 1, 9)]), .035))
    C.append(placa(np.array([[(x, -.80 - .05 * math.cos(x * 2), -.50 + z) for x in np.linspace(-.52, .52, 16)] for z in np.linspace(.06, -.06, 4)]), .035)); objeto('correias', solta(C), m_couro('#1c0f07', '#4a2c18', '#9a6a40')); objeto('fivela', solta([poe(gema(.042, .8, 8), (l * .34, -.90, -.52), (90, 0, 0)) for l in (-1, 1)] + [poe(aro((0, 0, 0), .075, .018, 'y', 24, 7), (l * .34, -.93, -.80)) for l in (-1, 1)]), m_ferro('#3a3a3c', '#8a8a90', '#e8e8f0')); R = []
    rs = np.random.RandomState(3); [R.append(ponta((math.sin(a) * .98, -math.cos(a) * .86, -.88), (math.sin(a) * 1.05, -math.cos(a) * .93, -1.12 - rs.uniform(0, .10)), rs.uniform(.08, .13), .035, (0, 0, 0), (math.sin(a), -math.cos(a), 0), 8, 10)) for a in np.linspace(0, 2 * np.pi, 22)[:-1]]; objeto('rasgos', solta(R), co)
def capuz_vale():
    """a mortalha de um espírito do Vale: pano que virou névoa, vazio por dentro"""
    pa = m_tecido('#62787c', '#8ea6a8', '#d8ecea', trama=30); rs = np.random.RandomState(5); V = Volume((-1.45, -1.15, -1.42), (1.45, 1.40, 1.62), .024); V.bola((0, .06, .14), (.665, .80, .84), .02); V.tubo([(0, .34, .76), (0, .70, .80), (0, 1.02, .56), (0, 1.20, .30)], [.32, .21, .11, .02], .20); V.bola((0, .05, -.52), (.62, .60, .34), .20)
    X, Y, Z = np.meshgrid(*V.eixos, indexing='ij'); a = np.arctan2(X, -Y); r = np.sqrt(X ** 2 + (Y * 1.18) ** 2); alt = np.clip((-.34 - Z) / .55, 0, 1); pe = -.98 - .16 * np.sin(a * 5 + 1) - .20 * np.abs(np.sin(a * 8.5 + .4)) ** 2.2 - .10 * np.sin(a * 13); cone = np.maximum(r - (.56 + .58 * alt ** .8 + .06 * alt * np.sin(a * 9)), np.maximum(Z + .32, pe - Z)); k = .12; h = np.clip(.5 + .5 * (V.D - cone) / k, 0, 1); V.D = V.D * (1 - h) + cone * h - k * h * (1 - h)
    V.D += .030 * np.sin(Z * 12 + 2.6 * np.abs(a) + 1.6 * V.ruido(.5, 11, 2)) * np.clip(Y + .5, 0, 1) + .014 * V.ruido(.20, 12, 3); V.bola((0, -.12, .12), (.545, .70, .76), .03, True); boca = np.abs(np.sin(X * 14 + 1.2)) ** 1.6 * .24 + .06 * np.sin(X * 31); V.D = np.maximum(V.D, -(np.sqrt((X / .47) ** 2 + ((Y + .80) / .80) ** 2 + ((Z - .06 + np.clip(Z, 0, 1) * boca) / .68) ** 2) - 1) * .5); V.bola((0, .02, -.80), (.44, .40, .62), .05, True); objeto('capuz', V.malha(), pa); _fundo_()
def _fundo_(r=(.525, .34, .74), c=(0, -.48, .10)): a, h = np.meshgrid(np.linspace(0, 2 * np.pi, 44), np.linspace(-1.35, 1.52, 26)); P = np.stack([np.sin(a) * np.cos(h) * r[0], -np.cos(a) * np.cos(h) * r[1], np.sin(h) * r[2]], 2) + c; v, f, at = pano(P); f = np.asarray(f); m = np.asarray(v)[f].mean(1); f = f[m[:, 1] > -.56]; objeto('breu', (v, f[:, ::-1], at), m_breu())
def turbante():
    """o turbante das Areias: muitas voltas de linho, a faixa bordada com a pedra turquesa e o lenço no pescoço"""
    li, ou = m_tecido('#b39868', '#d2ba8c', '#fff4da', trama=46), m_ouro('#7a4c14', '#c8923a', '#ffe0a0', zinabre=.05); V = Volume((-1.20, -1.30, -.10), (1.20, 1.30, 1.44), .024); V.bola((0, .04, .37), (.915, 1.005, .815), .02); X, Y, Z = np.meshgrid(*V.eixos, indexing='ij')
    R, c = np.array((.86, .95, .76)), np.array((0, .04, .36))
    for l, tomba in ((1, .30), (-1, .26)):      # voltas que cruzam na testa e sobem para o alto, uma por cima da outra
        for k in range(6): fi = math.radians(8 + 27 * k + (9 if l < 0 else 0)); ex = np.array((math.cos(tomba), 0, l * math.sin(tomba))); ey = np.array((-l * math.sin(tomba) * math.sin(fi), -math.cos(fi), math.cos(tomba) * math.sin(fi))); V.tubo([tuple(c + R * (1.0 + .02 * k) * (ex * math.cos(g) + ey * math.sin(g))) for g in np.linspace(-.1, np.pi + .1, 11)], [.115] * 2, .030, 14)
    for k in range(4): V.tubo([(math.sin(g) * (.90 - .06 * k), .06 + max(0, math.cos(g)) * (.98 - .06 * k), .16 + .19 * k) for g in np.linspace(-1.75, 1.75, 11)], [.12] * 2, .030, 14)
    V.D += .010 * V.ruido(.10, 3, 3) + .010 * np.sin(Z * 34 + X * 22); objeto('pano', V.malha(), li)
    fx = lambda a, z, o: np.stack([np.sin(a) * (.93 + o), .02 - np.cos(a) * (1.05 + o), .22 + z + .12 * np.cos(a)], -1); a = np.linspace(-1.5, 1.5, 60); objeto('faixa', solta([placa(np.array([fx(a, z, .035) for z in np.linspace(.15, -.15, 7)]), .035)] + [tubo_malha_(fx(a, np.full(60, z), .065), [.022, .022], 7) for z in (.155, -.155)] + [poe(aro((0, 0, 0), .165, .035, 'y', 34, 8), (0, -1.13, .36))]), ou); objeto('gravura', solta([tubo_malha_(fx(np.array(x), np.array(y), .064), [.012, .016, .012], 6) for l in (-1, 1) for k in range(5) for x, y in [zip(*[(l * (.32 + .24 * k + q), w) for q, w in _espiral(0, 0, .11, 1.6, 1 if k % 2 else -1, 0)])]]), m_ouro('#a8701c', '#ffd070', '#fff6d0', zinabre=.0)); g = gema(.150, .75, 10, .5); objeto('pedra', poe((np.asarray(g[0]) * (.80, 1.15, 1), g[1], g[2]), (0, -1.13, .36), (90, 0, 0)), _acesa('#0a8a80', '#9ffff0', .25), False)
    W = Volume((-1.18, -1.22, -1.32), (1.18, 1.18, .40), .024); X, Y, Z = np.meshgrid(*W.eixos, indexing='ij'); a = np.arctan2(X, -Y); alt = np.clip((-.30 - Z) / .8, 0, 1); r = np.sqrt((X / .92) ** 2 + (Y / 1.02) ** 2); casca_ = np.abs(r - (.80 + .14 * alt + .030 * np.sin(a * 7 + Z * 5) * alt)) - .075; W.D = np.maximum(casca_, np.maximum(Z - .32, -1.16 - .05 * np.sin(a * 4) - Z)) * .9
    for k, (z, rr, w, s) in enumerate(((-.62, .82, .11, .10), (-.80, .90, .125, .05), (-.98, .98, .125, .02), (-.70, .86, .10, -.12), (-1.10, 1.0, .10, .05))): W.tubo([(math.sin(g) * rr * .94, -math.cos(g) * rr * 1.06, z + s * math.cos(g) + .04 * math.sin(g * 2 + k)) for g in np.linspace(0, 2 * np.pi, 26)], [w] * 2, .045, 14)
    for l in (-1, 1): W.tubo([(l * .66, -.42, .30), (l * .68, -.50, -.08), (l * .58, -.70, -.40), (l * .30, -.90, -.60), (0, -.96, -.66)], [.09, .10, .11, .11, .11], .04, 14); W.tubo([(l * .80, -.10, .30), (l * .82, -.16, -.20), (l * .74, -.34, -.62), (l * .50, -.66, -.86)], [.10, .11, .11, .10], .04, 14)
    W.D += .012 * np.sin(a * 16 + Z * 9) + .008 * W.ruido(.10, 4, 3); W.bola((0, -.92, -.14), (.50, .62, .46), .05, True); objeto('lenco', W.malha(), li)


# ---------------------------------------------------------------- coroas (raio 1 = a volta da cabeça)
def _anel_(n, f): return [tuple(f(2 * np.pi * k / n)) for k in range(n)] + [tuple(f(0))]
def _brasa_(c1, c0, z0=-.16, z1=.40, r=.985):
    """o clarão que aparece entre os galhos: uma cinta fina, acesa embaixo e apagando para cima"""
    v, f, at = pano(np.array([[(math.sin(a) * r, -math.cos(a) * r, z) for a in np.linspace(0, 2 * np.pi, 61)] for z in np.linspace(z0, z1, 6)])); at['comp'] = np.repeat(np.linspace(0, 1, 6), 61).astype(F); m = Material('clarao'); t = m.conta('ADD', m.atributo('comp'), m.conta('MULTIPLY', m.conta('SUBTRACT', m.barulho(4, 5, .6, .5), .5), .9)); x = m.mistura(m.faixa(t, .0, .9), cor(c1), cor(c0)); objeto('brasa', (v, f, at), m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': 1.0, 'Emission Color': x, 'Emission Strength': m.faixa(t, .1, .95, .8, .05)}).outputs[0]))
def coroa_espinhos():
    """galhos de espinho trançados, com brasa no miolo"""
    L = []; rs = np.random.RandomState(6)
    for k in range(6): f = k * np.pi / 3; am = .15 + .03 * (k % 3); L += sarca(_anel_(16, lambda a: (math.sin(a) * (1.06 + .06 * math.sin(a * 3 + f)), -math.cos(a) * (1.06 + .06 * math.sin(a * 3 + f)), .12 + am * 1.35 * math.sin(a * 3 + f * 1.7))), .046, 20, k + 1, (.12, .26), 5, (1, 1, 1, 1), .4)
    for k in range(11): a = 2 * np.pi * k / 11; d = np.array((math.sin(a), -math.cos(a), 0)); h = .92 if k == 0 else rs.uniform(.50, .78); L.append(espinho(tuple(d * 1.04 + (0, 0, .10)), tuple(d * (1.14 + rs.uniform(0, .14)) + (0, 0, .24 + h)), .078, tuple(d * .05), 9, 9))
    objeto('galhos', solta(L), m_espinho('#100809', '#2a1112', '#8a3028', (.34, .60))); _brasa_('#ff2a12', '#3a0402', .0, .46)
def coroa_soberano():
    """ferro retorcido e rubis acesos"""
    fe = m_ferro('#100e13', '#36323c', '#b0a8b8', rug=(.22, .44)); L = [tubo_(_anel_(30, lambda a: (math.sin(a) * 1.05, -math.cos(a) * 1.05, z + s * math.cos(a * 5))), [.055, .055], 9, 3) for z, s in ((-.04, .07), (.16, -.07), (.06, .0))]; R = []
    for k in range(10):
        a = 2 * np.pi * k / 10; d = np.array((math.sin(a), -math.cos(a), 0)); la = np.array((math.cos(a), math.sin(a), 0)); par = k % 2 == 0; h = 1.12 if k == 0 else .74 if par else .58; b = d * 1.08 + np.array((0, 0, .10)); L.append(ponta(tuple(b), tuple(b + d * (.12 if par else .20) + (0, 0, h)), .165 if k == 0 else .125 if par else .095, .060, (0, 0, 0), tuple(d), 14, 12)); L.append(ponta(tuple(b), tuple(b + d * .03 - (0, 0, .36 if k == 0 else .27)), .115, .050, (0, 0, 0), tuple(d), 9, 10))
        for s in (-1, 1): L.append(raiz([tuple(b + la * s * .05 - (0, 0, .04)), tuple(b + la * s * .24 + (0, 0, .06)), tuple(b + la * s * .30 + d * .05 + (0, 0, .28)), tuple(b + la * s * .20 + d * .09 + (0, 0, .52))], [.060, .056, .040, .005], k, 3, .10, 3, .06, 5, 8))
        g = gema(1.0, .55, 6, .42); q = .125 if k == 0 else .085; R.append(poe((np.asarray(g[0]) * (q * .80, q * 1.6, q), g[1], g[2]), tuple(d * 1.18 + (0, 0, .08)), (90, 0, math.degrees(a))))
    objeto('ferro', solta(L), fe); objeto('rubis', solta(R), _acesa('#b00804', '#ff8a3a', .75), False); _brasa_('#d01408', '#1a0202', .0, .38)
def coroa_raiz():
    """raízes vivas da Floresta Morta, com brotos acesos"""
    ma = m_osso_velho('#17150b', '#4a4628', '#928a5c', '#050503', musgo=.7, c_musgo='#28501c', esc=1.4); L = []; B = []; rs = np.random.RandomState(9)
    for k in range(5): f = k * 1.26; L.append(raiz(_anel_(14, lambda a: (math.sin(a) * (1.05 + .06 * math.sin(a * 4 + f)), -math.cos(a) * (1.05 + .06 * math.sin(a * 4 + f)), .06 + .13 * math.sin(a * 3 + f * 1.5))), [.056, .060, .052, .056], k + 1, 5, .20, 9, .14, 5, 10))
    for k in range(13):
        a = 2 * np.pi * (k + .2) / 13; d = np.array((math.sin(a), -math.cos(a), 0)); la = np.array((math.cos(a), math.sin(a), 0)); h = rs.uniform(.52, .92); s = rs.choice((-1, 1)); p = d * 1.05 + np.array((0, 0, .10)); q = p + d * .10 + la * s * .10 + (0, 0, h * .55); e = p + d * .18 + la * s * .02 + (0, 0, h); L.append(raiz([tuple(p), tuple(p + d * .06 + la * s * .02 + (0, 0, h * .3)), tuple(q), tuple(e)], [.062, .052, .036, .005], k + 9, 4, .18, 4, .12, 5, 8)); w = q + la * s * .16 + d * .06 + np.array((0, 0, .14)); L.append(raiz([tuple(q), tuple((q + w) / 2), tuple(w)], [.026, .020, .004], k + 40, 4, .14, 4, .1, 4, 7))
        if k % 2 == 0:
            c = d * 1.16 + la * .05 + np.array((0, 0, .06)); [B.append(ponta(tuple(c), tuple(c + d * .10 + la * x + (0, 0, z)), .055, .022, tuple(d * .05), tuple(d), 9, 9)) for x, z in ((-.13, .10), (.0, .20), (.13, .10))]
    objeto('raizes', solta(L), ma); m = Material('broto'); t = m.atributo('comp'); objeto('brotos', solta(B), m.liga(m.no('BsdfPrincipled', {'Base Color': m.mistura(t, cor('#1c5a10'), cor('#8aff50')), 'Roughness': .5, 'Emission Color': cor('#58ff3a'), 'Emission Strength': m.conta('MULTIPLY', t, .7)}).outputs[0])); _brasa_('#3ad050', '#062010', .0, .42)
