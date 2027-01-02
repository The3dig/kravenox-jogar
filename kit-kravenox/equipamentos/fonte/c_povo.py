# POVO DE PEDRA (nível 155, chefe tmReipedra; 2/1/2027): coluna de basalto de seis lados, musgo em cima de tudo, e alguma coisa viva que não desistiu.
from conjuntos import *
def _bas(mu=.55, esc=1.3): return m_rocha('#0c0d0f', '#36383a', '#94968a', '#020202', musgo=mu, c_musgo='#4c6c20', esc=esc)
def _cla(mu=.35, esc=1.3): return m_rocha('#23211b', '#635d4c', '#b8ae90', '#060503', musgo=mu, c_musgo='#55702a', esc=esc)
def _raiz(): return m_espinho('#120c06', '#4c3820', '#b49c6c', (.55, .85))
def _folha_(): return m_tecido('#1c3c08', '#5c9c20', '#c8f07c')
def _luz_(k=1.0): vitrine((0, 0, 0), 1.1, k, c_chave='#fff6e0', c_borda='#d8e0d4', c_borda2='#a8cc5c', mundo='#1a1c17', f_mundo=.58)
def coluna6(c, r, h, giro=0.0, sem=1, incl=(0, 0), lados=6):
    """coluna de basalto: seis lados, juntas e o topo quebrado torto"""
    rs = np.random.RandomState(sem); a = np.linspace(0, 2 * PI, lados, endpoint=False) + math.radians(giro); w = 1 + rs.uniform(-.07, .07, lados); tp = rs.uniform(-.10, .10, 2); Z = [0]
    while Z[-1] < 1 - .02: Z.append(min(1.0, Z[-1] + rs.uniform(.16, .34)))
    P = []
    for i, z in enumerate(Z):
        for dz, k in (((.004, .955), (.016, 1.0)) if 0 < i < len(Z) - 1 else ((0, 1.0),)) if i < len(Z) - 1 or len(Z) < 2 else ((-.035, 1.0), (0, .93)):
            pt = [];
            for j in range(lados):
                a0, a1, r0, r1 = a[j], a[(j + 1) % lados], w[j], w[(j + 1) % lados]; p0, p1 = np.array((math.cos(a0), math.sin(a0))) * r * r0 * k, np.array((math.cos(a1), math.sin(a1))) * r * r1 * k
                for q in (.07, .5, .93): xy = p0 + (p1 - p0) * q; zz = (z + dz) * h + (tp[0] * xy[0] + tp[1] * xy[1]) * 3.0 * (z > .98); pt.append((xy[0] + incl[0] * zz, xy[1] + incl[1] * zz, zz))
            P.append(pt)
    v, f, _ = pano(np.array(P), fecha=True); v = np.concatenate([v, [np.mean(P[-1], 0)], [np.mean(P[0], 0)]]); n, m = len(P), len(P[0]); f = np.concatenate([f, [((n - 1) * m + j, (n - 1) * m + (j + 1) % m, n * m) for j in range(m)], [((j + 1) % m, j, n * m + 1) for j in range(m)]]); return v + np.array(c, F), f, {}


