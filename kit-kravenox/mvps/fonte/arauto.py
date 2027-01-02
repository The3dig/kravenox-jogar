# Enorme, quatro braços, o corpo coberto por placas de cristal negro; no peito, dois espinhos atravessados por uma linha vertical. Os olhos e a marca são os do busto (gente.py).
#   $PY arauto.py --ver=/tmp/a.png [--px=420 --am=8 --passo=.018]        $PY arauto.py --glb=PASTA
from figura import *; from monta import _co
h = float(arg('passo', '.0130')); limpa(); rs = np.random.RandomState(11); ALT = 4.0; M_ = lambda q, l: p3(*q) * p3(l, 1, 1)
S1, E1, W1 = p3(.66, .08, 2.90), p3(1.24, .22, 2.60), p3(1.58, -.22, 3.10); S2, E2, W2 = p3(.48, .06, 2.40), p3(.94, .20, 1.92), p3(1.06, -.34, 1.72); QU, JO, TO = p3(.24, .04, 1.76), p3(.40, -.10, .98), p3(.44, .10, .20)

# ---------------------------------------------------------------- o corpo por baixo do cristal: seco, comprido, peito em dois andares
V = vol((-2.10, -1.05, -.02), (2.10, .75, 3.95), h); V.bola((0, .05, 2.74), (.60, .37, .42), 0); V.bola((0, .07, 2.36), (.46, .32, .34), .14); V.bola((0, .03, 2.02), (.27, .21, .30), .14); V.bola((0, .04, 1.78), (.34, .25, .20), .10); V.cone((0, .05, 2.98), (0, -.05, 3.26), .17, .14, .08)
for l in (1, -1):
    V.bola((.28 * l, -.21, 2.80), (.28, .18, .20), .06); V.bola((.18 * l, -.20, 2.44), (.20, .14, .15), .05); [V.bola((.085 * l, -.150, z), (.088, .065, .072), .03) for z in (2.24, 2.10, 1.96)]; V.tubo([(.06 * l, .10, 3.14), (.34 * l, .10, 3.04), M_(S1, l)], [.10, .15, .17], .10)
    for a, b, c, r in ((S1, E1, W1, (.185, .150, .125, .092)), (S2, E2, W2, (.160, .130, .110, .084))): a, b, c = M_(a, l), M_(b, l), M_(c, l); V.tubo([a, a + (b - a) * .5, b], [r[0], r[1] * 1.12, r[1] * .84], .08); V.tubo([b, b + (c - b) * .35, c], [r[1] * .86, r[2] * 1.14, r[3]], .05)
    V.tubo([M_(QU, l), M_((.34, -.06, 1.40), l), M_(JO, l)], [.205, .195, .125], .08); V.tubo([M_(JO, l), M_((.44, .07, .66), l), M_(TO, l)], [.125, .130, .082], .05); V.tubo([M_((.44, .16, .11), l), M_((.47, -.08, .12), l), M_((.50, -.30, .07), l)], [.090, .100, .070], .05)
