# As dez formas da Lyra para o Reino Quebrado Online. O livro a mostra "quase coberta por raízes
# negras"; aqui elas são o fio da evolução: as raízes que a prendiam viram a força dela.
#   0 presa às raízes, com o cristal na mão   1 diadema, e a luz entra nas raízes  2 espinhos de cristal
#   3 manto azul e a lanterna do cristal       4 os ecos: anéis de água e som       5 páginas de memória
#   6 raízes brancas e fragmentos em volta     7 asas de galhos com folhas de luz   8 coroa de galhos, asas maiores
#   9 a Árvore Branca inteira atrás dela
# O desenho acompanha os poderes do MMO (ver thornox_formas.py).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lyra import *
from thornox_formas import chama as _chama, anel as _anel, fita, bolinha, tubo_malha, DET

NOMES = [('Guardiã da Memória', 'nível 20'), ('Voz da Fonte', 'nível 40'), ('Barreira de Memórias', 'renascimento'), ('Memória Viva', '4ª classe'), ('Eco da Vida', 'nível 140'), ('Memória Coletiva', 'nível 170'), ('Mil Memórias', 'nível 200'), ('Asas da Fonte', 'nível 230'), ('Coro da Fonte', 'nível 260'), ('A Primeira Memória', 'nível 300')]
TAM = [.88, .90, .92, .94, .95, .96, .98, 1.00, 1.02, 1.04]
RAIZ = [0, .22, .40, .55, .62, .70, 1, 1, 1, 1]      # quanto as raízes já clarearam
LUZR = [0, .55, .75, .70, .75, .80, .85, .9, .95, 1.0]      # a luz da Fonte dentro delas


leve = lambda a, b: a if DET[0] == 1 else b      # detalhe da foto ou do modelo leve


def anel(c, R, *a, n=72, m=8, **k): return _anel(c, R, *a, n=leve(n, max(10, int(n * (.62 if R > 1.4 else .42)))), m=leve(m, 3), **k)


def chama(b, p, r, achata=.55, curva_=(0, 0, 0), m=4, n=7, eixo=(0, 1, 0), gordo=.20):
    """folha ou chama; no modelo leve é um losango de oito faces"""
    if DET[0] == 1: return _chama(b, p, r, achata, curva_, m, n, eixo, gordo)
    b, p, x = np.array(b, F), np.array(p, F), np.array(eixo, F); e = p - b; w = np.cross(e, x); w /= np.linalg.norm(w) + 1e-9; h = np.cross(w, e); h /= np.linalg.norm(h) + 1e-9; c = b + e * .40 + np.array(curva_, F) * .6; v = np.array([b, c + w * r * .92, c + h * r * achata, c - w * r * .92, c - h * r * achata, p], F); f = np.array([x_ for j in range(4) for x_ in ((0, 1 + (j + 1) % 4, 1 + j), (5, 1 + j, 1 + (j + 1) % 4))]); return v, fora(v, f), {'comp': np.array([0, .42, .42, .42, .42, 1], F)}


def no_vestido(g, z, off=.05):
    a = math.radians(g); return np.array((math.cos(a) * (float(rvx(z)) * (1.05 if z < 2 else 1) + off), math.sin(a) * (float(rvy(z)) * (1.05 if z < 2 else 1) + off) + .03, z), F)


def raizes(N):
    """as raízes que sobem pelo vestido, do chão à cintura e ao ombro; vão sobrando menos, e mais claras"""
    rs = np.random.RandomState(5); L = []; pts = []
    lista = [(-128, 46, 2.15, .085), (-96, -38, 1.75, .075), (-62, 52, 2.55, .090), (-34, -44, 1.45, .070), (-8, 40, 2.30, .085), (28, -36, 1.70, .075), (62, 44, 1.30, .070), (104, -40, 1.60, .070), (150, 38, 1.35, .075), (192, -42, 2.05, .085), (216, 40, 1.55, .075)]
    fica = lista if N < 3 else [q for i, q in enumerate(lista) if i in (0, 2, 3, 5, 7, 9)] if N < 6 else [q for i, q in enumerate(lista) if i in (0, 2, 5, 9)]
    for i, (g, gi, z1, r) in enumerate(fica):
        z1 = z1 if N < 3 else min(z1, 1.45); q = [no_vestido(g - gi * .25, .10, .42) * (1, 1, .35), no_vestido(g, .22, .10)] + [no_vestido(g + gi * t, .22 + (z1 - .22) * t, .055) for t in (.25, .5, .75, 1)]; L.append(raiz(q, [r * .9, r, r * .85, r * .62, r * .40, .010], 20 + i, 4, .22, 4.0, .16, leve(9, 2), leve(14, 4), .25)); pts += [(q[2], g), (q[3], g), (q[4], g)]
        for k in (2, 3): d = q[k] * (1, 1, 0); d /= np.linalg.norm(d); w = np.array((-d[1], d[0], 0)) * (1 if (i + k) % 2 else -1); L.append(raiz([q[k], q[k] + d * .10 + w * .14 + (0, 0, .10), q[k] + d * .13 + w * .34 + (0, 0, .30 + .05 * k)], [r * .5, r * .32, .008], 60 + i * 3 + k, 3, .2, 3, .1, leve(6, 2), leve(9, 4)))
    if N < 3:      # a que atravessa o peito e agarra o ombro, e a do braço
        L.append(raiz([no_vestido(-20, 1.95), no_vestido(-48, 2.30, .045), no_vestido(-86, 2.66, .05), no_vestido(-118, 2.98, .06), (-.62, -.12, 3.36), (-.60, .28, 3.30)], [.075, .072, .062, .055, .045, .012], 91, 4, .22, 4, .14, leve(9, 2), leve(14, 4), .2))
        if N < 2: L.append(raiz([(-.74, -.22, 3.12), (-1.02, -.26, 2.86), (-1.20, -.02, 2.60), (-1.30, -.10, 2.42), (-1.18, -.42, 2.30)], [.050, .048, .040, .030, .008], 92, 4, .2, 4, .12, leve(8, 1), leve(12, 4), .2))
    return L, pts


