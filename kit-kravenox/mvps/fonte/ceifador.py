# Muito maior que os outros, coberto por uma espécie de armadura, sem rosto a não ser dois olhos vermelhos; correntes de sombra saem dos braços
# e uma sombra pulsa dentro do peito aberto. Dois braços são de ferro; os outros dois são de sombra, saem das costas e acabam em foice.
#   $PY ceifador.py --ver=/tmp/c.png [--px=420 --am=8 --passo=.018]        $PY ceifador.py --glb=PASTA
from figura import *; from monta import _co
h = float(arg('passo', '.0130')); limpa(); rs = np.random.RandomState(21); ALT = 4.2; M_ = lambda q, l: p3(*q) * p3(l, 1, 1)
ACO = m_aco_negro('#0b090b', '#2b2528', '#a08e92', '#5a1216', .016, .26, (.34, .58)); LISO = m_aco_negro('#0b090b', '#2b2528', '#a08e92', None, ferrugem=.20, rug=(.34, .58)); PANO = m_tecido('#050406', '#131015', '#312a31'); BREU = m_couraca('#030205', '#0c0912', '#2a2036', rug=(.5, .8))
T = Tronco([1.70, 1.90, 2.10, 2.30, 2.55, 2.80, 3.02, 3.20, 3.34], [.37, .35, .31, .34, .45, .55, .57, .47, .27], [.27, .26, .23, .25, .31, .37, .37, .31, .20]); S1, E1, W1 = p3(.66, .04, 3.06), p3(1.02, .24, 2.38), p3(1.16, -.24, 1.86); QU, JO, TO = p3(.20, .02, 1.72), p3(.28, -.08, .98), p3(.32, .06, .18)

# ---------------------------------------------------------------- o corpo por baixo: só sombra e couro
V = vol((-1.40, -.90, -.02), (1.40, .70, 3.70), h * 1.2); T.miolo(V, .86); V.cone((0, .03, 3.25), (0, -.06, 3.52), .15, .13, .06)
for l in (1, -1): V.tubo([M_(S1, l), M_(E1, l)], [.150, .115], .06); V.tubo([M_(E1, l), M_(W1, l)], [.115, .080], .03); V.tubo([M_(QU, l), M_(JO, l)], [.175, .125], .05); V.tubo([M_(JO, l), M_(TO, l)], [.120, .090], .03)
V.bola((0, -.30, 2.74), (.27, .30, .34), .05, True); V.D += (.006 * V.ruido(.09, 3, 3)).astype(F); objeto('miolo', V.malha({'fenda': np.zeros(V.n, F)}), BREU)
V = vol((-1.60, -1.10, -.02), (1.60, .50, 2.20), h * .8); G = []
for l in (1, -1): sabato(V, M_(TO, l), (.22 * l, -1), .50, 1.22); G += mao(V, M_(W1, l), (.16 * l, -.42, -1), (-.80 * l, -.55, .10), 1.55, 4, .70, (.10, .40, .45), l, garra=.13)
X, Y, Z = np.meshgrid(*V.eixos, indexing='ij', sparse=True); V.D = np.maximum(V.D + (.006 * np.sign(np.sin(Y * 54)) * (Z < .32) * (Z > .03) * (Y < .05)).astype(F), -Z * np.ones_like(V.D)).astype(F); objeto('maos', V.malha(), LISO); objeto('garras', garras_(G, 1.0), m_chifre('#070506', '#2e272b', '#8a7c80', .2))

# ---------------------------------------------------------------- o peito arrombado: as chapas viradas para fora, costelas de ferro e a sombra batendo lá dentro
def abre(a, z): return .030 + .16 * np.clip((34 - np.abs(a)) / 22, 0, 1) ** 1.5 * np.exp(-((z - 2.74) / .30) ** 2)
bo = lambda a: 1.0
for l in (1, -1):
    A = np.linspace(0, 1, 70)[None]; Tt = np.linspace(0, 1, 60)[:, None]; gola = 3.16 - .20 * A ** 1.6 * 0 - .28 * np.clip((A - .62) / .38, 0, 1) ** 1.4; pe = 2.24 + .02 * A; Zc = gola + (pe - gola) * Tt; a0 = 9 + 15 * np.exp(-((Zc - 2.74) / .27) ** 2) + 5 * lascas(Zc[:, :1], 3 + l, 5); ang = (a0 + (86 - a0) * A) * l; G_ = T.S(ang, Zc, abre(ang, Zc)); objeto('peito', placa(G_ if l > 0 else G_[:, ::-1], .024), ACO)
