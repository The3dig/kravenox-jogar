# As dez formas da Seraphyne para o Reino Quebrado Online. No livro ela foi criada para ser a chave e tomar
# o lugar dos irmãos, e carrega "uma pequena escuridão" que gira inquieta na palma da mão. O fio da evolução
# é ela se soltar dessa ordem: a marca vermelha vai virando violeta e depois branca, e a pequena escuridão
# cresce até virar um eclipse inteiro atrás dela.
#   0 armadura negra, a marca e a escuridão na palma   1 diadema e os cacos de espelho  2 cristais e a barreira
#   3 capa, lua na testa e três lâminas                 4 correntes de luz               5 lua negra atrás da cabeça
#   6 espelhos girando em volta   7 asas de cristal     8 coroa de espinhos e a sombra viva   9 o eclipse
# O desenho acompanha os poderes do MMO (ver thornox_formas.py).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seraphyne import *
from thornox_formas import chama, anel, bolinha, tubo_malha, DET
from lyra_formas import cristal_duplo, anel_por

NOMES = [('Mãos do Vazio', 'nível 20'), ('Espelho do Vazio', 'nível 40'), ('Fronteira', 'renascimento'), ('Seraphyne do Ciclo', '4ª classe'), ('Correntes do Vazio', 'nível 140'), ('Silêncio', 'nível 170'), ('Mil Reflexos', 'nível 200'), ('Asas de Cristal', 'nível 230'), ('Fome do Vazio', 'nível 260'), ('A Última Filha', 'nível 300')]
TAM = [.90, .915, .93, .945, .955, .965, .98, 1.00, 1.02, 1.04]
MARCA = ['#ff1f38', '#ff1f4c', '#f0248c', '#c334ff', '#b040ff', '#b45cff', '#c07cff', '#cf9aff', '#e2c2ff', '#ffffff']      # do vermelho da ordem ao branco dela
leve = lambda a, b: a if DET[0] == 1 else b


def pena(b, p, larg, grossa=.30, ombro=.30, frente=(0, -1, 0), torto=0.0):
    """lâmina de cristal lapidada: quatro faces, larga no ombro e fina nas pontas"""
    b, p, fr = np.array(b, F), np.array(p, F), np.array(frente, F); e = p - b; L = np.linalg.norm(e); e /= L; w = np.cross(e, fr); w /= np.linalg.norm(w); n = np.cross(w, e); c = b + e * L * ombro; o2 = b + e * L * (ombro + .34) + w * larg * torto; vs = [b, c + w * larg, c + n * larg * grossa, c - w * larg, c - n * larg * grossa, o2 + w * larg * .72, o2 + n * larg * grossa * .8, o2 - w * larg * .72, o2 - n * larg * grossa * .8, p + w * larg * torto * 2]
    f = [(0, 1 + (j + 1) % 4, 1 + j) for j in range(4)] + [x for j in range(4) for x in ((1 + j, 1 + (j + 1) % 4, 5 + (j + 1) % 4), (1 + j, 5 + (j + 1) % 4, 5 + j))] + [(9, 5 + j, 5 + (j + 1) % 4) for j in range(4)]; vs = np.array(vs, F); return vs, fora(vs, np.array(f)), {'comp': np.array([0] + [.34] * 4 + [.66] * 4 + [1], F)}


def foice(c, R, a0, a1, larg, u=(1, 0, 0), w=(0, 0, 1), grossa=.30, n=26, dentro=.35):
    """lua ou lâmina curva: fina nas pontas, larga no meio, com aresta. comp = 0 na aresta e 1 no fio"""
    c, u, w = (np.array(q, F) for q in (c, u, w)); n = leve(n, max(7, n // 3)); t = np.linspace(0, 1, n); a = np.radians(a0 + (a1 - a0) * t); r = np.cos(a)[:, None] * u + np.sin(a)[:, None] * w; z = np.cross(u, w); k = larg * np.sin(np.pi * np.clip(t, .004, .996)) ** .8; fo, de = c + r * (R + k * (1 - dentro))[:, None], c + r * (R - k * dentro)[:, None]; m = c + r * (R + k * .22)[:, None]; h = z * (k * grossa)[:, None]; vs = np.concatenate([fo, m + h, de, m - h]); f = [x for i in range(n - 1) for j in range(4) for x in ((j * n + i, (j + 1) % 4 * n + i, (j + 1) % 4 * n + i + 1), (j * n + i, (j + 1) % 4 * n + i + 1, j * n + i + 1))]; return vs, fora(vs, np.array(f)), {'comp': np.concatenate([np.ones(n), np.zeros(n), np.ones(n) * .8, np.zeros(n)]).astype(F)}


def corrente(P, passo=.17, r=.080, fio=.020):
    """elos ao longo de um caminho, um de pé e um deitado"""
    c = curva(P, 16); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]); L = []
    for i, d in enumerate(np.arange(passo / 2, s[-1], passo * leve(1, 1.65))): p = np.array([np.interp(d, s, c[:, j]) for j in range(3)]); q = np.array([np.interp(d + .02, s, c[:, j]) for j in range(3)]); e = q - p; e /= np.linalg.norm(e) + 1e-9; x = np.cross(e, (.2, .1, 1)); x /= np.linalg.norm(x); y = np.cross(e, x); a = math.pi / 4 + (math.pi / 2) * (i % 2); L.append(anel(p, r * leve(1.28, 1.95), fio * leve(1, 1.35), tuple(e), tuple(x * math.cos(a) + y * math.sin(a)), n=leve(22, 6), m=leve(7, 3), comp=.7, ry=r * .74))
    return junta(L)


