# Kravenox, nível 20: "Casca de Breu". Não é armadura de gente: é a casca dele, trocada no Abismo. Lâminas que se cobrem como as de um tatu, espinho torto e sem par,
# pata de garra grossa, vermelho só na rachadura. (O Abismo Carmesim é cristal de quina reta; a Noite Vermelha é bicho com dente. Aqui é couro de pedra e chifre.)
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'reliquias', 'fonte'))
from rbase import *
PI = np.pi
def _casca(f=1.5, esc=2.3, larg=.034, onde=None): return m_brasa('#070609', '#201c23', ('#960a04', '#ff3c10'), larg, esc, f, onde, .10, 0.0, (.30, .58), '#5a5058', .45)
def _chifre(f=1.2, onde=None): return m_brasa('#0a0809', '#2a2226', ('#8a0804', '#ff3a10'), .026, 3.4, f, onde, .06, 0.0, (.30, .55), '#9a7a74', .45)
def _couro(): return m_couro('#0a0608', '#241619', '#6a4446')
def _luz(k=1.0, t=1.1): vitrine((0, 0, 0), t, k, c_borda='#d8c8d4', c_borda2='#d0402c')
def _torto(b, d, h, r, s, m=20, n=22):
    """espinho que nasceu torto: a ponta foge para um lado, e às vezes quebrou"""
    rs = np.random.RandomState(s); b, d = np.array(b, F), np.array(d, F); d /= np.linalg.norm(d); w = np.cross(d, (0, 1, .1)); w /= np.linalg.norm(w); k = rs.uniform(.10, .22) * (1 if s % 2 else -1) * h; return espinho(tuple(b - d * r * .5), tuple(b + d * h + w * k), r, tuple(-w * k * .9 + np.array((0, rs.uniform(-.04, .04), 0))), m, n)
def _lasca(a, s, f=.03): return f * (lascas(a, s, 5) - .5)


def krav20_arma():
    """Espinho Solto: caiu das costas dele e continuou crescendo, cada vez mais torto"""
    P = [(.02, 0, -.30), (.10, 0, .16), (-.06, .02, .66), (.16, 0, 1.16), (-.02, -.02, 1.68), (.20, 0, 2.30)]; r = [.200, .205, .175, .140, .095, .006]; c = curva(P, 60); n = len(c); t = np.linspace(0, 1, n); R = np.interp(t, np.linspace(0, 1, 6), r); tg = np.gradient(c, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); u = np.cross(tg, (0, 1, 0)); u /= np.linalg.norm(u, axis=1, keepdims=True); w = np.cross(tg, u); a = np.linspace(0, 2 * PI, 60, endpoint=False)
    sul = 1 + .085 * np.cos(a[None] * 6 + t[:, None] * 5) * (1 - t[:, None] ** 3) + .030 * np.sin(t[:, None] * 95 + np.sin(a[None] * 3)) * np.clip(1.2 - t[:, None] * 1.3, 0, 1); G = c[:, None] + (u[:, None] * np.cos(a)[None, :, None] + w[:, None] * np.sin(a)[None, :, None] * .82) * (R[:, None] * sul)[..., None]; objeto('espinho', pano(G, fecha=True), _casca(1.6, 2.6, .036, (2, 2.1, .1))); S = []
    for k, (i, l, h, q) in enumerate(((.20, -1, .52, .092), (.33, 1, .62, .088), (.47, -1, .46, .076), (.60, 1, .40, .062), (.73, -1, .30, .048), (.26, 1, .26, .055))): j = int(i * (n - 1)); d = u[j] * l * 1.0 + tg[j] * (.62 if k != 5 else -.3) + np.array((0, (-.35 if k % 2 else .20), 0)); S.append(_torto(c[j] + u[j] * l * R[j] * .7, d, h, q, 3 + k))
    # a raiz: a casca que rasgou junto quando ele se soltou
    for k, g in enumerate(np.linspace(0, 2 * PI, 9, endpoint=False)): d = np.array((math.cos(g), math.sin(g), -1.15 - .5 * (k % 3) / 2)); b = np.array((.02 + math.cos(g) * .12, math.sin(g) * .10, -.24)); S.append(ponta(tuple(b), tuple(b + d / np.linalg.norm(d) * (.30 + .10 * ((k * 2) % 3))), .115, .045, (math.cos(g) * .05, math.sin(g) * .05, 0), (-math.sin(g), math.cos(g), 0), 14, 14, 1.1, .7))
    objeto('lados', solta(S), _chifre(1.3)); objeto('nervo', solta([raiz([(.02 + x * .3, y, -.26), (.02 + x, y * 1.4, -.50), (.02 + x * 1.7, y, -.74 - z)], [.030, .022, .006], 5 + k, 4, .2, 6, .16, 8, 12) for k, (x, y, z) in enumerate(((-.10, -.05, .10), (.02, -.08, .24), (.12, .03, .04)))]), m_couro('#1a0506', '#4a1012', '#9a4a40', (.25, .45)))
    f = lambda q: np.array((float(np.interp(q, t, c[:, 0])), float(np.interp(q, t, c[:, 1])), float(np.interp(q, t, c[:, 2])))); objeto('tira', solta([tiras_enroladas(lambda q: f(.035 + q * .155), lambda q: (.218 - .010 * q, .196 - .010 * q), 6, .085, 3, .014), ponta_de_faixa(tuple(f(.10) + (.19, -.06, 0)), (.55, -.10, -.55), .50, .080, 4, .45)]), _couro()); luz('POINT', (.0, -.5, .3), (0, 0, 0), .8, '#ff2a10', .1); gira_tudo(34); _luz(); foto(arg('saida'), lado=-10, cima=6)


