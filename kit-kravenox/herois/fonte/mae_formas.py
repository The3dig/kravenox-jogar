# As dez formas da Mãe para o Reino Quebrado Online. No livro ela passou milênios presa: na árvore de cristal
# branco e nas correntes do Entre, que "ficaram brancas" quando ela escolheu. O fio da evolução é esse: tudo o que
# a prendia passa a lutar com ela, até o tronco se abrir ao meio e ela sair de dentro.
#   0 a antiga lâmina, o diadema e o resto das correntes nos pulsos   1 peitoral, ombreira e as letras da lâmina
#   2 as correntes brancas voando em volta   3 capa, segunda ombreira e os cristais da árvore   4 as doze estrelas
#   5 os cristais que sobem do chão atrás dela   6 seis lâminas no ar   7 asas de penas
#   8 coroa e as quatro luzes dos filhos na mão   9 o tronco de cristal aberto
# O desenho acompanha os poderes do MMO (ver thornox_formas.py).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mae import *
from thornox_formas import bolinha, tubo_malha, DET
from lyra_formas import anel, chama, cristal_duplo, anel_por, fita
from seraphyne_formas import corrente as _corrente
from erya_formas import losango, MARCAS

NOMES = [('Lâmina de Auren', 'nível 20'), ('Guardiã do Entre', 'nível 40'), ('Correntes Brancas', 'renascimento'), ('Mãe do Recomeço', '4ª classe'), ('Promessa', 'nível 140'), ('De Pé', 'nível 170'), ('Estilhaços de Auren', 'nível 200'), ('Asas de Mãe', 'nível 230'), ('Por Meus Filhos', 'nível 260'), ('A Primeira Mãe', 'nível 300')]
TAM = [.92, .93, .94, .955, .965, .975, .99, 1.01, 1.03, 1.05]
leve = lambda a, b: a if DET[0] == 1 else b
A = lambda *a: np.array(a, F)
no_corpo = lambda a, z, mais=0.0: np.stack([np.cos(a) * (rvx(z) + mais), np.sin(a) * (rvy(z) + mais) + .03, np.broadcast_to(z, np.broadcast(a, z).shape)], -1)
chapa = lambda m: (m[0], m[1], {'comp': np.clip(m[2]['borda'] / .13, 0, 1).astype(F)})      # a beirada é ouro; o miolo, aço claro


def no_vestido(g, z, off=.05):
    a = math.radians(g); return np.array((math.cos(a) * (float(rvx(z)) * (1.05 if z < 2 else 1) + off), math.sin(a) * (float(rvy(z)) * (1.05 if z < 2 else 1) + off) + .03, z), F)


def gume(c, e, b, comp_, larg, grossa=.30, ombro=.08):
    """lâmina de duas faces: comp 0 no meio e 1 no fio"""
    c, e, b = (np.array(q, F) for q in (c, e, b)); e /= np.linalg.norm(e); b = b - e * (b @ e); b /= np.linalg.norm(b); f = np.cross(e, b); T = [(0, .74), (ombro, 1.0), (.55, .90), (.84, .74), (1, 0)]; vs, co = [], []
    for t, k in T: m = c + e * comp_ * t; h = larg * k * grossa if k else 0; vs += [m + b * larg * k, m + f * h, m - b * larg * k, m - f * h]; co += [1, .15 + .35 * t, 1, .15 + .35 * t]
    fs = [x for i in range(len(T) - 1) for j in range(4) for x in ((i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4), (i * 4 + j, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j))] + [(0, 2, 1), (0, 3, 2)]; vs = np.array(vs, F); return vs, fora(vs, np.array(fs)), {'comp': np.array(co, F)}


def pluma(c, e, w, comp_, larg, curva_=.10, frente=(0, -1, 0)):
    """pena de ave: ponta redonda, nervura alta. comp cresce do pé para a ponta"""
    c, e, w = (np.array(q, F) for q in (c, e, w)); e /= np.linalg.norm(e); w = w - e * (w @ e); w /= np.linalg.norm(w); n = np.cross(e, w); n *= np.sign(n @ np.array(frente, F)) or 1; T = leve([(0, .34), (.14, .62), (.36, .92), (.60, 1.0), (.78, .90), (.91, .60), (1, .0)], [(0, .40), (.45, 1.0), (.84, .80), (1, 0)]); vs, co = [], []
    for t, k in T: m = c + e * comp_ * t - n * curva_ * comp_ * t * t; h = larg * .16 * (1 - t * .6); vs += [m + w * larg * k, m + n * h, m - w * larg * k, m - n * h * .4]; co += [t] * 4
    fs = [x for i in range(len(T) - 1) for j in range(4) for x in ((i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4), (i * 4 + j, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j))] + [(0, 2, 1), (0, 3, 2)]; vs = np.array(vs, F); return vs, fora(vs, np.array(fs)), {'comp': np.array(co, F)}


def estrela(c, t, frente=(0, -1, 0)):
    """estrela de quatro pontas"""
    c, fr = np.array(c, F), np.array(frente, F); fr /= np.linalg.norm(fr); x = np.cross(fr, (0, 0, 1)); x /= np.linalg.norm(x); y = np.cross(x, fr); P = [c + (x * math.cos(a) + y * math.sin(a)) * r for a, r in ((math.pi / 2 + i * math.pi / 4, t * (1 if i % 4 == 0 else .72 if i % 2 == 0 else .22)) for i in range(8))]; v = np.array(P + [c + fr * t * .20, c - fr * t * .20], F); f = np.array([x_ for i in range(8) for x_ in ((8, i, (i + 1) % 8), (9, (i + 1) % 8, i))]); return v, fora(v, f), {'comp': np.array([.4, .7] * 4 + [1, 1], F)}