def caco(c, t, sem, frente=(0, -1, 0), giro=0.0):
    """caco de espelho: polígono torto e fino, com bisel"""
    rs = np.random.RandomState(sem); n = 5 + sem % 2; fr = np.array(frente, F); fr /= np.linalg.norm(fr); x = np.cross(fr, (0, 0, 1)); x /= np.linalg.norm(x); y = np.cross(x, fr); a = np.sort(np.linspace(0, 2 * np.pi, n, endpoint=False) + rs.uniform(-.28, .28, n)) + giro; r = t * rs.uniform(.62, 1.05, n) * (1 + .35 * np.abs(np.sin(a - giro))); an = lambda k, z: np.array(c, F) + (np.cos(a) * r * k)[:, None] * x + (np.sin(a) * r * k)[:, None] * y + fr * z; vs = np.concatenate([an(1, 0), an(.78, .035 * t / .3), an(.78, -.035 * t / .3)]); f = [x_ for j in range(n) for k in (n, 2 * n) for x_ in ((j, (j + 1) % n, k + (j + 1) % n), (j, k + (j + 1) % n, k + j))] + [(k, k + j, k + j + 1) for k in (n, 2 * n) for j in range(1, n - 1)]; alt = (vs[:, 2] - vs[:, 2].min()) / np.ptp(vs[:, 2]); return vs, np.array(f), {'comp': (alt * .75 + .25 * (np.arange(len(vs)) < n)).astype(F)}


def marca(c, t, frente, por, osso):
    """a marca: três espinhos, o do meio maior"""
    c, fr = np.array(c, F), np.array(frente, F); fr /= np.linalg.norm(fr); x = np.cross(fr, (0, 0, 1)); x /= np.linalg.norm(x); y = np.cross(x, fr)
    for dx, y0, dy, k, tb in ((0, -.62, 1.0, .20, 0), (.16, -.34, .52, .13, .30), (-.16, -.34, .52, .13, -.30)): por(chama(c + x * dx * t + y * y0 * t, c + x * (dx + tb) * t + y * dy * t, k * t, .30, n=leve(7, 5), eixo=tuple(fr), gordo=.45), 'marca', osso)


def capa_costas(n=70, m=150, longe=0.0):
    """a capa longa: sai das ombreiras, abre para os lados e termina em pontas"""
    n, m = leve(n, 16), leve(m, 34); q = np.linspace(-1, 1, m); t = np.linspace(0, 1, n)[:, None]; x0 = .86 * q; y0 = .22 + .30 * (1 - np.abs(q) ** 2.2); pt = np.abs(((q + 1) * 4.5) % 1 - .5) * 2; zf = .13 + .30 * pt ** 1.3 + .18 * np.abs(q) ** 3; z = 3.46 - .10 * np.abs(q) + (zf - 3.40) * t; ab = 1 + (1.02 + longe * .30) * t ** .85; dob = np.sin(q * 17 + .6 * np.sin(q * 5)) * .5 + np.sin(q * 29) * .2; P = np.stack([x0 * ab, y0 + (.34 + .55 * longe) * t + .62 * t ** 1.6 * (1 - .55 * np.abs(q) ** 2) + .085 * dob * t - .10 * np.abs(q) ** 3 * t, z * np.ones_like(q)], 2); return P, t