def pdp_armadura():
    """Peito de Basalto: o chão subiu em coluna e parou na altura do coração"""
    ba, cl = _bas(), _cla(); objeto('forro', forro(), m_breu()); objeto('costas', solta([peito(folga=-.02), costas()], 0), cl); C = []; rs = np.random.RandomState(3)
    for k, a in enumerate(np.linspace(-1.50, 1.50, 13)): t = .46 + .24 * math.cos(a * 2.1) * (abs(a) > .3) + rs.uniform(-.10, .10) - .30 * (abs(a) > 1.2); b = no_tronco(a, -.10, .035); q = abs(a) < .18; C.append(coluna6((b[0] * .96, b[1] * .96 - .02, -.84 - rs.uniform(0, .14)), .112, (t if not q else .18) + .90, 30 + math.degrees(a), 5 + k))
    for k, a in enumerate(np.linspace(-1.1, 1.1, 8)): b = no_tronco(a, -.30, .135); C.append(coluna6((b[0], b[1], -.94 - rs.uniform(0, .12)), .086, .44 + .30 * rs.uniform(0, 1) * (abs(a) > .25), 10 + math.degrees(a), 31 + k))
    for l in (-1, 1):      # os ombros são dois órgãos de pedra
        for k, (x, y, h, r) in enumerate(((.60, -.10, .56, .105), (.78, -.22, .48, .100), (.80, .02, .80, .120), (.98, -.12, .66, .110), (1.00, .12, .96, .110), (1.18, -.02, .52, .100), (1.16, .18, .70, .095), (.64, .16, .66, .100), (.96, -.30, .30, .085), (1.30, .12, .34, .080))): C.append(coluna6((l * x, y, .22 - .10 * (x > 1.1)), r, h * (1.08 if l < 0 else .92), 20 * k, 51 + k + l * 7, (l * .10 * (x - .5), 0)))
    objeto('colunas', solta(C, 0), ba, False); B = [bloco((.0, -.58, .50), (.20, .07, .20), (0, 45, 0), 4, .05)] + [bloco((math.sin(a) * .62, -math.cos(a) * .46 + .02, -.98), (.115, .075, .15), (0, 0, math.degrees(a)), 21 + k, .06) for k, a in enumerate(np.linspace(-1.5, 1.5, 9))]; objeto('blocos', solta(B), cl); objeto('marca', solta(estrela4((0, -.655, .50), .14, .03, .2)), m_luz('#ff5a20', .9)); R = [raiz([tuple(no_tronco(a, .62, .05)), tuple(no_tronco(a * 1.15 + .10, .30, .17)), tuple(no_tronco(a * 1.05 - .06, -.05, .19)), tuple(no_tronco(a * 1.2, -.42, .20))], [.030, .026, .020, .006], k + 2, 4, .2, 4, .12, 12, 12, .03) for k, a in enumerate((-.62, .52, -1.02, .98))]; objeto('raizes', solta(R), _raiz()); V_ = []
    for k in range(46): a = rs.choice((-.62, .52, -1.02, .98)) + rs.uniform(-.12, .12); z = rs.uniform(-.40, .55); p = no_tronco(a, z, .20); V_.append(ponta(tuple(p), tuple(p + (rs.uniform(-.07, .07), -.05, rs.uniform(-.08, .04))), .026, .008, (0, 0, 0), (0, -1, 0), 8, 8, .8, .8))
    objeto('hera', solta(V_), _folha_()); _luz_(); foto(arg('saida'), lado=-16, cima=10)


def pdp_luvas():
    """Mãos que Não Soltam: fecharam em volta da corda e a pedra pegou no sono"""
    cl, ba = _cla(.30), _bas(); rs = np.random.RandomState(7)
    for l in (-1, 1):
        cx = l * .58; B = [bloco((cx, .10, .40), (.28, .20, .25), (0, 0, 0), 3 + l, .05)]      # o dorso
        for k in range(4): x = cx + (-.225 + .150 * k); h = (.02, .05, .04, -.01)[k if l > 0 else 3 - k]; B += [bloco((x, -.08, .655 + h * .5), (.068, .16, .075), (-8, 0, 0), 11 + k + l, .07), bloco((x, -.265, .50 + h * .5), (.066, .070, .130), (6, 0, 0), 21 + k + l, .07), bloco((x, -.245, .285), (.064, .095, .060), (0, 0, 0), 31 + k + l, .07)]
        B += [bloco((cx - l * .32, -.09, .44), (.075, .11, .13), (0, l * -18, 0), 41 + l, .07), bloco((cx - l * .17, -.34, .31), (.15, .065, .070), (0, l * 12, 0), 43 + l, .07)]; objeto('mao', solta(B), cl); C = []
        for k, (r_, n) in enumerate(((.0, 1), (.205, 7))):
            for j in range(n): an = 2 * PI * j / n + .3; C.append(coluna6((cx + math.cos(an) * r_, .08 + math.sin(an) * r_, -.86 - rs.uniform(0, .12)), .104, 1.02 + rs.uniform(-.08, .06), 15 * j, 61 + j + k * 9 + l))
        objeto('braco', solta(C, 0), ba, False); objeto('argolas', solta([bloco((cx + math.sin(a) * .335, .08 - math.cos(a) * .335, z), (.088, .050, .058), (0, 0, math.degrees(a)), 81 + int(a * 10), .06) for z in (-.06, -.62) for a in np.linspace(0, 2 * PI, 11, endpoint=False)]), cl)
    q = np.linspace(0, 1, 420); P = curva([(-1.32, -.14, -.04), (-1.10, -.15, .40), (-.58, -.155, .47), (0, -.15, .36), (.58, -.155, .47), (1.12, -.15, .44), (1.30, -.13, .84)], 60); i = (q * (len(P) - 1)).astype(int); objeto('corda', solta([tubo_malha_([tuple(P[j] + np.array((0, math.cos(j * .55 + o), math.sin(j * .55 + o))) * .036) for j in range(len(P))], [.036, .036], 8) for o in (0, 2.09, 4.19)]), m_tecido('#4c3818', '#a4844c', '#ecd49c')); V_ = []
    for k in range(40): x, y = rs.uniform(-.9, .9), -.30; l = np.sign(x); p = np.array((l * (.58 + rs.uniform(-.30, .30)), -.06 + rs.uniform(-.1, .1), .74 + rs.uniform(-.02, .03))); V_.append(ponta(tuple(p), tuple(p + (rs.uniform(-.06, .06), rs.uniform(-.08, .02), .06)), .022, .008, (0, 0, 0), (0, -1, 0), 8, 8, .8, .8))
    objeto('folhinhas', solta(V_), _folha_()); _luz_(); foto(arg('saida'), lado=-8, cima=10)


