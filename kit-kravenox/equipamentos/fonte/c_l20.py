# Lyra, nível 20: "Cantiga Pequena". Ela é uma criança: lã, pano largo e comprido, fita, junco e um fio de prata. Nada de armadura, nada justo, nada de brilho de brinquedo.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'reliquias', 'fonte'))
from rbase import *
from c_h20 import _fita, _desfiado
PI = np.pi
def _la(t=95): return m_tecido('#0c1a30', '#2c4c76', '#5c84ac', trama=t)
def _pano(): return m_tecido('#0c1e3c', '#2f5c90', '#4a7aae', trama=170)
def _cru(): return m_tecido('#4a4438', '#9a907a', '#d2c8b0', trama=120)
def _prata(): return m_prata('#4a5a74', '#a8bcd8', '#ffffff')
def _gota(): return m_cristal('#041c3a', '#58b4f0', .50, .55, .16, .22)
def _luz(k=.95, t=1.1): vitrine((0, 0, 0), t, k, c_chave='#fff4e6', c_borda='#d4e6ff', c_borda2='#8cc0f4')
SINAL = ([(-.5, 0), (0, .6), (.5, 0)], [(-.4, .5), (.4, .5), (.4, -.4)], [(0, .7), (0, -.6)], [(-.5, -.4), (-.1, .5), (.3, -.4), (.55, .2)], [(.45 * math.cos(g), .5 * math.sin(g)) for g in np.linspace(.4, 5.9, 12)])      # sinais inventados, os mesmos do Laço da Memória
def _bordado(f, n=9, k=1, t0=.40, dt=.058, larg=.42, r=.0080, lados=(-.020, .020)): return [tubo_malha_([tuple(f(t0 + dt * q - y * .020, x * larg, o)) for x, y in SINAL[(q * 2 + k) % 5]], [r, r], 6) for q in range(n) for o in lados]
def _laco(n, s=1.0, cai=(.9, 1.2), larg=1.0, sem=1):
    """um laço de fita preso no ponto n, olhando para -y. Devolve (pano, bordado, fios soltos)"""
    n = np.array(n, F); A, B, D = [], [], []; pre = lambda k, am: (lambda T, S: am * (np.sin(S * 7.5 + k) + .5 * np.sin(S * 15 + 2 * k + T * 6)) * (np.exp(-(T / .20) ** 2) + np.exp(-((1 - T) / .22) ** 2) + .22) + .010 * s * np.sin(T * 17 + S * 2.4 + k))
    for l, q, v, k, ca in ((-1, 1.0, 10, sem, .0), (1, .92, -15, sem + 3, .10)): A.append(_fita([tuple(n), tuple(n + np.array((l * .30, -.14, .15)) * q * s), tuple(n + np.array((l * .74, -.15, .40 - ca)) * q * s), tuple(n + np.array((l * 1.05, -.02, .20 - ca * 1.6)) * q * s), tuple(n + np.array((l * .92, .12, -.08 - ca)) * q * s), tuple(n + np.array((l * .44, .10, -.10)) * q * s), tuple(n)], lambda t: (.070 + .165 * math.sin(PI * min(1, max(0, t))) ** .60) * s * larg, lambda t, v=v, l=l: 90 + v * math.sin(t * 6.3) + l * 12, 180, 30, .012 * s ** .5, .10, pre(k, .021 * s)))
    for l, v, c, k in ((-1, 22, cai[0], sem + 1), (1, -28, cai[1], sem + 6)): M, f = _fita([tuple(n + (l * .02, .02, 0)), tuple(n + np.array((l * .17 * s, -.08 * s, -.18 * c))), tuple(n + np.array((l * .37 * s, -.04 * s, -.45 * c))), tuple(n + np.array((l * .24 * s, -.12 * s, -.73 * c))), tuple(n + np.array((l * .44 * s, -.05 * s, -1.0 * c)))], lambda t: (.066 + .125 * min(1, t * 3)) * s * larg, lambda t, v=v: 90 + v * math.sin(t * 5 + .6), 200, 28, .011 * s ** .5, .05, (lambda k: lambda T, S: (.024 * np.sin(S * 7.5 + k) * np.exp(-(T / .30) ** 2) + .013 * np.sin(T * 14 + S * 3 + k)) * s)(k), True); A.append(M); D += _desfiado(f, 1.0, k, 20, .12 * s, .0045); B += _bordado(f, 6, k, .46, .075, .42, .0072)
    A.append(_fita([tuple(n + np.array((math.cos(g) * .115, -.02 + math.sin(g) * .150, .01 * math.sin(3 * g))) * s) for g in np.linspace(-.4, 2 * PI + .3, 14)], lambda t: .150 * s, lambda t: 90 + 6 * math.sin(t * 9), 110, 24, .013 * s ** .5, .14, lambda T, S: (.017 * np.sin(S * 8 + 5 * T) + .010 * np.sin(S * 17 - 3 * T)) * s)); return A, B, D
