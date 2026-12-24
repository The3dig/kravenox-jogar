# As dez formas da Erya para o Reino Quebrado Online. O livro diz que ela é "aquilo que você criou": a quinta
# marca, a escolha. O fio da evolução é o livro dela e as portas: primeiro fechados, depois abertos, até a
# árvore que ninguém plantou, com as quatro marcas (luz, sombra, memória e Vazio) e a quinta no centro.
#   0 o vestido, o livro fechado e a marca na mão   1 o livro abre, tiara e fios de ouro   2 as quatro marcas em volta dela
#   3 manto e os primeiros ramos                    4 páginas soltas e caminhos no chão    5 a porta aberta atrás dela
#   6 portas girando em volta   7 asas de páginas   8 coroa, asas maiores e a página em branco   9 a árvore das portas
# O desenho acompanha os poderes do MMO (ver thornox_formas.py).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from erya import *
from thornox_formas import bolinha, tubo_malha, DET
from lyra_formas import anel, chama, cristal_duplo, anel_por, fita

NOMES = [('Quinta Marca', 'nível 20'), ('Escolha Livre', 'nível 40'), ('E se Fosse Você?', 'renascimento'), ('Erya Renascida', '4ª classe'), ('Consequência', 'nível 140'), ('Outro Caminho', 'nível 170'), ('Mil Possibilidades', 'nível 200'), ('Asas do Talvez', 'nível 230'), ('Página em Branco', 'nível 260'), ('A Escolha que Faltava', 'nível 300')]
TAM = [.80, .815, .83, .845, .855, .865, .88, .90, .92, .94]
leve = lambda a, b: a if DET[0] == 1 else b
A = lambda *a: np.array(a, F)
QUATRO = ['m_luz', 'm_memoria', 'm_vazio', 'm_sombra']      # as marcas dos irmãos: Thornox, Lyra, Seraphyne e Kravenox


def no_vestido(g, z, off=.05):
    a = math.radians(g); return np.array((math.cos(a) * (float(rvx(z)) * (1.05 if z < 1.7 else 1) + off), math.sin(a) * (float(rvy(z)) * (1.05 if z < 1.7 else 1) + off) + .03, z), F)


def losango(c, u, w, a, b, e=.35):
    """pedra de oito faces deitada no plano u-w. comp: 0 nas pontas de baixo, 1 no meio"""
    c, u, w = (np.array(q, F) for q in (c, u, w)); u /= np.linalg.norm(u); w = w - u * (w @ u); w /= np.linalg.norm(w); n = np.cross(u, w); k = min(a, b) * e; v = np.array([c + u * a, c + w * b, c - u * a, c - w * b, c + n * k, c - n * k], F); f = np.array([x for j in range(4) for x in ((4, j, (j + 1) % 4), (5, (j + 1) % 4, j))]); return v, fora(v, f), {'comp': np.array([.55, .75, .55, .35, 1, 1], F)}


def quinta(c, t, por, osso, grupo='adornos', u=(1, 0, 0), w=(0, 0, 1), cores=None, meio='luz_cheia'):
    """a quinta marca: quatro pedras em cruz e, no centro delas, a dela"""
    c, u, w = (np.array(q, F) for q in (c, u, w)); por(losango(c, u, w, t * .52, t * .68, .55), meio, osso, grupo)
    for i, d in enumerate((w, u, -w, -u)): por(losango(c + d * t * 1.18, u, w, t * .36, t * .42, .55), cores[i] if cores else 'luz_cheia', osso, grupo)


def placa_caixa(c, u, w, n, a, b, e, comp=.6):
    """caixa fina: a, b e e são as meias medidas"""
    c, u, w, n = (np.array(q, F) for q in (c, u, w, n)); v = np.array([c + u * a * x + w * b * y + n * e * z for z in (-1, 1) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))], F); f = np.array([(0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7)] + [x for j in range(4) for x in ((j, (j + 1) % 4, 4 + (j + 1) % 4), (j, 4 + (j + 1) % 4, 4 + j))]); return v, fora(v, f), {'comp': np.full(8, comp, F)}


def folha(c, u, w, a, b, dobra=.18, grossa=.012, torce=0.0, pe=1.0):
    """folha de papel levemente curva. comp cresce do pé para o alto"""
    c, u, w = (np.array(q, F) for q in (c, u, w)); u /= np.linalg.norm(u); w = w - u * (w @ u); w /= np.linalg.norm(w); n = np.cross(u, w); k, m = leve(7, 3), leve(7, 2); x, y = np.linspace(-1, 1, k), np.linspace(-1, 1, m); G = np.array([[c + u * a * i * (pe + (1 - pe) * min(1, (j + 1) * .8)) + w * b * j + n * (dobra * a * (i * i - .5) + torce * a * i * j) for i in x] for j in y], F); cm = np.array([[.5 + .5 * j for i in x] for j in y], F); V = np.concatenate([(G + n * grossa).reshape(-1, 3), (G - n * grossa).reshape(-1, 3)]); q = k * m; f = []
    for j in range(m - 1):
        for i in range(k - 1): p = j * k + i; f += [(p, p + 1, p + k + 1), (p, p + k + 1, p + k), (q + p, q + p + k + 1, q + p + 1), (q + p, q + p + k, q + p + k + 1)]
    bo = [j for j in range(k)] + [(j + 1) * k - 1 for j in range(1, m)] + [(m - 1) * k + i for i in range(k - 2, -1, -1)] + [j * k for j in range(m - 2, 0, -1)]
    for i in range(len(bo)): p, r = bo[i], bo[(i + 1) % len(bo)]; f += [(p, q + p, q + r), (p, q + r, r)]
    return V, np.array(f), {'comp': np.concatenate([cm.ravel(), cm.ravel()])}


