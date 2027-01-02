# Um homem alto, com armadura feita de ossos de bichos que ninguém conhece; os olhos são tristes, não de fera.
#   $PY ossos.py --ver=/tmp/o.png [--px=420 --am=8 --passo=.016]        $PY ossos.py --glb=PASTA
import functools
from figura import *; from monta import _co
h = float(arg('passo', '.0115')); limpa(); rs = np.random.RandomState(17); ALT = 3.6; M_ = lambda q, l: p3(*q) * p3(l, 1, 1); rot = lambda *g: np.array(mathutils.Euler([math.radians(x) for x in g]).to_matrix())
COURO = m_couro('#0e0a09', '#2c211c', '#6a5548'); PELE_ = m_couraca('#4a3a33', '#8a7468', '#b8a294', '#1c1210', gasto=(.515, .64, .40), rug=(.48, .70)); PANO = m_tecido('#0b0a0c', '#232026', '#4c4650'); CABELO = m_tecido('#0a090b', '#232027', '#4e4952')
def m_oss(c0='#2c2217', c1='#7e6c50', claro='#c6b490', fundo='#080502'):
    """osso velho de bicho: poroso, encardido na raiz, polido na quina"""
    m = Material('osso'); n1, n2, n3 = m.barulho(5.0, 8, .68, .7), m.barulho(60, 7, .72), m.barulho(16, 7, .7, 1.0); q, o = m.quina(), ao(m, .09, 8); x = m.mistura(m.faixa(n1, .30, .70), cor(c0), cor(c1)); x = m.mistura(m.conta('MULTIPLY', m.faixa(n3, .52, .70), .5), x, cor(c0)); x = m.mistura(m.conta('MULTIPLY', m.faixa(q, .508, .60), .80), x, cor(claro)); x = m.mistura(m.faixa(q, .38, .485, .85, 0), x, cor(fundo)); x = m.mistura(m.faixa(o, .15, .9, .92, 0), x, cor(fundo)); tr = m.conta('MULTIPLY', m.faixa(m.no('TexVoronoi', {'Vector': pos(m), 'Scale': 11.0}, feature='DISTANCE_TO_EDGE').outputs['Distance'], .014, .0), m.faixa(m.barulho(5, 2, .5), .53, .60)); x = m.mistura(m.conta('MULTIPLY', tr, .30), x, cor(fundo))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(n2, .3, .7, .42, .72), 'Specular IOR Level': .4, 'Normal': m.relevo(m.conta('SUBTRACT', m.conta('ADD', n2, n3), tr), .45, .005)}).outputs[0])
OSSO = m_oss(); OSSO2 = m_oss('#211a14', '#625443', '#a89878')
T = Tronco([1.66, 1.78, 1.94, 2.12, 2.34, 2.56, 2.74, 2.88, 2.98], [.285, .275, .235, .240, .305, .365, .385, .315, .165], [.195, .190, .170, .180, .215, .245, .250, .205, .125]); S1, E1, W1 = p3(.49, .03, 2.82), p3(.72, .17, 2.24), p3(.80, -.16, 1.80); QU, JO, TO = p3(.17, .02, 1.70), p3(.24, -.07, .94), p3(.28, .05, .16)

# ---------------------------------------------------------------- o homem: couro escuro por baixo de tudo, mãos nuas
V = vol((-1.10, -.80, -.02), (1.10, .55, 3.20), h); T.miolo(V, .88); G = []
for l in (1, -1):
    a, b, c = (M_(q, l) for q in (S1, E1, W1)); V.tubo([a, (a + b) / 2, b], [.110, .092, .078], .05); V.tubo([b, b + (c - b) * .3, c], [.078, .080, .050], .03); a, b, c = (M_(q, l) for q in (QU, JO, TO)); V.tubo([a, (a + b) / 2, b], [.150, .125, .100], .05); V.tubo([b, b + (c - b) * .3, c], [.098, .102, .068], .03); V.tubo([c + (0, .07, -.05), c + p3(.02 * l, -.14, -.06), c + p3(.06 * l, -.36, -.105)], [.075, .082, .052], .03)
