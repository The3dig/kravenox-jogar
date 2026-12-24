# As dez formas do Thornox, na conta das classes do Reino Quebrado Online: passo pequeno dentro da
# classe, salto grande na troca. O Kravenox ganha lâminas rasgadas em brasa; o irmão ganha luz lisa.
#   1ª classe, Thornox:          0 como a estátua · 1 luz nas placas · 2 primeiros espinhos de luz
#   2ª classe, Guardião da Luz:  3 ombreiras e emblema · 4 pedras flutuantes · 5 meia auréola
#   3ª classe, Thornox Coroado:  6 coroa e auréola inteira · 7 asas · 8 asas maiores e saia de luz
#   4ª classe, Thornox Eterno:   9 o sol: azul celeste, duas auréolas, sete penas
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from thornox import *

NOMES = [('Thornox', 1), ('Primeira Luz', 7), ('Espinhos de Luz', 14), ('Guardião da Luz', 20), ('Pedras Flutuantes', 27), ('Aurora', 34), ('Thornox Coroado', 40), ('Asas da Aurora', 60), ('Sol da Primeira Cidade', 85), ('Thornox Eterno', 110)]
TAM = [.88, .90, .92, .94, .95, .96, .98, 1.00, 1.02, 1.04]
#        luz nas placas, luz nas pontas dos espinhos, luz nos olhos
MARCA = [(0, 0, 0), (.42, 0, 0), (.62, .12, 0), (.85, .25, .55), (1.0, .32, .65), (1.0, .40, .75), (1.0, .55, 1.0), (1.0, .62, 1.0), (1.0, .72, 1.0), (1.0, 1.0, 1.0)]


def chama(base, ponta, r, achata=.55, curva_=(0, 0, 0), m=4, n=7, eixo=(0, 1, 0), gordo=.20):
    """espinho de luz: lâmina de cristal com uma aresta no meio, cheia perto da raiz e fina na ponta; achatada no eixo dado"""
    a, b, c = np.array(base, F), np.array(ponta, F), np.array(curva_, F); t = np.linspace(0, 1, n); meio = (a + b) / 2 + c; P = ((1 - t) ** 2)[:, None] * a + (2 * t * (1 - t))[:, None] * meio + (t ** 2)[:, None] * b
    t_ = t; tg = np.gradient(P, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True) + 1e-9; e = np.array(eixo, F); vs = []; g = np.linspace(0, 2 * np.pi, m, endpoint=False)
    rr = r * np.where(t < gordo, .42 + .58 * np.sin(t / gordo * np.pi / 2), np.maximum(0, 1 - ((t - gordo) / (1 - gordo)) ** 1.25)); rr[-1] = r * .015
    for i in range(n): u = np.cross(tg[i], e); u /= np.linalg.norm(u) + 1e-9; w = np.cross(u, tg[i]); vs.append(P[i] + (np.cos(g)[:, None] * u + np.sin(g)[:, None] * w * achata) * rr[i])
    f = []
    for i in range(n - 1):
        for j in range(m): p, q = i * m + j, i * m + (j + 1) % m; f += [(p, q, q + m), (p, q + m, p + m)]
    vs = np.concatenate(vs + [P[:1]]); f += [(n * m, (j + 1) % m, j) for j in range(m)]; return vs, np.array(f), {'comp': np.concatenate([np.repeat(t, m), [0]])}


def anel(c, R, r, u=(1, 0, 0), w=(0, 0, 1), a0=0.0, a1=360.0, n=72, m=8, comp=.62, ry=None):
    """aro: centro, raio, grossura; u e w são os dois eixos do plano dele. a0 e a1 em graus"""
    c, u, w = np.array(c, F), np.array(u, F), np.array(w, F); nr = np.cross(u, w); fecha = abs(a1 - a0) >= 359.9; t = np.radians(np.linspace(a0, a1, n, endpoint=not fecha)); g = np.linspace(0, 2 * np.pi, m, endpoint=False); vs = []; ry = R if ry is None else ry
    for x in t: d = u * math.cos(x) * R + w * math.sin(x) * ry; e = d / np.linalg.norm(d); k = r if fecha else r * min(1, 6 * min(x - t[0], t[-1] - x) / (t[-1] - t[0]) + .12); vs.append(c + d + (np.cos(g)[:, None] * e + np.sin(g)[:, None] * nr) * k)
    f = []; L = len(t)
    for i in range(L if fecha else L - 1):
        for j in range(m): k = (i + 1) % L; p, q, s_, z = i * m + j, i * m + (j + 1) % m, k * m + (j + 1) % m, k * m + j; f += [(p, q, s_), (p, s_, z)]
    return np.concatenate(vs), np.array(f), {'comp': np.full(L * m, comp, F)}