def livro_fechado(c, u, w, n, por, osso, grupo):
    """couro escuro, cantos de metal e a quinta marca na capa"""
    a, b, e = .30, .40, .085
    por(placa_caixa(c, u, w, n, a - .025, b - .03, e - .02), 'papel', osso, grupo)
    for s in (-1, 1): por(placa_caixa(c + n * s * e, u, w, n, a, b, .020, .5), 'couro', osso, grupo)
    por(placa_caixa(c - u * (a - .005), n, w, u, e + .02, b, .022, .3), 'couro', osso, grupo)
    for x in (-1, 1):
        for y in (-1, 1): por(placa_caixa(c + n * (e + .018) + u * x * (a - .055) + w * y * (b - .055), u, w, n, .058, .058, .010, .8), 'ouro', osso, grupo)
    quinta(c + n * (e + .035), .115, por, osso, grupo, u, w)


def livro_aberto(c, u, w, n, por, osso, grupo, N):
    """o livro aberto para quem olha: duas capas, o miolo curvo e as frases que aparecem sozinhas"""
    k = 1 + .018 * (N - 1); a, b = .33 * k, .41 * k; ab = math.radians(20)
    for s in (-1, 1):
        us = u * math.cos(ab) * s + n * math.sin(ab); ns = np.cross(us, w) * (1 if np.cross(us, w) @ n > 0 else -1); m = c + us * a
        por(placa_caixa(m - ns * .035, us, w, ns, a, b, .018, .5), 'couro', osso, grupo)
        q, t = leve(9, 4), np.linspace(0, 1, leve(9, 4)); H = .020 + .075 * np.sin(np.pi * np.clip(t * .86 + .06, 0, 1)) ** .7; G = np.array([[c + us * (a * 1.90 * t[i] + .012) + w * (b - .035) * y + ns * H[i] for i in range(q)] for y in (-1, 1)], F); B = np.array([[c + us * (a * 1.90 * t[i] + .012) + w * (b - .035) * y - ns * .014 for i in range(q)] for y in (-1, 1)], F); P = np.concatenate([G, B[::-1]]); v, f, at = pano(P, fecha=False); P2 = np.concatenate([P, P[:1]]); v, f, at = pano(P2); por((v, fora(v, f), {'comp': np.concatenate([np.full(2 * q, .75 if N < 8 else 1), np.full(2 * q, .2), np.full(q, .75)]).astype(F)}), 'papel' if N < 8 else 'branca', osso, grupo)
        if N < 8:      # as linhas escritas com luz; na página em branco elas somem
            for i in range(leve(6, 4)): y = b * (.62 - i * leve(.25, .40)); l = (.62, .74, .50, .70, .66, .38)[i] * a; por(placa_caixa(c + us * (a * .28 + l) + w * y + ns * (.105 if leve(1, 0) else .110), us, w, ns, l, .013 * leve(1, 1.6), .006, .7), 'luz_cheia', osso, grupo)
        for y in (-1, 1): por(placa_caixa(c + us * (a * 1.96) - ns * .030 + w * y * (b - .045), us, w, ns, .05, .05, .030, .8), 'ouro', osso, grupo)
    if N >= 8:      # a luz da página em branco sobe
        for i, x in enumerate((-.42, -.16, .16, .42)): por(chama(c + u * x + n * .12, c + u * x * 1.7 + n * (.40 + .16 * (i % 3 > 0)) + (0, 0, .34 + .16 * (i % 3 > 0)), .040, .30, n=leve(7, 4), eixo=tuple(n)), 'branca', osso, grupo)


def porta(c, u, larg, alt, por, osso, grupo, aberta=0.0, luz_=True, fio=.030, tras=(0, 1, 0), fresta=0):
    """porta de arco em ponta: batente, moldura e a luz do outro lado. aberta = graus das duas folhas"""
    c, u = np.array(c, F), np.array(u, F); u /= np.linalg.norm(u); w = A(0, 0, 1); n = np.cross(u, w); n *= np.sign(n @ np.array(tras, F)) or 1; h0 = alt * .60; k = leve(12, 4); arco = lambda f, g: [c - u * larg * f + w * z for z in np.linspace(0, h0, leve(5, 2))] + [c + u * larg * f * (-math.cos(t) ** .9) + w * (h0 + (alt - h0) * g * math.sin(t) ** .9) for t in np.linspace(0, math.pi / 2, k)[1:]]
    def todo(f, g): e = arco(f, g); return np.array(e + [p - 2 * u * ((p - c) @ u) for p in e[::-1][1:]], F)
    P = todo(1, 1); por(tubo_malha(P, [fio * 2.1] * 3, leve(8, 4)), 'madeira', osso, grupo); por(tubo_malha(todo(.90, .955) - n * fio, [fio * .62] * 3, leve(7, 3)), 'luz_cheia', osso, grupo)
    if luz_: Q = todo(.86, .93) + n * fio * .6; m = Q.mean(0); v = np.concatenate([Q, Q + n * .012, [m, m + n * .012]]); q = len(Q); f = [x for i in range(q) for x in ((i, (i + 1) % q, 2 * q), (q + (i + 1) % q, q + i, 2 * q + 1))]; por((v, np.array(f), {'comp': np.clip((v[:, 2] - c[2]) / alt, 0, 1).astype(F)}), 'portal', osso, grupo)
    if aberta:      # as folhas abertas para trás
        for s in (-1, 1): g = math.radians(aberta); us = -s * u * math.cos(g) + n * math.sin(g); b = c + u * s * larg * .92; por(folha_de_porta(b, us, w, larg * .90, h0, alt), 'madeira', osso, grupo); [por(placa_caixa(b + us * larg * .45 + w * h0 * y, us, w, np.cross(us, w), larg * .455, alt * .011, .036 * alt / 6, .8), 'ouro', osso, grupo) for y in (.14, .52, .92)]; por(tubo_malha(friso(b, us, w, larg * .90, h0, alt), [.040] * 3, leve(7, 4)), 'ouro', osso, grupo); por(losango(b + us * larg * .45 + w * h0 * .72, us, w, larg * .13, alt * .045, .4), 'luz_cheia', osso, grupo)
    if fresta:      # porta pequena: uma folha só, entreaberta para quem olha
        g = math.radians(112 if fresta > 0 else 142); us = -fresta * u * math.cos(g) - n * math.sin(g); b = c + u * fresta * larg * .94; por(folha_de_porta(b, us, w, larg * 1.66, alt * .66, alt * .94), 'madeira', osso, grupo); [por(placa_caixa(b + us * larg * .83 + w * alt * y, us, w, np.cross(us, w), larg * .80, alt * .016, .016, .8), 'ouro', osso, grupo) for y in (.16, .52)]; por(tubo_malha(friso(b, us, w, larg * 1.66, alt * .66, alt * .94), [.013] * 3, leve(6, 3)), 'ouro', osso, grupo)
    por(cristal_duplo(c + w * (alt + fio * 2), alt * .055, alt * .020, 9), 'luz_cheia', osso, grupo)