def corrente(P, passo=.17, r=.080, fio=.020):
    """elos ao longo de um caminho; no modelo leve cada elo é uma argola chata de dezesseis triângulos"""
    if DET[0] == 1: return _corrente(P, passo, r, fio)
    c = curva(P, 16); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]); L = []; pa = passo * 1.75; q4 = [(1, .30), (.30, 1), (-.30, 1), (-1, .30), (-1, -.30), (-.30, -1), (.30, -1), (1, -.30)][::2]
    for i, d in enumerate(np.arange(pa / 2, s[-1], pa)):
        p, q = (np.array([np.interp(d + k, s, c[:, j]) for j in range(3)]) for k in (0, .03)); e = q - p; e /= np.linalg.norm(e) + 1e-9; x = np.cross(e, (.2, .1, 1)); x /= np.linalg.norm(x); y = np.cross(e, x); a = math.pi / 4 + (math.pi / 2) * (i % 2); w = x * math.cos(a) + y * math.sin(a); n = np.cross(e, w); K = [(1, 0), (.35, 1), (-.35, 1), (-1, 0), (-.35, -1), (.35, -1)]; v = np.array([p + (e * u * r * 2.1 + w * h * r * .95) * k + n * z for k, z in ((1.0, 0), (.58, fio * .9), (.58, -fio * .9)) for u, h in K], F); f = [t for j in range(6) for g in (6, 12) for t in ((j, (j + 1) % 6, g + (j + 1) % 6), (j, g + (j + 1) % 6, g + j))]; L.append((v, np.array(f), {'comp': np.full(18, .75, F)}))
    return junta(L)


def espada(N, por):
    """a antiga lâmina: guarda de espinhos, o símbolo da família, e letras que acendem"""
    e, p = FIO, PUNHO; b = np.cross(e, (0, -1, 0)); b /= np.linalg.norm(b); f = np.cross(b, e); c = p + e * .25; L_, w = 2.45 + .075 * N, .120 + .007 * N; q = lambda m, mat: por(m, mat, 'mao_d', 'lamina')
    q(gume(c, e, b, L_, w, .26), 'aco'); q(tubo_malha(np.array([p - e * .25, p, p + e * .24]), [.050, .044, .050], leve(12, 5)), 'couro'); q(cristal_duplo(p - e * .33, .10, .060, 4, tuple(e)), 'luz_cheia')
    for s in (-1, 1):
        for h, r, z0 in ((.46 + .012 * N, .062, .22), (.27, .045, .30)): v, fa, at = espinho(p + e * z0, p + e * (z0 + .20) + b * s * h, r, tuple(e * -.10), leve(12, 4), leve(9, 4)); q((v, fa, {'comp': np.full(len(v), .8, F)}), 'ouro')
    q(cristal_duplo(p + e * .27 - f * .0, .12, .085, 6, tuple(f)), 'luz_cheia')
    if N >= 1:
        for i in range(leve(9, 6)): t = .10 + .72 * i / leve(8, 5); q(losango(c + e * L_ * t, b, e, w * (.20 if i % 2 else .30), .085 if i % 2 else .060, 3.2), 'luz_cheia')
    if N >= 4:      # a luz corre pelos dois fios
        for s in (-1, 1): q(chama(c + e * .10 + b * s * w * 1.0, c + e * L_ * .92 + b * s * w * .72, .016 + .0022 * N, .7, tuple(b * s * .02), n=leve(9, 4), eixo=tuple(f), gordo=.4), 'luz_cheia')


def capa(longe, n=70, m=150):
    """a capa que sai das ombreiras: passa por baixo do cabelo, abre dos lados e arrasta atrás"""
    n, m = leve(n, 14), leve(m, 34); q = np.linspace(-1, 1, m); t = np.linspace(0, 1, n)[:, None]; ang = np.radians(90 + 118 * q); z = 3.50 - .10 * np.abs(q) ** 2 + (.045 - 3.42) * t; rx = np.interp(t, [0, .10, .30, 1], [.52, .74, .94, 1.92 + .12 * longe]); ry = np.interp(t, [0, .10, .30, 1], [.30, .46, .66, 1.42 + .20 * longe]); dob = np.sin(ang * 13 + .6 * np.sin(ang * 4)) * .6 + np.sin(ang * 21 + 1) * .25; k = 1 + (.012 + .055 * t) * dob; P = np.stack([np.cos(ang) * rx * k, np.sin(ang) * ry * k + .06 + (.10 + .85 * longe) * t ** 2 * np.clip(np.sin(ang), 0, 1), np.maximum(z, .045)], 2); return P, t


def asa(l, k, por, osso, fecha=0.0):
    """asa de penas, em arco: abraça mais do que voa"""
    f = lambda x, y, z: A(x * l, y, z); b0 = f(.30, .98, 3.02); O = [b0, b0 + f(.72, .20, .98) * k, b0 + f(1.62, .30, 1.62) * k, b0 + f(2.46, .26, 1.50) * k]; c = curva(O, 14); at = lambda t: c[int(np.clip(t, 0, 1) * (len(c) - 1))]
    por(tubo_malha(np.array(c)[::leve(1, 5)], [.10, .13, .115, .080, .040], leve(12, 5)), 'pluma', osso, 'asas')
    for t0, t1, qt, a0, a1, c0, c1, lg, dy in ((.50, 1.0, 9, -74, 30, 1.55, 1.42, .165, .05), (.06, .54, 8, -100, -78, 1.02, 1.52, .185, .03), (.10, .98, leve(13, 9), -98, 10, .62, .74, leve(.125, .165), -.05), (.08, .96, leve(12, 7), -94, 26, .34, .42, leve(.095, .150), -.12)):
        for i in range(qt): v = i / (qt - 1); a = math.radians(a0 + (a1 - a0) * v ** 1.15); d = f(math.cos(a), .04, math.sin(a)); w = f(-math.sin(a), 0, math.cos(a)); p = at(t0 + (t1 - t0) * v) + (0, dy + .012 * (i % 2), 0); por(pluma(p, d, w, (c0 + (c1 - c0) * v) * k * (1 + .10 * math.sin(math.pi * v)), lg * k, .10), 'pluma', osso, 'asas')