G = []
for l in (1, -1): G += mao(V, M_(W1, l), (.20 * l, -.10, 1.0), (-.25 * l, -1, .10), 1.30, 4, .95, (.05, .30, .40), l, garra=.14); G += mao(V, M_(W2, l), (.22 * l, -.90, -.42), (-.70 * l, -.10, -.75), 1.16, 4, .85, (.10, .35, .40), l, garra=.14)
# a cabeça: crânio estreito, testa em aba, queixo comprido
V.bola((0, -.06, 3.42), (.200, .235, .250), .02); V.bola((0, -.17, 3.23), (.125, .145, .120), .05); [V.tubo([(.215 * l, -.10, 3.52), (.150 * l, -.25, 3.505), (.030 * l, -.300, 3.435)], [.022, .036, .034], .03) for l in (1, -1)]; [V.tubo([(.185 * l, -.14, 3.36), (.110 * l, -.255, 3.335), (.050 * l, -.285, 3.24)], [.020, .036, .016], .03) for l in (1, -1)]; V.tubo([(0, -.300, 3.43), (0, -.318, 3.33), (0, -.300, 3.25)], [.020, .024, .014], .03)
for l in (1, -1): V.tubo([(.040 * l, -.325, 3.400), (.095 * l, -.300, 3.428), (.150 * l, -.245, 3.462)], [.014, .025, .012], .012, 5, True)
V.tubo([(-.085, -.27, 3.175), (0, -.315, 3.160), (.085, -.27, 3.175)], [.006, .013, .006], .010, 5, True); X, Y, Z = np.meshgrid(*V.eixos, indexing='ij', sparse=True); V.D = np.maximum(V.D, -Z * np.ones_like(V.D)).astype(F); PE = Pele(V); V.D += (.0045 * V.ruido(.07, 3, 3) + .006 * V.ruido(.30, 9, 1)).astype(F); objeto('corpo', V.malha({'fenda': np.zeros(V.n, F)}), m_couraca('#08070c', '#1f1b28', '#544c68', rug=(.34, .56)))

# ---------------------------------------------------------------- as placas: nascem na pele e apontam como penas
CR = m_caco('#050309', '#211839', veio='#70060e', forca=.55, raiz=.11, fio='#7e74b8', f_fio=.58, claro='#e02018'); L = []; n_ = [0]
def prega(p, cima, larg, alto, levanta=.3, n=None, gros=None): n_[0] += 1; L.append(placa_cr(p, PE.n(p) if n is None else n, cima, larg * rs.uniform(.9, 1.12), alto * rs.uniform(.88, 1.14), gros or .22 * larg, n_[0], levanta))
def membro_(a, b, ts, angs, cima, larg, alto, lev, l):
    a, b = M_(a, l), M_(b, l)
    for i, t in enumerate(ts):
        for g in angs: q = PE.em_volta(a, b, t, (g + (9 if i % 2 else -9)) * l); e = unit(b - a); prega(q, e * cima[0] + p3(*cima[1]) * p3(l, 1, 1), larg(t), alto(t), lev)