def krav20_armadura():
    """Casca do Abismo Raso: ela fecha no peito como uma mão. O lado esquerdo cresceu mais"""
    ca = _casca(1.5, 1.9); L = [costas()]; objeto('forro', forro(), m_breu())
    for k in range(7):      # as lâminas da barriga: cada uma sai de baixo da outra
        z0, h = .16 - .150 * k, .235; a = np.linspace(-1.86, 1.86, 130); v = lambda u: z0 - h * u - .115 * np.cos(a * .9) + .03 * np.sin(a * 3 + k) + _lasca(a, k * 3 + 1, .050) * u; L.append(placa(np.array([no_tronco(a, np.clip(v(u), -1.2, .8), np.full(130, .030 + .058 * u - .003 * k)) for u in (0, .35, .7, 1)]), .034))
    for l in (-1, 1):      # as duas placas do peito, que se encontram em V
        A, U = np.meshgrid(np.linspace(.035, 1.72, 90), np.linspace(0, 1, 40)); topo = np.where(A < .55, .52 + .30 * (A / .55) ** 1.5, np.where(A < .95, .82, .82 - .46 * liso((A - .95) / .6))); pe = -.17 + .34 * (A / 1.72) ** 1.2 + _lasca(A, 4 + l, .045); L.append(placa(no_tronco(l * A, topo + (pe - topo) * U, .062 + .050 * U + .030 * np.exp(-((A - .55) / .30) ** 2) * np.sin(U * PI)), .050))
    for l, R, n in ((-1, (.62, .64, .50), 5), (1, (.50, .54, .40), 4)):      # ombros: a mesma casca, um maior que o outro
        for k in range(n): m = casca((.74 * l, .02, .44 - .014 * k), tuple(q * (1.04 - .014 * k) for q in R), -34 + 21 * k, -34 + 21 * k + 39, -88, 88, 9, l, .09, 26, 90, .040); L.append(m)
    objeto('casca', solta(L, 0), ca); S = []
    for x, y, z, dx, dz, h, r, s in ((-.62, .10, .84, -.34, 1, .98, .150, 3), (-.90, .06, .74, -.80, .86, .82, .135, 5), (-1.16, .02, .52, -1, .42, .60, .115, 7), (-.36, .22, .84, -.06, 1, .66, .120, 9), (.52, .10, .76, .22, 1, .58, .120, 4), (.82, .06, .68, .66, .80, .72, .120, 6), (1.04, .02, .48, 1, .28, .42, .095, 8), (.26, .26, .82, .10, 1, .48, .100, 10), (-1.02, -.30, .46, -.72, .30, .34, .080, 11), (.88, -.30, .44, .70, .20, .28, .070, 12)): S.append(_torto((x, y, z), (dx, -.10 + .25 * (y > .15), dz), h, r, s))
    for a, z, h, s in ((-1.15, -.28, .26, 13), (1.20, -.20, .20, 14), (-1.32, -.58, .22, 15), (1.30, -.52, .27, 16), (-.98, -.84, .20, 17), (1.05, -.80, .22, 18)): b = no_tronco(a, z, .06); S.append(_torto(b, (math.sin(a), -.45, -.30), h, .062, s, 14, 14))
    objeto('espinhos', solta(S), _chifre(1.3)); L = []      # as pontas de baixo: escamas compridas, no lugar da saia
    for k, g in enumerate((-1.45, -.92, -.42, .10, .60, 1.12, 1.62)): b = no_tronco(g, -.86, .03); L.append(ponta(tuple(b), tuple(b + np.array((math.sin(g) * .16, -math.cos(g) * .10, -(.40 + .13 * math.cos(g * 1.2) + .06 * (k % 2))))), .185, .055, (math.sin(g) * .06, -math.cos(g) * .06, 0), (math.sin(g), -math.cos(g), 0), 22, 20, 1.0, .75))
    objeto('escamas', solta(L), ca); objeto('risca', solta([_no_tronco_fio([(0, .46), (.02, .20), (-.02, .02), (.015, -.14)], [.006, .020, .024, .004], .072)]), m_luz('#ff2a0c', 3.2)); luz('POINT', (0, -.75, .15), (0, 0, 0), 1.0, '#ff2a10', .1); _luz(); foto(arg('saida'), lado=-16, cima=8)