def concha(c, R, eixo, abre=68, n=9, m=22, grossa=.055):
    """ombreira: casca de elipsoide voltada para o eixo, com espessura"""
    c, e = np.array(c, F), np.array(eixo, F); e /= np.linalg.norm(e); u = np.cross(e, (0, 1, 0)); u /= np.linalg.norm(u); w = np.cross(e, u); vs, cp = [], []
    for fora in (1, 0):
        for i in range(n):
            a = math.radians(abre) * i / (n - 1)
            for j in range(m): b = 2 * math.pi * j / m; d = e * math.cos(a) + (u * math.cos(b) + w * math.sin(b)) * math.sin(a); vs.append(c + d * (np.array(R) - (0 if fora else grossa))); cp.append(.25 + .7 * math.cos(a) if fora else .1)
    f = []; k = n * m
    for s_, o in ((1, 0), (-1, k)):
        for i in range(n - 1):
            for j in range(m): p, q = o + i * m + j, o + i * m + (j + 1) % m; f += [(p, q, q + m)[::s_], (p, q + m, p + m)[::s_]]
    for j in range(m): p, q = (n - 1) * m + j, (n - 1) * m + (j + 1) % m; f += [(p, q, q + k), (p, q + k, p + k)]
    return np.array(vs), np.array(f), {'comp': np.array(cp, F)}


def pedra(c, t, sem):
    """pedra que flutua: lapidada, marfim, com um aro de ouro"""
    rs = np.random.RandomState(sem); c = np.array(c, F); ax = np.array((rs.uniform(-.25, .25), rs.uniform(-.25, .25), 1.0)); ax /= np.linalg.norm(ax); a, b = cristal(c, c + ax * t * 1.05, t * .62, 6, sem, .30, .98), cristal(c, c - ax * t * .85, t * .62, 6, sem, .26, .98); u = np.cross(ax, (0, 1, 0)); u /= np.linalg.norm(u)
    for q in (a, b): q[2]['comp'] = np.clip(.35 + .55 * np.asarray(q[2]['comp']), 0, 1)
    return junta([a, b]), anel(c, t * .70, t * .075, u, np.cross(ax, u), n=26, m=6, comp=.9)