def pecas(N):
    L = []; por = lambda m, mat, osso, grupo='adornos': L.append((m, mat, osso, grupo)); lados = ((-1, 'e'), (1, 'd'))
    espada(N, por)
    # ---- diadema de ouro com a ponta em pé, cinto e gola
    g = np.radians(np.linspace(-174, -6, 41)); pd = np.array([na_touca(q, 63 - 17 * math.exp(-((math.degrees(q) + 90) / 34) ** 2), .125 - .02 * abs(math.cos(q))) for q in g]); por(tubo_malha(pd[::leve(1, 3)], [.020, .032, .040, .032, .020], leve(9, 4)), 'ouro', 'cabeca'); b = na_touca(-math.pi / 2, 47, .15); por(chama(b + (0, -.01, -.10), b + (0, -.02, .36 + .015 * N), .060, .5, n=leve(9, 5), gordo=.35), 'ouro', 'cabeca'); por(cristal_duplo(b + (0, -.045, .0), .10, .058, 5), 'luz_cheia', 'cabeca')
    por(anel((0, .03, 2.555), .435, .040, (1, 0, 0), (0, 1, 0), n=64, m=8, comp=.8, ry=.375), 'ouro', 'tronco'); por(anel((0, .03, 3.815), .250, .024, (1, 0, 0), (0, 1, 0), n=40, m=6, comp=.8, ry=.24), 'ouro', 'tronco'); por(cristal_duplo((0, -.365, 2.555), .10, .062, 7), 'luz_cheia', 'tronco')
    for x, z1 in ((-.075, 1.52), (.075, 1.72)): por(fita(np.array([no_vestido(-90 + x * 60, z, .05) + A(x * (2.5 - z) * .5, 0, 0) for z in np.linspace(2.54, z1, 9)]), [A(0, -1, .1)] * 9, .070, .018), 'ouro', 'pano'); por(losango(no_vestido(-90 + x * 60, z1, .06) + A(x * (2.5 - z1) * .5, 0, -.09), (1, 0, 0), (0, 0, 1), .050, .10, .6), 'luz_cheia', 'pano')
    # ---- o que sobrou das correntes: argola nos pulsos e elos partidos
    for p, d, s in ((PUL_E + (.0, .03, .02), A(0, -1, 0), 'e'), (PUL_D + (.0, .02, -.02), A(.1, -.9, .3), 'd')):
        u = np.cross(d, (0, 0, 1)); u /= np.linalg.norm(u); w = np.cross(u, d); w /= np.linalg.norm(w); por(anel(p, .128, .034, tuple(u), tuple(w), n=leve(30, 20), m=leve(8, 6), comp=.6), 'corrente', 'mao_' + s)
        if s == 'e' or N < 2: por(corrente([p - (0, 0, .15), p - (.02, .02, .36), p - (-.03, -.02, .60 if s == 'e' else .46)], .16, .070, .020), 'corrente', 'mao_' + s)
    # ---- peitoral de aço claro e ombreiras com o fio de ouro
    if N >= 1:
        q, t = np.linspace(-1, 1, leve(100, 15)), np.linspace(0, 1, leve(50, 6))[:, None]; a = np.radians(-90 + 78 * q); k = np.degrees(a) + 90; sv = lambda x, u, v: np.clip((x - u) / (v - u), 0, 1) ** 2 * (3 - 2 * np.clip((x - u) / (v - u), 0, 1)); zt = 3.44 - .16 * np.exp(-(k / 24) ** 2) - .30 * sv(np.abs(k), 46, 76); zb = 2.74 - .16 * np.exp(-(k / 20) ** 2); z = zt + (zb - zt) * t; P = no_corpo(a[None], z, .045); P[..., :2] *= (1 + .045 * np.exp(-(k / 8) ** 2) * np.sin(np.pi * np.clip(t, 0, 1)) ** .6)[..., None]; por(chapa(placa(P, .045)), 'chapa', 'tronco')
        por(cristal_duplo((0, -.585, 3.10), .17 + .008 * N, .085, 8), 'luz_cheia', 'tronco')
        for s in (-1, 1): v, fa, at = espinho(A(.03 * s, -.56, 2.90), A(.20 * s, -.545, 3.24), .034, (.10 * s, -.02, -.02), leve(10, 4), leve(8, 4)); por((v, fa, {'comp': np.full(len(v), .8, F)}), 'ouro', 'tronco')
        for l, s in lados:
            if N < 3 and l < 0: continue
            c = A(.66 * l, .03, 3.30); n_, m_ = leve(30, 4), leve(50, 8); por(chapa(casca(c, (.355, .345, .300), 30, 92, -74, 74, 18, l, .16, n_, m_)), 'chapa', 'braco_' + s); por(chapa(casca(c, (.405, .385, .345), -8, 58, -76, 76, 22, l, .20, n_, m_)), 'chapa', 'braco_' + s)
            if N >= 3: por(chapa(casca(c, (.455, .420, .395), -46, 24, -74, 74, 26, l, .26, n_, m_)), 'chapa', 'braco_' + s)
    if N >= 3: cot, pul = np.array(COT_D, F), PUL_D; e = cot - pul; e /= np.linalg.norm(e); por(chapa(cano(pul + e * .02, cot - e * .02, .215, .235, (1, -.2, .2), .16, .04, 0, 1, leve(30, 4), leve(50, 9), .032)), 'chapa', 'mao_d')      # manopla do braço da espada
    # ---- as correntes brancas, agora a favor dela: dão a volta no corpo e terminam em ponta
    if N >= 2:
        for g0, g1, z0, z1, R, sem in ((-150, 78, 1.50, 2.75, 1.72, 1), (20, 236, 1.15, 2.20, 1.95, 2)) + (((-40, 150, 2.5, 3.9, 2.1, 3),) if N in (4, 5) else ()):
            v = np.linspace(0, 1, 9); P = np.array([A(R * math.cos(math.radians(g0 + (g1 - g0) * x)), .05 + R * .92 * math.sin(math.radians(g0 + (g1 - g0) * x)), z0 + (z1 - z0) * x + .16 * math.sin(x * 7 + sem)) for x in v]); por(corrente(P, .185, .088, .025), 'corrente', 'saia')
            for i, j in ((0, 1), (-1, -2)): d = P[i] - P[j]; d /= np.linalg.norm(d); por(gume(P[i] + d * .05, d, np.cross(d, (0, 0, 1)), .46, .085, .45, .30), 'aco', 'saia')
    # ---- capa lilás com forro cor de manhã e cristais da árvore nos ombros
    if N >= 3:
        lg = 0 if N < 7 else .45 if N == 7 else .70 if N == 8 else 1.0; P, t = capa(lg); n_ = np.stack([np.cos(np.radians(90 + 118 * np.linspace(-1, 1, P.shape[1]))), np.sin(np.radians(90 + 118 * np.linspace(-1, 1, P.shape[1]))), np.zeros(P.shape[1])], 1)[None]; T = np.broadcast_to(t, P.shape[:2]).ravel().astype(F)
        for q_, mat in ((P, 'manto'), (P - n_ * .030, 'forro')): v, f, at = pano(q_); f = f if mat == 'manto' else f[:, ::-1]; por((v, f, {'comp': T}), mat, 'pano')
        for j in (0, -1): por(tubo_malha((P[:, j] - n_[0, j] * .012)[::leve(1, 2)], [.028, .034, .036], leve(9, 4)), 'ouro', 'pano')
        por(tubo_malha(P[-1][::leve(1, 2)] + (0, 0, .015), [.036, .036], leve(9, 3)), 'ouro', 'pano')
        for l, s in lados:
            for i, (dx, dy, dz, h) in enumerate(((.14, .10, .32, .62), (.32, .06, .20, .48), (-.06, .16, .36, .44))): b = A((.62 + dx) * l, dy, 3.30 + dz); v = A((.30 + .50 * (i == 1)) * l, .16, 1.0 - .2 * (i == 1)); v /= np.linalg.norm(v); por(cristal(b, b + v * h * (1 + .05 * (N - 3)), .088, 6, 60 + i, .6, .72), 'cristal', 'braco_' + s)
    # ---- as doze estrelas da promessa
    if N >= 4:
        c, R = A(0, .72, 4.98), 1.52 + .02 * N
        for i in range(12): a = math.radians(-22 + 224 * i / 11); por(estrela(c + A(math.cos(a) * R, 0, math.sin(a) * R), (.175 if i % 2 else .125) + .004 * N), 'luz_cheia', 'tronco', 'asas')
        por(anel(c, R, .013, comp=.6, n=84, a0=-22, a1=202), 'ouro', 'tronco', 'asas')
    # ---- os cristais da árvore sobem do chão atrás dela
    if 5 <= N < 9:
        for i, (g_, h, r) in enumerate(((90, 3.3, .30), (62, 2.9, .27), (118, 2.9, .27), (34, 2.3, .24), (146, 2.3, .24), (8, 1.6, .20), (172, 1.6, .20))): a = math.radians(g_); d = A(math.cos(a), math.sin(a) * .8, 0); b = d * 2.05 + (0, 0, -.02); por(cristal(b, b + d * h * .34 + (0, 0, h), r, 6, 90 + i, .66, .80), 'cristal', 'raiz', 'asas'); por(cristal(b + (d[1] * .32, -d[0] * .32, 0), b + (d[1] * .55, -d[0] * .55, 0) + d * h * .30 + (0, 0, h * .46), r * .62, 5, 110 + i, .66, .80), 'cristal', 'raiz', 'asas')
    # ---- estilhaços: lâminas menores que lutam sozinhas
    if N >= 6:
        for i, g_ in enumerate((152, 28, 176, 4, 128, 52)[:6 if N == 6 else 4]): a = math.radians(g_); R = 2.02 if N == 6 else 2.35; d = A(math.cos(a), 0, math.sin(a)); z = 3.35 if N == 6 else 1.75; c = A(d[0] * R, .62 if N == 6 else -.10 + .5 * (i > 1), z + d[2] * R * (.86 if N == 6 else .55)); v = A(d[0] * .75, 0, .75 + .4 * d[2]) if N == 6 else A(d[0] * .25, 0, 1); v /= np.linalg.norm(v); por(gume(c, v, np.cross(v, (0, 1, 0)), 1.02, .095, .34), 'aco', 'saia'); por(gume(c, -v, np.cross(v, (0, 1, 0)), .24, .060, .5), 'ouro', 'saia'); por(cristal_duplo(c, .075, .055, 40 + i, tuple(v)), 'luz_cheia', 'saia')
    # ---- asas de penas
    if N >= 7:
        for l, s in lados: asa(l, {7: .92, 8: 1.06, 9: 1.10}[N], por, 'asa_' + s)
    # ---- a coroa e as quatro luzes dos filhos na mão estendida
    if N >= 8:
        for d, h in ((20, .52), (-20, .52), (40, .42), (-40, .42), (60, .32), (-60, .32)): q = math.radians(-90 + d); b = na_touca(q, 34 + abs(d) * .10, .06); por(chama(b, b + A(math.cos(q) * .22, math.sin(q) * .10, 1) * h, .062, .5, n=leve(8, 5), eixo=(math.cos(q), math.sin(q), 0), gordo=.36), 'ouro', 'cabeca')
        b = na_touca(-math.pi / 2, 30, .06); por(chama(b, b + A(0, -.05, .86), .095, .45, n=leve(9, 5), gordo=.38), 'branca', 'cabeca')
        c = PUL_E + (-.01, -.30, .44)
        for i, mat in enumerate(('m_luz', 'm_memoria', 'm_vazio', 'm_sombra')): a = math.radians(90 * i + 45); p = c + A(math.cos(a) * .20, math.sin(a) * .20, .05 * (i % 2)); por(bolinha(p, .105, leve(16, 6), leve(22, 8)), mat, 'mao_e', 'filhos'); por(chama(p + (0, 0, .05), p + (0, 0, .27), .048, .8, n=leve(7, 4)), mat, 'mao_e', 'filhos')
    # ---- o tronco de cristal branco, aberto ao meio, com ela saindo de dentro
    if N == 9:
        W_, H_, c = 2.30, 3.30, A(0, 1.55, 3.50); am = lambda a: c + A(W_ * math.cos(a) * (1 - .12 * math.sin(a)), 0, H_ * math.sin(a)); tg = lambda a: (lambda v: v / np.linalg.norm(v))(am(a + .02) - am(a - .02)); fo = lambda a: (lambda v: v / np.linalg.norm(v))(A(math.cos(a), 0, math.sin(a) * .55))
        for l in (-1, 1):      # as duas metades do tronco: cristais compridos que sobem pela curva, um por cima do outro
            for cam, (qt, a0, a1, h0, r0, dy, ab) in enumerate(((8, -62, 52, 2.05, .330, .0, .30), (7, -52, 58, 1.75, .27, .34, .10), (7, -56, 44, 1.25, .20, -.24, .62))):
                for i in range(qt): v = i / (qt - 1); g_ = a0 + (a1 - a0) * v; a = math.radians(g_ if l > 0 else 180 - g_); d = tg(a) * l + fo(a) * ab + A(0, .05 * math.sin(i * 2.1), .12); d /= np.linalg.norm(d); h = h0 * (1 - .30 * v) * (1 + .12 * math.sin(i * 2.7 + cam)); p = am(a) + A(0, dy, 0); por(cristal(p - d * h * .30, p + d * h * .70, r0 * (1 - .30 * v), 6, 130 + i + cam * 10, .58, .80), 'cristal', 'raiz', 'asas')
        for i, (g_, h, r) in enumerate(((64, 1.10, .17), (77, 1.45, .20), (90, 1.95, .24), (103, 1.45, .20), (116, 1.10, .17))): a = math.radians(g_); d = fo(a) + A(0, 0, .5); d /= np.linalg.norm(d); p = am(a); por(cristal(p - d * .22, p + d * h, r, 6, 170 + i, .58, .80), 'cristal', 'raiz', 'asas')
        aa = np.radians(np.linspace(-50, 230, leve(90, 34))); por(tubo_malha(np.array([am(a) * (.93, 1, 1) + A(0, -.16, (3.5 - am(a)[2]) * .06) for a in aa]), [.012, .040, .050, .040, .012], leve(10, 4)), 'branca', 'raiz', 'asas')      # a luz de dentro
        for i, (a, R) in enumerate(((44, 1.30), (59, 1.35), (121, 1.35), (136, 1.30))):      # os galhos
            p = am(math.radians(a)); d = fo(math.radians(a)) + A(0, 0, .25); d /= np.linalg.norm(d); por(raiz([p, p + d * R * .5 + (0, -.05, .08), p + d * R + (0, -.05, .30)], [.12, .080, .015], 170 + i, 4, .2, 3, .14, leve(8, 1), leve(12, 4)), 'cristal', 'raiz', 'asas')
            for j in range(5): t = .34 + .16 * j; q = p + d * R * t + (0, -.05, .24 * t); n_ = A(-d[2], 0, d[0]) * (1 if j % 2 else -1); v = d * .6 + n_ * .8; v /= np.linalg.norm(v); por(chama(q, q + v * .36, .085, .4, n=leve(6, 4), gordo=.42), 'luz', 'raiz', 'asas')
        for i in range(5): a = math.radians(72 * i + 18); d = A(math.cos(a), math.sin(a) * .7, 0); b = A(0, 1.55, 0); por(raiz([b + d * .9 + (0, 0, .30), b + d * 1.6 + (0, 0, .12), b + d * 2.4], [.17, .11, .015], 190 + i, 4, .2, 3, .14, leve(8, 2), leve(12, 4)), 'cristal', 'raiz', 'asas')
        for i in range(18): a = 2 * math.pi * i / 18 * 2.618; R = 1.7 + .9 * ((i * .37) % 1); por(losango(A(R * math.cos(a), .2 + R * .6 * math.sin(a), 1.0 + 5.2 * ((i * .618) % 1)), (1, 0, 0), (0, 0, 1), .038, .060, .9), 'luz_cheia', 'saia')      # as partículas douradas
    return L