def _no_tronco_fio(pts, r, o): P = curva([(a, z, 0) for a, z in pts], 10); return tubo_malha_(no_tronco(P[:, 0], P[:, 1], np.full(len(P), o)), r, 8)


def _pata():
    """a mão dele: três dedos grossos e o polegar, e no lugar da unha uma garra do tamanho do dedo"""
    V = Volume((-.66, -.66, -1.10), (.60, .40, .98), .0125); V.tubo([(0, .02, .92), (0, .02, .50), (0, .01, .10), (0, 0, -.10)], [.300, .275, .205, .215], .05); V.bola((0, -.01, -.30), (.315, .185, .300), .10); D = []
    for x, dx, h, r in ((-.215, -.24, .32, .108), (.0, -.02, .37, .116), (.215, .22, .31, .108)): p = [np.array((x, -.03, -.46)), np.array((x + dx * .35, -.10, -.46 - h * .55)), np.array((x + dx * .62, -.24, -.46 - h * .95))]; V.tubo([tuple(q) for q in p], [r * 1.10, r, r * .92], .05); V.bola(tuple(p[1]), r * 1.12, .03); D.append((p, r))
    p = [np.array((-.27, -.04, -.18)), np.array((-.46, -.13, -.30)), np.array((-.52, -.26, -.46))]; V.tubo([tuple(q) for q in p], [.115, .104, .092], .05); D.append((p, .100)); V.D += (.007 * V.ruido(.12, 4, 4)).astype(F); return V.malha(), D