def pecas(N):
    L = []; por = lambda m, mat, osso, grupo='adornos': L.append((m, mat, osso, grupo)); lados = ((-1, 'e'), (1, 'd')); A = lambda *a: np.array(a, F)
    # ---- a marca na testa e no peito, e a joia do cinto
    marca((0, -.845, 5.20), .155 + .004 * N, (0, -1, .42), por, 'cabeca'); marca((0, -.605, 3.08), .20 + .006 * N, (0, -1, .02), por, 'tronco'); por(cristal_duplo((0, -.50, 2.30), .115, .062, 5), 'marca', 'tronco')
    # ---- a pequena escuridão, na palma
    r = .175 + .020 * N; e = ESFERA + (0, 0, r * .55 - .10); por(bolinha(e, r, leve(26, 9), leve(40, 14)), 'vazio', 'mao_d', 'esfera')
    for k in range(3 + (N > 1) + (N > 3)): a = 2.1 * k + .5; d = A(math.cos(a), math.sin(a) * .8, .55 * math.sin(a * 1.7)); d /= np.linalg.norm(d); por(pena(e + d * (r + .05), e + d * (r + .19 + .012 * N) + (0, 0, .06), .034 + .002 * N), 'luz', 'mao_d', 'esfera')
    if N >= 1: por(anel(e, r + .115, .020, (1, 0, 0), (0, .90, .44), n=leve(52, 22), m=leve(7, 4), comp=.9), 'luz_cheia', 'mao_d', 'esfera')
    if N >= 4: por(anel(e, r + .20, .014, (.94, 0, .34), (0, 1, .10), n=leve(56, 22), m=leve(6, 3), comp=.6), 'luz_cheia', 'mao_d', 'esfera')
    if N >= 6: por(anel(e, r + .30, .011, (.90, 0, -.43), (.1, .95, -.2), n=leve(60, 22), m=leve(6, 3), comp=.4), 'luz_cheia', 'mao_d', 'esfera')
    # ---- diadema de prata
    if N >= 1:
        g = np.radians(np.linspace(-172, -8, 41)); pd = np.array([na_touca(q, 61 - 15 * math.exp(-((math.degrees(q) + 90) / 30) ** 2), .135 - .02 * abs(math.cos(q))) for q in g]); por(tubo_malha(pd[::leve(1, 3)], [.022, .034, .040, .034, .022], leve(9, 4)), 'prata', 'cabeca')
        for d, h, k in ((0, .26 + .02 * N, .050), (15, .19, .038), (-15, .19, .038), (30, .13, .030), (-30, .13, .030)): q = math.radians(-90 + d); b = na_touca(q, 61 - 15 * math.exp(-(d / 30) ** 2), .135); por(pena(b - (0, 0, .05), b + (math.cos(q) * .10, math.sin(q) * .06, h), k, .45), 'prata', 'cabeca')
    # ---- cacos de espelho
    if 1 <= N < 6:
        for i in range((5, 5, 6, 6, 7)[N - 1]): a = math.radians((168, 146, 190, 124, 208, 34, 12)[i]); R = 1.72 + .14 * (i % 2); por(caco((R * math.cos(a), .60 + .12 * i % .3, 3.30 + R * math.sin(a) * .95), .23 - .012 * (i % 3) + .012 * N, 20 + i, (-math.cos(a) * .35, -1, .1), i * .7), 'espelho', 'saia')
    # ---- a fronteira: cristais nos ombros e nos braços, e a barreira de placas do lado esquerdo
    if N >= 2:
        for l, s in lados:
            for i, (dx, dy, dz, h) in enumerate(((.10, .16, .30, .62), (.30, .12, .20, .50), (-.12, .20, .26, .42))): b = A((.72 + dx) * l, dy, 3.32 + dz); v = A((.34 + .45 * (i == 1)) * l, .16, 1.0); v /= np.linalg.norm(v); por(pena(b, b + v * h * (1 + .05 * N), .095, .55, .42), 'luz', 'braco_' + s)
            c = A(*(COT_D if l > 0 else COT_E)); v = A(.62 * l, .62, .28); v /= np.linalg.norm(v); por(pena(c + v * .14, c + v * (.52 + .02 * N), .070, .55, .35), 'luz', 'braco_' + s)
    if N in (2, 3, 4, 5):
        for i, (dz, dx) in enumerate(((.0, 0), (.58, .10), (-.58, .10), (.29, .36), (-.29, .36))[:3 if N < 4 else 5]): c = A(-1.72 + dx * .0 - .10 * (i > 2), -.62 + dx * .9, 2.62 + dz); fr = A(-.55, -1, .05); fr /= np.linalg.norm(fr); x = np.cross(fr, A(0, 0, 1)); x /= np.linalg.norm(x); y = np.cross(x, fr); g = np.radians(np.arange(6) * 60 + 30); H = [c + x * math.cos(q) * .29 + y * math.sin(q) * .29 for q in g]; por(anel_por(np.array(H), .020, leve(6, 4)), 'luz_cheia', 'mao_e', 'barreira'); a, b = np.array([c + fr * .012] + H, F), np.array([c - fr * .012] + H, F); por((np.concatenate([a, b]), np.array([(0, 1 + j, 1 + (j + 1) % 6) for j in range(6)] + [(7, 8 + (j + 1) % 6, 8 + j) for j in range(6)]), {'comp': np.array(([.75] + [.12] * 6) * 2, F)}), 'espelho', 'mao_e', 'barreira')
    # ---- a capa, a lua na testa e as três lâminas do ciclo
    if N >= 3:
        P, t = capa_costas(longe=0 if N < 7 else .5 if N < 9 else 1.0); n, m = P.shape[:2]; tt = np.broadcast_to(t, (n, m)).ravel().astype(F); v, f, at = pano(P); por((v, fora(v, f), {'comp': tt}), 'capa', 'pano'); v, f, at = pano(P - (0, .030, 0)); por((v, fora(v, f), {'comp': tt}), 'forro', 'pano'); por(tubo_malha(np.concatenate([P[:, 0], P[-1, 1:-1], P[::-1, -1]])[::leve(1, 2)] - (0, .015, 0), [.024, .024], leve(8, 3)), 'prata', 'pano')
        for l, s in lados: por(cristal_duplo((.66 * l, -.30, 3.46), .13, .070, 40), 'marca', 'tronco')
        c = na_touca(-math.pi / 2, 42, .13); por(foice(c + (0, 0, .10), .26 + .012 * N, 150, 390, .085, (1, 0, 0), (0, .25, .97), .5), 'prata', 'cabeca')
        if N < 7:
            for i, a in enumerate((90, 38, 142)): q = math.radians(a); c = A(math.cos(q) * 1.10, 1.05, 3.55 + math.sin(q) * 1.15); u = A(math.cos(q), .12, math.sin(q)); w = A(-math.sin(q), .05, math.cos(q)); por(foice(c, .78, -58, 62, .24, tuple(u), tuple(w), .22), 'lamina', 'saia', 'asas')
    # ---- correntes de luz, presas à esfera
    if N >= 4:
        d = A(*PUL_D); co = A(*COT_D); por(corrente([e + (0, .02, -r - .02), d + (.13, -.16, .06), d + (.05, .02, -.16), d + (-.13, .14, .02), co + (.16, -.20, .06), co + (.02, .02, -.20), co + (-.14, .10, .05), A(.86, -.16, 3.10)]), 'luz_cheia', 'mao_d' if False else 'braco_d')
        g = np.radians(np.linspace(-150, 170, 9)); por(corrente([no_tronco(q, 2.16 - .30 * (i / 8) + .05 * math.sin(i * 2), .16 + .035 * i) for i, q in enumerate(g)]), 'luz_cheia', 'pano')
        for k, R in enumerate((1.75, 2.12)): por(anel((0, .10, .05 + .03 * k), R, .032 - .010 * k, (1, 0, 0), (0, 1, 0), n=leve(84, 40), m=leve(6, 3), comp=.7 - .3 * k), 'luz_cheia', 'raiz')
        for k in range(8): a = math.radians(k * 45 + 22); u = A(math.cos(a), math.sin(a), 0); por(pena(A(0, .10, .05) + u * 1.80, A(0, .10, .05) + u * 2.40, .070, .3, .3, (0, 0, 1)), 'luz', 'raiz')
    # ---- a lua negra atrás da cabeça
    if 5 <= N < 9: c = A(0, 1.00, 4.95); por(foice(c, 1.52, 128, 412, .34, (1, 0, 0), (0, 0, 1), .16, 48, .55), 'lamina', 'cabeca', 'asas')
    # ---- mil reflexos: cacos girando em volta
    if N >= 6:
        k = {6: 12, 7: 12, 8: 13, 9: 14}[N]
        for i in range(k): a = math.radians(-38 + 256 * i / (k - 1)); z = 1.30 + 1.45 * (.5 + .5 * math.sin(i * 2.4)); R = 2.15 + .30 * math.sin(i * 1.7); por(caco((R * math.cos(a), .10 + R * .80 * math.sin(a), z), .19 + .085 * (i % 3), 50 + i, (math.cos(a) * .7, math.sin(a) * .7 - .8, .15 * math.sin(i)), i * .9), 'espelho', 'saia')
    # ---- asas de cristal: lâminas soltas em leque
    if N >= 7:
        g = {7: 1.0, 8: 1.12, 9: 1.18}[N]; n = {7: 6, 8: 7, 9: 7}[N]
        for l, s in lados:
            b0 = A(.34 * l, .86, 3.18)
            for i in range(n): u = i / (n - 1); a = math.radians(np.interp(u, [0, 1], [76, -28])); d = A(math.cos(a) * l, .16 - .10 * u, math.sin(a)); comp = g * np.interp(u, [0, .25, .6, 1], [2.25, 2.60, 2.15, 1.30]); por(pena(b0 + d * .42, b0 + d * (.42 + comp), .155 * g * (1 - .25 * u), .34, .34, (0, -1, 0), .10 * l), 'luz', 'asa_' + s, 'asas')
            for i in range(n - 2): u = i / (n - 3); a = math.radians(np.interp(u, [0, 1], [64, -14])); d = A(math.cos(a) * l, -.04, math.sin(a)); por(pena(b0 + d * .20 - (0, .10, 0), b0 + d * (.30 + g * np.interp(u, [0, .4, 1], [1.05, 1.20, .75])) - (0, .10, 0), .105 * g, .40, .36, (0, -1, 0), .06 * l), 'lamina', 'asa_' + s, 'asas')
    # ---- coroa de espinhos negros e a sombra viva que sobe do chão
    if N >= 8:
        for d, h, k in ((0, .78, .085), (22, .66, .075), (-22, .66, .075), (46, .60, .070), (-46, .60, .070), (74, .52, .062), (-74, .52, .062)): q = math.radians(-90 + d * 1.35); b = na_touca(q, 40, .02); v = A(math.cos(q) * .42, math.sin(q) * .30 + .10, 1.0); v /= np.linalg.norm(v); por(pena(b, b + v * h, k, .6, .30, tuple(A(math.cos(q), math.sin(q), 0))), 'lamina', 'cabeca')
        for i in range(7): a = math.radians(i * 360 / 7 + 14); u = A(math.cos(a), math.sin(a), 0); w = A(-u[1], u[0], 0) * (1 if i % 2 else -1); b = u * 1.62 + (0, .10, .02); h = 1.05 + .35 * (i % 3) * .5; v, f, at = espinho(b, b + u * .30 + w * .22 + (0, 0, h), .15, tuple(w * .34 + u * .16), leve(14, 5), leve(12, 5)); por((v, f, {'comp': np.clip((v[:, 2] - .02) / h, 0, 1).astype(F)}), 'lamina', 'raiz')
    # ---- o eclipse inteiro
    if N == 9:
        c = A(0, 1.42, 4.35); por(anel(c, 2.42, .150, n=leve(120, 56), m=leve(12, 5), comp=.0), 'vazio', 'tronco', 'asas'); por(anel(c, 2.60, .040, n=leve(120, 56), m=leve(6, 3), comp=1.0), 'branca', 'tronco', 'asas'); por(anel(c, 2.24, .024, n=leve(120, 56), m=leve(6, 3), comp=.8), 'branca', 'tronco', 'asas')
        for i in range(32): a = math.radians(i * 11.25 + 11.25 / 2 * 0 + 90); d = A(math.cos(a), 0, math.sin(a)); h = (.95, .30, .55, .30)[i % 4]; por(pena(c + d * 2.54, c + d * (2.60 + h), (.125, .070, .095, .070)[i % 4], .4, .16), 'branca', 'tronco', 'asas')
    return L