def _trico(P, r=.030, fecha=True):
    """uma carreira de tranca de lã ao longo dos pontos P"""
    c = np.array([tuple(p) for p in P], F); n = len(c); tg = np.gradient(c, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); up = np.array((0, 0, 1.0)); w = np.cross(tg, up); w /= np.maximum(np.linalg.norm(w, axis=1, keepdims=True), 1e-6); b = np.cross(w, tg); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]) / (r * 5.2) * 2 * PI
    return [tubo_malha_(c + w * (np.cos(s + o) * r * .75)[:, None] + b * (np.sin(s + o) * r * .95)[:, None], [r * .80, r * .80], 9) for o in (0, 2.094, 4.189)]


def lyra20_arma():
    """Flauta de Junco: oito juncos da beira do riacho. Cada um guarda uma nota que ela não quer perder"""
    ju = m_madeira('#4a3a1c', '#a08848', '#e2cc90', 3.0, 2); J, N, E = [], [], []; n = 8; rs = np.random.RandomState(4); X = np.linspace(-.63, .63, n); H = np.linspace(1.62, .66, n)
    for k, (x, h) in enumerate(zip(X, H)):
        r = .086 + .004 * math.sin(k * 2.1); z1 = .72 + rs.uniform(-.012, .012); y = .02 * math.sin(k * 1.7); nos = (.34, .72); p = [(r * .70, z1 - .05), (r * .72, z1), (r, z1), (r, z1 - .02)] + [(r * (1 + (.16 if j % 3 == 1 else .0)), z1 - h * q + d) for q in nos for j, d in enumerate((.030, 0, -.030))] + [(r * .98, z1 - h + .03), (r * .60, z1 - h), (.001, z1 - h)]; J.append(torno([(a, b) for a, b in p[::-1]], 40, (x, y, 0), 3)); E.append(poe(pano(np.array([[(math.cos(a) * q, math.sin(a) * q, 0) for a in np.linspace(0, 2 * PI, 24)] for q in (.001, r * .70)])), (x, y, z1 - .045)))
    objeto('juncos', solta(J), ju); objeto('escuro', solta(E), m_breu()); fa = lambda z, w, k: _fita([(-.76, -.02, z - .02), (-.72, -.118, z), (-.35, -.126, z + .010), (0, -.130, z), (.35, -.126, z - .010), (.72, -.118, z), (.76, .02, z), (.70, .122, z), (0, .128, z), (-.70, .122, z), (-.76, .02, z)], lambda t: w, lambda t: 90 + 4 * math.sin(t * 30), 260, 16, .014, .06, lambda T, S: .007 * np.sin(S * 5 + k) + .010 * np.sin(T * 60 + S), True)
    F1, F2 = fa(.42, .085, 1), fa(.06, .070, 3); A, B, D = _laco((-.30, -.175, .42), .52, (.95, 1.30), 1.0, 2); objeto('fita', solta([F1[0], F2[0]] + A), _pano()); objeto('desfiado', solta(D), _pano()); B += [tubo_malha_([tuple(f(t, s, -.018)) for t in np.linspace(.04, .46, 60)], [.0052, .0052], 6) for f in (F1[1], F2[1]) for s in (-.8, .8)]; objeto('fio', solta(B + [poe(aro((0, 0, 0), .040, .010, 'y'), (-.30, -.300, .335))]), _prata()); objeto('gota', cristal((-.30, -.305, .32), (-.29, -.315, .13), .044, 6, 3, .55, .6), _gota(), False); gira_tudo(-20); _luz(); foto(arg('saida'), lado=-12, cima=9)