def krav20_luvas():
    """Garras de Breu: ele não calça luva; a casca é que cresce por cima da mão"""
    B, D = _pata(); ca, ch = _casca(1.4, 2.6), _chifre(1.4); G = [espinho(tuple(p[2] - (p[2] - p[1]) * .25), tuple(p[2] + np.array((p[2][0] * .16, -.20, -.40)) * (1.0 if k != 3 else .78)), r * .90, (p[2][0] * .10, -.13, .02), 22, 24) for k, (p, r) in enumerate(D)]; L = []; R = lambda z: np.interp(z, [-.2, .05, .30, .60, .95], [.225, .235, .275, .315, .345])
    for k in range(5): z0, h = .92 - .195 * k, .275; a = np.linspace(-2.25, 2.25, 100); z = lambda u: z0 - h * u - .070 * np.cos(a * .8) + _lasca(a, k * 5 + 2, .045) * u; L.append(placa(np.array([np.stack([np.sin(a) * (R(z(u)) + .012 + .050 * u), .02 - np.cos(a) * (R(z(u)) + .012 + .050 * u), z(u)], 1) for u in (0, .35, .7, 1)]), .032))
    for k in range(3):      # o dorso, na mesma casca: três lâminas curvas até a raiz dos dedos
        z0 = .06 - .165 * k; a = np.linspace(-1.75, 1.75, 90); zz = lambda u: z0 - .25 * u - .075 * np.cos(a) + _lasca(a, k * 7 + 3, .040) * u; w = lambda u: (.292 + .030 * k + .042 * u, .185 + .014 * k + .046 * u); L.append(placa(np.array([np.stack([np.sin(a) * w(u)[0], -.005 - np.cos(a) * w(u)[1], zz(u)], 1) for u in (0, .35, .7, 1)]), .030))
    for p, r in D:      # um anel de casca em cada junta
        q, e = (p[1] + p[0]) / 2, (p[2] - p[0]) / np.linalg.norm(p[2] - p[0]); x = np.cross(e, (0, 1, 0)); x /= np.linalg.norm(x); y = np.cross(e, x); a = np.linspace(-2.0, 2.0, 40); s = -1 if (y @ np.array((0, -1, 0))) < 0 else 1; L.append(placa(np.array([q + e * (u - .5) * .17 + (x * np.sin(a)[:, None] + y * s * np.cos(a)[:, None]) * (r * (1.10 + .22 * u)) for u in (0, .5, 1)]), .020))
    S = [_torto((.27, .02, .78), (1, -.05, .75), .62, .098, 3), _torto((.27, .0, .50), (1, -.15, .55), .50, .088, 6), _torto((.24, -.02, .24), (1, -.20, .30), .36, .072, 9), _torto((-.24, .02, .66), (-1, -.1, .8), .34, .070, 4)] + [_torto((x, -.20, -.30 - .05 * abs(x)), (x * .8, -1, .35), .22, .056, 11 + k, 14, 14) for k, x in enumerate((-.17, .01, .18))]
    par_de_luvas([([B], _couro(), 0), (L, ca, 0), (G + S, ch, 0)], (.52, .02, .02), (4, 6, 14), boca=(.285, .90)); [luz('POINT', (.5 * l, -.8, -.7), (0, 0, 0), .8, '#ff3418', .2) for l in (-1, 1)]; _luz(); foto(arg('saida'), lado=-12, cima=8)