X, Y, Z = np.meshgrid(*V.eixos, indexing='ij', sparse=True); V.D = np.maximum(V.D, -Z * np.ones_like(V.D)).astype(F); PE = Pele(V); V.D += (.0050 * V.ruido(.10, 3, 3) + .003 * np.sin(Z * 60) * (Z < 1.0)).astype(F); objeto('corpo', V.malha(), COURO)
V = vol((-1.20, -.80, 1.20), (1.20, .30, 1.95), h * .7)
for l in (1, -1): mao(V, M_(W1, l), (.10 * l, -.30, -1), (-.80 * l, -.50, .05), 1.16, 4, .42, (.14, .36, .34), l, r=.026, larg=.050, garra=.0, comp=(.105, .080, .055))
objeto('maos', V.malha({'fenda': np.zeros(V.n, F)}), PELE_)

# ---------------------------------------------------------------- o rosto: velho, cansado, a sobrancelha que sobe no meio
HC = p3(0, -.070, 3.300); V = vol((-.34, -.44, 2.86), (.34, .32, 3.66), h * .50); B = lambda c, r, k, **q: V.bola(HC + p3(*c), r, k, **q); TU = lambda P, r, k, **q: V.tubo([HC + p3(*x) for x in P], r, k, **q); B((0, .035, .050), (.158, .188, .176), 0); B((0, -.045, -.060), (.120, .132, .150), .05); B((0, -.098, -.170), (.070, .074, .050), .05); V.cone((0, .03, 2.92), HC + (0, .03, -.10), .088, .084, .04)
for l in (1, -1):
    TU([(.016 * l, -.176, .056), (.060 * l, -.174, .046), (.116 * l, -.128, .006)], [.011, .016, .010], .020); B((.056 * l, -.176, .004), (.040, .030, .024), .014, tira=True); B((.090 * l, -.110, -.046), (.036, .046, .027), .03); B((.086 * l, -.112, -.108), (.026, .042, .036), .03, tira=True)
    TU([(.020 * l, -.166, .000), (.054 * l, -.180, .019), (.094 * l, -.150, -.010)], [.005, .0085, .006], .006); TU([(.022 * l, -.165, -.006), (.056 * l, -.176, -.018), (.092 * l, -.150, -.013)], [.004, .0055, .004], .006); TU([(.024 * l, -.166, -.030), (.058 * l, -.174, -.045), (.092 * l, -.148, -.036)], [.004, .009, .004], .010)
    B((.0155 * l, -.198, -.068), (.0125, .015, .011), .008); TU([(.030 * l, -.180, -.060), (.050 * l, -.166, -.095), (.054 * l, -.152, -.128)], [.003, .006, .003], .007, tira=True); TU([(.020 * l, -.172, .084), (.060 * l, -.166, .092), (.104 * l, -.138, .078)], [.002, .0048, .002], .006, tira=True); TU([(.014 * l, -.172, .108), (.054 * l, -.164, .116), (.092 * l, -.140, .106)], [.002, .0042, .002], .006, tira=True); TU([(.006 * l, -.181, .050), (.010 * l, -.182, .074)], [.004, .002], .005, tira=True); TU([(.100 * l, -.140, -.004), (.124 * l, -.116, -.020)], [.003, .002], .004, tira=True); TU([(.100 * l, -.138, .004), (.126 * l, -.112, .002)], [.003, .002], .004, tira=True)