def _vestido(pa, la, pr, cru):
    """vestido de lã, largo e comprido, em pé como se alguém invisível o usasse: devolve f(a, z) da saia para bordar"""
    m, n = 260, 170; a = np.linspace(-PI, PI, m, endpoint=False); z = np.linspace(.60, -1.62, n)[:, None]; rx = np.interp(z, [-1.62, -1.1, -.55, -.12, .02, .22, .45, .60], [1.02, .82, .60, .43, .41, .45, .44, .30]); ry = rx * np.interp(z, [-1.62, -.12, .3, .6], [.86, .84, .74, .78]); q = np.clip((-.05 - z) / 1.3, 0, 1) ** .8; pr_ = q * (.105 * np.sin(a * 9 + .8 * np.sin(z * 2.1)) + .040 * np.sin(a * 17 + 1.3 + z * 1.6)) + .012 * np.sin(a * 22 + z * 4) * np.exp(-((z + .05) / .16) ** 2); P = lambda aa, zz, rrx, rry, pp, o=0.0: np.stack([np.sin(aa) * (rrx + pp + o), -np.cos(aa) * (rry + pp + o), zz * np.ones_like(aa)], 2); G = P(np.broadcast_to(a, (n, m)), z, rx, ry, pr_); G[:, :, 2] += -.035 * q * np.cos(a * 9) - .02 * q * np.sin(a * 4); objeto('saia', placa(G, .022, True), pa)
    def f(aa, zz, o=0.0):
        i = (.60 - zz) / 2.22 * (n - 1); j = ((aa + PI) / (2 * PI) * m) % m; i0, j0 = int(min(n - 2, max(0, i))), int(j); fi, fj = i - i0, j - j0; j1 = (j0 + 1) % m; p = (G[i0, j0] * (1 - fi) + G[i0 + 1, j0] * fi) * (1 - fj) + (G[i0, j1] * (1 - fi) + G[i0 + 1, j1] * fi) * fj; d = np.array((math.sin(aa), -math.cos(aa), .15)); return p + d / np.linalg.norm(d) * o
    objeto('dentro', pano(np.array([[(math.sin(q_) * r, -math.cos(q_) * r * .8, h) for q_ in np.linspace(-PI, PI, 60)] for r, h in ((.30, .56), (.18, .40), (.001, .34))])), m_breu()); M_ = []
    for l in (-1, 1):      # mangas largas, que passam da mão
        c = curva([(.34 * l, .0, .42), (.56 * l, -.02, .24), (.78 * l, -.08, -.14), (.92 * l, -.16, -.52)], 24); t = np.linspace(0, 1, len(c)); g = np.linspace(0, 2 * PI, 90, endpoint=False); tg = np.gradient(c, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); u = np.cross(tg, (0, 1, 0)); u /= np.linalg.norm(u, axis=1, keepdims=True); w = np.cross(tg, u); R = np.interp(t, [0, .3, .7, 1], [.185, .180, .235, .330])[:, None] * (1 + .10 * np.sin(g * 6 + t[:, None] * 3) * t[:, None] + .05 * np.sin(t[:, None] * 26 + g * 2) * np.sin(t[:, None] * PI)); M_.append(placa(c[:, None] + (u[:, None] * np.cos(g)[None, :, None] + w[:, None] * np.sin(g)[None, :, None]) * R[..., None], .020, True)); M_[-1] = (M_[-1][0], M_[-1][1], M_[-1][2])
        objeto('boca', pano(np.array([c[-6] + (u[-6] * math.cos(q_) + w[-6] * math.sin(q_)) * R[-6].mean() * k for k in (.95, .001) for q_ in np.linspace(0, 2 * PI, 40)]).reshape(2, 40, 3)), m_breu())
    objeto('mangas', solta(M_), pa); return f