# ------------------------------------------------------------ materiais da foto
def m_peca(tipo, N):
    m = Material(tipo); t = m.atributo('comp'); fr = m.no('LayerWeight', {'Blend': .45}).outputs['Facing']
    if tipo in ('luz', 'luz_cheia', 'branca'):
        a, b, c = ('#1d0650', '#8a2dff', '#ecd6ff') if tipo != 'branca' else ('#7a3cff', '#c9a4ff', '#ffffff'); x = m.mistura(m.faixa(t, .60, 1.0), m.mistura(m.faixa(t, .0, .50), cor(a), cor(b)), cor(c)) if tipo == 'luz' else m.mistura(m.faixa(t, .2, 1.0), cor(b), cor(c)); return m.liga(m.no('BsdfPrincipled', {'Base Color': m.mistura(.55, x, cor('#0a0220')), 'Roughness': .10, 'Coat Weight': .7, 'Coat Roughness': .04, 'Emission Color': m.mistura(m.conta('MULTIPLY', fr, .6), x, cor('#ffffff')), 'Emission Strength': m.faixa(t, 0, .9, .30, .95) if tipo == 'luz' else 1.0 if tipo == 'luz_cheia' else 1.5}).outputs[0])
    if tipo == 'marca': return m.liga(m.no('BsdfPrincipled', {'Base Color': cor(MARCA[N]), 'Roughness': .15, 'Emission Color': cor(MARCA[N]), 'Emission Strength': 1.7}).outputs[0])
    if tipo == 'vazio': return m.liga(m.no('BsdfPrincipled', {'Base Color': cor('#020104'), 'Roughness': .55, 'Specular IOR Level': .15, 'Emission Color': m.mistura(m.faixa(fr, .55, 1.0), cor('#5a12d0'), cor('#d6a4ff')), 'Emission Strength': m.conta('MULTIPLY', m.conta('POWER', fr, 2.4), 1.9)}).outputs[0])
    if tipo == 'espelho': x = m.mistura(m.faixa(m.conta('ADD', t, m.conta('MULTIPLY', m.barulho(2.2, 3, .5, .6), .45)), .30, 1.05), cor('#5a2cc4'), cor('#f6f2ff')); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Metallic': .6, 'Roughness': .10, 'Emission Color': x, 'Emission Strength': .62}).outputs[0])
    if tipo == 'prata': return m.liga(m.no('BsdfPrincipled', {'Base Color': cor('#dfe3f2'), 'Metallic': 1.0, 'Roughness': m.faixa(m.barulho(18, 5, .6), .3, .7, .18, .34), 'Emission Color': cor('#c9ccff'), 'Emission Strength': .06}).outputs[0])
    if tipo == 'lamina': x = m.mistura(m.faixa(t, .35, .80), cor('#0b0713'), cor('#6a24d8')); x = m.mistura(m.faixa(t, .80, 1.0), x, cor('#e2ccff')); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Metallic': .5, 'Roughness': .20, 'Coat Weight': .6, 'Coat Roughness': .06, 'Emission Color': x, 'Emission Strength': m.faixa(t, .45, 1.0, 0, 1.0)}).outputs[0])
    c0, c1, ba = (('#100c18', '#29213c', '#53309c') if N < 7 else ('#120c22', '#33265c', '#7a3cff') if N < 9 else ('#140d2c', '#3e2d7c', '#b48cff')); n = m.barulho(3.5, 6, .6, .3)
    if tipo == 'capa': x = m.mistura(m.faixa(n, .3, .7), cor(c0), cor(c1)); x = m.mistura(m.faixa(m.quina(), .505, .57, 0, .6), x, cor('#6d5fa0')); x = m.mistura(m.faixa(t, .60, 1.05, 0, .8), x, cor(ba))
    else: x = m.mistura(t, cor('#2c1058'), cor('#7438d8' if N < 9 else '#9a68ff')); x = m.mistura(m.faixa(n, .35, .75, 0, .4), x, cor('#160830'))
    ent = {'Base Color': x, 'Roughness': .62, 'Sheen Weight': .5, 'Sheen Tint': cor('#a890ff'), 'Normal': m.relevo(m.barulho(60, 5, .6), .2, .008)}
    if N >= 7: v = m.no('TexVoronoi', {'Vector': m.no('NewGeometry').outputs['Position'], 'Scale': 4.5}).outputs['Distance']; ent.update({'Emission Color': cor('#dcc8ff'), 'Emission Strength': m.conta('MULTIPLY', m.faixa(v, .02, .07, 1, 0), 1.6)})
    return m.liga(m.no('BsdfPrincipled', ent).outputs[0])