for l in (1, -1):
    # ombros: as lâminas grandes, que dão a silhueta
    for (x, y, z), (a, b, c), w, k in (((.62, .04, 3.02), (.30, -.05, 1), .24, .62), ((.78, .04, 3.00), (.62, .0, 1), .25, .66), ((.88, .06, 2.90), (1, .05, .62), .23, .56), ((.90, .05, 2.78), (1, .0, .10), .20, .42), ((.56, .16, 3.02), (.35, .75, 1), .23, .56), ((.76, .22, 2.92), (.75, .8, .8), .22, .50), ((.68, -.10, 2.98), (.50, -.60, .75), .20, .36), ((.82, -.08, 2.86), (.90, -.55, .35), .18, .32)): q = PE.sai(M_(S1, l) * .96 + p3(.02 * l, 0, 0), M_(p3(x, y, z) - S1 + p3(0, 0, .01), l)); prega(q, (a * l, b, c), w, k, 1.10, gros=.055)
    for (x, y, z), (a, b, c), w, k in (((.58, .0, 2.50), (.80, -.10, .55), .18, .34), ((.60, .05, 2.40), (1, .0, .12), .17, .30), ((.52, .14, 2.52), (.6, .6, .8), .17, .32)): q = PE.sai(M_(S2, l), M_(p3(x, y, z) - S2 + p3(.01, 0, .01), l)); prega(q, (a * l, b, c), w, k, .80)
    membro_(S1, E1, (.34, .74), (-62, 20, 105, 195), (-.9, (.5, 0, .5)), lambda t: .235, lambda t: .36, .34, l); membro_(E1, W1, (.10, .40, .70), (-45, 45, 135, 225), (-1, (.5, .25, -.2)), lambda t: .220 - .06 * t, lambda t: .48 - .16 * t, .30, l)
    membro_(S2, E2, (.44, .84), (-55, 35, 125, 215), (-.9, (.5, 0, .4)), lambda t: .200, lambda t: .31, .32, l); membro_(E2, W2, (.10, .42, .72), (-45, 50, 145, 225), (-1, (.5, .3, .1)), lambda t: .190 - .05 * t, lambda t: .41 - .14 * t, .30, l)
    # peito em lajes que abrem para mostrar a marca; costelas; barriga; e o que cobre o pescoço
    for x, z, w, k, a in ((.40, 3.02, .36, .46, -.20), (.60, 2.94, .34, .46, -.10), (.50, 2.68, .33, .42, -.28), (.34, 2.62, .25, .32, -.34), (.42, 2.44, .28, .36, -.22), (.25, 2.38, .21, .28, -.28), (.31, 2.20, .24, .32, -.12), (.15, 2.14, .17, .25, -.18)): prega(PE.sai((x * .55 * l, .04, z), (x * .9 * l, -1, 0)), (a * l, -.1, -1), w, k, .18)
    for z, w, k in ((2.66, .32, .44), (2.34, .30, .42), (2.02, .25, .34)): prega(PE.sai((0, .05, z), (l, .05, 0)), (.3 * l, .1, -1), w, k, .22)
    for (x, y, z), u, w, k, lv in (((.20, .02, 3.12), (.75, -.15, .9), .24, .34, .35), ((.38, .08, 3.08), (.55, .10, 1), .28, .50, .60), ((.22, .18, 3.08), (.35, .6, 1), .24, .40, .6)): prega(PE.sai((.05 * l, .06, 2.95), (x * l, y - .06, z - 2.95)), M_(u, l), w, k, lv)
    # coxas, canelas (a ponta sobe por cima do joelho) e pés
    membro_(QU, JO, (.16, .48, .80), (-40, 40, 125, 210), (.9, (.25, 0, -.3)), lambda t: .250, lambda t: .40 - .06 * t, .22, l); membro_(JO, TO, (.92, .52), (-48, 30, 110, 215), (-1, (.15, -.05, .2)), lambda t: .185, lambda t: .46 - .12 * t, .17, l); prega(PE.sai(M_(JO, l), (0, -1, .1)), (.05 * l, -.25, 1), .22, .44, .42)
    for dx, a in ((-.06, -.25), (.01, .05), (.08, .40)): L.append(cristal(tuple(M_((.49 + dx, -.28, .075), l)), tuple(M_((.49 + dx + a * .42, -.60, .018), l)), .055, 6, 40 + int(100 * dx), .5, .8))
    for a, k in ((.35, .42), (.9, .36)): prega(PE.sai(M_((.46, -.05, .12), l), (a * l, -.2, 1)), (a * l, -1, -.1), .18, .28, .12)
