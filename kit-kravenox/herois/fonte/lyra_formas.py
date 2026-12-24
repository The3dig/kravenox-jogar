# As dez formas da Lyra para o Reino Quebrado Online. O livro a mostra "quase coberta por raízes
# negras"; aqui elas são o fio da evolução: as raízes que a prendiam viram a força dela.
#   0 presa às raízes, com o cristal na mão   1 diadema, e a luz entra nas raízes  2 espinhos de cristal
#   3 manto azul e a lanterna do cristal       4 os ecos: anéis de água e som       5 páginas de memória
#   6 raízes brancas e fragmentos em volta     7 asas de galhos com folhas de luz   8 coroa de galhos, asas maiores
#   9 a Árvore Branca inteira atrás dela
# O desenho acompanha os poderes do MMO (ver thornox_formas.py).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lyra import *
from thornox_formas import chama, anel, fita, bolinha, tubo_malha, DET

NOMES = [('Guardiã da Memória', 'nível 20'), ('Voz da Fonte', 'nível 40'), ('Barreira de Memórias', 'renascimento'), ('Memória Viva', '4ª classe'), ('Eco da Vida', 'nível 140'), ('Memória Coletiva', 'nível 170'), ('Mil Memórias', 'nível 200'), ('Asas da Fonte', 'nível 230'), ('Coro da Fonte', 'nível 260'), ('A Primeira Memória', 'nível 300')]
TAM = [.88, .90, .92, .94, .95, .96, .98, 1.00, 1.02, 1.04]
RAIZ = [0, .22, .40, .55, .62, .70, 1, 1, 1, 1]      # quanto as raízes já clarearam
LUZR = [0, .55, .75, .70, .75, .80, .85, .9, .95, 1.0]      # a luz da Fonte dentro delas


def no_vestido(g, z, off=.05):
    a = math.radians(g); return np.array((math.cos(a) * (float(rvx(z)) * (1.05 if z < 2 else 1) + off), math.sin(a) * (float(rvy(z)) * (1.05 if z < 2 else 1) + off) + .03, z), F)


def raizes(N):
    """as raízes que sobem pelo vestido, do chão à cintura e ao ombro; vão sobrando menos, e mais claras"""
    rs = np.random.RandomState(5); L = []; pts = []
    lista = [(-128, 46, 2.15, .085), (-96, -38, 1.75, .075), (-62, 52, 2.55, .090), (-34, -44, 1.45, .070), (-8, 40, 2.30, .085), (28, -36, 1.70, .075), (62, 44, 1.30, .070), (104, -40, 1.60, .070), (150, 38, 1.35, .075), (192, -42, 2.05, .085), (216, 40, 1.55, .075)]
    fica = lista if N < 3 else [q for i, q in enumerate(lista) if i in (0, 2, 3, 5, 7, 9)] if N < 6 else [q for i, q in enumerate(lista) if i in (0, 2, 5, 9)]
    for i, (g, gi, z1, r) in enumerate(fica):
        z1 = z1 if N < 3 else min(z1, 1.45); q = [no_vestido(g - gi * .25, .10, .42) * (1, 1, .35), no_vestido(g, .22, .10)] + [no_vestido(g + gi * t, .22 + (z1 - .22) * t, .055) for t in (.25, .5, .75, 1)]; L.append(raiz(q, [r * .9, r, r * .85, r * .62, r * .40, .010], 20 + i, 4, .22, 4.0, .16, max(3, int(9 * DET[0])), max(6, int(14 * DET[0])), .25)); pts += [(q[2], g), (q[3], g), (q[4], g)]
        for k in (2, 3): d = q[k] * (1, 1, 0); d /= np.linalg.norm(d); w = np.array((-d[1], d[0], 0)) * (1 if (i + k) % 2 else -1); L.append(raiz([q[k], q[k] + d * .10 + w * .14 + (0, 0, .10), q[k] + d * .13 + w * .34 + (0, 0, .30 + .05 * k)], [r * .5, r * .32, .008], 60 + i * 3 + k, 3, .2, 3, .1, max(3, int(6 * DET[0])), max(5, int(9 * DET[0]))))
    if N < 3:      # a que atravessa o peito e agarra o ombro, e a do braço
        L.append(raiz([no_vestido(-20, 1.95), no_vestido(-48, 2.30, .045), no_vestido(-86, 2.66, .05), no_vestido(-118, 2.98, .06), (-.62, -.12, 3.36), (-.60, .28, 3.30)], [.075, .072, .062, .055, .045, .012], 91, 4, .22, 4, .14, max(3, int(9 * DET[0])), max(6, int(14 * DET[0])), .2))
        if N < 2: L.append(raiz([(-.74, -.22, 3.12), (-1.02, -.26, 2.86), (-1.20, -.02, 2.60), (-1.30, -.10, 2.42), (-1.18, -.42, 2.30)], [.050, .048, .040, .030, .008], 92, 4, .2, 4, .12, max(3, int(8 * DET[0])), max(6, int(12 * DET[0])), .2))
    return L, pts


