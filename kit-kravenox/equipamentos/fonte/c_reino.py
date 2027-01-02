# REINO QUE NÃO HOUVE (nível 50, chefe tmFuturo; 2/1/2027): a prata de um rei que reinou sozinho. Coroa torta, estrela de quatro pontas, pano cor de vinho velho e pedra partida.
from conjuntos import *
def _prata(f=0): return m_prata('#4a4c5a', '#a8aabc', '#ffffff', '#07070c', (.14, .32), *(('#3c3a48', f) if f else ()))
def _ferro(f=.020): return m_ferro('#0e0e13', '#34323c', '#c8c4d4', '#030304', fio='#9a98ac', f_fio=f, rug=(.24, .48))
def _vinho(): return m_tecido('#22040c', '#6c0f26', '#d05c6c')
def _pedra(): return m_rocha('#1c1a20', '#56525c', '#9c98a4', '#060508', esc=1.4)
def _luz_(k=1.0): vitrine((0, 0, 0), 1.1, k, c_chave='#f4f0ea', c_borda='#dcdcf0', c_borda2='#b0a8d8', mundo='#1a1920', f_mundo=.58)
def _emblema(c, r=.13): c = np.array(c, F); return [(solta([poe(placa(np.array([[(math.copysign(abs(math.cos(a)) ** 1.0, math.cos(a)) * r * q / (abs(math.cos(a)) + abs(math.sin(a))), -.02 * (1 - q), math.sin(a) * r * q / (abs(math.cos(a)) + abs(math.sin(a)))) for a in np.linspace(0, 2 * PI, 61)] for q in (.01, .5, .92, 1.0)]), .035), tuple(c))]), 'losango'), (solta(estrela4(tuple(c + (0, -.035, 0)), r * .66, .035, .15)), 'estrela')]
def _dentes_tortos(anel, n, h, larg, sem=1, abre=.12, quebra=()):
    """as pontas da coroa torta: cada uma para um lado"""
    rs = np.random.RandomState(sem); L = []
    for k in range(n): p, o = (np.array(q, F) for q in anel(2 * PI * k / n)); hh = h * rs.uniform(.45, 1.0) * (1.25 if k in (0, n - 1) else 1) * (.45 if k in quebra else 1); d = np.array((0, 0, 1)) + o * abre + rs.normal(0, .14, 3) * (1, 1, 0); L.append(ponta(tuple(p), tuple(p + d * hh), larg * rs.uniform(.8, 1.15), larg * .55, tuple(o * .05 + rs.normal(0, .03, 3)), tuple(o), 22, 16, 1.0 if k not in quebra else .55, .8))
    return L


def rqn_arma():
    """Espada que Nunca Parou: tantas guerras no mesmo fio que ele ficou todo mordido"""
    lg = lambda t: .200 * (1 - .16 * t) * np.interp(t, [0, .90, 1], [1, .86, .0]) + .003; M = lamina_reta(2.15, lg, .085, 420, 26, .34, .5); v = np.asarray(M[0]).copy(); t = v[:, 2] / 2.15; rs = np.random.RandomState(8)
    for l in (-1, 1):
        for c in np.linspace(.07, .93, 11) + rs.uniform(-.03, .03, 11): g, w = rs.uniform(.30, .74), rs.uniform(.013, .032); s = (v[:, 0] * l > .0); k = np.clip(1 - np.abs(t - c) / w, 0, 1); lim = lg(c) * (1 - g * k); v[:, 0] = np.where(s & (np.abs(v[:, 0]) > lim), np.sign(v[:, 0]) * lim, v[:, 0])
    objeto('lamina', (v, M[1], M[2]), m_lamina('#1c1c24', '#62626e', '#ffffff')); pr, fe = _prata(), _ferro(); objeto('gravura', solta(estrela4((0, -.045, .30), .13, .02, .13)), m_breu()); G = [espinhao([(l * .05, 0, -.03), (l * .34, 0, -.02), (l * .58, 0, .10), (l * .66, 0, .24)], lambda t_: .066 * (1 - .55 * t_) + .004, 4, 60, 8, .8, .3) for l in (-1, 1)] + _dentes_tortos(lambda a: ((math.cos(a) * .44, math.sin(a) * .05, .03), (math.cos(a) * .6, -.2, 0)), 7, .30, .050, 3, .1); objeto('guarda', solta(G + [torno([(.05, -.14), (.12, -.10), (.13, -.02), (.10, .05), (.03, .09)], 50, n=6)]), pr); [objeto('emblema', m, pr if k == 'losango' else m_breu()) for m, k in _emblema((0, -.13, -.02), .125)]; objeto('punho', solta([tubo_([(0, 0, -.12), (0, 0, -.45), (0, 0, -.78)], [.056, .064, .054], 16, 8)]), _vinho()); q = np.linspace(0, 1, 160); objeto('fio', solta([tubo_malha_([(math.cos(x * 34 + o) * .066, math.sin(x * 34 + o) * .066, -.17 - .56 * x) for x in q], [.009, .009], 7) for o in (0, PI)]), pr); objeto('pomo', solta([poe(m, (0, 0, -.96)) for m in _dentes_tortos(lambda a: ((math.cos(a) * .085, math.sin(a) * .085, 0), (math.cos(a), math.sin(a), 0)), 7, .15, .034, 5, .35)][0:0] + [aro((0, 0, -.82), .075, .030, 'z', 40, 10), poe(bolota_(.085, 30, 20), (0, 0, -.90))] + [ponta((math.cos(a) * .06, math.sin(a) * .06, -.92), (math.cos(a) * .12, math.sin(a) * .12, -1.10 - .05 * (k % 2)), .034, .026, (0, 0, 0), (math.cos(a), math.sin(a), 0), 12, 10) for k, a in enumerate(np.linspace(0, 2 * PI, 7, endpoint=False))]), pr); gira_tudo(34); _luz_(); foto(arg('saida'), lado=-10, cima=6)