TU([(0, -.176, .034), (0, -.196, -.020), (0, -.214, -.060)], [.013, .015, .0185], .016); TU([(-.040, -.160, -.122), (-.018, -.174, -.113), (0, -.177, -.1155), (.018, -.174, -.113), (.040, -.160, -.122)], [.003, .0075, .007, .0075, .003], .007); TU([(-.036, -.160, -.126), (0, -.174, -.132), (.036, -.160, -.126)], [.003, .009, .003], .007); TU([(-.044, -.166, -.127), (-.02, -.182, -.1215), (0, -.184, -.123), (.02, -.182, -.1215), (.044, -.166, -.127)], [.002, .0032, .0032, .0032, .002], .003, tira=True)
LISAS['cabeca'] = [V.malha()[:2]]; V.D += (.0012 * V.ruido(.022, 3, 2) + .0022 * V.ruido(.08, 7, 2)).astype(F); objeto('cabeca', V.malha({'fenda': np.zeros(V.n, F)}), PELE_)
def m_olho(): m = Material('olho'); return m.liga(m.no('BsdfPrincipled', {'Base Color': cor('#8c8a88'), 'Roughness': .15}).outputs[0])
for l in (1, -1): c = HC + p3(.056 * l, -.146, .000); esfera(c, .0285, m_olho(), 'olhos'); d = unit(p3(.02 * l, -1, -.16)); esfera(c + d * .0190, (.0130, .0110, .0130), m_luz('#8fb4d0', .55), 'iris'); esfera(c + d * .0262, (.0060, .0050, .0060), m_liso('#020203', .1), 'pupila'); esfera(c + d * .0290 + p3(-.0055, -.002, .0075), .0026, m_luz('#ffffff', 2.0), 'ponto', n=10, m=8)
# cabelo comprido repartido no meio, barba e bigode em mechas
CB = []
def mecha(P, r, fl=.5): c = curva([tuple(q) for q in P], 7); t = np.linspace(0, 1, len(c)); rr = np.interp(t, [0, .2, .7, 1], [.55, 1, .8, .05]) * r; x = tubo_malha_(c, list(rr), 8); CB.append(x)
for l in (1, -1):
    for i, a in enumerate(np.linspace(70, 172, 13)): q = math.radians(a); d = p3(math.sin(q) * l, -math.cos(q), 0); L = .78 + .16 * math.sin(i * 2.1) + .10 * (a > 90); t0 = HC + p3(.012 * l, .035 - .145 * math.cos(q * .92) * (1.10 if i < 3 else 1), .205 if i < 3 else .222); p1 = HC + p3(0, .035, .070) + d * p3(.172, .196, 0); p2 = HC + p3(0, .04, -.14) + d * p3(.185, .205, 0) * (1.0 if a > 60 else 1.06); p3_ = HC + p3(0, .05, -.14 - L * .55) + d * p3(.25, .22, 0); p4 = HC + p3(rs.uniform(-.02, .02), .05 - .05 * (a < 70), -.14 - L) + d * p3(.24, .22, 0); mecha([t0, p1, p2, p3_, p4], .036)
for i in range(17): u = (i - 8) / 8; p = HC + p3(.100 * u, -.165 + .085 * u * u, -.150 + .055 * abs(u) ** 1.5); k = .30 - .13 * abs(u); mecha([p, p + p3(.010 * u, -.030, -k * .35), p + p3(.004 * u + .008 * math.sin(i * 2), -.022, -k * .75), p + p3(-.02 * u, -.004, -k)], .020)
for l in (1, -1): [mecha([HC + p3(.006 * l, -.198, -.088 - .006 * j), HC + p3(.034 * l, -.186, -.102 - .008 * j), HC + p3(.064 * l, -.150, -.155 - .02 * j), HC + p3(.072 * l, -.140, -.235 - .02 * j)], .0095) for j in range(3)]; [mecha([HC + p3(.014 * l, -.186, .056 + .005 * j), HC + p3(.060 * l, -.186, .050 + .007 * j), HC + p3(.116 * l, -.134, .014 + .004 * j)], .0075) for j in range(2)]
v, k, _ = bolota_(1.0, 40, 26); v = np.asarray(v, float); v = v * (1 + .035 * np.sin(np.arctan2(v[:, 0], v[:, 1]) * 14)[:, None]) * (.168, .200, .188) + HC + (0, .038, .052); w = v - HC; fica = (w[:, 2] > .100 - .55 * np.clip(w[:, 1] + .06, -.06, .2)) & (w[:, 1] > -.098 - .25 * np.abs(w[:, 0])); k = np.asarray(k); CB.append((v, k[fica[k].all(1)], {}))      # o alto da cabeça
objeto('cabelo', solta(CB), CABELO)