def pecas(N):
    """lista de (malha, material, osso, grupo): o que cada forma acrescenta ao corpo"""
    L = []; por = lambda m, mat, osso, grupo='adornos': L.append((m, mat, osso, grupo)); lados = ((-1, 'e'), (1, 'd'))
    # ---- espinhos de luz nos ombros, saindo das costas (viram asas na forma 7)
    if 2 <= N <= 6:
        q = {2: 2, 3: 2, 4: 3, 5: 3, 6: 4}[N]; tam = {2: .95, 3: 1.15, 4: 1.30, 5: 1.5, 6: 1.8}[N]
        for l, s in lados:
            for i in range(q): a = math.radians(np.interp(i, [0, max(1, q - 1)], [62, 8])); k = tam * (1 - .16 * abs(i - .4)); b = np.array(((1.02 + .12 * i) * l, .62, 2.98 - .17 * i)); por(chama(b, b + np.array((math.cos(a) * l, .42, math.sin(a))) * k * 1.35, .17 + .03 * tam, .55, (0, .05, .12)), 'luz', 'asa_' + s, 'asas')
    # ---- ombreiras de marfim com aro de ouro, e braceletes
    if N >= 3:
        g = 1 + .05 * (N - 3)
        for l, s in lados:
            e = (.42 * l, -.10, 1.0); c = (1.50 * l, -.04, 2.62); R = (.66 * g, .66 * g, .60 * g); por(concha(c, R, e, 70), 'marfim', 'braco_' + s); n = np.array(e) / np.linalg.norm(e); u = np.cross(n, (0, 1, 0)); u /= np.linalg.norm(u); w = np.cross(n, u); por(anel(np.array(c) + n * .60 * g * math.cos(math.radians(70)), .62 * g, .060, u, w, n=30, m=6, comp=.8), 'ouro', 'braco_' + s)
            por(chama(np.array(c) + n * .56 * g, np.array(c) + n * (.95 + .10 * (N - 3)) * g, .13, .9, n=7), 'luz', 'braco_' + s)
            if N >= 4: d = np.array((.43 * l, -.08, -.30)); d /= np.linalg.norm(d); u = np.cross(d, (0, 1, 0)); u /= np.linalg.norm(u); w = np.cross(d, u); [por(anel((x * l, y, z), r, k, u, w, n=28, m=6, comp=t), mt, 'mao_' + s) for x, y, z, r, k, mt, t in ((1.80, -.10, 2.40, .515, .055, 'ouro', .8), (1.90, -.12, 2.32, .505, .085, 'marfim', .6), (2.00, -.13, 2.24, .485, .055, 'ouro', .8))]
    # ---- emblema do sol no peito
    if N >= 3:
        c = np.array((0, -1.235, 2.43)); k = 1 + .04 * (N - 3); por(anel(c, .205 * k, .042, n=26, m=6, comp=.85), 'ouro', 'tronco'); por(bolinha(c, (.140 * k, .09, .140 * k), n=8, m=14), 'luz_cheia', 'tronco')
        for i in range(8): a = math.pi / 4 * i; v = np.array((math.cos(a), 0, math.sin(a))); por(chama(c + v * .23 * k, c + v * (.36 if i % 2 else .44) * k, .055, .5, n=6), 'ouro', 'tronco')
    # ---- pedras flutuantes em volta do quadril
    if N >= 4:
        n = {4: 3, 5: 4, 6: 5, 7: 5, 8: 6, 9: 8}[N]
        for i in range(n): a = 2 * math.pi * (i + .5) / n + .35; p, o = pedra((2.72 * math.cos(a), .25 + 2.45 * math.sin(a), 1.30 + .30 * math.sin(i * 2.4)), .36 + .07 * (i % 2), 40 + i); por(p, 'marfim', 'saia'); por(o, 'ouro_vivo', 'saia')
    # ---- auréola: meia na forma 5, inteira na 6, dupla na 9
    if N >= 5:
        c = np.array((0, 1.25, 4.30)); R = 2.22; a0, a1 = (-18, 198) if N == 5 else (0, 360); por(anel(c, R, .085, a0=a0, a1=a1, comp=.35), 'luz_cheia', 'tronco', 'asas'); por(anel(c, R - .24, .030, a0=a0 + 4, a1=a1 - 4 if N == 5 else 360 + a0 + 4, comp=.6), 'luz_cheia', 'tronco', 'asas')
        n = {5: 15, 6: 24, 7: 24, 8: 28, 9: 32}[N]
        for i in range(n):
            a = math.radians(np.interp(i, [0, n - 1], [-6, 186]) if N == 5 else 360 / n * i + 90); v = np.array((math.cos(a), 0, math.sin(a))); k = (.34 if i % 2 else .78 if i % 4 else 1.02) * (1 + .05 * (N - 5)); por(chama(c + v * (R + .02), c + v * (R + k), .125, .4, n=7), 'luz', 'tronco', 'asas')
        if N == 9: por(anel(c, R + 1.05, .035, comp=.95), 'luz_cheia', 'tronco', 'asas')
    # ---- coroa que paira sobre a cabeça
    if N >= 6:
        z = 6.42; R = .84; por(anel((0, .06, z), R, .075, (1, 0, 0), (0, 1, 0), n=48, comp=.85), 'ouro', 'cabeca'); por(anel((0, .06, z + .15), R + .01, .035, (1, 0, 0), (0, 1, 0), n=40, m=6, comp=.7), 'ouro', 'cabeca')
        for i in range(9): a = 2 * math.pi * i / 9 - math.pi / 2; v = np.array((math.cos(a), math.sin(a), 0)); k = .80 if i == 0 else .56 if i % 2 else .44; b = np.array((0, .06, z + .06)) + v * R; por(chama(b, b + v * .16 + np.array((0, 0, k)), .125 if i == 0 else .10, .6, n=7, eixo=v), 'luz', 'cabeca')
        por(bolinha((0, .06 - R - .05, z + .02), (.12, .08, .13), n=8, m=12), 'luz_cheia', 'cabeca')
    # ---- asas: braço de ouro e penas lisas de luz
    if N >= 7:
        n = {7: 5, 8: 6, 9: 7}[N]; g = {7: .92, 8: 1.04, 9: 1.16}[N]; rz = np.array((.70, .98, 2.86))
        for l, s in lados:
            f = lambda q: np.array((q[0] * l, q[1], q[2])); b = [f(rz), f(rz + np.array((.95, .28, .88)) * g), f(rz + np.array((1.62, .34, 2.10)) * g)]; cv = curva(b, 10)
            por(tubo_malha(cv, [.17, .15, .11, .05]), 'ouro', 'asa_' + s, 'asas')
            for i in range(n):
                u = i / (n - 1); p = cv[int(np.interp(u, [0, 1], [len(cv) - 1, 4]))]; a = math.radians(np.interp(u, [0, 1], [74, -34])); k = g * (2.20 + .85 * math.sin(math.pi * min(1, u * 1.15 + .18))); d = np.array((math.cos(a) * l, .16, math.sin(a))); por(chama(p - d * .08, p + d * k, .25 * g, .30, (.0, .06, .24 * g * math.cos(a)), n=9, gordo=.34), 'luz', 'asa_' + s, 'asas')
                if i: q = p + d * .02 + np.array((0, -.10, 0)); por(chama(q, q + d * k * .46, .17 * g, .35, (0, 0, .08), n=6, gordo=.35), 'marfim_ouro', 'asa_' + s, 'asas')
    # ---- saia de luz
    if N >= 8:
        for l, s in lados:
            for i in range(2 if N == 8 else 3): a = math.radians((-4, -30, -56)[i]); b = np.array((1.12 * l, .72, 1.62 - .20 * i)); por(chama(b, b + np.array((math.cos(a) * l, .40, math.sin(a))) * (1.62 - .22 * i), .19, .4, (0, 0, .12)), 'luz', 'saia')
    return L