def lyra20_armadura():
    """Vestido das Cantigas: a barra tem todas as que ela aprendeu; ainda sobra pano"""
    pa, la, pr = m_tecido('#0a1830', '#274a78', '#5580ac', trama=110), _la(), _prata(); f = _vestido(pa, la, pr, _cru()); B, W = [], []
    for z0, r in ((-1.40, .010), (-1.12, .010)): B.append(tubo_malha_([tuple(f(a, z0, .020)) for a in np.linspace(-PI, PI, 420)], [r, r], 6))
    for k in range(34): a0 = -PI + 2 * PI * k / 34; s = SINAL[(k * 3) % 5]; B.append(tubo_malha_([tuple(f(a0 + x * .085, -1.26 + y * .13, .022)) for x, y in s], [.0105, .0105], 6))
    # o xale de lã nos ombros, em carreiras de trança, e a barra da saia em lã
    for k, (z, r, y) in enumerate(((.60, .335, .0), (.52, .400, .0), (.43, .468, .005), (.33, .535, .01), (.22, .590, .02))): W += _trico([(math.sin(a) * r * (1.02 + .06 * abs(math.sin(a))), -math.cos(a) * r * .84 + y, z - .05 * math.cos(a) - .045 * k * abs(math.sin(a)) ** 2) for a in np.linspace(-PI, PI, 360)], .046)
    W += _trico([tuple(f(a, -1.575, .030)) for a in np.linspace(-PI, PI, 700)], .040); objeto('la', solta(W), la); A, B2, D = _laco((.0, -.50, .30), .40, (.95, 1.25), 1.0, 4); ci = _fita([(math.sin(a) * .455, -math.cos(a) * .385, -.045 + .012 * math.sin(a * 5)) for a in np.linspace(-PI, PI, 24)], lambda t: .060, lambda t: 90, 240, 14, .014, .06, lambda T, S: .008 * np.sin(S * 6 + 9 * T)); objeto('fita', solta(A + [ci]), _pano()); objeto('desfiado', solta(D), _pano()); objeto('prata', solta(B + B2 + [poe(aro((0, 0, 0), .034, .009, 'y'), (.0, -.598, .235))]), pr); objeto('gota', cristal((.0, -.602, .22), (.005, -.612, .04), .040, 6, 3, .55, .6), _gota(), False); BR = []
    for l in (-1, 1):
        for k in range(5): a = l * (.35 + .42 * k); b = np.array((math.sin(a) * .64, -math.cos(a) * .53, .12 - .02 * k)); BR += [tubo_([tuple(b), tuple(b + (math.cos(g) * .020, math.sin(g) * .020, -.06)), tuple(b + (math.cos(g) * .030, math.sin(g) * .030, -.17))], [.012, .011, .007], 6, 5) for g in np.linspace(0, 2 * PI, 9, endpoint=False)]
    objeto('borlas', solta(BR), la); _luz(); foto(arg('saida'), lado=-16, cima=7)


def _tira(n, l, comp, larg, sem):
    """ponta de fita que cai, com a beirada desfiada; devolve (malhas, f)"""
    n = np.array(n, F); M, f = _fita([tuple(n), tuple(n + np.array((l * .05, -.03, -.30 * comp))), tuple(n + np.array((l * .14, .0, -.66 * comp))), tuple(n + np.array((l * .10, -.03, -comp)))], lambda t: larg * (.55 + .45 * min(1, t * 3)), lambda t: 90 + 14 * math.sin(t * 5 + sem), 120, 16, .008, .06, lambda T, S: .006 * np.sin(S * 6 + sem + T * 5), True); return [M] + _desfiado(f, 1.0, sem, 12, .045, .0034), f


def lyra20_luvas():
    """Luvas de Lã Azul: a Mãe fez grandes, para durarem"""
    V = Volume((-.62, -.40, -1.02), (.46, .40, .60), .0115); V.tubo([(0, 0, .50), (0, 0, .20), (0, 0, -.06)], [.235, .225, .235], .05); V.caixa((.02, -.01, -.40), (.225, .100, .300), .12, .09); V.bola((.02, -.02, -.66), (.225, .135, .215), .07); V.tubo([(-.16, -.01, -.10), (-.31, -.03, -.26), (-.37, -.03, -.44), (-.37, -.03, -.50)], [.110, .108, .098, .082], .05); x = V.eixos[0][:, None, None]; z = V.eixos[2][None, None, :]; m = np.abs(((x * 14 + 100) % 1) - .5) * 2; V.D += (.016 * (np.abs(np.sin(z * 40 + m * 2.4)) ** .7 - .6)).astype(F); L = []      # ponto de meia: um V atrás do outro
    for k in range(5): L += _trico([(math.cos(a) * (.262 - .003 * k), math.sin(a) * (.262 - .003 * k), .52 - .085 * k) for a in np.linspace(0, 2 * PI, 220)], .043)
    for x0, r in ((-.085, .026), (.02, .040), (.125, .026)): L += _trico([(x0, -.125 - .040 * math.sin(PI * min(1, q * 1.08)) - (.0 if r < .03 else .008), .08 - .86 * q) for q in np.linspace(0, 1, 170)], r)
    fi, ff = _fita([(math.cos(a) * .300, math.sin(a) * .300, .118) for a in np.linspace(-PI / 2, 1.5 * PI, 22)], lambda t: .036, lambda t: 90, 200, 10, .012, .05, lambda T, S: .005 * np.sin(S * 6 + 9 * T), True); T1, f1 = _tira((.04, -.318, .118), 1, .44, .044, 3); T2, f2 = _tira((-.04, -.318, .118), -1, .34, .044, 6); nó = [poe(bolota_(.050, 20, 14), (0, -.325, .118))]; par_de_luvas([([V.malha()], m_tecido('#0c1a30', '#2c4c76', '#6a94bc', trama=60), 0), (L, _la(120), 0), ([fi] + T1 + T2 + nó, _pano(), 0), (_bordado(f1, 4, 1, .34, .14, .42, .0048) + _bordado(f2, 3, 2, .36, .16, .42, .0048), _prata(), 0)], (.50, .02, .02), (4, 4, 16), boca=(.232, .54)); objeto('cordao', solta(_trico([tuple(p) for p in curva([(-.62, .12, .56), (-.46, .05, .88), (-.16, -.02, .72), (.0, -.05, .63), (.16, -.02, .72), (.46, .05, .88), (.62, .12, .56)], 30)], .022)), _la(140)); _luz(); foto(arg('saida'), lado=-10, cima=9)