# ------------------------------------------------------------ materiais da foto
def m_peca(tipo, N):
    m = Material(tipo); t = m.atributo('comp'); fr = m.no('LayerWeight', {'Blend': .45}).outputs['Facing']
    if tipo in ('luz', 'luz_cheia', 'branca') or tipo in MARCAS:
        a, b, c = ('#b8503a', '#ffa684', '#fff2e8') if tipo == 'luz' else ('#ff9c78', '#ff9c78', '#fff0e4') if tipo == 'luz_cheia' else ('#ffd8c4', '#fff4ec', '#ffffff') if tipo == 'branca' else (MARCAS[tipo][0],) + MARCAS[tipo]; x = m.mistura(m.faixa(t, .60, 1.0), m.mistura(m.faixa(t, .0, .50), cor(a), cor(b)), cor(c)) if tipo == 'luz' else m.mistura(m.faixa(t, .3, 1.0), cor(b), cor(c)); return m.liga(m.no('BsdfPrincipled', {'Base Color': m.mistura(.55, x, cor('#2a0c06')), 'Roughness': .10, 'Coat Weight': .7, 'Coat Roughness': .04, 'Emission Color': m.mistura(m.conta('MULTIPLY', fr, .6), x, cor('#ffffff')), 'Emission Strength': m.faixa(t, 0, .9, .35, .95) if tipo == 'luz' else 1.0 if tipo != 'branca' else 1.3}).outputs[0])
    if tipo == 'cristal': x = m.mistura(m.faixa(t, .05, .85), cor('#957cd8'), cor('#fbf7ff')); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': .12, 'Coat Weight': .6, 'Coat Roughness': .05, 'Emission Color': m.mistura(m.faixa(t, .3, 1.0), cor('#a88cf0'), cor('#ffe2d6')), 'Emission Strength': m.conta('ADD', m.faixa(t, .2, 1.0, .06, .42), m.conta('MULTIPLY', fr, .22))}).outputs[0])
    if tipo == 'ouro': return m.liga(m.no('BsdfPrincipled', {'Base Color': cor('#f0bd62'), 'Metallic': 1.0, 'Roughness': m.faixa(m.barulho(18, 5, .6), .3, .7, .20, .38), 'Emission Color': cor('#ffc878'), 'Emission Strength': .08}).outputs[0])
    if tipo == 'corrente': return m.liga(m.no('BsdfPrincipled', {'Base Color': cor('#f2ecfa'), 'Metallic': .7, 'Roughness': m.faixa(m.barulho(22, 6, .6), .3, .7, .22, .42), 'Emission Color': cor('#ffe4da'), 'Emission Strength': (.05 if N < 2 else .28)}).outputs[0])
    if tipo == 'chapa': x = m.mistura(m.faixa(m.barulho(5, 7, .62, .4), .3, .72), cor('#cdc3da'), cor('#f7f3fc')); x = m.mistura(m.conta('MULTIPLY', m.faixa(t, .46, .50), m.faixa(t, .62, .58)), x, cor('#6b5c86')); x = m.mistura(m.faixa(t, .36, .30), x, cor('#f0bd62')); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Metallic': .45, 'Roughness': m.faixa(m.barulho(22, 6, .6), .3, .7, .24, .40), 'Coat Weight': .3, 'Coat Roughness': .12}).outputs[0])
    if tipo == 'aco': x = m.mistura(m.faixa(t, .45, 1.0), cor('#8f86a8'), cor('#ffffff')); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Metallic': .92, 'Roughness': m.faixa(m.barulho(26, 6, .6), .3, .7, .14, .30), 'Emission Color': cor('#ffe6da'), 'Emission Strength': m.faixa(t, .5, 1.0, .02, .12 + .055 * N)}).outputs[0])
    if tipo == 'couro': n = m.barulho(24, 7, .65, .5); return m.liga(m.no('BsdfPrincipled', {'Base Color': m.mistura(m.faixa(n, .3, .7), cor('#4a3568'), cor('#7a5f9c')), 'Roughness': .6, 'Normal': m.relevo(n, .5, .010)}).outputs[0])
    if tipo == 'pluma': n = m.barulho(12, 5, .6, .3); x = m.mistura(m.faixa(n, .3, .7), cor('#d8cde6'), cor('#fdfaff')); x = m.mistura(m.faixa(t, .62, 1.0, 0, .85), x, cor('#ffc0a4')); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': .66, 'Sheen Weight': .5, 'Emission Color': cor('#ff9c78'), 'Emission Strength': m.faixa(t, .70, 1.0, .02, .26 + .05 * (N - 7))}).outputs[0])
    n = m.barulho(3.5, 6, .6, .3)
    if tipo == 'manto': c0, c1 = ('#4c3a80', '#7d69b8') if N < 6 else ('#54408e', '#8c78cc') if N < 9 else ('#7a66b4', '#c0b0ec'); x = m.mistura(m.faixa(n, .3, .7), cor(c0), cor(c1)); x = m.mistura(m.faixa(m.quina(), .505, .57, 0, .6), x, cor('#d4c6f8'))
    else: x = m.mistura(t, cor('#c97a90'), cor('#ffc8b0')); x = m.mistura(m.faixa(n, .35, .75, 0, .30), x, cor('#9a5474'))
    ent = {'Base Color': x, 'Roughness': .62, 'Sheen Weight': .5, 'Sheen Tint': cor('#e0d0ff'), 'Normal': m.relevo(m.barulho(60, 5, .6), .2, .008)}
    if N >= 6 and tipo == 'manto': v = m.no('TexVoronoi', {'Vector': m.no('NewGeometry').outputs['Position'], 'Scale': 4.2}).outputs['Distance']; ent.update({'Emission Color': cor('#fff0e0'), 'Emission Strength': m.conta('MULTIPLY', m.faixa(v, .02, .075, 1, 0), 1.5)})
    return m.liga(m.no('BsdfPrincipled', ent).outputs[0])