def cristal_duplo(c, t, r, sem, eixo=(0, 0, 1)):
    """cristal de duas pontas"""
    e = np.array(eixo, F); e /= np.linalg.norm(e); c = np.array(c, F); a, b = cristal(c, c + e * t, r, 6, sem, .34, .99), cristal(c, c - e * t * .82, r, 6, sem, .30, .99); return junta([a, b])


def galho_vivo(p, raios, sem, folhas, tam, por, osso, grupo, lado_=1, eixo=(0, -1, 0)):
    """galho branco com folhas de cristal nas duas margens"""
    por(raiz(p, raios, sem, 4, .18, 3.0, .12, max(3, int(8 * DET[0])), max(6, int(12 * DET[0]))), 'raiz', osso, grupo); c = curva(p, 12); rs = np.random.RandomState(sem)
    for i in range(folhas):
        k = int(np.interp(i, [0, max(1, folhas - 1)], [len(c) * .30, len(c) - 2])); d = c[min(k + 1, len(c) - 1)] - c[k - 1]; d /= np.linalg.norm(d); n = np.cross(d, np.array(eixo, F)); n /= np.linalg.norm(n); s = 1 if i % 2 else -1; v = d * .70 + n * s * .72 + (0, rs.uniform(-.12, .12), 0); v /= np.linalg.norm(v); t = tam * rs.uniform(.82, 1.12) * (.75 + .5 * i / max(1, folhas - 1)); por(chama(c[k], c[k] + v * t, .13 * t + .035, .32, tuple(n * s * .06), n=6, gordo=.42), 'luz', osso, grupo)
    v = c[-1] - c[-3]; v /= np.linalg.norm(v); por(chama(c[-1] - v * .05, c[-1] + v * tam * 1.25, .17 * tam + .03, .32, n=6, gordo=.42), 'luz', osso, grupo)