def lyra20_botas():
    """Botinhas do Riacho: a lã encolheu com a água fria e ficou do tamanho certo"""
    def pe_l(k, z0, z1, passo):
        V = Volume((-.42, -.90, -.34), (.42, .46, .92), passo); z = V.eixos[2][None, None, :]
        if z1 > .3: V.tubo([(0, .07, .80), (0, .08, .42), (0, .06, .10)], [.245, .225, .220], .06)
        V.bola((0, .06, -.06), (.225 + k, .250 + k, .200), .10); V.bola((0, -.28, -.12), (.215 + k, .350 + k, .155), .14); V.bola((0, -.50, -.13), (.200 + k, .205 + k, .140), .10); V.D = np.maximum(V.D, np.maximum(-(z - z0), z - z1)); return V
    V = pe_l(0, -.225, 9, .0115); z = V.eixos[2][None, None, :]; V.D += (.005 * V.ruido(.05, 3, 3) + .008 * V.ruido(.16, 5, 2)).astype(F); S = pe_l(.022, -.285, -.205, .0115); L = []
    for k in range(3): L += _trico([(math.cos(a) * (.280 - .006 * k), .07 + math.sin(a) * (.280 - .006 * k), .80 - .10 * k) for a in np.linspace(0, 2 * PI, 220)], .052)
    C, OJ = [], []      # fita cruzada na frente, do peito do pé até a lã
    for k, zc in enumerate((.02, .15, .28, .41)): y = float(np.interp(zc, [.0, .12, .5], [-.300, -.205, -.165])); C += [_fita([(-l * .135, y + .045, zc - .065), (0, y - .030 - .008 * (l > 0), zc), (l * .135, y + .045, zc + .065)], lambda t: .026, lambda t: 90, 40, 8, .010, .04) for l in (-1, 1)]; OJ += [poe(aro((0, 0, 0), .024, .008, 'y'), (l * .140, y + .030, zc + .065)) for l in (-1, 1)]
    T1, f1 = _tira((.05, -.245, .47), 1, .36, .038, 4); T2, f2 = _tira((-.05, -.245, .47), -1, .30, .038, 7); P = [tubo_([(math.sin(a) * .222, -.27 - math.cos(a) * .430, -.150 + .025 * math.cos(a)), (math.sin(a + .075) * .226, -.27 - math.cos(a + .075) * .436, -.178 + .025 * math.cos(a))], [.0085, .0085], 6, 2) for a in np.linspace(-1.8, 1.8, 28)]; par_de_botas([([V.malha()], m_tecido('#0c1a30', '#2c4c76', '#5c84ac', rug=.95, trama=60), 0), (L, _la(120), 0), (C + T1 + T2 + [poe(bolota_(.045, 20, 14), (0, -.250, .47))], _pano(), 0), ([S.malha()], m_couro('#1c1008', '#4e3420', '#9a7448'), 0), (P + OJ + _bordado(f1, 3, 1, .36, .16, .42, .0046), _prata(), 0)], (((-.33, -.08, 0), (0, 0, 8)), ((.37, -.02, 0), (0, 0, -12))), boca=False); [objeto('boca', pano(np.array([[(x + math.cos(a) * r, y + math.sin(a) * r, z_) for a in np.linspace(0, 2 * PI, 40)] for r, z_ in ((.225, .80), (.001, .62))])), m_breu()) for x, y in ((-.34, -.01), (.385, .05))]; _luz(); foto(arg('saida'), lado=-24, cima=12)