def krav20_botas():
    """Passos Fundos: três garras em cada pé, e a marca fica na pedra"""
    V = Volume((-.56, -1.02, -.32), (.56, .52, 1.36), .0135); V.tubo([(0, .06, 1.30), (0, .09, .84), (0, .06, .42), (0, .04, .10), (0, .02, -.04)], [.262, .292, .225, .200, .220], .06); V.bola((0, -.16, -.10), (.245, .330, .175), .12); D = []
    for x, dx, h, r in ((-.150, -.22, .40, .112), (.0, .0, .50, .120), (.150, .22, .40, .112)): p = [np.array((x, -.34, -.12)), np.array((x + dx * .45, -.34 - h * .55, -.12)), np.array((x + dx * .85, -.34 - h, -.18))]; V.tubo([tuple(q) for q in p], [r * 1.15, r * 1.05, r * .90], .06); D.append((p, r))
    V.D += (.007 * V.ruido(.12, 3, 4)).astype(F); z = V.eixos[2][None, None, :]; V.D = np.maximum(V.D, -(z + .255)); B = V.malha(); ca, ch = _casca(1.4, 2.4), _chifre(1.4); L = []
    for k in range(5): z0, h = 1.30 - .225 * k, .315; a = np.linspace(-2.05, 2.05, 100); R = lambda q: np.interp(q, [-.1, .16, .45, .78, 1.35], [.235, .222, .252, .305, .290]); zz = lambda u: z0 - h * u - .085 * np.cos(a * .8) + _lasca(a, k * 5 + 1, .050) * u; L.append(placa(np.array([np.stack([np.sin(a) * (R(zz(u)) + .010 + .055 * u), .07 - np.cos(a) * (R(zz(u)) + .010 + .055 * u), zz(u)], 1) for u in (0, .35, .7, 1)]), .034))
    for k in range(3): s0 = .05 + .20 * k; a = np.linspace(-1.75, 1.75, 60); L.append(placa(np.array([np.stack([np.sin(a) * (.245 + .028 * u - .012 * k), np.full(60, -.02 - (s0 + .26 * u) * .86) - .05 * np.cos(a), -.115 + np.cos(a) * (.205 - .060 * (s0 + .26 * u) + .026 * u)], 1) for u in (0, .5, 1)]), .028))      # o peito do pé
    G = [espinho(tuple(p[2] - (p[2] - p[1]) * .3), tuple(p[2] + np.array((p[2][0] * .32, -.31, -.05))), r * .92, (0, -.03, .11), 22, 22) for p, r in D] + [_torto((0, -.24, 1.16), (0, -.75, 1), .58, .110, 3), _torto((.17, -.20, .92), (.6, -.8, .7), .36, .080, 6), _torto((-.17, -.20, .96), (-.7, -.8, .6), .30, .074, 9), _torto((0, .32, .66), (.05, 1, .7), .46, .092, 4), _torto((0, .27, .30), (-.05, 1, .55), .36, .080, 7), _torto((0, .22, -.10), (0, 1, .30), .34, .085, 5)]
    par_de_botas([([B], _couro(), 0), (L, ca, 0), (G, ch, 0)], (((-.36, -.12, 0), (0, 0, 7)), ((.42, -.04, 0), (0, 0, -11)))); luz('POINT', (.05, -1.1, .4), (0, 0, 0), .8, '#ff3418', .3); _luz(); foto(arg('saida'), lado=-24, cima=9)


def krav20_anel():
    """Anel de Espinho: um espinho só, que deu a volta no dedo e passou por cima da própria raiz"""
    n = 300; t = np.linspace(0, 1, n); fim = np.clip((t - .80) / .20, 0, 1); a = np.radians(66) - t * 2 * PI * 1.17; r = .62 + .56 * fim ** 1.7 + .03 * np.sin(t * 11); y = .07 - .33 * liso((t - .45) / .45); c = np.stack([np.cos(a) * r, y, np.sin(a) * r], 1); R = np.interp(t, [0, .05, .25, .55, .80, .93, 1], [.150, .200, .172, .130, .098, .052, .004]); tg = np.gradient(c, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); u = np.cross(tg, (0, 1, 0)); u /= np.linalg.norm(u, axis=1, keepdims=True); w = np.cross(tg, u); g = np.linspace(0, 2 * PI, 44, endpoint=False); s = 1 + .10 * np.cos(g[None] * 5 + t[:, None] * 9) * (1 - t[:, None] ** 2) + .030 * np.sin(t[:, None] * 120); objeto('espinho', pano(c[:, None] + (u[:, None] * np.cos(g)[None, :, None] + w[:, None] * np.sin(g)[None, :, None]) * (R[:, None] * s)[..., None], fecha=True), _casca(1.6, 3.4, .034)); S = []
    for k, (q, h, rr) in enumerate(((.15, .34, .070), (.29, .26, .060), (.43, .30, .058), (.57, .22, .050), (.70, .26, .048))): j = int(q * (n - 1)); e = np.array((math.cos(a[j]), -.25 + .5 * (k % 2), math.sin(a[j]))) + tg[j] * .50; S.append(_torto(c[j] + np.array((math.cos(a[j]), 0, math.sin(a[j]))) * R[j] * .6, e, h, rr, 3 + k, 14, 16))
    for k, q in enumerate(np.linspace(0, 2 * PI, 8, endpoint=False)): d = -tg[0] + (u[0] * math.cos(q) + w[0] * math.sin(q)) * .85; S.append(ponta(tuple(c[0] + tg[0] * .04 + (u[0] * math.cos(q) + w[0] * math.sin(q)) * .10), tuple(c[0] + d * (.24 + .09 * (k % 3))), .095, .036, (0, 0, 0), tuple(np.cross(d, tg[0]) + 1e-3), 12, 14))      # a raiz arrancada
    objeto('lados', solta(S), _chifre(1.5)); objeto('nervo', solta([raiz([tuple(c[0] + tg[0] * .06), tuple(c[0] - tg[0] * .16 + (x, y_, 0)), tuple(c[0] - tg[0] * .30 + (x * 2.6, y_ * 2, z))], [.026, .018, .005], 4 + k, 4, .2, 6, .16, 8, 10) for k, (x, y_, z) in enumerate(((.05, -.04, .05), (-.04, .03, .09), (.0, -.05, -.06)))]), m_couro('#1a0506', '#4a1012', '#9a4a40', (.25, .45)))
    luz('POINT', (0, -.6, .3), (0, 0, 0), .5, '#ff3a18', .1); _luz(); foto(arg('saida'), lado=-24, cima=14)