def m_parte(n, N, e=1.0):
    """o material de cada parte do corpo em cada forma"""
    q = 0 if N < 3 else 1 if N < 6 else 2 if N < 9 else 3
    if n == 'pele': return m_rosto(FICHA, e, [.15, .2, .3, .4, .45, .5, .6, .7, .85, 1.1][N])
    if n == 'cabelo': return m_fios(pontas=[0, 0, 0, 0, 0, .10, .35, .5, .7, .9][N]) if N < 9 else m_fios('#5a4c8c', '#a79ad6', '#f0eaff', '#33265c', .9, '#a060ff')
    if n == 'malha': return m_malha(*(('#15111d', '#2b2340') if q < 2 else ('#181030', '#36285e')))
    if n == 'armadura': return m_metal(*((('#0f0c15', '#2b243c', '#8a80ac', '#c9cee2'), ('#120c20', '#2f2452', '#9a86d8', '#dfe3f4'), ('#150d2a', '#38286a', '#ab95f0', '#eceffc'), ('#171033', '#43318a', '#c8b8ff', '#ffffff'))[q]), f_fio=.040, acende=(None, ('#9a4dff', .9), ('#b070ff', 1.5), ('#e6d2ff', 2.0))[q])
    return m_saial(barra=('#4a2a86', '#5a2fb0', '#7a3cff', '#b48cff')[q], acende=(0, .12, .35, .6)[q])