CO = p3(0, -.13, 2.74); V = vol((-.36, -.50, 2.30), (.36, .24, 3.16), h * .55); V.bola(CO, (.185, .165, .235), 0); [V.bola(CO + p3(*q), r, .05) for q, r in (((.07, -.05, .09), .11), ((-.08, -.05, .05), .11), ((.02, -.06, -.13), .10))]; V.D += (.018 * V.ruido(.09, 5, 2)).astype(F); objeto('coracao', V.malha(), m_sombra_viva())
K = []
for l in (1, -1):
    for z, c in ((3.00, .30), (2.87, .35), (2.74, .37), (2.61, .35), (2.48, .29)): a = T.S(30 * l, z, .055); b = p3(.050 * l + rs.uniform(-.02, .02), T.S(0, z, .0)[1] - .035, z - .06 + rs.uniform(-.02, .02)); K.append(ponta(tuple(a), tuple(b), .030, .026, (.02 * l, -.085, .02), (0, -1, 0), 16, 12, 1.1, .9))
objeto('costelas', solta(K), m_osso('#1a1416', '#8c7f80')); objeto('costas', T.chapa(96, 264, lambda a: 3.20 - .16 * (abs(a - 180) / 84) ** 2.2, 2.20, .030, 34, 60, .022), ACO); objeto('barriga', solta([T.chapa(-94, 94, lambda a, z=z: z - .05 * math.exp(-(a / 22) ** 2), lambda a, z=z: z - .15 - .08 * math.exp(-(a / 22) ** 2), o, 14, 70, .020) for z, o in ((2.25, .022), (2.13, .036), (2.01, .050))] + [T.chapa(94, 266, z, z - .15, o, 12, 50, .020) for z, o in ((2.20, .026), (2.06, .040))]), ACO)
objeto('gola', solta([membro((0, .02, 3.20), (0, .03, 3.50), .300, .360, topo=-.10, pe=.05, achata=.84, n=18, m=60, g=.022), membro((0, .02, 3.10), (0, .02, 3.28), .410, .320, topo=.02, pe=.06, achata=.78, n=12, m=60, g=.020)]), ACO)

# ---------------------------------------------------------------- o elmo: uma fenda preta e dois olhos; chifres que descem
testa = lambda a: .20 + .16 * math.exp(-(a / .34) ** 2); abre_ = lambda z: float(np.interp(z, [-1, -.80, -.40, -.10, .10, .26, .36], [.30, .28, .30, .44, .62, .56, .16])); PE_, KE, GE = (0, -.055, 3.655), .262, (8, 0, 0); pe_ = lambda m: poe(m, PE_, GE, KE)
objeto('elmo', pe_(solta([cupula(testa, 50, 120, 0.0, .060, quina=.16)] + [lado_do_elmo(l, abre_, testa, lambda a: -1.02 - .22 * math.exp(-(a / .5) ** 2), n=54, m=64, grossa=.060, quina=.16) for l in (-1, 1)] + [no_elmo_fio([(l * .66, .17), (l * .36, .30), (0, .38)], [.034, .050, .056], .05, quina=.16) for l in (-1, 1)] + [tubo_([(0, -.96, .46), (0, -.66, 1.02), (0, .02, 1.28), (0, .62, 1.14), (0, 1.02, .66)], [.030, .075, .105, .085, .020], 12, 8)], 0)), ACO); objeto('breu', pe_(forro_elmo(-.13)), m_breu())
def elmo_leve(n=18, zs=(-1.05, -.72, -.38, -.10, .18, .44, .70, .87, .96)): a = np.linspace(-PI, PI, n, endpoint=False); P = np.concatenate([no_elmo(a, np.full(n, max(z, -1)), .05 - .27 * (np.abs(a) < .55) * (-.95 < z < .25), .16) + np.array((0, 0, min(0, z + 1))) for z in zs] + [[(0, .02, 1.04), (0, .02, -.90)]]); m = len(zs); q = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(m - 1) for j in range(n)]; f = [t for a_, b_, c_, d_ in q for t in ((a_, b_, c_), (a_, c_, d_))] + [((m - 1) * n + j, (m - 1) * n + (j + 1) % n, m * n) for j in range(n)] + [((j + 1) % n, j, m * n + 1) for j in range(n)]; c = tubo_([(0, -.96, .48), (0, -.66, 1.04), (0, .02, 1.30), (0, .62, 1.16), (0, 1.02, .68)], [.034, .080, .110, .090, .030], 5, 1); return np.concatenate([P, c[0]]), np.concatenate([np.array(f), np.asarray(c[1]) + len(P)])
LEVES['elmo'] = tuple(pe_(elmo_leve() + ({},)))[:2]; CH = []
for l in (1, -1):
    for P, r in (([(.72, .08, .42), (1.35, .16, .78), (2.00, .10, .70), (2.45, -.25, .10)], .20), ([(.60, .30, .78), (.98, .55, 1.40), (1.02, .85, 2.10), (.72, 1.05, 2.75)], .17), ([(.80, .10, -.20), (1.30, .05, -.10), (1.72, -.15, -.45), (1.85, -.45, -.95)], .13)): c = curva([(x * l, y, z) for x, y, z in P], 10); t = np.linspace(0, 1, len(c)); w = tubo_malha_(c, list(np.maximum(r * (1 - t) ** .8 * (1 + .08 * np.abs(np.sin(t * 24))), .004)), 14); i = np.repeat(t, 14); CH.append((w[0], w[1], {'comp': np.resize(i, len(w[0]))}))