def tubo_malha(c, raios, m=10):
    """tubo liso ao longo de uma curva pronta"""
    c = np.asarray(c, F); n = len(c); r = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(raios)), raios); tg = np.gradient(c, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); u = np.cross(tg[0], (.2, .9, .1)); vs = []; g = np.linspace(0, 2 * np.pi, m, endpoint=False)
    for i in range(n): u = u - tg[i] * (u @ tg[i]); u /= np.linalg.norm(u); w = np.cross(tg[i], u); vs.append(c[i] + (np.cos(g)[:, None] * u + np.sin(g)[:, None] * w) * r[i])
    f = [x for i in range(n - 1) for j in range(m) for x in ((i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m), (i * m + j, (i + 1) * m + (j + 1) % m, (i + 1) * m + j))]; k = n * m; vs = np.concatenate(vs + [c[:1], c[-1:]]); f += [(k, (j + 1) % m, j) for j in range(m)] + [(k + 1, k - m + j, k - m + (j + 1) % m) for j in range(m)]
    return vs, np.array(f), {'comp': np.concatenate([np.repeat(np.linspace(.4, .95, n), m), [.4, .95]])}


def cajado(N):
    """a arma do Guardião, na mão direita dele: raiz, marfim, sol e estrela, um por classe"""
    k = 0 if N < 3 else 1 if N < 6 else 2 if N < 9 else 3; x, y = 2.52, -.46; L = []; rs = np.random.RandomState(4); por = lambda m, mat: L.append((m, mat, 'mao_d', 'cajado')); topo = np.array((x, y, 4.62 + .10 * k))
    if k == 0:
        c = curva([(x + .02, y, .62), (x - .05, y + .02, 1.6), (x + .04, y, 2.6), (x - .03, y, 3.6), (x + .02, y, 4.25)], 8); por(raiz([tuple(p) for p in c[::4]], [.075, .095, .085, .10, .11, .13], 3, 4, .20, 3.0, .16, 10, 30), 'madeira')
        for i in range(4): a = math.pi / 2 * i + .4; v = np.array((math.cos(a), math.sin(a), 0)); por(raiz([(x, y, 4.15), tuple(np.array((x, y, 4.42)) + v * .27), tuple(np.array((x, y, 4.80)) + v * .25), tuple(np.array((x, y, 5.05)) + v * .10)], [.075, .06, .045, .015], 5 + i, 3, .2, 3, .1, 7, 12), 'madeira')
        por(chama(topo, topo + np.array((0, 0, .42)), .13, 1.0, n=7), 'luz_cheia'); return L
    por(tubo_malha(curva([(x, y, .60), (x, y, 2.4), (x, y, 4.30)], 6), [.070, .092, .085, .10]), 'marfim')
    for z, r in ((.62, .10), (1.95, .105), (2.55, .105), (4.02, .12), (4.28, .135)): por(anel((x, y, z), r, .035, (1, 0, 0), (0, 1, 0), n=20, m=6, comp=.8), 'ouro')
    R = .36 + .05 * k; c = topo + np.array((0, 0, .18)); por(anel(c, R, .050, n=40, m=8, comp=.85, a0=-60, a1=240) if k == 1 else anel(c, R, .055, n=40, m=8, comp=.85), 'ouro'); por(cristal(c - np.array((0, 0, .26)), c + np.array((0, 0, .34)), .135, 6, 2, .55, .45), 'luz_cheia')
    if k >= 2:
        n = 12 if k == 2 else 8
        for i in range(n): a = 2 * math.pi * i / n + math.pi / 2; v = np.array((math.cos(a), 0, math.sin(a))); q = (.17 if i % 2 else .30) if k == 2 else (.22 if i % 2 else .62); por(chama(c + v * (R + .03), c + v * (R + q), .075 if k == 2 else .105, .5, n=6), 'luz')
    if k == 1: por(chama(c + np.array((0, 0, R + .02)), c + np.array((0, 0, R + .34)), .08, .6, n=6), 'luz')
    return L