def krav20_colar():
    """Dente de Sombra: de quem era, ele não conta"""
    E = [(.02, .04, .50), (.06, .0, .16), (.05, -.05, -.26), (-.06, -.09, -.66), (-.26, -.10, -1.04)]; c = curva(E, 50); n = len(c); t = np.linspace(0, 1, n); R = np.interp(t, [0, .10, .40, .75, 1], [.170, .250, .215, .125, .004]); tg = np.gradient(c, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); u = np.cross(tg, (0, 1, 0)); u /= np.linalg.norm(u, axis=1, keepdims=True); w = np.cross(tg, u); g = np.linspace(0, 2 * PI, 60, endpoint=False); s = 1 + .035 * np.cos(g[None] * 9 + t[:, None] * 2) * (1 - t[:, None]) + .018 * np.sin(t[:, None] * 70); objeto('dente', pano(c[:, None] + (u[:, None] * np.cos(g)[None, :, None] + w[:, None] * np.sin(g)[None, :, None] * .78) * (R[:, None] * s)[..., None], fecha=True), _casca(1.9, 2.5, .046, (2, .55, -1.0))); K = []
    for k, q in enumerate(np.linspace(0, 2 * PI, 8, endpoint=False)): b = np.array((.02 + math.cos(q) * .16, .04 + math.sin(q) * .13, .48)); K.append(_torto(b, (math.cos(q) * .55, math.sin(q) * .55, 1), .24 + .09 * (k % 3), .062, 3 + k, 14, 14))      # a raiz do dente, ainda com casca
    objeto('raiz', solta(K), _chifre(1.4)); co = _couro(); objeto('tira', solta([tiras_enroladas(lambda q: np.array((.02 + .02 * q, .03, .46 - .20 * q)), lambda q: (.215 + .03 * q, .185 + .02 * q), 5, .060, 3, .012), aro((.02, .02, .64), .075, .030, 'y')]), co); P = lambda l: [(.02 + .05 * l, .02, .70), (.02 + .30 * l, .05, .92), (.02 + .52 * l, .05, 1.20), (.02 + .66 * l, .02, 1.58)]; objeto('cordao', solta([tubo_([tuple(np.array(q) + (.016 * math.cos(o), .016 * math.sin(o), 0)) for q in P(l)], [.030, .030], 8, 12) for l in (-1, 1) for o in (0, 2.1, 4.2)]), co); S = []
    for l in (-1, 1):
        d = curva(P(l), 20)
        for k, (q, h) in enumerate(((.24, .30), (.45, .23), (.66, .18))): j = int(q * (len(d) - 1)); S.append(_torto(d[j], (.25 * l, -.25, -1), h * (1.15 if l < 0 else .9), .050, 5 + k + (l > 0) * 7, 14, 14)); S.append(poe(aro((0, 0, 0), .040, .016, 'z'), tuple(d[j])))
    objeto('espinhos', solta(S), _chifre(1.2)); luz('POINT', (0, -.6, -.2), (0, 0, 0), .8, '#ff3418', .1); _luz(); foto(arg('saida'), lado=-14, cima=5)