objeto('chifres', pe_(junta(CH)), m_chifre('#070506', '#2b2427', '#8a7c7e', .25)); [esfera(pe_((np.array([(.250 * l, -.72, .05)]), np.zeros((0, 3), int), {}))[0][0], (.038, .012, .0125), m_luz('#ff0c10', 2.2), giro=(0, -22 * l, 18 * l)) for l in (1, -1)]

# ---------------------------------------------------------------- ombreiras em lâminas com pontas quebradas, e os braços
C = (.66, .03, 3.12); objeto('ombreiras', solta([q for l in (1, -1) for q in ombreira(C, (.37, .36, .33), l, 4, .024, 16)]), ACO); K = []
for l in (1, -1):
    for a, k, y, r in ((8, .52, .04, .075), (34, .70, .02, .084), (62, .54, -.02, .074), (90, .36, -.02, .060)): q = math.radians(a); d = p3(math.sin(q) * l, 0, math.cos(q)); b = p3(C[0] * l, C[1] + y, C[2]) + d * p3(.375, 0, .338); K.append(ponta(tuple(b - d * .05), tuple(b + d * k + p3(0, .10, .10)), r, r * .76, (0, 0, -.07), (0, -1, 0), 18, 14, 1.2, .95))
objeto('pontas', solta(K), m_chifre('#0a0709', '#332a2e', '#958688', .25)); B = []
for l in (1, -1): o, e, w = M_(S1, l), M_(E1, l), M_(W1, l); d, f = e - o, w - e; fo = p3(l, 0, .15); B += [membro(o + d * .95, o + d * .34, .145, .170, fo, pe=.02, g=.020), membro(o + d * .70, o + d * .26, .172, .186, fo, pe=.04, g=.020), membro(e + f * .98, e + f * .10, .105, .178, fo, topo=.14, pe=.03, meio=.012, g=.020), membro(e + f * 1.05, e + f * .74, .130, .122, fo, g=.016, n=10), ponta(tuple(e + p3(.08 * l, .10, .02)), tuple(e + p3(.26 * l, .44, .20)), .062, .048, (0, 0, .05), (0, 0, 1), 14, 12)]
objeto('bracos', solta(B), ACO); P_ = []
for l in (1, -1): a, b, c = M_(QU, l), M_(JO, l), M_(TO, l); e, f = b - a, c - b; P_ += [membro(a + e * .98, a + e * .30, .158, .196, topo=.05, pe=.04, g=.020), membro(b + f * .98, b + f * .10, .118, .160, topo=.13, pe=.02, meio=.016, g=.020), joelheira(b + (0, -.03, .01), .170), ponta(tuple(b + p3(0, -.18, .04)), tuple(b + p3(.02 * l, -.36, .24)), .060, .046, (0, -.02, -.02), (0, 0, 1), 12, 12)]
objeto('pernas', solta(P_), ACO)