def pecas(N):
    L = []; por = lambda m, mat, osso, grupo='adornos': L.append((m, mat, osso, grupo)); lados = ((-1, 'e'), (1, 'd'))
    R, pts = raizes(N); [por(m, 'raiz', 'quadril') for m in R]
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
        for i, (p, g) in enumerate(pts): a = math.radians(g + 14 * math.sin(i * 2.3)); v = np.array((math.cos(a), math.sin(a), .55 + .35 * math.sin(i))); v /= np.linalg.norm(v); h = (.26 + .10 * (i % 3)) * (1 + .03 * N); por(cristal(p - v * .04, p + v * h, .060 + .012 * (i % 2), 5, 30 + i, .55, .75), 'luz', 'quadril')
        for l, s in lados:
            for i, (dx, dz, h) in enumerate(((.10, .16, .52), (.24, .06, .42), (-.02, .20, .34))): b = np.array(((.66 + dx) * l, .06 + .06 * i, 3.18 + dz * .6)); v = np.array(((.45 + .5 * i * (i < 2)) * l, .10, 1.0 - .28 * i * (i < 2))); v /= np.linalg.norm(v); por(cristal(b, b + v * h * (1 + .05 * (N - 2)), .085, 6, 50 + i, .6, .7), 'luz', 'braco_' + s)
    # ---- manto azul: sobressaia aberta na frente e capelete, com barra de ouro
    if N >= 3:
        cd = 0 if N < 8 else .75 if N == 8 else 1.05; pn, Q = camada(2.26, .30, -52, 232, .085, cd); por(pn, 'manto', 'quadril')
        for j in (0, -1): b = Q[:, j]; o = b * (1, 1, 0); o /= np.linalg.norm(o, axis=1, keepdims=True); por(tubo_malha(b + o * .012, [.026, .030, .034]), 'ouro', 'quadril')
        b = Q[-1]; por(tubo_malha(b + (0, 0, .01), [.034, .034]), 'ouro', 'quadril')
        n, m = 14, 72; a = np.linspace(0, 2 * np.pi, m, endpoint=False); C = np.array([[(math.cos(q) * x * (1 + .02 * k * math.sin(q * 9)), math.sin(q) * y * (1 + .02 * k * math.sin(q * 9)) + .03, z - .10 * k / 13 * max(0, -math.sin(q)) ** 6) for q in a] for k, (x, y, z) in enumerate(zip(np.interp(np.linspace(0, 1, n), [0, .4, 1], [.33, .74, 1.02]), np.interp(np.linspace(0, 1, n), [0, .4, 1], [.31, .52, .72]), np.interp(np.linspace(0, 1, n), [0, .4, 1], [3.42, 3.33, 2.86])))], F); por(pano(np.concatenate([C, C[::-1] * (.96, .96, 1) + (0, 0, -.02)]), fecha=True), 'manto', 'tronco'); por(anel_por(C[-1], .026), 'ouro', 'tronco')
    # ---- páginas de memória: placas finas de luz com moldura
    if N >= 5:
        k = 5 if N < 8 else 7
        for i in range(k): a = math.radians(np.interp(i, [0, k - 1], [8, 172])); c = np.array((math.cos(a) * 2.35, 1.15, 3.55 + math.sin(a) * 1.75)); g = math.radians((90 - math.degrees(a)) * .55); u, w = np.array((math.cos(g), 0, -math.sin(g))), np.array((math.sin(g), 0, math.cos(g))); m0 = [c + u * x * .29 + w * z * .41 for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; por((np.array(m0 + [p + (0, .03, 0) for p in m0], F), np.array([(0, 1, 2), (0, 2, 3), (6, 5, 4), (7, 6, 4)]), {'comp': np.array([.25, .25, .8, .8] * 2, F)}), 'pagina', 'tronco', 'asas'); por(anel_por(np.array([m0[j] * (1 - t) + m0[(j + 1) % 4] * t for j in range(4) for t in (0, .5)]), .026), 'ouro', 'tronco', 'asas'); por(cristal_duplo(c + (0, -.03, 0), .13, .05, 70 + i, tuple(w)), 'luz_cheia', 'tronco', 'asas')
    # ---- mil memórias: fragmentos soltos que giram em volta
    if N >= 6:
        k = {6: 10, 7: 10, 8: 12, 9: 14}[N]
        for i in range(k): a = 2 * math.pi * i / k + .3; z = 1.05 + 1.05 * (.5 + .5 * math.sin(i * 2.4)); r = 2.45 + .25 * math.sin(i * 1.7); por(cristal_duplo((r * math.cos(a), .1 + r * .92 * math.sin(a), z), .24 + .07 * (i % 3), .085 + .015 * (i % 2), 80 + i, (math.sin(i) * .4, math.cos(i * 1.3) * .4, 1)), 'luz_cheia', 'saia')
    # ---- asas: galhos brancos que saem das costas, com folhas de cristal
    if N >= 7:
        g = {7: .95, 8: 1.10, 9: 1.18}[N]; n = {7: 5, 8: 6, 9: 6}[N]
        for l, s in lados:
            f = lambda x, y, z: np.array((x * l, y, z), F); b0 = f(.34, .98, 2.75); P = [b0, b0 + f(.62, .22, .62) * g, b0 + f(1.18, .34, 1.50) * g, b0 + f(1.45, .36, 2.45) * g]; por(raiz(P, [.13, .115, .085, .05], 7, 5, .2, 3.5, .14, max(3, int(12 * DET[0])), max(7, int(14 * DET[0]))), 'raiz', 'asa_' + s, 'asas'); c = curva(P, 12)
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