# ------------------------------------------------------------ materiais da foto
OURO3 = [('#a14a06', '#ff9d14', '#ffe48a')] * 9 + [('#d07a12', '#ffc23a', '#fffbe0')]
CORPO3 = {0: (AZUL, BARRIGA), 3: (('#17488a', '#2a68b8'), ('#3b7fc6', '#62a4e0')), 6: (('#143c86', '#2560bd'), ('#3f7fd0', '#6aa8ea')), 9: (('#2f74c4', '#66aaf0'), ('#c4def6', '#f6fbff'))}


def m_peca(tipo, N):
    a, b, c = OURO3[N]; m = Material(tipo); t = m.atributo('comp')
    if tipo.startswith('luz'):
        x = m.mistura(m.faixa(t, .62, 1.0), m.mistura(m.faixa(t, .0, .45), cor(a), cor(b)), cor(c)) if tipo == 'luz' else m.mistura(t, cor(b), cor(c)); fr = m.no('LayerWeight', {'Blend': .4}).outputs['Facing']; x = m.mistura(m.conta('MULTIPLY', fr, .45), x, cor(b))
        p = m.no('BsdfPrincipled', {'Base Color': m.mistura(.72, x, cor('#1a0800')), 'Roughness': .22, 'Emission Color': x, 'Emission Strength': m.faixa(t, 0, .9, .38, 1.0) if tipo == 'luz' else 1.0, 'Coat Weight': .35}); return m.liga(p.outputs[0])
    if tipo.startswith('ouro'): p = m.no('BsdfPrincipled', {'Base Color': cor('#f2b43c'), 'Metallic': 1.0, 'Roughness': m.faixa(m.barulho(18, 5, .6), .3, .7, .20, .38), 'Emission Color': cor('#ffb83a'), 'Emission Strength': .9 if tipo == 'ouro_vivo' else .10}); return m.liga(p.outputs[0])
    if tipo == 'madeira': return m_casca('#23140c', '#5b3a22', '#9a7048')
    x = m.mistura(m.faixa(m.barulho(6, 6, .6), .3, .7), cor('#cfc4ae'), cor('#f3ecdc')); x = m.mistura(m.faixa(m.quina(), .505, .57), x, cor('#ffffff'))
    if tipo == 'marfim_ouro': x = m.mistura(m.faixa(t, .1, .9), cor('#e8b64a'), x)
    p = m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': .42, 'Normal': m.relevo(m.barulho(30, 6, .65), .25, .01), 'Emission Color': cor('#ffe2a0'), 'Emission Strength': .12 if tipo == 'marfim_ouro' else 0.0}); return m.liga(p.outputs[0])