# ---------------------------------------------------------------- saia de lâminas, panos em farrapo e a capa
SA = [lamina(g, 1.96, 1.30 - .12 * (i % 2), lambda z: (.400, .300), 34, .42, .16, .022, 34, 24, (0, .0)) for i, g in enumerate((-142, -104, -76, -38, 14, 62, 118, 166, 208))]; objeto('saia', solta(SA), ACO); objeto('cinto', solta([tubo_malha_(T.S(np.linspace(-180, 180, 70), 1.94, .070), [.040, .040], 9)]), LISO)
def saiote(a0, a1, r0, r1, z0, z1, n=60, m=90, sem=1, rasga=.22): a, t = np.meshgrid(np.radians(np.linspace(a0, a1, m)), np.linspace(0, 1, n)); R = r0 + (r1 - r0) * t ** .9 + (.012 + .060 * t) * (np.sin(a * 13 + sem) + .5 * np.sin(a * 23 - t * 2)); z = z0 - t * (z0 - z1) * (1 - rasga * 2.2 * lascas(np.linspace(0, 9, m), sem, 1.2)[None] * t ** 2); return para_fora(pano(np.stack([np.sin(a) * R, -np.cos(a) * R * .80 + .02, z], 2)))
objeto('panos', solta([saiote(22, 338, .36, .82, 1.90, .06, sem=5)]), PANO); u, t = np.meshgrid(np.linspace(-1, 1, 26), np.linspace(0, 1, 60)); objeto('tira', placa(np.stack([u * np.interp(t, [0, .3, 1], [.115, .140, .185]), -.385 - .26 * t ** .6 + .022 * np.sin(u * 5 + t * 6) * t, 1.95 - t * (1.42 - .26 * lascas(u, 4, 3) * t)], 2), .012), m_tecido('#0a0203', '#220609', '#471616'))
objeto('capa', capa((.50, .66, .86, 1.04), 3.16, .20, .300, .72, sem=6, rasga=.20), PANO)

# ---------------------------------------------------------------- as correntes de sombra e os dois braços de sombra, que acabam em foice
def corrente(P, r, fio, ate=1.0, n=14):
    c = curva([tuple(q) for q in P], n); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]); k = int(s[-1] * ate / (r * 1.62)); L = []
    for i in range(k): q, q1 = (np.array([np.interp(min(1, (i + d) / k * ate) * s[-1], s, c[:, j]) for j in range(3)]) for d in (.5, 1.0)); e = unit(q1 - q); w = unit(np.cross(e, (.3, 1, .2))); w = w if i % 2 else np.cross(e, w); f = 1 - .45 * i / k; x = tubo_malha_(np.array([q + e * r * 1.15 * f * math.cos(a) + w * r * .72 * f * math.sin(a) for a in np.linspace(0, 2 * PI, 11)]), [fio * f] * 2, 6); L.append((x[0], x[1], {'comp': np.full(len(x[0]), i / k)}))
    return L
SOMBRA = m_caco('#030206', '#120c1c', veio='#6a060c', forca=.55, raiz=.26, fio='#5a3c6c', f_fio=.6, claro='#d82418'); CR = []
for l in (1, -1):
    w = M_(W1, l); CR += corrente([w + p3(.10 * l, -.02, .10), w + p3(.34 * l, -.10, -.34), w + p3(.30 * l, -.34, -.92), w + p3(.62 * l, -.52, -1.36), w + p3(.98 * l, -.44, -1.20)], .074, .023); CR += corrente([w + p3(-.06 * l, .10, .14), w + p3(.02 * l, .30, -.40), w + p3(.26 * l, .34, -1.00), w + p3(.16 * l, .20, -1.50)], .068, .021); CR += corrente([w + p3(.13 * l, .06, .22), w + p3(.52 * l, .18, .14), w + p3(.86 * l, .10, .50), w + p3(1.04 * l, -.14, .92)], .062, .019)