def lyra20_anel():
    """Anel de Fita: para não esquecer; ela só não lembra o quê"""
    n = 26; F_ = _fita([(math.cos(a) * .60, .012 * math.sin(a * 3), math.sin(a) * .60) for a in np.linspace(PI / 2 + .03, PI / 2 + 2 * PI - .03, n)], lambda t: .125, lambda t: 6 * math.sin(t * 12), 320, 20, .034, .10, lambda T, S: .008 * np.sin(S * 7 + 3 * np.sin(T * 9)) + .006 * np.sin(T * 60), True); A, B, D = _laco((0, -.02, .68), .56, (.62, .86), .92, 2); objeto('fita', solta([F_[0]] + A), _pano()); objeto('desfiado', solta(D), _pano()); f = F_[1]; B += [tubo_malha_([tuple(f(t, s, o)) for t in np.linspace(.01, .99, 220)], [.0095, .0095], 7) for s in (-.90, .90) for o in (-.030, .030)] + [tubo_malha_([tuple(f(t0 + y * .013, x * .42, o)) for x, y in SINAL[(q * 2) % 5]], [.0098, .0098], 6) for q, t0 in enumerate(np.linspace(.10, .90, 15)) for o in (-.030, .030)]; objeto('prata', solta(B + [poe(aro((0, 0, 0), .044, .011, 'y'), (0, -.128, .645))]), _prata()); objeto('gota', cristal((0, -.135, .63), (.006, -.145, .41), .052, 6, 3, .55, .6), _gota(), False); _luz(); foto(arg('saida'), lado=-22, cima=13)


def lyra20_colar():
    """Pingente da Primeira Nota: bata de leve e escute; as outras vêm sozinhas"""
    pr = _prata(); W = Volume((-.40, -.12, -.98), (.40, .12, .72), .0085); u = [(-.200, 0, .58), (-.200, 0, .10), (-.185, 0, -.14), (-.100, 0, -.275), (0, 0, -.315), (.100, 0, -.275), (.185, 0, -.14), (.200, 0, .10), (.200, 0, .58)]      # um diapasão
    for a, b in zip(curva(u, 8)[:-1], curva(u, 8)[1:]): W.viga(tuple(a), tuple(b), .052, .046, .016, .02)
    W.viga((0, 0, -.30), (0, 0, -.86), .044, .044, .018, .03); W.bola((0, 0, -.90), .070, .02); objeto('diapasao', W.malha(), pr); FP = [poe(aro((0, 0, 0), .062, .016, 'z'), (0, 0, z)) for z in (-.36, -.42, -.80)] + [tubo_malha_([(x, -.055, z) for x, z in ((l * .200 + q[0] * .030, z0 + q[1] * .045) for q in SINAL[k % 5])], [.0070, .0070], 6) for l in (-1, 1) for k, z0 in enumerate((.46, .32, .18, .04))]; FP += [poe(aro((0, 0, 0), .050, .013, 'y'), (0, 0, .325)), tubo_([(-.150, 0, .37), (0, .0, .395), (.150, 0, .37)], [.010, .012, .010], 7, 6)]; objeto('gota', solta([cristal((0, 0, .29), (.0, -.01, -.13), .078, 6, 3, .62, .55), cristal((0, 0, .29), (.0, .0, .335), .070, 6, 3, .4, .6)]), _gota(), False)
    objeto('fio', solta(FP + [poe(aro((0, 0, 0), .078, .020, 'y'), (0, 0, .76)), tubo_([(-.200, 0, .58), (-.130, 0, .69), (0, 0, .705), (.130, 0, .69), (.200, 0, .58)], [.030, .024, .026, .024, .030], 9, 8)]), pr); C = []
    for l in (-1, 1): C += _trico([tuple(p) for p in curva([(.05 * l, .0, .80), (.26 * l, .03, 1.02), (.46 * l, .03, 1.28), (.60 * l, .0, 1.62)], 50)], .036)
    A, B, D = _laco((0, -.060, .84), .25, (.34, .44), 1.0, 6); objeto('cordao', solta(C), _la(140)); objeto('fita', solta(A + D), _pano()); objeto('bordado', solta(B), pr); luz('POINT', (0, -.7, .1), (0, 0, 0), .35, '#8cc8ff', .1); _luz(); foto(arg('saida'), lado=-14, cima=5)