def pinta_corpo(N):
    """o material do corpo de cada forma: azul da classe, luz nos sulcos e nas pontas"""
    import thornox; pl, pt, _ = MARCA[N]; k = max(q for q in CORPO3 if q <= N); thornox.AZUL, thornox.BARRIGA = CORPO3[k]; o = m_corpo(); m = Material.__new__(Material); m.m, m.t = o, o.node_tree; m.sai = next(n for n in o.node_tree.nodes if n.type == 'OUTPUT_MATERIAL'); sh = m.sai.inputs['Surface'].links[0].from_socket
    if pl or pt:
        s = m.conta('MULTIPLY', m.atributo('clarao'), m.faixa(m.atributo('longe'), max(.02, pl - .12), pl + .04, 1, 0)); p = m.conta('MULTIPLY', m.faixa(m.atributo('ponta'), 1.0 - pt, min(1.0, 1.42 - pt)), 1.0 if pt else 0.0); f = m.conta('MAXIMUM', m.conta('MULTIPLY', s, 1.45), m.conta('MULTIPLY', p, 1.0)); e = m.no('Emission', {'Color': m.mistura(m.conta('MINIMUM', f, 1.0), cor('#ff8a10'), cor('#ffc548' if N < 9 else '#ffdf80')), 'Strength': f}).outputs[0]
        m.liga(m.no('MixShader', {0: m.conta('MINIMUM', m.conta('MAXIMUM', m.conta('MULTIPLY', p, .92), m.conta('MULTIPLY', s, 1.35)), 1.0), 1: sh, 2: e}).outputs[0])
    return o


def m_olho(N):
    q = MARCA[N][2]
    if not q: return m_liso('#0b0a0d')
    m = Material('olho'); r = m.atributo('iris'); a = m.conta('MULTIPLY', m.conta('MULTIPLY', m.faixa(r, .34, .62), m.faixa(r, .86, .97, 1, 0)), m.faixa(m.atributo('baixo'), .22, .62, 1, 0)); p = m.no('BsdfPrincipled', {'Base Color': cor('#0b0a0d'), 'Roughness': .12, 'Coat Weight': .8, 'Coat Roughness': .04, 'Emission Color': m.mistura(r, cor('#ffe9a0'), cor('#ffa51e')) if N < 9 else cor('#fff2c0'), 'Emission Strength': m.conta('MULTIPLY', a, 1.5 * q)}); return m.liga(p.outputs[0])


def monta(N, ps):
    e = TAM[N]; k = lambda n: (np.asarray(ps[n][0]) * e, ps[n][1], ps[n][2])
    objeto('corpo', k('corpo'), pinta_corpo(N)); objeto('rosto', k('rosto'), m_rosto()); objeto('olhos', k('olhos'), m_olho(N)); objeto('focinho', k('focinho'), m_liso('#1a1416', .3, .4)); objeto('lingua', k('lingua'), m_liso('#b4584c', .4, .3)); objeto('brilhos', k('brilhos'), m_luz('#ffffff', 1.0)); g = {}
    for m, mat, osso, grupo in pecas(N) + (cajado(N) if arg('cajado', '1') == '1' else []): g.setdefault(mat, []).append(m)
    for mat, l in g.items():
        for q in l: q[2].setdefault('comp', np.full(len(q[0]), .5, F))
        J = junta([(q[0], q[1], {'comp': np.asarray(q[2]['comp'], F)}) for q in l]); objeto(mat, (np.asarray(J[0]) * e, J[1], J[2]), m_peca(mat, N), liso=mat not in ('luz', 'marfim_ouro'))


if __name__ == '__main__':
    ps = guarda(arg('passo', '0.03')); N = int(arg('forma', '9')); S = arg('saida', '/tmp'); os.makedirs(S, exist_ok=True); W = int(arg('w', '900'))
    for v in arg('vistas', 'frente').split(','):
        limpa(); monta(N, ps); g = {'frente': 0, 'lado': 90, 'costas': 180, 'tres': -24}[v]; estudio_thx(g, (0, .4, 3.4)); fotografa(f'{S}/{v}.png', W, W, (0, .5 if v == 'lado' else 0, 4.05), 9.8, int(arg('am', '20')), float(g), float(arg('cima', '0')))