def friso(b, u, w, larg, h0, alt):
    """o contorno da folha: sobe pela beirada livre e desce pela curva"""
    return np.array([b + u * larg * .985 + w * alt * .01, b + u * larg * .985 + w * (alt * .5)] + [b + u * larg * (.985 - .97 * math.sin(t)) + w * (h0 + (alt * .975 - h0) * math.cos(t) ** .9) for t in np.linspace(0, math.pi / 2, leve(10, 4))], F)


def folha_de_porta(b, u, w, larg, h0, alt):
    """uma folha: reta embaixo e meia ponta em cima"""
    n = np.cross(u, w); k = leve(8, 3); p = [b, b + u * larg, b + u * larg + w * (alt * .985)] + [b + u * larg * (1 - math.sin(t)) + w * (h0 + (alt * .985 - h0) * math.cos(t) ** .9) for t in np.linspace(0, math.pi / 2, k)[1:]]; p = np.array(p, F); q = len(p); m = p.mean(0); v = np.concatenate([p - n * .028 * alt / 6, p + n * .028 * alt / 6, [m - n * .028 * alt / 6, m + n * .028 * alt / 6]]); f = [x for i in range(q) for x in ((i, (i + 1) % q, 2 * q), (q + (i + 1) % q, q + i, 2 * q + 1), (i, q + i, q + (i + 1) % q), (i, q + (i + 1) % q, (i + 1) % q))]; return v, np.array(f), {'comp': np.clip((v[:, 2] - b[2]) / alt, 0, 1).astype(F)}


def ramo(p, raios, sem, folhas, tam, por, osso, grupo, eixo=(0, -1, 0)):
    """ramo escuro com folhas de luz"""
    por(raiz(p, raios, sem, 4, .18, 3.0, .12, leve(8, 1), leve(12, 4)), 'raiz', osso, grupo); c = curva(p, 12); rs = np.random.RandomState(sem)
    for i in range(folhas): k = int(np.interp(i, [0, max(1, folhas - 1)], [len(c) * .34, len(c) - 2])); d = c[min(k + 1, len(c) - 1)] - c[k - 1]; d /= np.linalg.norm(d); n = np.cross(d, np.array(eixo, F)); n /= np.linalg.norm(n) + 1e-9; s = 1 if i % 2 else -1; v = d * .55 + n * s * .85; v /= np.linalg.norm(v); t = tam * rs.uniform(.8, 1.15); por(chama(c[k], c[k] + v * t, t * .26, .34, tuple(n * s * .05), n=leve(6, 4), gordo=.42), 'luz', osso, grupo)
    return c