def cranio(V, c, R_, t, k=.012):
    """focinho comprido para -y, três órbitas de cada lado, dentes e dois chifres; c = nuca"""
    g = lambda q: np.array(c) + R_ @ (p3(*q) * t); b = lambda q, r, kk=k, tira=False: V.bola(tuple(g(q)), tuple(np.array(r) * t), kk * t / .3, tira=tira, giro=R_); tb = lambda P, r, kk=k, tira=False: V.tubo([tuple(g(q)) for q in P], [x * t for x in r], kk * t / .3, 7, tira=tira)
    b((0, 0, 0), (.46, .44, .38)); b((0, -.50, -.06), (.36, .56, .28), .06); b((0, -1.02, -.14), (.22, .32, .17), .05); tb([(0, .36, .30), (0, -.30, .40), (0, -1.00, .06)], [.06, .09, .04], .04)
    for l in (1, -1): [b((l * x, y, z), (r, r * 1.1, r * .9), .02, True) for x, y, z, r in ((.36, -.26, .16, .145), (.34, -.58, .08, .105), (.27, -.82, .00, .075))]; b((l * .075, -1.30, -.08), (.05, .10, .06), .01, True); tb([(l * .40, .10, .12), (l * .47, -.26, .32), (l * .36, -.62, .22)], [.06, .09, .04], .03); tb([(l * .40, .06, -.20), (l * .42, -.40, -.24), (l * .24, -1.10, -.26)], [.10, .08, .06], .03); [V.cone(tuple(g((l * x, y, -.26))), tuple(g((l * x * .96, y - .04, -.26 - z))), .046 * t, .004 * t, .006) for x, y, z in ((.16, -1.22, .34), (.25, -1.04, .18), (.31, -.84, .20), (.36, -.62, .16), (.39, -.42, .18))]
    return g

# ---------------------------------------------------------------- a armadura: uma caixa de costelas que não é dele
U = vol((-1.25, -.80, 1.40), (1.25, .95, 3.95), h * .75)
def costela(P, r0, r1, k=.012): U.tubo([tuple(q) for q in P], [r0, r0 * 1.02, (r0 + r1) / 2, r1], k, 9)
for l in (1, -1):
    for i, (z, k, r) in enumerate(((2.74, 128, .034), (2.61, 136, .037), (2.48, 138, .037), (2.35, 132, .034), (2.22, 118, .029), (2.10, 98, .023))): P = [T.S(a * l, z + .06 * math.sin(math.radians(a)) - .16 * (1 - a / k) ** 1.6 - .02 * i * (1 - a / k), .050 + .040 * math.sin(PI * a / k)) for a in np.linspace(k, 20 - i * 1.5, 8)]; U.tubo([tuple(q) for q in P], [r * .8, r * 1.15, r * 1.20, r, r * .30], .012, 6)
    U.tubo([(.05 * l, -.235, 2.80), (.24 * l, -.235, 2.90), (.46 * l, -.06, 2.95)], [.030, .024, .036], .02)