def pdp_botas():
    """Passos do Reino nas Costas: em cada bota cabe um pedaço de cidade; pesa, e ele não reclama"""
    cl, ba = _cla(.30), _bas(); rs = np.random.RandomState(9)
    for p, g in (((-.46, -.08, 0), 6), ((.48, -.02, 0), -9)):
        B = [bloco((0, -.02, -.12), (.25, .26, .17), (0, 0, 0), 3, .05), bloco((0, -.40, -.16), (.235, .17, .13), (4, 0, 0), 5, .06)] + [bloco((x, -.64, -.20), (.072, .12, .088), (6, 0, 0), 7 + k, .08) for k, x in enumerate((-.155, 0, .155))] + [bloco((0, .02, .24), (.285, .285, .17), (0, 0, 4), 11, .05), bloco((0, .02, .60), (.315, .310, .165), (0, 0, -5), 13, .05), bloco((0, .02, .94), (.350, .345, .135), (0, 0, 3), 15, .05), bloco((0, -.32, .58), (.15, .07, .17), (0, 45, 0), 17, .05)]; R = np.array(rot_(g)); M = lambda m: poe(m, p, (0, 0, g)); objeto('bota', M(solta(B)), cl); C = []
        for k, a in enumerate(np.linspace(0, 2 * PI, 12, endpoint=False)): C.append(coluna6((math.cos(a) * .335, .02 + math.sin(a) * .330, 1.02), .088, .12 + .10 * rs.uniform(0, 1), 20 * k, 31 + k))
        objeto('borda', M(solta(C, 0)), ba, False); T, J, H = [], [], []      # a cidade em cima
        for k, (x, y, r, h) in enumerate(((.02, .06, .100, .64), (-.19, .02, .066, .40), (.20, .10, .062, .46), (-.06, -.17, .056, .28), (.15, -.15, .050, .22))): qb = k in (1, 3); tr = corta_faces(torno([(r * 1.08, 1.06), (r, 1.10)] + [(r * (1 - .06 * q), 1.10 + (h * .76) * q) for q in np.linspace(.1, 1, 9)] + [(r * 1.16, 1.06 + h * .86), (r * 1.16, 1.06 + h)], 30, (x, y, 0), 1), (lambda X, Y, Z: Z < 1.06 + h * (.62 + .30 * np.sin(np.arctan2(Y - y, X - x) * 2 + k) + .10 * np.sin(np.arctan2(Y - y, X - x) * 7))) if qb else (lambda X, Y, Z: Z < 9)); T.append(tr); qb or H.append(poe(torno([(r * 1.24, 0), (r * .70, r * .9), (.001, r * 2.1)], 10, (0, 0, 0), 1), (x, y, 1.06 + h), (rs.uniform(-9, 9), rs.uniform(-9, 9), 0))); [T.append(bloco((x + math.cos(t_) * r * 1.02, y + math.sin(t_) * r * 1.02, 1.08 + .02 * t_), (.022, .018, .018), (20 * t_, 30, 10), 71 + int(t_ * 9), .1)) for t_ in (rs.uniform(0, 6, 3) if qb else ())]; J += [(lambda v, f, at, q=(x + math.cos(a_) * r * .97, y + math.sin(a_) * r * .97, 1.06 + h * z_): (v * (.011, .011, .026) + q, f, {}))(*bolota_(1.0, 8, 6)) for a_, z_ in ((-1.3, .60), (-1.9, .38), (-1.55, .78))]
        H_ = [bloco((x, y, 1.13), (.058, .050, .050), (0, 0, g_), 51 + k, .03) for k, (x, y, g_) in enumerate(((-.19, -.20, 10), (.05, -.27, -8), (.24, -.05, 20), (-.27, -.07, 30)))]; objeto('torres', M(solta(T + H_)), m_rocha('#1c1a16', '#5c564a', '#b4a88c', '#050403', musgo=.3, c_musgo='#4c6c20', esc=4)); objeto('telhados', M(solta(H + [(lambda v, f, at, c=c: (v + np.array(c), f, {}))(np.array([(-.07, -.06, 0), (.07, -.06, 0), (.07, .06, 0), (-.07, .06, 0), (-.07, 0, .07), (.07, 0, .07)]), np.array([(0, 1, 5), (0, 5, 4), (2, 3, 4), (2, 4, 5), (1, 2, 5), (3, 0, 4)]), {}) for c in ((-.19, -.20, 1.175), (.05, -.27, 1.175), (.24, -.05, 1.175), (-.27, -.07, 1.175))])), m_rocha('#0c0a0a', '#2c2624', '#6c605a', '#020202', esc=4)); objeto('janelas', M(solta(J)), m_luz('#ffa830', 1.1))
    _luz_(); foto(arg('saida'), lado=-18, cima=14)