def pecas(N):
    L = []; por = lambda m, mat, osso, grupo='adornos': L.append((m, mat, osso, grupo)); lados = ((-1, 'e'), (1, 'd'))
    # ---- a marca no peito, a faixa da cintura e o fio da gola
    quinta((0, -.515, 2.50), .105 + .004 * N, por, 'tronco', w=(0, .06, 1)); por(anel((0, .03, 1.985), .535, .040, (1, 0, 0), (0, 1, 0), n=64, m=8, comp=.8, ry=.460), 'ouro' if N else 'fio', 'tronco'); por(anel((0, .03, 3.055), .285, .024, (1, 0, 0), (0, 1, 0), n=40, m=6, comp=.8, ry=.27), 'ouro' if N else 'fio', 'tronco')
    for x, z1 in ((-.075, 1.20), (.075, 1.36)): por(fita(np.array([no_vestido(-90 + x * 60, z, .045) + A(x * (1.95 - z) * .6, 0, 0) for z in np.linspace(1.97, z1, 9)]), [A(0, -1, .1)] * 9, .060, .016), 'ouro' if N else 'fio', 'pano')      # as pontas da faixa
    if N >= 1: P, z, a = grade_vestido(); li = int(np.argmin(np.abs(z - .33))); por(anel_por((P[li] * (1.012, 1.012, 1))[::leve(2, 9)], .022, leve(6, 3)), 'ouro', 'pano')      # bordado da barra
    if N >= 1:
        for i in range(leve(12, 8)): g = -90 + i * 360 / leve(12, 8); p = no_vestido(g, .60, .035); r_ = math.radians(g); por(losango(p, (-math.sin(r_), math.cos(r_), 0), (0, 0, 1), .045, .085, .5), 'luz_cheia', 'pano')
    # ---- a marca na mão e o livro
    t = .175 + .011 * N; m0 = MARCA + (0, 0, .03 * N); quinta(m0, t, por, 'mao_d', 'marca', cores=QUATRO if N == 9 else None, meio='branca' if N >= 8 else 'luz_cheia')
    if N >= 1: por(anel(m0, t * 2.05, .018, (1, 0, 0), (0, .12, .99), n=52, m=6, comp=.85), 'ouro', 'mao_d', 'marca')
    if N >= 4: por(anel(m0, t * 2.55, .013, (.94, .34, 0), (0, .1, 1), n=52, m=5, comp=.7), 'luz_cheia', 'mao_d', 'marca')
    if N >= 6: por(anel(m0, t * 2.95, .011, (.80, -.60, 0), (0, .25, .97), n=52, m=5, comp=.5), 'luz_cheia', 'mao_d', 'marca')
    u, w = A(math.cos(math.radians(16)), math.sin(math.radians(-16)), 0), A(-.03, .50, .86); w /= np.linalg.norm(w); n = np.cross(u, w); n *= -np.sign(n[1]); n /= np.linalg.norm(n)
    if N == 0: livro_fechado(LIVRO + (0, .02, -.02), u, w, n, por, 'mao_e', 'livro')
    else: livro_aberto(LIVRO + (0, -.02, .06), u, w, n, por, 'mao_e', 'livro', N)
    # ---- tiara fina com a marca de lado
    if N >= 1:
        g = np.radians(np.linspace(-176, -4, 31)); pd = np.array([na_touca(q, 40 + 14 * abs(math.cos(q)), .105) for q in g]); por(tubo_malha(pd[::leve(1, 3)], [.018, .028, .032, .028, .018], leve(8, 4)), 'ouro', 'cabeca')
        for l, s in lados: q = math.radians(-90 + 62 * l); c = na_touca(q, 52, .15); o = A(math.cos(q), math.sin(q), .35); o /= np.linalg.norm(o); x = np.cross(o, (0, 0, 1)); x /= np.linalg.norm(x); quinta(c, .115 + .006 * N, por, 'cabeca', u=x, w=np.cross(x, o))
    # ---- as quatro marcas em volta dela: a quinta é ela
    if N >= 2:
        c, R = A(0, .98, 4.12), 1.56 + .02 * N; cor4 = QUATRO if N == 9 else ['luz_cheia'] * 4
        if N < 9:
            por(anel(c, R, .034, comp=.8, n=84), 'ouro', 'tronco', 'asas'); por(anel(c, R + .13, .013, comp=.9, n=84), 'luz_cheia', 'tronco', 'asas')
            for i, g in enumerate((90, 0, 180, 270)): q = math.radians(g); d = A(math.cos(q), 0, math.sin(q)); e = A(-math.sin(q), 0, math.cos(q)); por(losango(c + d * (R + .05), e, d, .155, .30, .4), 'luz_cheia', 'tronco', 'asas')
            for g in (30, 60, 120, 150, 210, 240, 300, 330): q = math.radians(g); d = A(math.cos(q), 0, math.sin(q)); por(losango(c + d * (R + .06), (-math.sin(q), 0, math.cos(q)), d, .035, .13, .5), 'ouro', 'tronco', 'asas')
        for l, s in lados:      # o golpe volta para quem bateu: lascas nos ombros
            for i, (dx, dy, dz, h) in enumerate(((.10, .10, .10, .46), (.22, .02, -.02, .36), (-.02, .14, .12, .32))): b = A((.56 + dx) * l, dy, 2.78 + dz); v = A((.45 + .5 * (i == 1)) * l, .12, 1.0 - .3 * (i == 1)); v /= np.linalg.norm(v); por(cristal(b, b + v * h * (1 + .05 * (N - 2)), .075, 5, 50 + i, .6, .7), 'luz', 'braco_' + s)
    # ---- manto com capuz caído e os ramos da árvore que ninguém plantou
    if N >= 3:
        cd = 0 if N < 7 else .55 if N == 7 else .80 if N == 8 else 1.05; pn, Q = camada(1.92, .24, -48, 228, .095, cd); por(pn, 'manto', 'pano')
        for j in (0, -1): b = Q[:, j]; o = b * (1, 1, 0); o /= np.linalg.norm(o, axis=1, keepdims=True); por(tubo_malha((b + o * .012)[::leve(1, 3)], [.024, .028, .032], leve(10, 4)), 'ouro', 'pano')
        por(tubo_malha((Q[-1] + (0, 0, .01))[::leve(1, 3)], [.030, .030], leve(10, 3)), 'ouro', 'pano')
        k, m = 14, leve(72, 26); a = np.linspace(0, 2 * np.pi, m, endpoint=False); tt = np.linspace(0, 1, k); C = np.array([[(math.cos(q) * x * (1 + .02 * i / 13 * math.sin(q * 9)), math.sin(q) * y * (1 + .02 * i / 13 * math.sin(q * 9)) + .03, z - .12 * i / 13 * max(0, -math.sin(q)) ** 6) for q in a] for i, (x, y, z) in enumerate(zip(np.interp(tt, [0, .4, 1], [.30, .68, .92]), np.interp(tt, [0, .4, 1], [.28, .48, .66]), np.interp(tt, [0, .4, 1], [3.06, 2.94, 2.42])))], F); C = C[::leve(1, 3)]; por(pano(np.concatenate([C, C[::-1] * (.96, .96, 1) + (0, 0, -.02)]), fecha=True), 'manto', 'tronco'); por(anel_por(C[-1], .024, leve(6, 4)), 'ouro', 'tronco')
        for i, (g, gi, z1, r) in enumerate(((-128, 40, 1.30, .060), (-50, -34, 1.05, .055), (18, 36, 1.40, .060), (160, -36, 1.20, .055))): q = [no_vestido(g - gi * .25, .10, .40) * (1, 1, .35), no_vestido(g, .20, .15)] + [no_vestido(g + gi * t_, .20 + (z1 - .20) * t_, .16) for t_ in (.33, .66, 1)]; ramo(q, [r * .9, r, r * .8, r * .55, .010], 20 + i, 5 if N < 8 else 7, .24 + .01 * N, por, 'pano', 'adornos', eixo=(math.cos(math.radians(g)), math.sin(math.radians(g)), 0))
    # ---- páginas que se soltam do livro e sobem em espiral
    if N >= 4:
        for i, (g, R, z) in enumerate(((203, 1.66, 2.95), (180, 1.84, 3.50), (161, 1.94, 4.10), (24, 1.86, 3.95), (141, 2.02, 4.75), (44, 1.98, 4.62), (118, 2.06, 5.35), (66, 2.06, 5.22))[:{4: 8, 5: 7, 6: 5, 7: 4, 8: 4, 9: 4}[N]]): a = math.radians(g); c = A(R * math.cos(a), .10 + R * .55 * math.sin(a), z); g = .45 * math.sin(i * 2.3 + 1); x, y = A(1, .25 * math.cos(a), 0), A(.1 * math.sin(i), -.25, 1); por(folha(c, x * math.cos(g) + y * math.sin(g), y * math.cos(g) - x * math.sin(g), .20, .27, .45, .010, .25 * math.sin(i)), 'papel', 'saia')
        for i in range(5):      # os caminhos que se dividem no chão
            a = math.radians(-90 + 72 * i + 36); d, e = A(math.cos(a), math.sin(a), 0), A(-math.sin(a), math.cos(a), 0); z_ = A(0, 0, .035); g = .10 * (1 if i % 2 else -1); q1 = d * 1.95 + e * g + z_
            for s in (-1, 1): p = curva([d * 1.30 + z_, d * 1.62 + e * g * 1.6 + z_, q1, q1 + d * .34 + e * s * .16, q1 + d * .62 + e * s * .46, q1 + d * .98 + e * s * .56], leve(8, 1)); por(tubo_malha(p, [.012, .028, .026, .012], leve(7, 3)), 'luz_cheia', 'raiz'); por(losango(p[-1] + d * .10, d, e, .11, .065, .5), 'luz_cheia', 'raiz')
    # ---- a porta aberta atrás dela
    if N in (5, 6): porta((0, 1.62, .02), (1, 0, 0), 1.62, 6.55, por, 'raiz', 'asas', aberta=140, luz_=False, fio=.052)
    # ---- portas pequenas que giram em volta: cada uma é um "e se"
    if N >= 6:
        for i, g in enumerate((-8, 188, 30, 150, 66, 114)[:{6: 6, 7: 4, 8: 6, 9: 4}[N]]): a = math.radians(g); R = 2.42 + .10 * (i % 4 > 1); c = A(R * math.cos(a), .10 + R * .92 * math.sin(a), (.30, .95, 1.75)[i // 2] + .22 * (i % 2)); x = A(-math.sin(a) * .55 - .45 * (1 if math.cos(a) > 0 else -1) * 0 + .75, -.35 * math.cos(a), 0); porta(c, x, .27, 1.12, por, 'saia', 'adornos', tras=(-math.cos(a) * .2, 1, 0), fio=.024, fresta=1 if g < 90 else -1)
    # ---- asas feitas de páginas
    if N >= 7:
        k = {7: 1.10, 8: 1.24, 9: 1.18}[N]
        for l, s in lados:
            f = lambda x, y, z: A(x * l, y, z); b0 = f(.34, .92, 2.40); O = [b0, b0 + f(.80, .20, .62) * k, b0 + f(1.62, .30, 1.36) * k, b0 + f(2.10, .34, 1.98) * k]; por(raiz(O, [.085, .080, .060, .025], 7, 5, .2, 3.5, .14, leve(12, 2), leve(12, 4)), 'raiz', 'asa_' + s, 'asas'); c = curva(O, 12)
            baixa = 0 if N < 9 else 22
            for fil, (qt, r0, r1, la, al) in enumerate(((9, 96, -36, .175, .66), (8, 90, -42, .155, .46), (6, 82, -46, .130, .30))):      # de fora para dentro: folhas grandes, médias e pequenas
                for i in range(qt): v = i / (qt - 1); p = c[int(np.interp(v, [0, 1], [len(c) - 1, len(c) * .18]))] + (0, -.075 * fil + .030 * i, 0); a = math.radians(np.interp(v, [0, 1], [r0, r1]) - baixa); d = f(math.cos(a), .10, math.sin(a)); e = f(-math.sin(a), 0, math.cos(a)); al_ = al * k * (1 + .26 * math.sin(math.pi * min(1, v * 1.25 + .10))); por(folha(p + d * al_ * .94, e, d, la * k, al_, .30, .010, 0, .62), 'papel_luz', 'asa_' + s, 'asas')
    # ---- a coroa: quatro folhas e a quinta, mais alta, no centro
    if N >= 8:
        for d, h, k_ in ((0, .78, .115), (24, .50, .085), (-24, .50, .085), (48, .36, .070), (-48, .36, .070)): q = math.radians(-90 + d); b = na_touca(q, 34, .06); por(chama(b, b + A(math.cos(q) * .20, math.sin(q) * .10, 1) * h, k_, .42, n=leve(8, 5), eixo=(math.cos(q), math.sin(q), 0), gordo=.40), 'ouro' if d else 'branca', 'cabeca')
    # ---- a árvore que ninguém plantou, com uma porta em cada galho
    if N == 9:
        b = A(0, 1.75, .0); por(raiz([b, b + (.06, .02, 1.6), b + (-.05, .0, 3.2), b + (.03, .0, 4.7), b + (0, 0, 5.9)], [.46, .30, .26, .24, .12], 61, 6, .24, 3.0, .16, leve(14, 3), leve(20, 7), .1), 'raiz', 'raiz', 'asas')
        for i in range(6): a = math.radians(60 * i + 20); d = A(math.cos(a), math.sin(a) * .7, 0); por(raiz([b + (0, 0, .95), b + d * .55 + (0, 0, .36), b + d * 1.15 + (0, 0, .10), b + d * 1.75 + (0, 0, .0)], [.20, .16, .10, .015], 70 + i, 4, .2, 3, .14, leve(8, 2), leve(12, 4)), 'raiz', 'raiz', 'asas')
        for i, (a, R, h, cai) in enumerate(((172, 3.10, 4.35, .10), (150, 3.05, 4.9, .16), (126, 2.70, 5.3, .10), (90, 1.75, 5.9, 0), (54, 2.70, 5.3, .10), (30, 3.05, 4.9, .16), (8, 3.10, 4.35, .10))):
            q = math.radians(a); v = A(math.cos(q), 0, math.sin(q)); p0 = b + A(0, 0, h - .25); P_ = [p0, p0 + v * R * .34 + (0, -.08, .22), p0 + v * R * .70 + (0, -.14, .26), p0 + v * R + (0, -.16, -cai)]; c = ramo(P_, [.19, .145, .090, .022], 80 + i, leve(9, 6), leve(.40, .50), por, 'raiz', 'asas')
            for j_, (t_, s_) in enumerate(((.45, 1), (.68, -1))): e = c[int(len(c) * t_)]; o_ = A(-v[2], 0, v[0]) * s_; ramo([e, e + (v * .6 + o_ * .5) * .55 + (0, -.05, 0), e + (v * .5 + o_ * .8) * 1.05 + (0, -.08, .06)], [.070, .050, .012], 95 + i * 3 + j_, leve(5, 3), leve(.32, .42), por, 'raiz', 'asas')
            if i in (0, 1, 5, 6): e = c[int(len(c) * (.80 if i in (0, 6) else .62))]; por(tubo_malha(np.array([e, e + (0, -.025, -.17), e + (0, -.05, -.34)]), [.016, .016], leve(6, 3)), 'ouro', 'raiz', 'asas'); porta(e + (0, -.05, -1.52), (1, 0, 0), .27, 1.12, por, 'raiz', 'asas', fio=.024, fresta=1 if i > 3 else -1)
        quinta((0, 1.15, 6.55), .46, por, 'raiz', 'asas', cores=QUATRO, meio='branca'); por(anel((0, 1.22, 6.55), 1.06, .036, comp=.8, n=64), 'ouro', 'raiz', 'asas'); por(anel((0, 1.22, 6.55), 1.20, .014, comp=.8, n=64), 'luz_cheia', 'raiz', 'asas')
    return L


# ------------------------------------------------------------ materiais da foto
MARCAS = {'m_luz': ('#ffb52e', '#fff0b8'), 'm_sombra': ('#ff2a1c', '#ffb09a'), 'm_memoria': ('#2ea4ff', '#c8ecff'), 'm_vazio': ('#9a3cff', '#e2c6ff')}


def m_peca(tipo, N):
    m = Material(tipo); t = m.atributo('comp'); fr = m.no('LayerWeight', {'Blend': .45}).outputs['Facing']
    if tipo in ('luz', 'luz_cheia', 'branca') or tipo in MARCAS:
        a, b, c = ('#012a16', '#06b862', '#9affcc') if tipo[:3] == 'luz' else ('#ffe9a0', '#fff8dc', '#ffffff') if tipo == 'branca' else (MARCAS[tipo][0],) + MARCAS[tipo]; x = m.mistura(m.faixa(t, .60, 1.0), m.mistura(m.faixa(t, .0, .50), cor(a), cor(b)), cor(c)) if tipo == 'luz' else m.mistura(m.faixa(t, .3, 1.0), cor(b), cor(c)); return m.liga(m.no('BsdfPrincipled', {'Base Color': m.mistura(.55, x, cor('#021a0e')), 'Roughness': .10, 'Coat Weight': .7, 'Coat Roughness': .04, 'Emission Color': m.mistura(m.conta('MULTIPLY', fr, .6), x, cor('#ffffff')), 'Emission Strength': m.faixa(t, 0, .9, .30, .95) if tipo == 'luz' else 1.0 if tipo == 'luz_cheia' else 1.35}).outputs[0])
    if tipo == 'ouro': return m.liga(m.no('BsdfPrincipled', {'Base Color': cor('#e8d79a'), 'Metallic': 1.0, 'Roughness': m.faixa(m.barulho(18, 5, .6), .3, .7, .20, .38), 'Emission Color': cor('#ffe9a8'), 'Emission Strength': .08}).outputs[0])
    if tipo == 'fio': return m.liga(m.no('BsdfPrincipled', {'Base Color': m.mistura(m.faixa(m.barulho(30, 5, .6), .3, .7), cor('#8d8565'), cor('#c9c09a')), 'Roughness': .8}).outputs[0])
    if tipo == 'couro': n = m.barulho(14, 7, .65, .5); return m.liga(m.no('BsdfPrincipled', {'Base Color': m.mistura(m.faixa(m.quina(), .505, .56, 0, .7), m.mistura(m.faixa(n, .3, .7), cor('#100907'), cor('#291711')), cor('#6a4630')), 'Roughness': .55, 'Normal': m.relevo(n, .5, .012)}).outputs[0])
    if tipo in ('papel', 'papel_luz'):
        n = m.barulho(9, 6, .6, .3); x = m.mistura(m.faixa(n, .3, .7), cor('#b9a878'), cor('#e6d9b2')); ent = {'Base Color': x, 'Roughness': .80, 'Normal': m.relevo(m.barulho(50, 5, .6), .15, .006)}
        if tipo == 'papel_luz': x = m.mistura(m.faixa(t, .74, 1.0, 0, .85), x, cor('#2aa66c')); ent.update({'Base Color': x, 'Emission Color': cor('#0fd078'), 'Emission Strength': m.faixa(t, .80, 1.0, 0, .30)})
        return m.liga(m.no('BsdfPrincipled', ent).outputs[0])
    if tipo == 'portal': x = m.mistura(m.faixa(m.conta('ADD', t, m.conta('MULTIPLY', m.barulho(3, 3, .5, .8), .35)), .15, 1.15), cor('#eaa63a'), cor('#fff3c4')); return m.liga(m.no('Emission', {'Color': x, 'Strength': 1.05}).outputs[0])
    if tipo == 'madeira': n = m.barulho(9, 8, .7, .6); x = m.mistura(m.faixa(n, .3, .7), cor('#150e0b'), cor('#362217')); x = m.mistura(m.faixa(m.quina(), .505, .56, 0, .7), x, cor('#7d5e40')); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': .82, 'Specular IOR Level': .18, 'Normal': m.relevo(m.barulho(40, 8, .7, 1.0), .6, .015)}).outputs[0])
    if tipo == 'manto':
        c0, c1 = ('#0a2a1c', '#1b5a3c') if N < 6 else ('#0a3524', '#1f7450') if N < 9 else ('#0f4a34', '#38a878'); n = m.barulho(3.5, 6, .6, .3); x = m.mistura(m.faixa(n, .3, .7), cor(c0), cor(c1)); x = m.mistura(m.faixa(m.quina(), .505, .57, 0, .6), x, cor('#8fe6bc')); ent = {'Base Color': x, 'Roughness': .62, 'Sheen Weight': .5, 'Sheen Tint': cor('#9fffd0'), 'Normal': m.relevo(m.barulho(60, 5, .6), .2, .008)}
        if N >= 6: v = m.no('TexVoronoi', {'Vector': m.no('NewGeometry').outputs['Position'], 'Scale': 4.5}).outputs['Distance']; ent.update({'Emission Color': cor('#d0ffe6'), 'Emission Strength': m.conta('MULTIPLY', m.faixa(v, .02, .075, 1, 0), 1.5)})
        return m.liga(m.no('BsdfPrincipled', ent).outputs[0])
    n = m.barulho(9, 8, .7, .6); x = m.mistura(m.faixa(n, .3, .7), cor('#120d0b'), cor('#3a2b24')); s = m.atributo('sulco'); x = m.mistura(m.faixa(m.conta('ADD', s, m.conta('MULTIPLY', n, .8)), .6, 1.7), x, cor('#8a705c')); x = m.mistura(m.faixa(s, -1.2, -.25, .85, 0), x, cor('#030202'))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': .58, 'Normal': m.relevo(m.barulho(40, 8, .7, 1.0), .6, .015), 'Emission Color': cor('#25e88a'), 'Emission Strength': m.conta('MULTIPLY', m.faixa(s, -1.25, -.55, 1, 0), 1.6)}).outputs[0])


def m_parte(n, N, e=1.0):
    """o material de cada parte do corpo em cada forma"""
    q = 0 if N < 3 else 1 if N < 6 else 2 if N < 9 else 3
    if n == 'pele': return m_rosto(FICHA, e, [.30, .36, .42, .50, .55, .60, .70, .80, .95, 1.15][N], ('#ecc9b0', '#f7dcc8'), '#b0745f')
    if n == 'cabelo': return m_preto([0, 0, 0, 0, 0, .10, .30, .45, .62, .85][N])
    if n == 'sapatos': return m_verde('#0a1410', '#15261d')
    return m_verde(*(('#0d2618', '#1c4a30', '#4f9a72', '#0a1a10'), ('#0f3020', '#22603f', '#66b88c', '#0e4029'), ('#0f3a27', '#2a7a52', '#86dcb0', '#1b8a5a'), ('#12503a', '#339066', '#a8f5cf', '#2fbf80'))[q], acende=(0, .08, .20, .34)[q])


# ------------------------------------------------------------ o que o exportador precisa saber (menina_glb.py)
OSSOS = {  # nome: (começo, fim, pai). Os nomes são os do Kravenox; aqui a "cauda" é o cabelo comprido
    'raiz': ((0, 0, 0), (0, 0, .6), None), 'quadril': ((0, .05, 1.45), (0, .04, 1.95), 'raiz'), 'tronco': ((0, .04, 1.95), (0, .02, 2.95), 'quadril'), 'cabeca': ((0, .02, 3.05), (0, .0, 4.95), 'tronco'),
    'braco_e': ((-OMB[0], OMB[1], OMB[2]), COT_E, 'tronco'), 'mao_e': (COT_E, tuple(PUL_E), 'braco_e'), 'braco_d': (OMB, COT_D, 'tronco'), 'mao_d': (COT_D, tuple(PUL_D), 'braco_d'),
    'perna_e': ((-.32, .0, 1.42), (-.31, -.05, .62), 'quadril'), 'pe_e': ((-.31, -.05, .62), (-.30, -1.1, .10), 'perna_e'), 'perna_d': ((.32, .0, 1.42), (.31, -.05, .62), 'quadril'), 'pe_d': ((.31, -.05, .62), (.30, -1.1, .10), 'perna_d'),
    'cauda1': ((0, .92, 3.75), (0, 1.00, 2.80), 'cabeca'), 'cauda2': ((0, 1.00, 2.80), (0, 1.15, 1.80), 'cauda1'), 'cauda3': ((0, 1.15, 1.80), (0, 1.40, .50), 'cauda2'),
    'asa_e': ((-.34, .92, 2.40), (-2.0, 1.2, 4.2), 'tronco'), 'asa_d': ((.34, .92, 2.40), (2.0, 1.2, 4.2), 'tronco'), 'saia': ((0, .05, 1.40), (0, .55, 1.20), 'quadril')}
PARTES = {'pele': dict(cota=2900, uv=1.0, ext=.020, sombra=(.38, .35)), 'cabelo': dict(cota=5200, uv=.44, ext=.045, sombra=(.45, .22)), 'tecido': dict(cota=2700, uv=.80, ext=.040, sombra=(.75, .5)), 'sapatos': dict(cota=140, uv=.5, ext=.03, sombra=(.6, .3))}
PANOS, FACETAS, COTA_PANO, CLARO, ESCALA_ROSTO = ('manto',), ('luz', 'luz_cheia', 'branca', 'papel', 'couro', 'portal', 'madeira', *MARCAS), 900, {'pele': 1.0, 'cabelo': 1.35, 'tecido': 1.35, 'sapatos': 1.3}, .076
no_rosto = lambda p: (p[:, 1] < -.40) & (p[:, 2] > 3.12) & (np.abs(p[:, 0]) < .90)
paleta = lambda N: 'abcd'[0 if N < 3 else 1 if N < 6 else 2 if N < 9 else 3]
MANGAS = {'d': (OMB, COT_D, PUL_D + (-.03, .12, -.03)), 'e': ((-OMB[0], OMB[1], OMB[2]), COT_E, PUL_E + (.02, .12, -.03))}
su = lambda t, a, b: np.clip((t - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((t - a) / (b - a), 0, 1))
def material(n, N): return m_parte(n, N)


def brilhos(N):
    """quanto a íris e as pontas do cabelo acendem, e em que cor"""
    return [.28, .32, .36, .40, .44, .48, .54, .60, .70, .85][N], [0, 0, 0, 0, 0, .05, .12, .18, .26, .38][N], '#e4fff5', '#12d880'


def pesos(n, p):
    """quanto cada osso manda em cada ponto da peça"""
    from esqueleto_kravenox import d_tubo
    p = np.asarray(p, F); x, y, z = p.T
    if n == 'sapatos': return {'pe_e': (x < 0).astype(F), 'pe_d': (x >= 0).astype(F)}
    if n == 'pele': c = su(z, 2.80, 3.14); mao = z < 2.76; meio = np.abs(x) < .56; return {'cabeca': c * (~mao | meio), 'tronco': (1 - c) * (~mao | meio), 'mao_d': (mao & ~meio & (x > 0)).astype(F), 'mao_e': (mao & ~meio & (x < 0)).astype(F)}
    if n == 'cabelo':      # as costas balançam em três partes; a frente acompanha a cabeça e pousa no peito
        fr = 1 - su(y, -.42, -.05); a, b, c = su(-z, -3.85, -3.15), su(-z, -2.95, -2.25), su(-z, -2.00, -1.35); t = su(-z, -3.25, -2.45) * .75; return {'cabeca': (1 - a) * (1 - fr) + fr * (1 - t), 'tronco': fr * t, 'cauda1': a * (1 - b) * (1 - fr), 'cauda2': a * b * (1 - c) * (1 - fr), 'cauda3': a * b * c * (1 - fr)}
    ve = (np.sqrt((x / rvx(z)) ** 2 + ((y - .03) / rvy(z)) ** 2) - 1) * .5; D = {s: d_tubo(p, [o, (np.array(o) + c) / 2 + (0, .02, .06), c, (np.array(c) + q) / 2, q], [.30, .275, .265, .33, .43]) for s, (o, c, q) in MANGAS.items()}; T = [ve, D['e'][0], D['d'][0]]; m = np.min(T, 0); e = [np.exp(-np.clip(k - m, 0, 9) / .07) for k in T]; so = sum(e); e = [k / so for k in e]; h = su(z, 1.65, 2.10); k = su(-z, -1.38, -.22) * .55 * (1 - h); l = su(x, -.42, .42); W = {'tronco': e[0] * h, 'quadril': e[0] * (1 - h) * (1 - k), 'perna_e': e[0] * (1 - h) * k * (1 - l), 'perna_d': e[0] * (1 - h) * k * l}
    for s, i in (('e', 1), ('d', 2)): t = su(D[s][1], .36, .62); W['braco_' + s], W['mao_' + s] = e[i] * (1 - t), e[i] * t
    return W


def faixas(N):
    """uma régua de cor e uma de brilho para cada material dos adornos"""
    from menina_glb import lin, hexa
    x = np.linspace(0, 1, 256)[:, None]; Lh = lambda h: lin(hexa(h)); g = lambda q: np.stack([np.interp(x[:, 0], [p for p, _ in q], [Lh(c)[i] for _, c in q]) for i in range(3)], 1); lz = g([(0, '#023a1e'), (.5, '#04b45e'), (.62, '#08c068'), (1, '#8dffc6')]); mt = ('#0f3a27', '#22704c') if N < 6 else ('#104632', '#2a8a60') if N < 9 else ('#16604a', '#3fae80')
    d = {'luz': (lz * .16, lz * np.interp(x, [0, .9], [.42, .84])), 'luz_cheia': (Lh('#04b45e') * .10, (Lh('#0cc46c') * (1 - x) + Lh('#a4ffd2') * x) * .80), 'branca': (Lh('#fff0c0') * .16, g([(0, '#ffd878'), (.45, '#fff0c4'), (1, '#ffffff')]) * .92), 'ouro': (g([(0, '#8d7a3a'), (.6, '#cbb468'), (1, '#f0e0a4')]), g([(0, '#1e1808'), (1, '#5a4a20')])), 'fio': (g([(0, '#7d7558'), (1, '#b9b08a')]), x * 0), 'couro': (g([(0, '#1a100c'), (1, '#43281c')]), x * 0), 'papel': (g([(0, '#a8966a'), (1, '#e2d4aa')]), x * 0 + Lh('#2a2414')), 'papel_luz': (g([(.5, '#a8966a'), (.78, '#dccd9e'), (1, '#5cc894')]), g([(.5, '#1c180c'), (.80, '#241f10'), (1, '#0c7a48')])), 'portal': (Lh('#f0b040') * .20, g([(0, '#c8761a'), (.5, '#f4be5a'), (1, '#fff0bc')]) * .85), 'madeira': (g([(0, '#2c1c14'), (1, '#4c3222')]), x * 0), 'manto': (g([(0, mt[1]), (.5, mt[0]), (1, mt[1])]), x * 0 + Lh('#04160d')), 'raiz': (g([(0, '#2a1f1a'), (1, '#5a4538')]), x * 0 + Lh('#0b7a48') * .10)}
    for k, (a, b) in MARCAS.items(): d[k] = (Lh(a) * .22, (Lh(a) * (1 - .30 * x) + Lh(b) * .30 * x) * .74)      # no jogo a cor forte some se clarear demais
    return d


def animacoes():
    """a dança do corpo é a da Lyra; o braço do livro fica firme, para ela não perder a página"""
    import lyra_formas as LF
    def firme(g, k):
        def novo(t): r = g(t); G = dict(r[0]); G['braco_e'] = tuple(k * a for a in G.get('braco_e', (0, 0, 0))); m = G.get('mao_e', (0, 0, 0)); G['mao_e'] = tuple(k * a for a in m) if k < .5 else m; return (G,) + tuple(r[1:])
        return novo
    return [(n, f, p, firme(g, {'parado': .8, 'andando': .30, 'atacando': .28}[n])) for n, f, p, g in LF.animacoes()]


def monta(N, ps):
    e = TAM[N]; g = {}
    for n in ps: o = objeto(n, ps[n], m_parte(n, N, e)); o.scale = (e, e, e)
    for m, mat, osso, grupo in pecas(N): g.setdefault(mat, []).append(m)
    for mat, l in g.items(): J = junta([(np.asarray(q[0], F), q[1] if mat in ('papel', 'papel_luz', 'madeira', 'portal') else fora(q[0], q[1]), {'comp': np.asarray(q[2]['comp'], F), 'sulco': np.asarray(q[2].get('sulco', np.zeros(len(q[0]))), F)}) for q in l]); o = objeto(mat, J, m_peca(mat, N), liso=mat in ('ouro', 'manto', 'raiz', 'fio', 'papel_luz')); o.scale = (e, e, e)


if __name__ == '__main__':
    ps = guarda(arg('passo', '0.024')); N = int(arg('forma', '9')); S = arg('saida', '/tmp'); os.makedirs(S, exist_ok=True); W = int(arg('w', '900'))
    for v in arg('vistas', 'frente').split(','):
        limpa(); monta(N, ps); g = {'frente': 0, 'lado': 90, 'costas': 180, 'tres': -17}[v]; estudio_erya(g, (0, .4, 3.4)); fotografa(f'{S}/{v}.png', W, W, (0, .5 if v == 'lado' else 0, 4.60 if v == 'tres' else 4.95), 11.2 if v == 'tres' else 11.88, int(arg('am', '20')), float(g), float(arg('cima', '0')))