def rqn_armadura():
    """Manto do Trono Sozinho: ficou no encosto, esperando alguém sentar"""
    fe, pr = _ferro(), _prata(); T = []; EN = lambda x: .98 + .30 * (1 - abs(x) / .62) ** 1.0; xs = np.linspace(-.62, .62, 40); objeto('encosto', placa(np.array([[(x, .34 + .03 * math.cos(x * 9), -1.55 + (EN(x) + 1.55) * q) for x in xs] for q in np.linspace(0, 1, 40)]), .11), m_madeira('#0a0709', '#2c2026', '#7c6470'))
    for x, h, r in ((0, 1.06, .115), (.36, .74, .090), (-.36, .66, .090), (.66, .52, .085), (-.66, .60, .085)): b = np.array((x, .34, EN(min(.6, abs(x))) - .06)); T.append(ponta(tuple(b), tuple(b + (x * .25 + .03 * (-1) ** int(x * 9), 0, h)), r, r * .7, (.02, 0, 0), (0, -1, 0), 26, 18, 1.0, .74))
    objeto('pinaculos', solta(T + [tubo_([(l * .68, .30, -1.5), (l * .68, .30, -.2), (l * .67, .30, 1.02)], [.060, .052, .050], 14, 8) for l in (-1, 1)]), fe); [objeto('emblema', m, pr if k == 'losango' else m_breu()) for m, k in _emblema((0, .20, 1.02), .21)]; vi = _vinho(); objeto('manto', manto_(2.66, 2.30, .68, .50, (.10, .05), 6, .66, 1.15, 1.06), vi); forro__ = manto_(2.64, 2.24, .630, .50, (.10, .05), 6, .655, 1.15, 1.06); objeto('forro', forro__, m_tecido('#050304', '#171014', '#54424c')); P, N = [], []
    for a in np.linspace(-2.55, 2.55, 74):
        for k, (r, z) in enumerate(((.60, .70), (.68, .62), (.72, .52), (.70, .42))): o = np.array((math.sin(a), -math.cos(a) * .82, 0)); P.append(o * r + (0, .04, z - .09 * math.cos(a))); N.append(o + (0, 0, .25 - .3 * k))
    objeto('pele', solta(pelos(P, N, .155, .040, 3, (0, 0, -.55), 2)), m_pena('#4c4852', '#9c98a4', '#e8e4f0', '#2c2830')); a_, b_ = np.array((-.27, -.56, .44)), np.array((.27, -.56, .44)); objeto('fecho', solta([corrente([tuple(a_), (-.12, -.62, .34), (0, -.64, .31), (.12, -.62, .34), tuple(b_)], .11, .078, .017, 9, 3)] + [aro(tuple(p), .085, .024, 'y', 40, 10) for p in (a_, b_)] + [poe(bolota_(.050, 22, 14), tuple(p + (0, -.02, 0))) for p in (a_, b_)]), pr); objeto('barra', solta([tubo_malha_([(l * (.34 + .26 * q + .02 * math.sin(q * 9)), -.53 - .36 * q - .03 * math.sin(q * 11), .36 - 1.95 * q) for q in np.linspace(0, 1, 60)], [.024, .020], 8) for l in (-1, 1)]), pr); objeto('assento', bloco((0, -.02, -1.02), (.56, .36, .09), (0, 0, 0), 3, .01), fe); _luz_(); foto(arg('saida'), lado=-12, cima=6)