def rot_(g): return mathutils.Euler((0, 0, math.radians(g))).to_matrix()


def pdp_colar():
    """Semente no Peito de Pedra: a pedra rachou, e quem rachou foi o broto"""
    V = Volume((-.56, -.36, -.72), (.56, .36, .66), .0095); V.bola((0, 0, -.02), (.47, .27, .60), .05); V.bola((.20, .0, .22), (.28, .22, .30), .08); V.bola((-.22, .0, -.20), (.28, .22, .34), .08); V.D += (.040 * V.ruido(.22, 4, 4) + .012 * V.ruido(.06, 6, 3)).astype(F); X, Y, Z = eixos_(V); xc = .035 * np.sin(Z * 9) + .05 * np.sin(Z * 4 + 1); w = .012 + .060 * np.clip((Z + .45) / 1.0, 0, 1) ** 1.5; V.D = np.maximum(V.D, np.where(Y < .10, w - np.abs(X - xc) * (1 + .6 * lascas(Z * 3.0, 4, 4)), -1)).astype(F); objeto('pedra', V.malha(), _bas(.60, 2.0)); z = np.linspace(-.44, .50, 50); objeto('seiva', solta([tubo_malha_([(.035 * math.sin(h * 9) + .05 * math.sin(h * 4 + 1), -.10, h) for h in z], [.030, .030], 8)]), m_luz('#a8f040', .9)); P = [(.02, -.12, .10), (-.03, -.20, .46), (.06, -.22, .76), (.02, -.20, .98)]; objeto('caule', solta([raiz(P, [.040, .034, .028, .016], 3, 4, .08, 3, .05, 14, 14), raiz([(.0, -.16, .26), (-.16, -.24, .34), (-.26, -.22, .22)], [.020, .014, .003], 5, 3, .1, 3, .05, 10, 10), raiz([(.02, -.14, .06), (.14, -.24, -.02), (.22, -.24, -.20)], [.018, .012, .002], 7, 3, .1, 3, .05, 10, 10)]), m_tecido('#2c5c10', '#6cac2c', '#d4f48c')); Fo = []
    for b, d, h, la in (((.02, -.20, .96), (-.75, -.35, .75), .50, .125), ((.02, -.20, .97), (.80, -.35, .55), .46, .115), ((.02, -.20, .98), (.05, -.2, 1), .26, .060), ((-.01, -.20, .58), (-.9, -.4, .25), .22, .055)):
        b, d = np.array(b), np.array(d); d = d / np.linalg.norm(d); l_ = np.cross(d, (0, -1, .15)); l_ /= np.linalg.norm(l_); n_ = np.cross(l_, d); t = np.linspace(0, 1, 26)[:, None]; u = np.linspace(-1, 1, 17)[None]; wi = la * np.sin(PI * t ** .72) ** .9 + .002; Fo.append(placa(b + d * (h * t)[..., None] + l_ * (u * wi)[..., None] + n_ * (.10 * h * np.sin(PI * t) + .22 * wi * u ** 2 - .02 * np.cos(u * 9) * wi)[..., None], .012))
    objeto('folhas', solta(Fo), _folha_()); objeto('cordao', solta([aro((0, .05, .64), .085, .030, 'y')] + [raiz([(l * .05, .05, .70), (l * .30, .06, .98), (l * .50, .04, 1.26), (l * .64, .02, 1.52)], [.028, .030, .028, .026], 4 + l, 4, .22, 7, .12, 18, 14, .03) for l in (-1, 1)]), _raiz()); luz('POINT', (.0, -.5, .30), (0, 0, 0), .5, '#b8ff60', .1); _luz_(); foto(arg('saida'), lado=-12, cima=6)