def cristal_duplo(c, t, r, sem, eixo=(0, 0, 1)):
    """cristal de duas pontas"""
    e = np.array(eixo, F); e /= np.linalg.norm(e); c = np.array(c, F); k = leve(6, 4); a, b = cristal(c, c + e * t, r, k, sem, .34, .99), cristal(c, c - e * t * .82, r, k, sem, .30, .99); return junta([a, b])


def galho_vivo(p, raios, sem, folhas, tam, por, osso, grupo, lado_=1, eixo=(0, -1, 0)):
    """galho branco com folhas de cristal nas duas margens"""
    por(raiz(p, raios, sem, 4, .18, 3.0, .12, leve(8, 1), leve(12, 4)), 'raiz', osso, grupo); c = curva(p, 12); rs = np.random.RandomState(sem)
    for i in range(folhas):
        k = int(np.interp(i, [0, max(1, folhas - 1)], [len(c) * .30, len(c) - 2])); d = c[min(k + 1, len(c) - 1)] - c[k - 1]; d /= np.linalg.norm(d); n = np.cross(d, np.array(eixo, F)); n /= np.linalg.norm(n); s = 1 if i % 2 else -1; v = d * .70 + n * s * .72 + (0, rs.uniform(-.12, .12), 0); v /= np.linalg.norm(v); t = tam * rs.uniform(.82, 1.12) * (.75 + .5 * i / max(1, folhas - 1)); por(chama(c[k], c[k] + v * t, .13 * t + .035, .32, tuple(n * s * .06), n=leve(6, 4), gordo=.42), 'luz', osso, grupo)
    v = c[-1] - c[-3]; v /= np.linalg.norm(v); por(chama(c[-1] - v * .05, c[-1] + v * tam * 1.25, .17 * tam + .03, .32, n=leve(6, 4), gordo=.42), 'luz', osso, grupo)