# ------------------------------------------------------------ o que o exportador precisa saber (menina_glb.py)
OSSOS = {  # nome: (começo, fim, pai). Os nomes são os do Kravenox; aqui a "cauda" é o cabelo comprido
    'raiz': ((0, 0, 0), (0, 0, .6), None), 'quadril': ((0, .04, 2.10), (0, .03, 2.55), 'raiz'), 'tronco': ((0, .03, 2.55), (0, .04, 3.50), 'quadril'), 'cabeca': ((0, .04, 3.86), (0, .0, 5.80), 'tronco'),
    'braco_e': ((-.60, .03, 3.34), COT_E, 'tronco'), 'mao_e': (COT_E, PUL_E, 'braco_e'), 'braco_d': (OMB, COT_D, 'tronco'), 'mao_d': (COT_D, PUL_D, 'braco_d'),
    'perna_e': ((-.25, .03, 2.06), (-.30, -.03, 1.16), 'quadril'), 'pe_e': ((-.30, -.03, 1.16), (-.32, .07, .20), 'perna_e'), 'perna_d': ((.25, .03, 2.06), (.30, -.03, 1.16), 'quadril'), 'pe_d': ((.30, -.03, 1.16), (.32, .07, .20), 'perna_d'),
    'cauda1': ((0, .80, 4.40), (0, .86, 3.50), 'cabeca'), 'cauda2': ((0, .86, 3.50), (0, .95, 2.70), 'cauda1'), 'cauda3': ((0, .95, 2.70), (0, 1.10, 1.75), 'cauda2'),
    'asa_e': ((-.34, .86, 3.18), (-2.0, 1.1, 4.8), 'tronco'), 'asa_d': ((.34, .86, 3.18), (2.0, 1.1, 4.8), 'tronco'), 'saia': ((0, .05, 1.60), (0, .55, 1.40), 'quadril')}