def m_parte(n, N, e=1.0):
    """o material de cada parte do corpo em cada forma"""
    q = 0 if N < 3 else 1 if N < 6 else 2 if N < 9 else 3
    if n == 'pele': return m_rosto(FICHA, e, [.14, .18, .22, .28, .32, .36, .45, .55, .70, .95][N], ('#eccab2', '#f9dfcc'), '#b4766a')
    if n == 'cabelo': return m_lilas([0, 0, 0, 0, 0, .08, .22, .34, .46, .70][N]) if N < 9 else m_lilas(.70, '#8a78bc', '#c8b8ea', '#f6efff', '#6a5a94')
    if n == 'sapatos': return m_creme('#8a7450', '#b89c70')
    return m_creme(*(('#dccfb6', '#f8f0de', '#ffffff', '#c4ad86'), ('#e2d6c2', '#fbf5e8', '#ffffff', '#d8b88c'), ('#e8ddd0', '#fffaf2', '#ffffff', '#ffc8a8'), ('#f0e6e2', '#ffffff', '#ffffff', '#ffbfa4'))[q], acende=(0, .06, .20, .40)[q])


# ------------------------------------------------------------ o que o exportador precisa saber (menina_glb.py)
OSSOS = {  # nome: (começo, fim, pai). Os nomes são os do Kravenox; aqui a "cauda" é o cabelo comprido
    'raiz': ((0, 0, 0), (0, 0, .6), None), 'quadril': ((0, .04, 2.06), (0, .03, 2.52), 'raiz'), 'tronco': ((0, .03, 2.52), (0, .04, 3.50), 'quadril'), 'cabeca': ((0, .04, 3.86), (0, .0, 5.80), 'tronco'),
    'braco_e': ((-OMB[0], OMB[1], OMB[2]), COT_E, 'tronco'), 'mao_e': (COT_E, tuple(PUL_E), 'braco_e'), 'braco_d': (OMB, COT_D, 'tronco'), 'mao_d': (COT_D, tuple(PUL_D), 'braco_d'),
    'perna_e': ((-.28, .02, 2.00), (-.29, -.04, 1.05), 'quadril'), 'pe_e': ((-.29, -.04, 1.05), (-.28, -1.2, .10), 'perna_e'), 'perna_d': ((.28, .02, 2.00), (.29, -.04, 1.05), 'quadril'), 'pe_d': ((.29, -.04, 1.05), (.28, -1.2, .10), 'perna_d'),
    'cauda1': ((0, .80, 4.40), (0, .92, 3.20), 'cabeca'), 'cauda2': ((0, .92, 3.20), (0, 1.15, 1.95), 'cauda1'), 'cauda3': ((0, 1.15, 1.95), (0, 1.52, .55), 'cauda2'),
    'asa_e': ((-.30, .98, 3.02), (-2.2, 1.25, 4.6), 'tronco'), 'asa_d': ((.30, .98, 3.02), (2.2, 1.25, 4.6), 'tronco'), 'saia': ((0, .05, 1.60), (0, .55, 1.40), 'quadril')}