objeto('correntes', solta(CR), SOMBRA); BS, FO = [], []
for l in (1, -1):
    R = [M_(q, l) for q in ((.30, .34, 3.02), (.72, .66, 3.42), (1.20, .56, 3.92), (1.58, .10, 3.98), (1.78, -.34, 3.72))]
    for k in range(3): c = curva([tuple(q) for q in R], 10); t = np.linspace(0, 1, len(c)); g = t * 11 + k * 2 * PI / 3; w = .055 * (1 - .5 * t); c = c + np.stack([np.cos(g) * w, np.sin(g) * w * .8, np.sin(g) * w], 1); x = tubo_malha_(c, list(np.interp(t, [0, .15, .55, .85, 1], [.05, .092, .075, .070, .045])), 9); BS.append((x[0], x[1], {'comp': np.full(len(x[0]), .8)}))
    for k, (a, b) in enumerate((((.78, .66, 3.48), (.98, 1.05, 3.72)), ((1.10, .60, 3.86), (1.30, .96, 4.20)), ((1.44, .30, 4.00), (1.62, .56, 4.34)))): x = espinho(M_(a, l), M_(b, l), .060, (0, 0, .05), 9, 7); BS.append((x[0], x[1], {'comp': .5 + .5 * np.asarray(x[2]['comp'])}))
    # a lâmina da foice: meia-lua larga, fio claro
    c = curva([tuple(M_(q, l)) for q in ((1.70, -.16, 3.86), (1.92, -.52, 3.62), (1.94, -.96, 3.08), (1.66, -1.22, 2.44), (1.28, -1.24, 2.02))], 12); t = np.linspace(0, 1, len(c)); tg = unit(np.gradient(c, axis=0)); de = unit(np.cross(tg, np.cross(M_((-.55, .55, -.55), l)[None] * np.ones_like(tg), tg))); lg = .30 * np.sin(np.linspace(.35, PI, len(c))) ** .8 + .004; s_ = np.linspace(0, 1, 9); lad = unit(np.cross(tg, de)); gr = .030 * (1 - s_) ** .7 * np.minimum(1, s_ * 6 + .4); Pa = c[:, None] + de[:, None] * (lg[:, None] * s_)[..., None] + lad[:, None] * gr[None, :, None]; Pb = c[:, None] + de[:, None] * (lg[:, None] * s_)[..., None] - lad[:, None] * gr[None, :, None]; x = pano(np.concatenate([Pa, Pb[:, ::-1]], 1), fecha=True); FO.append(x)
objeto('bracos_sombra', solta(BS), SOMBRA); objeto('foices', solta(FO), m_ferro('#0c0a0d', '#332d33', '#b8a8ac', '#030203', ferrugem=.20, rug=(.28, .5)))

P = np.concatenate([_co(o) for o in bpy.data.objects if o.type == 'MESH']); K_ = ALT / P[:, 2].max(); arruma(lambda v, n: v * K_)
if __name__ == '__main__':
    print('peças', len(bpy.data.objects), 'escala', round(K_, 4), 'caixa', (P.min(0) * K_).round(2), (P.max(0) * K_).round(2))
    if arg('glb'):      # igual dos dois lados: assa a metade direita e espelha
        mt = {n: 1 for n in ('peito', 'costas', 'barriga', 'gola', 'elmo', 'ombreiras', 'bracos', 'pernas', 'saia')}; mt.update(maos=.9, cinto=.8, foices=.85)
        exporta('mvp_ceifador', arg('glb'), None, dict(miolo=260, maos=330, garras=110, peito=250, coracao=130, costelas=130, costas=70, barriga=130, gola=90, chifres=130, ombreiras=380, pontas=90, bracos=300, pernas=200, saia=240, cinto=36, panos=230, tira=44, capa=220, correntes=640, bracos_sombra=220, foices=130),
            [(('miolo', 'coracao', 'cinto'), .018), (('elmo', 'breu', 'olhos'), .024), (('peito', 'costas', 'barriga', 'gola', 'maos'), .014), (('ombreiras', 'bracos', 'pernas'), .014), (('saia', 'panos', 'tira', 'capa'), .012), (('costelas', 'pontas', 'chifres', 'garras', 'foices'), .012), (('correntes',), .006), (('bracos_sombra',), .018)], (), dict(elmo=1.9, coracao=1.9, peito=1.35, miolo=.45, capa=.60, panos=.65, costas=.5, correntes=.55, maos=1.1), ('breu', 'olhos'), int(arg('tex', '1024')), mt, None, 1.0, None, ('peito', 'costas', 'barriga', 'gola', 'ombreiras', 'bracos', 'pernas', 'saia'), aco=(.74, .09, 1.42, (1.0, .94, 1.04)), fundo=.30)
    if arg('ver'): confere_e_mostra(arg('ver'), int(arg('px', '420')), int(arg('am', '8')))