def rqn_botas():
    """Botas da Ponte Partida: a ponte entre as duas caiu no meio, e ninguém atravessou"""
    fe, pr = _ferro(.022), _prata(); L = bota_de_placas(None, lames=7); L[-1] = joelheira(); par_de_botas([([bota_base(), sola()], m_couro('#0b080a', '#2e2226', '#846c74'), 0), (L, fe, 0), ([tubo_malha_([(math.sin(w) * .305, .06 - math.cos(w) * .335, h) for w in np.linspace(-1.5, 1.5, 40)], [.020, .020], 8) for h in (.24, .98)], pr, 0)], lugares=(((-.70, .0, 0), (0, 0, 4)), ((.70, .0, 0), (0, 0, -4)))); B, S = [], []; rs = np.random.RandomState(4)
    for l in (-1, 1):      # cada bota ficou com a sua cabeceira: o arco embaixo, o tabuleiro em cima e a mureta
        n_ = 4 if l < 0 else 3
        for k in range(n_): an = math.radians(4 + 19 * k); x, z = l * (.70 - .56 * (1 - math.cos(an)) - .10), .34 + .70 * math.sin(an); B.append(bloco((x - l * .10 * k, -.16, z), (.115, .20, .120), (0, -l * math.degrees(an) * .62, 0), 5 + k + (l > 0) * 9, .06))
        for k in range(n_): x = l * (.56 - .165 * k); B.append(bloco((x, -.16, 1.14 + .016 * (k % 2)), (.080, .23, .062), (0, rs.uniform(-5, 5), 0), 31 + k + (l > 0) * 7, .05)); k % 2 == 0 and B.append(bloco((x, -.33, 1.28), (.048, .050, .105), (0, rs.uniform(-7, 7), 0), 51 + k, .04))
        B.append(bloco((l * .52, -.16, .56), (.085, .19, .42), (0, 0, 0), 61 + l, .03))
    for x, z, r, g in ((.05, .88, .095, 30), (.10, .58, .075, 70), (-.02, .32, .085, 15), (.08, .06, .060, 50), (.15, 1.10, .055, 20), (-.05, -.10, .050, 40)): S.append(bloco((x, -.20, z), (r, r * .9, r * .8), (g, g * 1.7, g * .6), int(g), .12))
    objeto('ponte', solta(B + S), _pedra()); _luz_(); foto(arg('saida'), lado=-10, cima=9)


def rqn_anel():
    """Anel do Rei sem Ninguém: a coroa deu a volta no engaste, e no engaste não tem nada"""
    pr = _prata(); A, w = aro_do_anel(None, .60, .20, .125, .070); objeto('aro', A, _ferro(.018)); objeto('fios', solta([tubo_malha_([(math.cos(a) * .668, s * (w(a) + .004), math.sin(a) * .668) for a in np.linspace(0, 2 * PI, 130)], [.017, .017], 8) for s in (-1, 1)]), pr); an = lambda g: ((math.sin(g) * .31, -math.cos(g) * .25, .70), (math.sin(g), -math.cos(g) * .8, 0)); th = np.linspace(0, 2 * PI, 90, endpoint=False); objeto('coroa', solta([placa(np.array([[(math.sin(g) * r, -math.cos(g) * r * .82, z) for g in th] for r, z in ((.255, .60), (.300, .66), (.325, .76), (.330, .84))]), .045, True)] + _dentes_tortos(lambda g: ((math.sin(g) * .325, -math.cos(g) * .265, .82), (math.sin(g), -math.cos(g) * .8, 0)), 11, .46, .074, 6, .24, (4,)) + [tubo_malha_([(math.sin(g) * .335, -math.cos(g) * .275, z) for g in np.linspace(0, 2 * PI, 90)], [.016, .016], 8) for z in (.68, .83)]), pr); objeto('vazio', placa(np.array([[(math.sin(g) * r, -math.cos(g) * r * .82, z) for g in np.linspace(0, 2 * PI, 60)] for r, z in ((.30, .82), (.26, .74), (.15, .69), (.001, .68))]), .01), m_breu()); objeto('garras', solta([espinho((math.sin(g) * .20, -math.cos(g) * .16, .69), (math.sin(g) * .10, -math.cos(g) * .08, .98), .026, (math.sin(g) * .07, -math.cos(g) * .05, 0), 10, 10) for g in np.linspace(.4, 2 * PI + .4, 4, endpoint=False)]), pr); [objeto('emblema', m, pr if k == 'losango' else m_breu()) for m, k in _emblema((0, -.300, .72), .115)]; _luz_(); foto(arg('saida'), lado=-16, cima=15)