# o colar de presas e a espinha nas costas, com duas costelas enormes que sobem por trás dos ombros
for i, a in enumerate(np.linspace(-78, 78, 13)): p = T.S(a, 2.905 - .070 * math.cos(math.radians(a)) ** 2, .060); k = .13 - .05 * abs(a) / 78; d = T.S(a, 2.85, .10) - T.S(a, 2.85, .0); U.cone(tuple(p), tuple(p + unit(d) * .03 - p3(0, 0, k)), .0195, .003, .004)
U.tubo([tuple(T.S(a, 2.905 - .070 * math.cos(math.radians(a)) ** 2, .058)) for a in np.linspace(-96, 96, 15)], [.014, .014], .004, 4)
for i, z in enumerate(np.linspace(2.94, 1.80, 11)): p = T.S(180, z, .070); U.bola(tuple(p), (.056, .048, .044), .012); U.cone(tuple(p), tuple(p + p3(0, .16 - .006 * i, -.05)), .028, .004, .014); [U.cone(tuple(p), tuple(p + p3(.13 * l, .02, .03)), .022, .006, .012) for l in (1, -1)]
for l in (1, -1):
    for P, r in (([(.10, .30, 2.86), (.42, .52, 3.16), (.66, .44, 3.56), (.56, .16, 3.86)], .050), ([(.10, .30, 2.66), (.52, .56, 2.80), (.90, .52, 3.12), (.94, .26, 3.46)], .044), ([(.10, .28, 2.46), (.50, .52, 2.44), (.92, .54, 2.66), (1.08, .34, 2.98)], .036)): U.tubo([tuple(M_(q, l)) for q in P], [r, r * .96, r * .72, .004], .016, 12)
gp = cranio(U, p3(0, -.245, 2.655), rot(80, 0, 0), .475, .010)      # no peito, a cabeça do maior de todos: três olhos de cada lado, os chifres por cima do ombro
for l in (1, -1):
    for P, r in (([(.34, .02, .20), (.62, .34, .30), (.92, .62, .22), (1.06, 1.02, -.06)], .105), ([(.42, -.22, .22), (.78, -.10, .34), (1.06, .18, .26), (1.16, .50, .05)], .070)): c = curva([tuple(gp((x * l, y, z))) for x, y, z in P], 12); rr = r * .475 * (1 - np.linspace(0, 1, len(c))) ** .7 * (1 + .09 * np.abs(np.sin(np.linspace(0, 20, len(c))))) + .003; [U.cone(c[i], c[i + 1], rr[i], rr[i + 1], .010) for i in range(len(c) - 1)]
LISAS['costelas'] = [U.malha(solta=.002)[:2]]; U.D += (.0030 * U.ruido(.05, 5, 3)).astype(F); objeto('costelas', U.malha(solta=.002), OSSO)

# ---------------------------------------------------------------- ombreiras: crânios de um bicho de três olhos de cada lado
O = vol((-1.30, -.75, 2.50), (1.30, .55, 3.55), h * .65); CF = []
for l in (1, -1):
    R_ = rot(-14, 0, 0) @ np.eye(3); R_ = rot(0, 24 * l, 34 * l) @ rot(6, 0, 0); g = cranio(O, M_((.58, .05, 2.99), l), R_, .255)
    for s_ in (1, -1):
        for P, r in (([(.30, .16, .24), (.62, .34, .66), (.66, .30, 1.20), (.46, .02, 1.62)], .125), ([(.40, .20, .00), (.84, .46, .20), (1.10, .48, .62)], .085)): c = curva([tuple(g((x * s_, y, z))) for x, y, z in P], 9); t = np.linspace(0, 1, len(c)); w = tubo_malha_(c, list(np.maximum(r * .255 * (1 - t) ** .8 * (1 + .10 * np.abs(np.sin(t * 22))), .0025)), 11); CF.append((w[0], w[1], {'comp': np.resize(np.repeat(t, 11), len(w[0]))}))
LISAS['cranios'] = [O.malha(solta=.002)[:2]]; O.D += (.0028 * O.ruido(.045, 6, 3)).astype(F); objeto('cranios', O.malha(solta=.002), OSSO2); objeto('chifres', solta(CF), m_chifre('#120e0c', '#4a3e34', '#a89880', .3))