PARTES = {'pele': dict(cota=1700, uv=1.15, ext=.020, sombra=(.38, .30)), 'cabelo': dict(cota=3700, uv=.44, ext=.045, sombra=(.50, .22)), 'malha': dict(cota=1900, uv=.42, ext=.030, sombra=(.55, .30)), 'armadura': dict(cota=3300, uv=.86, ext=.022, sombra=(.55, .25)), 'saial': dict(cota=700, uv=.62, ext=.030, sombra=(.55, .45))}
PANOS, FACETAS, COTA_PANO, CLARO, ESCALA_ROSTO = ('capa', 'forro'), ('luz', 'espelho', 'lamina', 'branca', 'marca'), 900, {'pele': 1.0, 'cabelo': 1.05, 'malha': 1.5, 'armadura': 1.7, 'saial': 1.5}, .088
no_rosto = lambda p: (p[:, 1] < -.36) & (p[:, 2] > 4.00) & (np.abs(p[:, 0]) < .74)
paleta = lambda N: 'abcd'[0 if N < 3 else 1 if N < 6 else 2 if N < 9 else 3]
su = lambda t, a, b: np.clip((t - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((t - a) / (b - a), 0, 1))
def material(n, N): return m_parte(n, N)


def brilhos(N):
    """quanto a íris e as pontas do cabelo acendem, e em que cor"""
    return [.15, .2, .25, .35, .4, .45, .5, .6, .7, .9][N], [0, 0, 0, 0, 0, .06, .16, .24, .34, .50][N], '#a04cff', '#7a30ff'


def pesos(n, p):
    """quanto cada osso manda em cada ponto da peça"""
    from esqueleto_kravenox import d_tubo
    p = np.asarray(p, F); x, y, z = p.T
    if n == 'pele': c = su(z, 3.72, 4.02); return {'cabeca': c, 'tronco': 1 - c}
    if n == 'cabelo':      # as costas balançam em três partes; a frente acompanha a cabeça e pousa no peito
        fr = 1 - su(y, -.34, .02); a, b, c = su(-z, -4.45, -3.85), su(-z, -3.70, -3.05), su(-z, -2.90, -2.25); t = su(-z, -4.00, -3.25) * .8; return {'cabeca': (1 - a) * (1 - fr) + fr * (1 - t), 'tronco': fr * t, 'cauda1': a * (1 - b) * (1 - fr), 'cauda2': a * b * (1 - c) * (1 - fr), 'cauda3': a * b * c * (1 - fr)}
    if n in ('saial', 'tecido'):      # a saia e a capa: presas em cima, seguem as pernas embaixo
        cima = su(z, 2.30, 2.85); k = su(-z, -2.05, -.35) * (.62 if n == 'saial' else .34) * (1 - cima); l = su(x, -.40, .40); return {'tronco': cima, 'quadril': (1 - cima) * (1 - k), 'perna_e': (1 - cima) * k * (1 - l), 'perna_d': (1 - cima) * k * l}
    # malha e armadura: cada ponto segue o membro mais perto; a chapa é dura, a malha dobra
    J = {'tronco': [(0, .02, 2.60), (0, .0, 3.05), (0, .02, 3.45)], 'braco_e': [(-.66, .03, 3.34), (-.84, .07, 3.04), COT_E], 'mao_e': [COT_E, (-1.12, -.02, 2.38), PUL_E, (-1.19, -.26, 1.66)], 'braco_d': [(.66, .03, 3.34), (.86, .08, 3.04), COT_D], 'mao_d': [COT_D, (1.15, -.26, 2.79), PUL_D, (1.24, -1.10, 2.95)], 'quadril': [(-.14, .04, 2.22), (0, .04, 2.34), (.14, .04, 2.22)], 'perna_e': [(-.25, .03, 1.98), (-.28, -.01, 1.62), (-.30, -.03, 1.20)], 'pe_e': [(-.30, -.03, 1.12), (-.32, .06, .70), (-.32, .0, .16), (-.35, -.60, .06)], 'perna_d': [(.25, .03, 1.98), (.28, -.01, 1.62), (.30, -.03, 1.20)], 'pe_d': [(.30, -.03, 1.12), (.32, .06, .70), (.32, .0, .16), (.35, -.60, .06)]}
    R = {'tronco': [.36, .48, .40], 'quadril': [.40, .42, .40]}; ks = list(J); D = np.stack([d_tubo(p, J[k], R.get(k, [.20, .17, .13, .10][:len(J[k])]))[0] for k in ks], 1); m = D.min(1, keepdims=True); E = np.exp(-np.clip(D - m, 0, 9) / (.055 if n == 'malha' else .030)); fora_ = z > 2.75; E[:, ks.index('quadril')] *= ~fora_; aba = (z < 2.36) & (z > 1.30) & (np.hypot(x, y) > .47) & (np.abs(x) < np.where(z > 1.96, .84, 1.06)) & (n == 'armadura'); E[aba] = 0; E[aba, ks.index('quadril')] = 1; E /= E.sum(1, keepdims=True); return {k: E[:, i].astype(F) for i, k in enumerate(ks)}


def faixas(N):
    """uma régua de cor e uma de brilho para cada material dos adornos"""
    from menina_glb import lin, hexa
    x = np.linspace(0, 1, 256)[:, None]; Lh = lambda h: lin(hexa(h)); g = lambda q: np.stack([np.interp(x[:, 0], [p for p, _ in q], [Lh(c)[i] for _, c in q]) for i in range(3)], 1); lz = g([(0, '#22085e'), (.5, '#7a22f0'), (.62, '#8a34ff'), (1, '#dcb8ff')]); ba = '#4a2a8c' if N < 7 else '#6a34e0' if N < 9 else '#a078ff'; fo = '#6428c4' if N < 9 else '#8a58ff'
    return {'luz': (lz * .14, lz * np.interp(x, [0, .9], [.42, .84])), 'luz_cheia': (Lh('#7a22f0') * .10, (Lh('#8a34ff') * (1 - x) + Lh('#dcb8ff') * x) * .80), 'branca': (Lh('#c9a4ff') * .15, g([(0, '#8a50ff'), (.4, '#d8bcff'), (1, '#ffffff')]) * .92), 'marca': (Lh(MARCA[N]) * .20, x * 0 + Lh(MARCA[N]) * .85), 'vazio': (Lh('#08040f'), x * 0 + Lh('#12062a')), 'espelho': (g([(0, '#5a2cc4'), (1, '#e6dcff')]) * .45, g([(0, '#3a1596'), (1, '#d4c4ff')]) * .55), 'prata': (g([(0, '#7c82a0'), (.6, '#b9bfd8'), (1, '#e8ebf8')]), g([(0, '#0c0c16'), (1, '#26283c')])), 'lamina': (g([(0, '#191226'), (.5, '#2c1850'), (1, '#6a3cc8')]), g([(0, '#05020a'), (.42, '#10042a'), (.8, '#5a1cd0'), (1, '#c8a0ff')]) * .85), 'capa': (g([(0, '#2c2540'), (.6, '#1c1530'), (1, ba)]), x * 0 + Lh('#07040f')), 'forro': (g([(0, '#24104c'), (1, fo)]), g([(0, '#0a0418'), (1, '#2a0e66')]))}


def animacoes():
    S = lambda t, k=1, f=0.0: math.sin(2 * math.pi * (t * k + f)); cab = lambda t, a, k=1, b=0.0: {'cauda1': (b + a * .5 * S(t, k), 0, a * .5 * S(t, k, .2)), 'cauda2': (b * .8 + a * .8 * S(t, k, -.12), 0, a * .6 * S(t, k, .08)), 'cauda3': (b * .6 + a * 1.1 * S(t, k, -.24), 0, a * .7 * S(t, k, -.04))}
    parado = lambda t: ({'tronco': (.9 * S(t), 0, 0), 'cabeca': (-1.0 * S(t, 1, -.08), .8 * S(t, 1, .2), 1.4 * S(t, 1, .1)), 'braco_e': (1.2 * S(t), 2.2 * S(t, 1, -.1), 0), 'mao_e': (-2.4 * S(t, 1, -.15), 0, 0), 'braco_d': (-1.4 * S(t, 1, -.05), 0, 0), 'mao_d': (-3.2 * S(t, 1, -.1), 0, 0), 'asa_e': (0, 5 * S(t, 1, -.05), 6 * S(t)), 'asa_d': (0, -5 * S(t, 1, -.05), -6 * S(t)), 'saia': (0, 0, 18 * S(t)), **cab(t, 2.8)}, .016 * S(t), .12 * S(t, 1, .25))
    def andando(t):      # passo firme e comprido, tronco quase parado
        d = lambda f: max(0.0, S(t, 1, f)) ** 1.4; return ({'perna_e': (-27 * S(t) - 3, 0, 0), 'perna_d': (27 * S(t) - 3, 0, 0), 'pe_e': (38 * d(.30) + 3, 0, 0), 'pe_d': (38 * d(.80) + 3, 0, 0), 'braco_e': (20 * S(t), 4, 0), 'mao_e': (-12 + 8 * S(t, 1, -.1), 0, 0), 'braco_d': (-6 * S(t), 0, 0), 'mao_d': (3 * S(t, 2), 0, 0), 'quadril': (3, 2.0 * S(t), 6 * S(t)), 'tronco': (3, -2 * S(t), -9 * S(t)), 'cabeca': (-4, 0, 3 * S(t)), 'asa_e': (0, 4 * S(t, 2), 7 * S(t, 2)), 'asa_d': (0, -4 * S(t, 2), -7 * S(t, 2)), 'saia': (3 * S(t, 2), 0, 8 * S(t)), **cab(t, 3.6, 2, 9)}, .055 * abs(S(t, 1, .25)) - .04, .06 * S(t, 2))
    def golpe(t):      # recolhe a escuridão junto ao peito, avança e a lança com a palma aberta
        k = [(0, 0), (.28, 1), (.38, 1), (.52, 2), (.64, 2), (1, 0)]
        def v(a, b, c): q = (a, b, c); i = next(i for i in range(len(k) - 1) if t <= k[i + 1][0] + 1e-6); u = (t - k[i][0]) / (k[i + 1][0] - k[i][0]); u = u * u * (3 - 2 * u); return q[k[i][1]] * (1 - u) + q[k[i + 1][1]] * u
        return ({'braco_d': (v(0, 26, -58), v(0, 6, -4), v(0, 14, -20)), 'mao_d': (v(0, -40, 44), 0, 0), 'braco_e': (v(0, -14, 34), v(0, 10, 40), 0), 'mao_e': (v(0, -34, -18), 0, 0), 'quadril': (v(0, -4, 9), 0, v(0, 14, -18)), 'tronco': (v(0, -8, 12), 0, v(0, 16, -22)), 'cabeca': (v(0, 6, -10), 0, v(0, -24, 32)), 'perna_e': (v(0, 6, 22), 0, 0), 'pe_e': (v(0, 4, 8), 0, 0), 'perna_d': (v(0, -8, -30), 0, 0), 'pe_d': (v(0, 14, 24), 0, 0), 'asa_e': (0, v(0, 16, -12), v(0, 14, -18)), 'asa_d': (0, v(0, -16, 12), v(0, -14, 18)), 'saia': (0, 0, v(0, 38, -52)), 'cauda1': (v(0, -5, 14), 0, v(0, -9, 10)), 'cauda2': (v(0, -7, 17), 0, v(0, -10, 12)), 'cauda3': (v(0, -9, 21), 0, v(0, -11, 15))}, v(0, .02, -.12), v(0, .5, .1))
    return [('parado', 72, 6, parado), ('andando', 30, 3, andando), ('atacando', 27, 1, golpe)]


def monta(N, ps):
    e = TAM[N]; g = {}
    for n in ps: o = objeto(n, ps[n], m_parte(n, N, e)); o.scale = (e, e, e)
    for m, mat, osso, grupo in pecas(N): g.setdefault(mat, []).append(m)
    for mat, l in g.items(): J = junta([(q[0], fora(q[0], q[1]), {'comp': np.asarray(q[2]['comp'], F)}) for q in l]); o = objeto(mat, J, m_peca(mat, N), liso=mat not in ('luz', 'espelho', 'lamina', 'branca', 'marca')); o.scale = (e, e, e)


if __name__ == '__main__':
    ps = guarda(arg('passo', '0.024')); N = int(arg('forma', '9')); S = arg('saida', '/tmp'); os.makedirs(S, exist_ok=True); W = int(arg('w', '900'))
    for v in arg('vistas', 'frente').split(','):
        limpa(); monta(N, ps); g = {'frente': 0, 'lado': 90, 'costas': 180, 'tres': -17}[v]; estudio_sera(g, (0, .4, 3.4)); fotografa(f'{S}/{v}.png', W, W, (0, .5 if v == 'lado' else 0, 4.60 if v == 'tres' else 4.95), 11.2 if v == 'tres' else 11.88, int(arg('am', '20')), float(g), float(arg('cima', '0')))