# a saia de lajes do quadril (duas fileiras) e a espinha das costas
for i in range(12): a = math.radians(-165 + i * 30); d = p3(math.sin(a), -math.cos(a), 0); prega(PE.sai((0, .04, 1.84), d), d * .20 + p3(0, 0, -1), .285, .66 if i % 2 else .54, .10)
for i in range(11): a = math.radians(-150 + i * 30); d = p3(math.sin(a), -math.cos(a), 0); prega(PE.sai((0, .04, 1.90), d), d * .24 + p3(0, 0, -1), .25, .36, .24)
for z, k in ((3.08, .54), (2.84, .72), (2.56, .68), (2.28, .54), (2.02, .40)): prega(PE.sai((0, .0, z), (0, 1, .1)), (0, .55, 1), .25, k, .95, gros=.06); [prega(PE.sai((.14 * l, .05, z - .10), (1.1 * l, 1, .1)), (.5 * l, .30, .9), .26, k * .66, .60) for l in (1, -1)]
# a cabeça: máscara de placas, e a coroa de lâminas
for l in (1, -1):
    for c, n, u, w, k, lv in (((.10, -.285, 3.50), (.30, -1, .35), (.55, .25, 1), .15, .30, .20), ((.19, -.13, 3.50), (1, -.5, .2), (.30, .35, 1), .14, .28, .25), ((.17, -.19, 3.33), (.9, -.8, -.1), (.35, .55, .10), .12, .22, .20), ((.10, -.25, 3.24), (.7, -1, -.2), (.15, .15, -1), .11, .22, .18), ((.045, -.285, 3.17), (.3, -1, -.3), (.05, -.05, -1), .095, .26, .22), ((.17, -.02, 3.28), (1, 0, -.2), (.35, .30, -1), .13, .24, .2)): prega(p3(*c) * p3(l, 1, 1), M_(u, l), w, k, lv, M_(n, l))
    for (x, y, z), (a, b, c), r in (((.050, -.10, 3.62), (.12, -.02, 1.0), .050), ((.125, -.07, 3.60), (.34, .05, .86), .047), ((.180, -.02, 3.54), (.58, .12, .66), .043), ((.200, .04, 3.44), (.74, .22, .40), .040), ((.075, .06, 3.64), (.20, .30, .74), .044), ((.150, .12, 3.54), (.44, .46, .50), .040)): d = p3(a * l, b, c); k = float(np.linalg.norm(d)) * .60; L.append(cristal(tuple(p3(x * l, y, z) - unit(d) * .04), tuple(p3(x * l, y, z) + unit(d) * k), r, 5, int(90 + 100 * x + l), .42, .85))
prega(p3(0, -.305, 3.47), (0, .25, 1), .085, .30, .12, (0, -1, .25)); prega(p3(0, -.322, 3.42), (0, -.05, -1), .060, .20, .06, (0, -1, 0))
objeto('placas', solta(L), CR, False); objeto('garras', garras_(G), m_chifre('#07050b', '#241d38', '#8a80b0', .25))

# ---------------------------------------------------------------- os olhos e a marca
for l in (1, -1): esfera(p3(.098 * l, -.288, 3.431), (.058, .016, .0165), m_luz('#ff1420', 1.9), giro=(0, -26 * l, 24 * l))
na_pele = lambda x, z, o: PE.sai((x, .05, z), (0, -1, 0), o=o); MC = (0, 2.715); MK = [tubo_malha_(np.array([na_pele(0, z, .012) for z in np.linspace(2.40, 3.03, 15)]), list(.021 * np.sin(np.linspace(.06, PI - .06, 15)) ** .8 + .002), 8)]
for x, z in ((.235, .215), (-.235, .215), (.215, -.215), (-.215, -.215)):      # dois espinhos cruzados: cada um afina do meio para a ponta
    t = np.linspace(0, 1, 9); MK.append(tubo_malha_(np.array([na_pele(MC[0] + x * q, MC[1] + z * q, .014) for q in t]), list(.034 * (1 - t) ** .85 + .002), 8))
objeto('marca', solta(MK), m_luz('#ff0c16', 1.5))

P = np.concatenate([_co(o) for o in bpy.data.objects if o.type == 'MESH']); K = ALT / P[:, 2].max(); arruma(lambda v, n: v * K)
if __name__ == '__main__':
    print('peças', len(bpy.data.objects), 'placas', len(L), 'escala', round(K, 4), 'caixa', (P.min(0) * K).round(2), (P.max(0) * K).round(2))
    if arg('glb'):      # a figura é igual dos dois lados: assa a metade direita e espelha (o dobro de nitidez na mesma textura)
        exporta('mvp_arauto', arg('glb'), None, dict(corpo=1900, placas=2600, garras=230, olhos=40, marca=90), [(('corpo',), .016), (('placas', 'garras', 'olhos', 'marca'), .010)], (), dict(corpo=1.0, placas=1.0, marca=.6), (), int(arg('tex', '1024')), {}, None, 1.0, fundo=.34, foco=dict(corpo=lambda v: (v[:, 2] > 3.12 * K) * (v[:, 1] < .05)))
    if arg('ver'): confere_e_mostra(arg('ver'), int(arg('px', '420')), int(arg('am', '8')))