PARTES = {'pele': dict(cota=2700, uv=1.05, ext=.020, sombra=(.36, .32)), 'cabelo': dict(cota=5600, uv=.44, ext=.045, sombra=(.42, .22)), 'tecido': dict(cota=2700, uv=.78, ext=.040, sombra=(.80, .5)), 'sapatos': dict(cota=140, uv=.45, ext=.03, sombra=(.6, .3))}
PANOS, FACETAS, COTA_PANO, CLARO, ESCALA_ROSTO = ('manto', 'forro'), ('luz', 'luz_cheia', 'branca', 'cristal', 'aco', *MARCAS), 1100, {'pele': 1.0, 'cabelo': .70, 'tecido': .84, 'sapatos': .9}, .086
no_rosto = lambda p: (p[:, 1] < -.36) & (p[:, 2] > 4.00) & (np.abs(p[:, 0]) < .74)
paleta = lambda N: 'abcd'[0 if N < 3 else 1 if N < 6 else 2 if N < 9 else 3]
su = lambda t, a, b: np.clip((t - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((t - a) / (b - a), 0, 1))
def material(n, N): return m_parte(n, N)


def brilhos(N):
    """quanto a íris e as pontas do cabelo acendem, e em que cor"""
    return [.12, .15, .18, .24, .28, .32, .40, .48, .60, .80][N], [0, 0, 0, 0, 0, .04, .10, .16, .22, .34][N], '#ffc24a', '#ff9a78'


def pesos(n, p):
    """quanto cada osso manda em cada ponto da peça"""
    from esqueleto_kravenox import d_tubo
    p = np.asarray(p, F); x, y, z = p.T
    if n == 'sapatos': return {'pe_e': (x < 0).astype(F), 'pe_d': (x >= 0).astype(F)}
    if n == 'pele': c = su(z, 3.74, 4.04); mao = z < 3.44; meio = np.abs(x) < .56; return {'cabeca': c * (~mao | meio), 'tronco': (1 - c) * (~mao | meio), 'mao_d': (mao & ~meio & (x > 0)).astype(F), 'mao_e': (mao & ~meio & (x < 0)).astype(F)}
    if n == 'cabelo':      # as costas balançam em três partes; a trança e as mechas da frente acompanham a cabeça e pousam no peito
        fr = 1 - su(y, -.30, .06); a, b, c = su(-z, -4.45, -3.70), su(-z, -3.40, -2.60), su(-z, -2.25, -1.45); t = su(-z, -4.00, -3.25) * .85; return {'cabeca': (1 - a) * (1 - fr) + fr * (1 - t), 'tronco': fr * t, 'cauda1': a * (1 - b) * (1 - fr), 'cauda2': a * b * (1 - c) * (1 - fr), 'cauda3': a * b * c * (1 - fr)}
    ve = (np.sqrt((x / rvx(z)) ** 2 + ((y - .03) / rvy(z)) ** 2) - 1) * .5; D = {s: d_tubo(p, [o, (np.array(o) + c) / 2 + (0, .02, .04), c, (np.array(c) + q) / 2, q], R_D if s == 'd' else R_E) for s, (o, c, q) in MANGAS.items()}; T = [ve, D['e'][0], D['d'][0]]; m = np.min(T, 0); e = [np.exp(-np.clip(k - m, 0, 9) / .06) for k in T]; so = sum(e); e = [k / so for k in e]; h = su(z, 2.25, 2.75); k = su(-z, -1.95, -.30) * .55 * (1 - h); l = su(x, -.42, .42); W = {'tronco': e[0] * h, 'quadril': e[0] * (1 - h) * (1 - k), 'perna_e': e[0] * (1 - h) * k * (1 - l), 'perna_d': e[0] * (1 - h) * k * l}
    for s, i in (('e', 1), ('d', 2)): t = su(D[s][1], .36, .62); W['braco_' + s], W['mao_' + s] = e[i] * (1 - t), e[i] * t
    return W


def faixas(N):
    """uma régua de cor e uma de brilho para cada material dos adornos"""
    from menina_glb import lin, hexa
    x = np.linspace(0, 1, 256)[:, None]; Lh = lambda h: lin(hexa(h)); g = lambda q: np.stack([np.interp(x[:, 0], [p for p, _ in q], [Lh(c)[i] for _, c in q]) for i in range(3)], 1); lz = g([(0, '#a03c28'), (.5, '#ff8a62'), (.62, '#ff9c78'), (1, '#ffe4d6')]); mt = ('#4a3a7c', '#7664ae') if N < 6 else ('#52408c', '#8472c4') if N < 9 else ('#7260ac', '#b4a4e4')
    d = {'luz': (lz * .16, lz * np.interp(x, [0, .9], [.42, .80])), 'luz_cheia': (Lh('#ff8a62') * .10, (Lh('#ff9a76') * (1 - x) + Lh('#ffeadc') * x) * .82), 'branca': (Lh('#ffd8c4') * .16, g([(0, '#ffb89a'), (.4, '#ffe8dc'), (1, '#ffffff')]) * .92), 'cristal': (g([(0, '#7a62bc'), (.6, '#c9bcec'), (1, '#f4eeff')]) * .72, g([(0, '#20123c'), (.5, '#54408c'), (1, '#c8a8c8')]) * .55), 'ouro': (g([(0, '#8a5c1c'), (.6, '#cf9438'), (1, '#f4c468')]), g([(0, '#241404'), (1, '#6a4410')])), 'corrente': (g([(0, '#a8a0ba'), (1, '#efeaf6')]) * .9, x * 0 + Lh('#a86a58') * (.08 if N < 2 else .36)), 'chapa': (g([(0, '#d8a040'), (.32, '#d8a040'), (.38, '#cdc4da'), (.48, '#cdc4da'), (.52, '#8678a0'), (.58, '#8678a0'), (.63, '#d4ccdf'), (1, '#ece7f4')]) * .88, x * 0 + Lh('#0a0810')), 'aco': (g([(0, '#8e86a4'), (.5, '#b4aeca'), (1, '#ffffff')]) * .85, g([(0, '#0a0810'), (.5, '#141020'), (1, '#ffb498')]) * (.35 + .05 * N)), 'couro': (g([(0, '#4a3568'), (1, '#7a5f9c')]), x * 0), 'pluma': (g([(0, '#c4b8d6'), (.45, '#f2ecfa'), (.72, '#fdf6fa'), (1, '#ffbea4')]) * .84, g([(0, '#04040a'), (.66, '#0a080e'), (1, '#c05a3c')]) * (.7 + .1 * (N - 7))), 'manto': (g([(0, mt[1]), (.5, mt[0]), (1, mt[1])]), x * 0 + Lh('#0c0818')), 'forro': (g([(0, '#b06880'), (1, '#f4ac94')]) * .85, x * 0 + Lh('#1c0a0c'))}
    for k, (a, b) in MARCAS.items(): d[k] = (Lh(a) * .22, (Lh(a) * (1 - .30 * x) + Lh(b) * .30 * x) * .74)      # no jogo a cor forte some se clarear demais
    return d


def animacoes():
    S = lambda t, k=1, f=0.0: math.sin(2 * math.pi * (t * k + f)); cab = lambda t, a, k=1, b=0.0: {'cauda1': (b + a * .5 * S(t, k), 0, a * .5 * S(t, k, .2)), 'cauda2': (b * .8 + a * .8 * S(t, k, -.12), 0, a * .6 * S(t, k, .08)), 'cauda3': (b * .6 + a * 1.1 * S(t, k, -.24), 0, a * .7 * S(t, k, -.04))}
    parado = lambda t: ({'tronco': (.9 * S(t), 0, 0), 'cabeca': (-1.0 * S(t, 1, -.08) + 1, .8 * S(t, 1, .2), 1.4 * S(t, 1, .1)), 'braco_e': (1.4 * S(t), 1.8 * S(t, 1, -.1), 0), 'mao_e': (-2.6 * S(t, 1, -.15), 0, 0), 'braco_d': (-1.0 * S(t, 1, -.05), 0, 0), 'mao_d': (-1.8 * S(t, 1, -.1), 0, 0), 'asa_e': (0, 5 * S(t, 1, -.05), 6 * S(t)), 'asa_d': (0, -5 * S(t, 1, -.05), -6 * S(t)), 'saia': (0, 0, 16 * S(t)), **cab(t, 2.8)}, .016 * S(t), .12 * S(t, 1, .25))
    andando = lambda t: ({'perna_e': (-22 * S(t), 0, 0), 'perna_d': (22 * S(t), 0, 0), 'pe_e': (10 * S(t, 1, .18), 0, 0), 'pe_d': (-10 * S(t, 1, .18), 0, 0), 'braco_e': (9 * S(t), 3, 0), 'mao_e': (-4 + 5 * S(t, 1, -.1), 0, 0), 'braco_d': (-7 * S(t) - 4, 0, 0), 'mao_d': (-5 + 3 * S(t, 2), 0, 0), 'quadril': (3, 2.0 * S(t), 5 * S(t)), 'tronco': (3, -2 * S(t), -7 * S(t)), 'cabeca': (-5, 0, 3 * S(t)), 'asa_e': (0, 4 * S(t, 2), 7 * S(t, 2)), 'asa_d': (0, -4 * S(t, 2), -7 * S(t, 2)), 'saia': (3 * S(t, 2), 0, 8 * S(t)), **cab(t, 3.6, 2, 8)}, .05 * abs(S(t)) - .02, .06 * S(t, 2))
    def golpe(t):      # ergue a lâmina por cima do ombro, avança um passo e corta de cima para baixo
        k = [(0, 0), (.30, 1), (.38, 1), (.52, 2), (.64, 2), (1, 0)]
        def v(a, b, c): q = (a, b, c); i = next(i for i in range(len(k) - 1) if t <= k[i + 1][0] + 1e-6); u = (t - k[i][0]) / (k[i + 1][0] - k[i][0]); u = u * u * (3 - 2 * u); return q[k[i][1]] * (1 - u) + q[k[i + 1][1]] * u
        return ({'braco_d': (v(0, -34, 16), v(0, 4, -6), v(0, 10, 8)), 'mao_d': (v(0, -46, 66), v(0, 0, -8), v(0, 6, 22)), 'braco_e': (v(0, -8, 26), v(0, 10, 30), 0), 'mao_e': (v(0, -14, -20), 0, 0), 'quadril': (v(0, -4, 10), 0, v(0, -14, 16)), 'tronco': (v(0, -10, 16), 0, v(0, -18, 24)), 'cabeca': (v(0, 8, -14), 0, v(0, 24, -32)), 'perna_e': (v(0, 5, 14), 0, 0), 'perna_d': (v(0, -6, -20), 0, 0), 'pe_d': (v(0, 6, 10), 0, 0), 'asa_e': (0, v(0, 16, -12), v(0, 14, -18)), 'asa_d': (0, v(0, -16, 12), v(0, -14, 18)), 'saia': (0, 0, v(0, -34, 48)), 'cauda1': (v(0, -5, 14), 0, v(0, 9, -10)), 'cauda2': (v(0, -7, 17), 0, v(0, 10, -12)), 'cauda3': (v(0, -9, 21), 0, v(0, 11, -15))}, v(0, .03, -.06), v(0, .4, .1))
    return [('parado', 72, 6, parado), ('andando', 30, 3, andando), ('atacando', 27, 1, golpe)]


def monta(N, ps):
    e = TAM[N]; g = {}
    for n in ps: o = objeto(n, ps[n], m_parte(n, N, e)); o.scale = (e, e, e)
    for m, mat, osso, grupo in pecas(N): g.setdefault(mat, []).append(m)
    for mat, l in g.items(): J = junta([(np.asarray(q[0], F), q[1] if mat in ('manto', 'forro', 'chapa') else fora(q[0], q[1]), {'comp': np.asarray(q[2]['comp'], F)}) for q in l]); o = objeto(mat, J, m_peca(mat, N), liso=mat in ('ouro', 'corrente', 'chapa', 'manto', 'forro', 'couro', 'pluma')); o.scale = (e, e, e)


if __name__ == '__main__':
    ps = guarda(arg('passo', '0.024')); N = int(arg('forma', '9')); S = arg('saida', '/tmp'); os.makedirs(S, exist_ok=True); W = int(arg('w', '900'))
    for v in arg('vistas', 'frente').split(','):
        limpa(); monta(N, ps); g = {'frente': 0, 'lado': 90, 'costas': 180, 'tres': -17}[v]; estudio_mae(g, (0, .4, 3.4)); fotografa(f'{S}/{v}.png', W, W, (0, .5 if v == 'lado' else 0, 4.60 if v == 'tres' else 4.95), 11.2 if v == 'tres' else 11.88, int(arg('am', '20')), float(g), float(arg('cima', '0')))