# ---------------------------------------------------------------- braços e pernas: ossos compridos amarrados, mandíbulas com dente
Q = vol((-1.10, -.70, .10), (1.10, .60, 2.80), h * .75); COR = []
def osso(a, b, r, k=.008): a, b = np.array(a, float), np.array(b, float); e = unit(b - a); s_ = unit(np.cross(e, (.2, 1, .3))); Q.tubo([tuple(a), tuple((a + b) / 2), tuple(b)], [r * 1.05, r * .78, r * 1.05], k, 4); [Q.bola(tuple(p + s_ * r * .75 * d), r * 1.30, k * 1.5) for p in (a, b) for d in (1, -1)]
for l in (1, -1):
    o, e, w = (M_(q, l) for q in (S1, E1, W1)); d, f = e - o, w - e
    for g_, t0, t1, r, off in ((96, .10, .98, .024, .020), (40, .12, .95, .021, .020), (150, .14, .95, .021, .020)): a, b = (PE.em_volta(e, w, t, g_ * l) for t in (t0, t1)); n1, n2 = PE.n(a), PE.n(b); osso(a + n1 * off, b + n2 * off, r)
    for t in (.24, .54, .84): COR.append(tubo_malha_(np.array([(q := PE.em_volta(e, w, t, g_)) + PE.n(q) * .046 for g_ in np.linspace(-180, 180, 22)]), [.0115, .0115], 6))
    for i, t in enumerate((.34, .52, .70)): q = PE.em_volta(e, w, t, 98 * l); n = PE.n(q); Q.cone(tuple(q + n * .03), tuple(q + n * (.17 - .02 * i) - unit(f) * .07), .024, .003, .010)
    for i, t in enumerate((.36, .56, .76)): P = [(q := PE.em_volta(o, e, t, g_ * l)) + PE.n(q) * .022 for g_ in np.linspace(-20, 190, 8)]; Q.tubo([tuple(q) for q in P], [.012, .024, .024, .010], .006, 5)
    a, b, c = (M_(q, l) for q in (QU, JO, TO)); q = PE.em_volta(a, b, .97, 0); n = PE.n(q); Q.bola(tuple(q + n * .012), (.092, .055, .100), .02); [Q.bola(tuple(q + n * .055 + p3(.034 * s_, 0, .012)), (.021, .030, .025), .006, True) for s_ in (1, -1)]; Q.cone(tuple(q + n * .05 + p3(0, 0, .07)), tuple(q + n * .14 + p3(0, 0, .20)), .026, .003, .012)
    for s_ in (1, -1):      # mandíbula na canela: duas hastes com uma fileira de dentes
        P = [PE.em_volta(b, c, t, 30 * s_) + PE.n(PE.em_volta(b, c, t, 30 * s_)) * .018 for t in (.10, .36, .64, .92)]; Q.tubo([tuple(x) for x in P], [.032, .028, .024, .018], .008, 6); [Q.cone(tuple(x), tuple(x + unit(p3(-s_ * .035, -.055, .012)) * .070), .0135, .002, .004) for x in curva([tuple(x) for x in P], 4)[1:-1]]
    for t in (.26, .74): COR.append(tubo_malha_(np.array([(q := PE.em_volta(b, c, t, g_)) + PE.n(q) * .030 for g_ in np.linspace(-180, 180, 22)]), [.0115, .0115], 6))
    for g_ in (70, 118): a_, b_ = (PE.em_volta(a, b, t, g_ * l) for t in (.28, .84)); osso(a_ + PE.n(a_) * .022, b_ + PE.n(b_) * .022, .026)