def pecas(N):
    L = []; por = lambda m, mat, osso, grupo='adornos': L.append((m, mat, osso, grupo)); lados = ((-1, 'e'), (1, 'd'))
    R, pts = raizes(N); [por(m, 'raiz', 'pano') for m in R]
    # ---- cinto e gola de ouro, o cristal do peito
    por(anel((0, .03, 2.29), .585, .045, (1, 0, 0), (0, 1, 0), n=64, m=8, comp=.8, ry=.505), 'ouro', 'tronco'); por(anel((0, .03, 3.40), .335, .028, (1, 0, 0), (0, 1, 0), n=40, m=6, comp=.8, ry=.31), 'ouro', 'tronco')
    if N >= 1:
        por(cristal_duplo((0, -.585, 2.90), .17 + .012 * N, .085 + .005 * N, 8), 'luz_cheia', 'tronco'); por(anel((0, -.57, 2.90), .135 + .006 * N, .020, n=24, m=6, comp=.85), 'ouro', 'tronco')
        g = np.radians(np.linspace(-168, -12, 27)); pd = [na_touca(q, 50 + 7 * math.sin(-q) ** 2, .115) for q in g]; fd = [np.array((math.cos(q), math.sin(q), .45)) / 1.1 for q in g]; por(fita(pd, fd, .10, .055), 'ouro', 'cabeca'); c = na_touca(-math.pi / 2, 58, .20); por(cristal_duplo(c + (0, -.01, -.02), .19 + .008 * N, .075, 12), 'luz_cheia', 'cabeca')
        for q, h in ((-128, .13), (-108, .17), (-72, .17), (-52, .13)): p = na_touca(math.radians(q), 50, .15); por(chama(p, p + np.array((math.cos(math.radians(q)) * .12, math.sin(math.radians(q)) * .10, 1)) * h, .045, .6, n=5), 'ouro', 'cabeca')
    # ---- o cristal da mão, "como quem segura uma lanterna"
    t = .30 + .026 * N; por(cristal_duplo(CRISTAL + (0, 0, .04 * N * .3), t, .125 + .010 * N, 3), 'luz_cheia', 'mao_d', 'cristal')
    if N >= 1: por(anel(CRISTAL, .30 + .02 * N, .022, (1, 0, 0), (0, .92, .39), n=44, m=6, comp=.85), 'ouro', 'mao_d', 'cristal')
    if N >= 3:
        for a in (0, 60, 120): q = math.radians(a + 20); por(anel(CRISTAL + (0, 0, .04), .42 + .015 * N, .022, (math.cos(q), math.sin(q), 0), (0, 0, 1), n=48, m=6, comp=.8, a0=-62, a1=242), 'ouro', 'mao_d', 'cristal')
        por(chama(CRISTAL + (0, 0, .46 + .015 * N), CRISTAL + (0, 0, .74 + .02 * N), .06, .8, n=6), 'luz', 'mao_d', 'cristal')
    if N >= 4:      # os ecos: anéis de água que se espalham do cristal e dos pés
        for k, r in enumerate((.72, .98)[:1 if N == 4 else 2]): por(anel(CRISTAL + (0, 0, -.05 - .10 * k), r, .020 - .004 * k, (1, 0, 0), (0, 1, .18), n=60, m=5, comp=.55), 'luz_cheia', 'mao_d', 'cristal')
        for k, r in enumerate((1.95, 2.35, 2.75)): por(anel((0, .05, .07 + .05 * k), r, .034 - .007 * k, (1, 0, 0), (0, 1, 0), n=84, m=5, comp=.45 + .2 * k), 'luz_cheia', 'raiz')
    # ---- espinhos de cristal: nascem das raízes e dos ombros e devolvem o golpe
    if N >= 2:
        for i, (p, g) in enumerate(pts): a = math.radians(g + 14 * math.sin(i * 2.3)); v = np.array((math.cos(a), math.sin(a), .55 + .35 * math.sin(i))); v /= np.linalg.norm(v); h = (.26 + .10 * (i % 3)) * (1 + .03 * N); por(cristal(p - v * .04, p + v * h, .060 + .012 * (i % 2), 5, 30 + i, .55, .75), 'luz', 'pano')
        for l, s in lados:
            for i, (dx, dz, h) in enumerate(((.10, .16, .52), (.24, .06, .42), (-.02, .20, .34))): b = np.array(((.66 + dx) * l, .06 + .06 * i, 3.18 + dz * .6)); v = np.array(((.45 + .5 * i * (i < 2)) * l, .10, 1.0 - .28 * i * (i < 2))); v /= np.linalg.norm(v); por(cristal(b, b + v * h * (1 + .05 * (N - 2)), .085, 6, 50 + i, .6, .7), 'luz', 'braco_' + s)
    # ---- manto azul: sobressaia aberta na frente e capelete, com barra de ouro
    if N >= 3:
        cd = 0 if N < 8 else .75 if N == 8 else 1.05; pn, Q = camada(2.26, .30, -52, 232, .085, cd); por(pn, 'manto', 'pano')
        for j in (0, -1): b = Q[:, j]; o = b * (1, 1, 0); o /= np.linalg.norm(o, axis=1, keepdims=True); por(tubo_malha((b + o * .012)[::leve(1, 3)], [.026, .030, .034], leve(10, 4)), 'ouro', 'pano')
        b = Q[-1]; por(tubo_malha((b + (0, 0, .01))[::leve(1, 2)], [.034, .034], leve(10, 4)), 'ouro', 'pano')
        n, m = 14, 72; a = np.linspace(0, 2 * np.pi, m, endpoint=False); C = np.array([[(math.cos(q) * x * (1 + .02 * k * math.sin(q * 9)), math.sin(q) * y * (1 + .02 * k * math.sin(q * 9)) + .03, z - .10 * k / 13 * max(0, -math.sin(q)) ** 6) for q in a] for k, (x, y, z) in enumerate(zip(np.interp(np.linspace(0, 1, n), [0, .4, 1], [.33, .74, 1.02]), np.interp(np.linspace(0, 1, n), [0, .4, 1], [.31, .52, .72]), np.interp(np.linspace(0, 1, n), [0, .4, 1], [3.42, 3.33, 2.86])))], F); por(pano(np.concatenate([C, C[::-1] * (.96, .96, 1) + (0, 0, -.02)]), fecha=True), 'manto', 'tronco'); por(anel_por(C[-1][::leve(1, 3)], .026, leve(6, 4)), 'ouro', 'tronco')
    # ---- páginas de memória: placas finas de luz com moldura
    if N >= 5:
        k = 5 if N < 8 else 7
        for i in range(k): a = math.radians(np.interp(i, [0, k - 1], [8, 172])); c = np.array((math.cos(a) * 2.35, 1.15, 3.55 + math.sin(a) * 1.75)); g = math.radians((90 - math.degrees(a)) * .55); u, w = np.array((math.cos(g), 0, -math.sin(g))), np.array((math.sin(g), 0, math.cos(g))); m0 = [c + u * x * .29 + w * z * .41 for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; por((np.array(m0 + [p + (0, .03, 0) for p in m0], F), np.array([(0, 1, 2), (0, 2, 3), (6, 5, 4), (7, 6, 4)]), {'comp': np.array([.25, .25, .8, .8] * 2, F)}), 'pagina', 'tronco', 'asas'); por(anel_por(np.array([m0[j] * (1 - t) + m0[(j + 1) % 4] * t for j in range(4) for t in leve((0, .5), (0,))]), .026, leve(6, 4)), 'ouro', 'tronco', 'asas'); por(cristal_duplo(c + (0, -.03, 0), .13, .05, 70 + i, tuple(w)), 'luz_cheia', 'tronco', 'asas')
    # ---- mil memórias: fragmentos soltos que giram em volta
    if N >= 6:
        k = {6: 10, 7: 10, 8: 12, 9: 14}[N]
        for i in range(k): a = 2 * math.pi * i / k + .3; z = 1.05 + 1.05 * (.5 + .5 * math.sin(i * 2.4)); r = 2.45 + .25 * math.sin(i * 1.7); por(cristal_duplo((r * math.cos(a), .1 + r * .92 * math.sin(a), z), .24 + .07 * (i % 3), .085 + .015 * (i % 2), 80 + i, (math.sin(i) * .4, math.cos(i * 1.3) * .4, 1)), 'luz_cheia', 'saia')
    # ---- asas: galhos brancos que saem das costas, com folhas de cristal
    if N >= 7:
        g = {7: .95, 8: 1.10, 9: 1.18}[N]; n = {7: 5, 8: 6, 9: 6}[N]
        for l, s in lados:
            f = lambda x, y, z: np.array((x * l, y, z), F); b0 = f(.34, .98, 2.75); P = [b0, b0 + f(.62, .22, .62) * g, b0 + f(1.18, .34, 1.50) * g, b0 + f(1.45, .36, 2.45) * g]; por(raiz(P, [.13, .115, .085, .05], 7, 5, .2, 3.5, .14, leve(12, 2), leve(14, 5)), 'raiz', 'asa_' + s, 'asas'); c = curva(P, 12)
            for i in range(n):
                u = i / (n - 1); p = c[int(np.interp(u, [0, 1], [len(c) - 1, len(c) * .22]))]; a = math.radians(np.interp(u, [0, 1], [72, -30])); d = f(math.cos(a), .10, math.sin(a)); k = g * (1.35 + .55 * math.sin(math.pi * min(1, u * 1.1 + .15))); galho_vivo([p, p + d * k * .5 + (0, .03, .10 * k * math.cos(a)), p + d * k], [.060, .042, .015], 100 + i, 5 if DET[0] == 1 else 4, .46 * g, por, 'asa_' + s, 'asas')
    # ---- coroa de galhos
    if N >= 8:
        for l, s in lados: b = np.array((.52 * l, -.02, 5.50)); galho_vivo([b, b + (.34 * l, .04, .42), b + (.40 * l, .06, .92), b + (.22 * l, .06, 1.32)], [.065, .052, .036, .012], 130, 6, .24, por, 'cabeca', 'adornos')
    # ---- a Árvore Branca, inteira, dentro do círculo
    if N == 9:
        c = np.array((0, 1.55, 4.55)); R_ = 2.55; por(anel(c, R_, .060, comp=.6), 'luz_cheia', 'tronco', 'asas'); por(anel(c, R_ + .20, .024, comp=.9), 'luz_cheia', 'tronco', 'asas')
        for i, a in enumerate((90, 62, 118, 36, 144, 12, 168)): q = math.radians(a); v = np.array((math.cos(q), 0, math.sin(q))); galho_vivo([c + (0, 0, -.55), c + v * .75 + (0, 0, -.15), c + v * 1.60, c + v * (R_ - .10)], [.12, .085, .055, .020], 150 + i, 6, .34, por, 'tronco', 'asas')
    return L


def anel_por(P, r, m=6, comp=.8):
    """aro que passa por uma volta fechada de pontos"""
    P = np.asarray(P, F); n = len(P); tg = np.roll(P, -1, 0) - np.roll(P, 1, 0); tg /= np.linalg.norm(tg, axis=1, keepdims=True) + 1e-9; c = P.mean(0); fo = P - c; fo -= tg * np.einsum('ij,ij->i', fo, tg)[:, None]; fo /= np.linalg.norm(fo, axis=1, keepdims=True) + 1e-9; w = np.cross(tg, fo); g = np.linspace(0, 2 * np.pi, m, endpoint=False); v = (P[:, None] + (np.cos(g)[None, :, None] * fo[:, None] + np.sin(g)[None, :, None] * w[:, None]) * r).reshape(-1, 3); f = [x for i in range(n) for j in range(m) for x in ((i * m + j, i * m + (j + 1) % m, (i + 1) % n * m + (j + 1) % m), (i * m + j, (i + 1) % n * m + (j + 1) % m, (i + 1) % n * m + j))]; return v, fora(v, np.array(f)), {'comp': np.full(len(v), comp, F)}


# ------------------------------------------------------------ materiais da foto
AZUL3 = ('#06296e', '#18a2ff', '#c6f1ff')


def m_peca(tipo, N):
    a, b, c = AZUL3; m = Material(tipo); t = m.atributo('comp')
    if tipo in ('luz', 'luz_cheia'):
        x = m.mistura(m.faixa(t, .60, 1.0), m.mistura(m.faixa(t, .0, .50), cor(a), cor(b)), cor(c)) if tipo == 'luz' else m.mistura(m.faixa(t, .2, 1.0), cor(b), cor(c)); fr = m.no('LayerWeight', {'Blend': .45}).outputs['Facing']; p = m.no('BsdfPrincipled', {'Base Color': m.mistura(.55, x, cor('#021026')), 'Roughness': .10, 'Coat Weight': .7, 'Coat Roughness': .04, 'Emission Color': m.mistura(m.conta('MULTIPLY', fr, .6), x, cor('#ffffff')), 'Emission Strength': m.faixa(t, 0, .9, .35, .95) if tipo == 'luz' else .95}); return m.liga(p.outputs[0])
    if tipo == 'pagina': p = m.no('BsdfPrincipled', {'Base Color': cor('#0a2f5e'), 'Roughness': .2, 'Emission Color': m.mistura(t, cor('#1b7fd8'), cor('#bfeeff')), 'Emission Strength': .75, 'Alpha': .78}); return m.liga(p.outputs[0])
    if tipo == 'ouro': p = m.no('BsdfPrincipled', {'Base Color': cor('#f0b84a'), 'Metallic': 1.0, 'Roughness': m.faixa(m.barulho(18, 5, .6), .3, .7, .20, .38), 'Emission Color': cor('#ffb83a'), 'Emission Strength': .10}); return m.liga(p.outputs[0])
    if tipo == 'manto':
        c0, c1 = (('#12275e', '#2a4fa0') if N < 6 else ('#0e1f58', '#2b56b8') if N < 9 else ('#13307c', '#5b8fe6')); n = m.barulho(3.5, 6, .6, .3); x = m.mistura(m.faixa(n, .3, .7), cor(c0), cor(c1)); x = m.mistura(m.faixa(m.quina(), .505, .57, 0, .6), x, cor('#8fb4f0')); ent = {'Base Color': x, 'Roughness': .62, 'Sheen Weight': .5, 'Sheen Tint': cor('#8fb8ff'), 'Normal': m.relevo(m.barulho(60, 5, .6), .2, .008)}
        if N >= 6: v = m.no('TexVoronoi', {'Vector': m.no('NewGeometry').outputs['Position'], 'Scale': 4.5}).outputs['Distance']; ent.update({'Emission Color': cor('#bfe9ff'), 'Emission Strength': m.conta('MULTIPLY', m.faixa(v, .02, .075, 1, 0), 1.6)})      # estrelas bordadas
        return m.liga(m.no('BsdfPrincipled', ent).outputs[0])
    # raiz: preta e morta no começo, branca e viva no fim
    k, l = RAIZ[N], LUZR[N]; mx = lambda p, q: tuple(np.array(cor(p)) * (1 - k) + np.array(cor(q)) * k); n = m.barulho(9, 8, .7, .6); x = m.mistura(m.faixa(n, .3, .7), mx('#070508', '#9aa7c4'), mx('#241b22', '#e4ebf7')); s = m.atributo('sulco'); x = m.mistura(m.faixa(m.conta('ADD', s, m.conta('MULTIPLY', n, .8)), .6, 1.7), x, mx('#5d4d54', '#ffffff')); x = m.mistura(m.faixa(s, -1.2, -.25, .85, 0), x, mx('#030204', '#5f7bb0'))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': .58, 'Normal': m.relevo(m.barulho(40, 8, .7, 1.0), .6, .015), 'Emission Color': cor('#35b8ff'), 'Emission Strength': m.conta('MULTIPLY', m.faixa(s, -1.25, -.55, 1, 0), 1.5 * l)}).outputs[0])


# ------------------------------------------------------------ o que o exportador precisa saber (menina_glb.py)
OSSOS = {  # nome: (começo, fim, pai). Os nomes são os do Kravenox; aqui a "cauda" é o cabelo comprido
    'raiz': ((0, 0, 0), (0, 0, .6), None), 'quadril': ((0, .05, 1.70), (0, .04, 2.25), 'raiz'), 'tronco': ((0, .04, 2.25), (0, .02, 3.30), 'quadril'), 'cabeca': ((0, .02, 3.45), (0, .0, 5.55), 'tronco'),
    'braco_e': ((-.52, .03, 3.08), (-1.00, .02, 2.54), 'tronco'), 'mao_e': ((-1.00, .02, 2.54), (-1.24, -.26, 1.98), 'braco_e'), 'braco_d': ((.52, .03, 3.08), (.98, .06, 2.52), 'tronco'), 'mao_d': ((.98, .06, 2.52), (1.26, -.80, 2.72), 'braco_d'),
    'perna_e': ((-.36, .0, 1.65), (-.36, -.05, .70), 'quadril'), 'pe_e': ((-.36, -.05, .70), (-.36, -1.0, .12), 'perna_e'), 'perna_d': ((.36, .0, 1.65), (.36, -.05, .70), 'quadril'), 'pe_d': ((.36, -.05, .70), (.36, -1.0, .12), 'perna_d'),
    'cauda1': ((0, .92, 4.20), (0, 1.02, 3.20), 'cabeca'), 'cauda2': ((0, 1.02, 3.20), (0, 1.16, 2.20), 'cauda1'), 'cauda3': ((0, 1.16, 2.20), (0, 1.42, .95), 'cauda2'),
    'asa_e': ((-.34, .98, 2.75), (-1.80, 1.30, 5.0), 'tronco'), 'asa_d': ((.34, .98, 2.75), (1.80, 1.30, 5.0), 'tronco'), 'saia': ((0, .05, 1.60), (0, .55, 1.40), 'quadril')}
PARTES = {'pele': dict(cota=2900, uv=1.0, ext=.020, sombra=(.38, .35)), 'cabelo': dict(cota=5000, uv=.46, ext=.045, sombra=(.42, .22)), 'tecido': dict(cota=2700, uv=.80, ext=.040, sombra=(.85, .5)), 'sapatos': dict(cota=140, uv=.6, ext=.03, sombra=(.6, .3))}
PANOS, FACETAS, COTA_PANO, CLARO, ESCALA_ROSTO = ('manto',), ('luz', 'luz_cheia', 'pagina'), 800, {'pele': 1.0, 'cabelo': .86, 'tecido': .80, 'sapatos': .9}, .075
no_rosto = lambda p: (p[:, 1] < -.42) & (p[:, 2] > 3.62) & (np.abs(p[:, 0]) < .92)
paleta = lambda N: 'abcd'[0 if N < 3 else 1 if N < 6 else 2 if N < 9 else 3]
MANGAS = {'d': ((.50, .03, 3.10), (.98, .06, 2.52), PULSO_D + (-.03, .13, -.03)), 'e': ((-.50, .03, 3.10), (-1.00, .02, 2.54), PULSO_E + (.02, .08, .16))}
su = lambda t, a, b: np.clip((t - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((t - a) / (b - a), 0, 1))


def material(n, N):
    return m_pele(1.0, 1.0) if n == 'pele' else m_cabelo_vivo(N) if n == 'cabelo' else m_couro(N) if n == 'sapatos' else m_tecido() if N < 3 else m_tecido('#d5d9e6', '#ffffff', '#c9d2ea') if N < 9 else m_tecido('#e6ecfa', '#ffffff', '#bfe3ff')


def brilhos(N):
    """quanto a íris e as pontas do cabelo acendem, e em que cor"""
    return [0, .1, .2, .3, .35, .4, .5, .55, .6, .7][N], [0, 0, 0, .08, .10, .14, .28, .36, .44, .55][N], '#ffb21c', '#1f9cff'


def pesos(n, p):
    """quanto cada osso manda em cada ponto da peça"""
    from esqueleto_kravenox import d_tubo
    p = np.asarray(p, F); x, y, z = p.T
    if n == 'sapatos': return {'pe_e': (x < 0).astype(F), 'pe_d': (x >= 0).astype(F)}
    if n == 'pele': c = su(z, 3.22, 3.60); mao = z < 3.12; meio = np.abs(x) < .6; return {'cabeca': c * (~mao | meio), 'tronco': (1 - c) * (~mao | meio), 'mao_d': (mao & ~meio & (x > 0)).astype(F), 'mao_e': (mao & ~meio & (x < 0)).astype(F)}
    if n == 'cabelo':      # as costas balançam em três partes; a frente acompanha a cabeça e pousa no peito
        fr = 1 - su(y, -.45, -.05); a, b, c = su(-z, -4.30, -3.60), su(-z, -3.40, -2.70), su(-z, -2.45, -1.80); t = su(-z, -3.70, -2.90) * .75; return {'cabeca': (1 - a) * (1 - fr) + fr * (1 - t), 'tronco': fr * t, 'cauda1': a * (1 - b) * (1 - fr), 'cauda2': a * b * (1 - c) * (1 - fr), 'cauda3': a * b * c * (1 - fr)}
    ve = (np.sqrt((x / rvx(z)) ** 2 + ((y - .03) / rvy(z)) ** 2) - 1) * .55; D = {s: d_tubo(p, [o, (np.array(o) + c) / 2 + (0, .02, .06), c, (np.array(c) + q) / 2, q], [.30, .275, .265, .33, .43]) for s, (o, c, q) in MANGAS.items()}; T = [ve, D['e'][0], D['d'][0]]; m = np.min(T, 0); e = [np.exp(-np.clip(k - m, 0, 9) / .07) for k in T]; so = sum(e); e = [k / so for k in e]; h = su(z, 1.95, 2.45); k = su(-z, -1.60, -.25) * .55 * (1 - h); l = su(x, -.45, .45); W = {'tronco': e[0] * h, 'quadril': e[0] * (1 - h) * (1 - k), 'perna_e': e[0] * (1 - h) * k * (1 - l), 'perna_d': e[0] * (1 - h) * k * l}
    for s, i in (('e', 1), ('d', 2)): t = su(D[s][1], .36, .62); W['braco_' + s], W['mao_' + s] = e[i] * (1 - t), e[i] * t
    return W


def faixas(N):
    """uma régua de cor e uma de brilho para cada material dos adornos"""
    from menina_glb import lin, hexa
    x = np.linspace(0, 1, 256)[:, None]; Lh = lambda h: lin(hexa(h)); g = lambda q: np.stack([np.interp(x[:, 0], [p for p, _ in q], [Lh(c)[i] for _, c in q]) for i in range(3)], 1); a, b, c = '#052258', '#0a84ff', '#8fdcff'; lz = g([(0, a), (.5, b), (.62, b), (1, c)]); k = RAIZ[N]; mx = lambda p, q: Lh(p) * (1 - k) + Lh(q) * k; mt = ('#0d1c48', '#24489a') if N < 6 else ('#0a1744', '#234aa6') if N < 9 else ('#0f2a70', '#4a7fd8')
    return {'luz': (lz * .12, lz * np.interp(x, [0, .9], [.40, .86])), 'luz_cheia': (Lh(b) * .08, (Lh(b) * (1 - x) + Lh(c) * x) * .82), 'pagina': (Lh('#0a2f5e'), g([(0, '#1257a4'), (1, '#6cc4f8')]) * .72), 'ouro': (g([(0, '#8a5410'), (.6, '#c9821a'), (1, '#f2b640')]), g([(0, '#2a1604'), (1, '#6a3c06')])), 'manto': (g([(0, mt[1]), (.5, mt[0]), (1, mt[1])]), x * 0 + Lh('#050a1c')), 'raiz': (mx('#120d11', '#b4bfd6') * (1 - .35 * x) + mx('#2c2126', '#dfe7f5') * .35 * x, x * 0 + Lh('#0f6fc0') * LUZR[N] * .16)}


def animacoes():
    S = lambda t, k=1, f=0.0: math.sin(2 * math.pi * (t * k + f)); cab = lambda t, a, k=1, b=0.0: {'cauda1': (b + a * .5 * S(t, k), 0, a * .5 * S(t, k, .2)), 'cauda2': (b * .8 + a * .8 * S(t, k, -.12), 0, a * .6 * S(t, k, .08)), 'cauda3': (b * .6 + a * 1.1 * S(t, k, -.24), 0, a * .7 * S(t, k, -.04))}
    parado = lambda t: ({'tronco': (1.0 * S(t), 0, 0), 'cabeca': (-1.2 * S(t, 1, -.08), 1.2 * S(t, 1, .2), 1.6 * S(t, 1, .1)), 'braco_e': (1.5 * S(t), 2.0 * S(t, 1, -.1), 0), 'mao_e': (-2 * S(t, 1, -.15), 0, 0), 'braco_d': (-1.5 * S(t, 1, -.05), 0, 0), 'mao_d': (-3.0 * S(t, 1, -.1), 0, 0), 'asa_e': (0, 4 * S(t, 1, -.05), 5 * S(t)), 'asa_d': (0, -4 * S(t, 1, -.05), -5 * S(t)), 'saia': (0, 0, 16 * S(t)), **cab(t, 3.2)}, .022 * S(t), .12 * S(t, 1, .25))
    andando = lambda t: ({'perna_e': (-19 * S(t), 0, 0), 'perna_d': (19 * S(t), 0, 0), 'pe_e': (9 * S(t, 1, .18), 0, 0), 'pe_d': (-9 * S(t, 1, .18), 0, 0), 'braco_e': (15 * S(t), 3, 0), 'mao_e': (-8 + 6 * S(t, 1, -.1), 0, 0), 'braco_d': (-4 * S(t), 0, 0), 'mao_d': (3 * S(t, 2), 0, 0), 'quadril': (2, 2.5 * S(t), 4 * S(t)), 'tronco': (2, -3 * S(t), -6 * S(t)), 'cabeca': (-3, 1.5 * S(t), 3 * S(t)), 'asa_e': (0, 4 * S(t, 2), 6 * S(t, 2)), 'asa_d': (0, -4 * S(t, 2), -6 * S(t, 2)), 'saia': (3 * S(t, 2), 0, 8 * S(t)), **cab(t, 4.0, 2, 7)}, .06 * abs(S(t)) - .02, .06 * S(t, 2))
    def golpe(t):      # recolhe o cristal, empurra a luz para a frente, volta
        k = [(0, 0), (.30, 1), (.38, 1), (.52, 2), (.66, 2), (1, 0)]
        def v(a, b, c): q = (a, b, c); i = next(i for i in range(len(k) - 1) if t <= k[i + 1][0] + 1e-6); u = (t - k[i][0]) / (k[i + 1][0] - k[i][0]); u = u * u * (3 - 2 * u); return q[k[i][1]] * (1 - u) + q[k[i + 1][1]] * u
        return ({'braco_d': (v(0, 24, -52), v(0, 6, -4), v(0, 8, -14)), 'mao_d': (v(0, -34, 40), 0, 0), 'braco_e': (v(0, -10, 24), v(0, 20, 34), 0), 'mao_e': (v(0, -24, -10), 0, 0), 'quadril': (v(0, -4, 7), 0, v(0, 10, -12)), 'tronco': (v(0, -7, 12), 0, v(0, 13, -17)), 'cabeca': (v(0, 5, -8), 0, v(0, -18, 22)), 'perna_e': (v(0, 3, 8), 0, 0), 'perna_d': (v(0, 3, -12), 0, 0), 'asa_e': (0, v(0, 13, -10), v(0, 12, -15)), 'asa_d': (0, v(0, -13, 10), v(0, -12, 15)), 'saia': (0, 0, v(0, 34, -46)), 'cauda1': (v(0, -5, 13), 0, v(0, -8, 9)), 'cauda2': (v(0, -7, 16), 0, v(0, -9, 11)), 'cauda3': (v(0, -9, 20), 0, v(0, -10, 14))}, v(0, .04, -.05), v(0, .5, .1))
    return [('parado', 72, 6, parado), ('andando', 30, 3, andando), ('atacando', 27, 1, golpe)]


def monta(N, ps):
    e = TAM[N]; k = lambda n: (np.asarray(ps[n][0]) * e, ps[n][1], ps[n][2]); objeto('pele', k('pele'), m_pele(e, [0, .1, .2, .3, .35, .4, .55, .65, .75, 1.0][N])); objeto('cabelo', k('cabelo'), m_cabelo_vivo(N)); objeto('tecido', k('tecido'), m_tecido() if N < 3 else m_tecido('#d5d9e6', '#ffffff', '#c9d2ea') if N < 9 else m_tecido('#e6ecfa', '#ffffff', '#bfe3ff')); objeto('sapatos', k('sapatos'), m_couro(N)); g = {}
    for m, mat, osso, grupo in pecas(N): g.setdefault(mat, []).append(m)
    for mat, l in g.items(): J = junta([(q[0], fora(q[0], q[1]), {'comp': np.asarray(q[2]['comp'], F), 'sulco': np.asarray(q[2].get('sulco', np.zeros(len(q[0]))), F)}) for q in l]); objeto(mat, (np.asarray(J[0]) * e, J[1], J[2]), m_peca(mat, N), liso=mat not in ('luz', 'luz_cheia', 'pagina'))


def m_couro(N): m = Material('couro'); return m.liga(m.no('BsdfPrincipled', {'Base Color': cor('#4a3830' if N < 3 else '#1b356f'), 'Roughness': .6, 'Normal': m.relevo(m.barulho(30, 5, .6), .3, .01)}).outputs[0])


def m_cabelo_vivo(N):
    """prata; das formas altas em diante as pontas acendem com a luz da Fonte"""
    o = m_cabelo() if N < 6 else m_cabelo('#4a6aa4', '#9cbce6', '#e6f3ff') if N < 9 else m_cabelo('#5c86c6', '#b2d2f4', '#ffffff'); q = [0, 0, 0, .10, .15, .2, .45, .6, .75, 1.0][N]
    if q: m = Material.__new__(Material); m.m, m.t = o, o.node_tree; p = next(n for n in o.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); p.inputs['Emission Color'].default_value = cor('#3cc0ff'); m.t.links.new(m.conta('MULTIPLY', m.faixa(m.atributo('comp'), .55, 1.0), q * .85), p.inputs['Emission Strength'])
    return o


if __name__ == '__main__':
    ps = guarda(arg('passo', '0.024')); N = int(arg('forma', '9')); S = arg('saida', '/tmp'); os.makedirs(S, exist_ok=True); W = int(arg('w', '900'))
    for v in arg('vistas', 'frente').split(','):
        limpa(); monta(N, ps); g = {'frente': 0, 'lado': 90, 'costas': 180, 'tres': -17}[v]; estudio_lyra(g, (0, .4, 3.4)); fotografa(f'{S}/{v}.png', W, W, (0, .5 if v == 'lado' else 0, 4.60 if v == 'tres' else 4.95), 11.2 if v == 'tres' else 11.88, int(arg('am', '20')), float(g), float(arg('cima', '0')))