# cinto de vértebras, com um crânio pequeno no meio, e os ossos pendurados
for i, a in enumerate(np.linspace(-180, 180, 18, endpoint=False)):
    p = T.S(a, 1.800, .052); d = unit(T.S(a, 1.8, .1) - T.S(a, 1.8, 0)); Q.bola(tuple(p), (.050, .044, .042), .008); Q.cone(tuple(p), tuple(p + d * .085), .020, .004, .010)
    if abs(a) > 25 and i % 2: k = .46 + .10 * math.sin(i * 1.9); q = p + d * .035 + p3(0, 0, -.06); osso(q, q + d * (.10 + .05 * k) + p3(0, 0, -k), .020)
cranio(Q, p3(0, -.235, 1.815), rot(38, 0, 0), .135); LISAS['ossos'] = [Q.malha(solta=.001)[:2]]; Q.D += (.0026 * Q.ruido(.045, 8, 3)).astype(F); objeto('ossos', Q.malha(solta=.001), OSSO); objeto('tiras', solta(COR), m_couro('#120b08', '#3a281e', '#7c6250'))

# ---------------------------------------------------------------- saiote de couro e o manto
def saiote(a0, a1, r0, r1, z0, z1, n=60, m=90, sem=1, rasga=.22): a, t = np.meshgrid(np.radians(np.linspace(a0, a1, m)), np.linspace(0, 1, n)); R = r0 + (r1 - r0) * t ** .9 + (.010 + .040 * t) * (np.sin(a * 13 + sem) + .5 * np.sin(a * 23 - t * 2)); z = z0 - t * (z0 - z1) * (1 - rasga * 2.2 * lascas(np.linspace(0, 9, m), sem, 1.2)[None] * t ** 2); return para_fora(pano(np.stack([np.sin(a) * R, -np.cos(a) * R * .78 + .02, z], 2)))
objeto('saia', solta([saiote(20, 340, .285, .55, 1.79, .42, sem=7)]), PANO); u, t = np.meshgrid(np.linspace(-1, 1, 24), np.linspace(0, 1, 56)); objeto('avental', placa(np.stack([u * np.interp(t, [0, .3, 1], [.105, .130, .175]), -.262 - .20 * t ** .7 + .020 * np.sin(u * 5 + t * 6) * t, 1.77 - t * (1.18 - .24 * lascas(u, 9, 3) * t)], 2), .012), m_couro('#140d0a', '#3a2a22', '#7a6250')); objeto('manto', capa((.36, .52, .70, .92), 2.90, .10, .315, .74, sem=12, rasga=.22, dobras=12), PANO)

P = np.concatenate([_co(o) for o in bpy.data.objects if o.type == 'MESH']); K_ = ALT / P[:, 2].max(); arruma(lambda v, n: v * K_)
if __name__ == '__main__':
    print('peças', len(bpy.data.objects), 'escala', round(K_, 4), 'caixa', (P.min(0) * K_).round(2), (P.max(0) * K_).round(2))
    if arg('glb'):      # igual dos dois lados: assa a metade direita e espelha
        exporta('mvp_ossos', arg('glb'), None, dict(corpo=420, maos=240, cabeca=640, olhos=32, cabelo=500, costelas=860, cranios=400, chifres=110, ossos=740, tiras=120, saia=230, avental=50, manto=260),
            [(('corpo',), .018), (('maos',), .012), (('cabeca',), .008), (('olhos', 'iris', 'pupila', 'ponto'), .006), (('cabelo',), .010), (('costelas',), .012), (('cranios', 'chifres', 'ossos'), .010), (('tiras', 'saia', 'avental', 'manto'), .010)], (), dict(cabeca=2.5, olhos=2.6, costelas=1.15, cranios=1.1, ossos=.8, corpo=.5, manto=.55, saia=.6, maos=1.1), ('iris', 'pupila', 'ponto'), int(arg('tex', '1024')), {}, None, 1.0, fundo=.32, foco=dict(cabeca=lambda v: v[:, 1] < -.13 * K_))
    if arg('ver'): confere_e_mostra(arg('ver'), int(arg('px', '420')), int(arg('am', '8')))
