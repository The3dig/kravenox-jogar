# Thornox, nível 20: "Primeira Luz". Pedra clara talhada à goiva, ouro gasto em raios de sol, tudo simétrico e pesado, como coisa de templo.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'reliquias', 'fonte'))
from rbase import *
from c_h20 import _goiva
PI = np.pi
def _pedra(esc=1.7): return m_rocha('#453d30', '#a2967e', '#efe3ca', fundo='#0e0905', musgo=.0, esc=esc)
def _ouro(): return m_ouro('#5e3c0c', '#b27c26', '#ffe09a', zinabre=.12, rug=(.24, .48))
def _ambar(): return m_cristal('#4a1802', '#f08a18', .50, .9, .12, .20)
def _couro(): return m_couro('#24170c', '#5c4026', '#b08a58')
def _luz(k=.92, t=1.1): vitrine((0, 0, 0), t, k, c_chave='#fff0d0', c_borda='#dfe6f8', c_borda2='#ffc870')
def _sol(c, r=.30, y=0.0, gx=0.0):
    """o disco do sol: anéis de ouro com o âmbar no meio, olhando para -y. Devolve (ouro, âmbar, contas de luz)"""
    k = r / .335; p = [(0, -.02), (.30, -.02), (.335, .02), (.30, .075), (.235, .055), (.215, .085), (.15, .070), (.13, .110), (0, .125)]; g = (90 + gx, 0, 0); c = np.array(c, F); return poe(torno([(a * k, b * k) for a, b in p], 80), tuple(c), g), poe(gema(.118 * k, .75, 10, .55), tuple(c + (0, -.140 * k, .140 * k * math.sin(math.radians(gx)))), g), [poe(gema(.024 * k, .8, 6, .5), tuple(c + (math.cos(a) * .185 * k, -.090 * k, math.sin(a) * .185 * k)), g) for a in np.linspace(0, 2 * PI, 12, endpoint=False)]
def _raios(c, r0, comp, n, a0, a1, w=.150, g=.065, menor=.70, foge=.0, giro=0.0):
    """raios de ouro em leque: um comprido, um curto. ângulos em graus, 90 = para cima; foge = quanto a ponta vai para trás"""
    c = np.array(c, F); L = []
    for k, a in enumerate(np.linspace(a0, a1, n)): h = comp * (1 if k % 2 == 0 else menor); q = w * (1 if k % 2 == 0 else .66); d = np.array((math.cos(math.radians(a)), 0, math.sin(math.radians(a)))); L.append(ponta(tuple(c + d * r0), tuple(c + d * (r0 + h) + (0, foge, 0)), q, g, (0, 0, 0), (0, -1, 0), 24, 18, 1.35, .7))
    return L
def _blocos(R, z0, z1, n, sai=.0, achata=1.0, gira=0.0, sem=3, c=(0, 0, 0), grossa=.055, vao=.020, cinta=1.0):
    """um anel de blocos de pedra, como a base do Elmo do Amanhecer; R = raio de dentro"""
    L, m = [], (z0 + z1) / 2; h = z1 - z0; fr = []
    for g in np.linspace(-PI, PI, n, endpoint=False) + gira:
        a0, a1 = g + vao, g + 2 * PI / n - vao; P = []
        for z, o in ((z1, .0), (z1 - .02 * h, .070), (z1 - .08 * h, .100), (m + .2 * h, .112), (m - .2 * h, .112), (z0 + .08 * h, .100), (z0 + .02 * h, .070), (z0, .0)):
            P.append([(math.sin(a) * (R + o * cinta + sai + e), -math.cos(a) * (R * achata + o * cinta + sai + e), z) for a, e in ((a0 + (a1 - a0) * u, float(_goiva(a0 + (a1 - a0) * u, z * 1.4, sem, 220, .018)) - .030 * max(0, (abs(2 * u - 1) - .92) / .08) ** 2) for u in np.linspace(0, 1, 44))])
        v, f, at = placa(np.array(P), grossa); L.append((np.asarray(v) + c, f, at)); a = (a0 + a1) / 2; fr.append((np.array((math.sin(a) * (R + .112 * cinta + sai), -math.cos(a) * (R * achata + .112 * cinta + sai), m)) + c, math.degrees(a)))
    return L, fr
def _tacha_ouro(p, g, r=.034): return poe(torno([(0, -.012), (r, -.012), (r, r * .45), (r * .65, r * .75), (0, r * .8)], 24), tuple(p), (90, 0, g))


def thor20_arma():
    """Cajado da Alvorada: o sol nasce em cima dele todo dia, mesmo quando lá fora não nasce"""
    pe, ou = _pedra(2.2), _ouro(); a = np.linspace(-PI, PI, 120, endpoint=False); z = np.linspace(.70, -1.58, 260)[:, None]; oct_ = lambda q: 1 / np.cos((q + PI / 8) % (PI / 4) - PI / 8); r = .098 * (.94 + .06 * oct_(a)[None] * 1.0) * (1 + .05 * np.sin(z * 2.2)) + _goiva(np.broadcast_to(a * 1.0, (260, 120)), (z + .44) * .92, 5, 300, .012); objeto('haste', pano(np.stack([np.cos(a)[None] * r, np.sin(a)[None] * r, np.broadcast_to(z, r.shape)], 2), fecha=True), pe)
    V = Volume((-.62, -.30, .56), (.62, .30, 1.12), .0095); V.caixa((0, 0, .90), (.43, .150, .105), .035, .02); V.caixa((0, 0, .76), (.28, .130, .085), .035, .05); V.cone((0, 0, .60), (0, 0, .78), .120, .200, .04); V.rocha(.22, .020, .012, .02, 4, .3, .04); V.D += (.010 * V.ruido(.06, 7, 3)).astype(F); objeto('horizonte', V.malha(), pe)
    c = np.array((0, -.02, 1.02)); D, A, B = _sol(c + (0, -.115, 0), .285); objeto('sol', D, ou); objeto('ambar', A, _ambar(), False); objeto('contas', solta(B), m_luz('#ffc860', 1.2)); objeto('raios', solta(_raios(c, .20, .80, 9, 4, 176, .155, .070, .66)), ou); O = [placa(np.array([[(x, -.17 * s, zz) for x in np.linspace(-.47, .47, 30)] for s, zz in ((1, .990), (1, 1.022), (-1, 1.022), (-1, .990))]), .020)]
    for zz, q in ((.58, 1.1), (.40, .95), (-.30, .95), (-.42, .95), (-1.40, 1.0)): O.append(poe(torno([(.085, -.05), (.128 * q, -.05), (.142 * q, -.02), (.142 * q, .02), (.128 * q, .05), (.085, .05)], 64), (0, 0, zz)))
    O.append(poe(torno([(0, -.44), (.045, -.30), (.098, -.10), (.128, .0), (.085, .02)], 48), (0, 0, -1.48))); O += [ponta((math.sin(g) * .100, -math.cos(g) * .100, .40), (math.sin(g) * .108, -math.cos(g) * .108, .10), .052, .022, (0, 0, 0), (math.sin(g), -math.cos(g), 0), 14, 12) for g in np.linspace(0, 2 * PI, 8, endpoint=False)]; objeto('ouro', solta(O), ou); luz('POINT', (0, -.7, 1.0), (0, 0, 0), .8, '#ffc05a', .1); gira_tudo(30); _luz(); foto(arg('saida'), lado=-10, cima=6)


def thor20_armadura():
    """Peitoral de Pedra Clara: pesa como uma promessa"""
    pe, ou = _pedra(1.7), _ouro(); objeto('forro', forro(), m_breu()); n, m = 110, 230; a = np.linspace(-1.80, 1.80, m); q = np.abs(a); topo = np.where(q < .55, .56 + .28 * (q / .55) ** 2, np.where(q < .95, .84, .84 - .50 * liso((q - .95) / .6))); T = np.linspace(0, 1, n)[:, None]; Z = topo + (-.70 - topo) * T; A = np.broadcast_to(a, (n, m)); L = [placa(no_tronco(A, Z, .055 + _goiva(A * .9, Z * 1.05, 4, 210, .034, (-.9, 1.0))), .075), costas()]
    L += _blocos(.40, .80, 1.00, 9, .02, .86, PI / 9, 5, (0, .02, 0), .050)[0]; bl, fr = _blocos(.605, -.93, -.70, 9, .0, .76, PI / 9, 8, (0, 0, 0), .055); L += bl
    for l in (-1, 1):      # ombro: um bloco redondo de cada lado, iguais
        u = np.radians(np.linspace(-42, 74, 90))[:, None]; v = np.radians(np.linspace(-90, 90, 110)); w = _goiva(np.broadcast_to(v * 1.5, (90, 110)), u * .8, 9, 200, .034); R = (.66, .64, .50); P = np.stack([(np.sin(u) * np.cos(v) * (R[0] + w)) * l, np.sin(v) * (R[1] + w) * np.ones_like(u), np.cos(u) * np.cos(v) * (R[2] + w)], 2) + np.array((.70 * l, .02, .40)); p = placa(P, .070); L.append(p)
    objeto('pedra', solta(L, 0), pe); O = [_tacha_ouro(p, g, .040) for p, g in fr]; c = no_tronco(0, .12, .085) + np.array((0, -.02, 0)); D, Am, B = _sol(c, .27); objeto('sol', D, ou); objeto('ambar', Am, _ambar(), False); objeto('contas', solta(B), m_luz('#ffc860', 1.2))
    for k, g in enumerate(np.linspace(0, 360, 16, endpoint=False)):      # os raios deitam na curva do peito
        h, w = ((.62, .082) if k % 2 == 0 else (.40, .056)); h *= .82 if 200 < g < 340 else 1.0; g_ = math.radians(g + 90); f = lambda s: no_tronco(math.cos(g_) * s * 1.55, .12 + math.sin(g_) * s, .125); s = np.linspace(.20, .20 + h, 22); e = np.array([f(x) for x in s]); t = np.gradient(e, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); no_ = np.stack([e[:, 0] / .62 ** 2 * .5, e[:, 1] / .5 ** 2, 0 * e[:, 0]], 1); no_ /= np.linalg.norm(no_, axis=1, keepdims=True); b = np.cross(t, no_); b /= np.linalg.norm(b, axis=1, keepdims=True); W = w * (1 - np.linspace(0, 1, 22) ** 1.35)[:, None] + .003; O.append(placa(np.stack([e - b * W, e + no_ * W * .42, e + b * W], 1), .022))
    for l in (-1, 1): O += [tubo_([tuple(np.array((.70 * l, .02, .40)) + np.array((math.sin(math.radians(74)) * math.cos(v) * .70 * l, math.sin(v) * .68, math.cos(math.radians(74)) * math.cos(v) * .54))) for v in np.radians(np.linspace(-90, 90, 14))], [.030, .036, .030], 10, 6)] + [ponta(tuple(np.array((.70 * l, .02, .40)) + np.array((math.sin(u) * math.cos(v) * .70 * l, math.sin(v) * .67, math.cos(u) * math.cos(v) * .53))), tuple(np.array((.70 * l, .02, .40)) + np.array((math.sin(u + .15) * math.cos(v) * (.72 + h) * l, math.sin(v) * (.67 + h), math.cos(u + .15) * math.cos(v) * (.53 + h)))), .078, .034, (0, 0, 0), (0, -1, .3), 18, 14) for u, v, h in ((math.radians(8), -.30, .30), (math.radians(34), -.30, .38), (math.radians(58), -.30, .30))]
    raio = lambda z: (.62 + .10 * (-.86 - z), .45 + .12 * (-.86 - z)); objeto('fraldas', solta([lamina(g, -.90, -1.44 if abs(g + 90) < 20 else -1.34, raio, 24, .30, .10, .060) for g in (-90, -48, -132, -8, -172)], 0), pe); objeto('ouro', solta(O), ou); luz('POINT', tuple(c + (0, -.5, 0)), (0, 0, 0), .7, '#ffc05a', .1); _luz(); foto(arg('saida'), lado=-14, cima=8)


def thor20_luvas():
    """Palmas de Luz: ele encosta a mão, e a parede se lembra do dia em que foi feita"""
    pe, ou = _pedra(2.4), _ouro(); L = mao_de_chapas(1.06); B1, f1 = _blocos(.292, .52, .86, 7, .0, 1.0, .2, 6, (0, .01, 0), .045, .028, .85); B2, f2 = _blocos(.232, .22, .47, 6, .0, 1.0, .0, 8, (0, .01, 0), .040, .030, .80); D, A, B = _sol((0, -.205, -.25), .175); O = [D] + [_tacha_ouro(p, g, .030) for p, g in f1 + f2] + _raios((0, -.185, -.25), .13, .22, 12, 0, 330, .064, .034, .62) + [poe(torno([(.235, -.03), (.295, -.025), (.305, .0), (.295, .025), (.235, .03)], 72), (0, .01, .495)), poe(torno([(.200, -.026), (.262, -.02), (.270, .0), (.262, .02), (.200, .026)], 72), (0, .01, .19)), poe(torno([(.29, -.03), (.392, -.025), (.405, .0), (.392, .025), (.29, .03)], 72), (0, .01, .885))]
    par_de_luvas([([luva_base(None)], _couro(), 0), (L[3:], pe, 0), (B1 + B2, pe, 0), (O, ou, 0), ([A], _ambar(), 0), (B, m_luz('#ffc860', 1.4), 0)], (.47, .02, .02), (4, 6, 13), boca=(.300, .84)); [luz('POINT', (.47 * l, -.75, -.25), (0, 0, 0), .55, '#ffc05a', .1) for l in (-1, 1)]; _luz(); foto(arg('saida'), lado=-10, cima=9)


def thor20_botas():
    """Grevas do Caminho Reto: duas colunas do primeiro templo. A linha de ouro nunca desvia"""
    pe, ou = _pedra(2.0), _ouro(); a = np.linspace(-PI, PI, 192, endpoint=False); z = np.linspace(1.16, .10, 150)[:, None]; e = np.interp(z, [.10, .5, 1.16], [.250, .292, .312]); cn = np.abs(np.sin(a * 6)); r = e - .034 * cn[None] ** .6 * np.clip((z - .14) * 12, 0, 1) * np.clip((1.12 - z) * 12, 0, 1) + _goiva(np.broadcast_to(a, (150, 192)), (z - .6) * 1.4, 4, 160, .008); C = [pano(np.stack([np.sin(a)[None] * r, .06 - np.cos(a)[None] * r, np.broadcast_to(z, r.shape)], 2), fecha=True)]
    t1, _ = _blocos(.250, 1.15, 1.40, 8, .0, 1.0, PI / 8, 3, (0, .06, 0), .045, .024, 1.10); t2, f2 = _blocos(.220, -.07, .12, 8, .0, 1.0, PI / 8, 5, (0, .06, 0), .045, .024, .95); V = Volume((-.40, -1.02, -.36), (.40, .30, .06), .0105); V.caixa((0, -.10, -.135), (.250, .200, .150), .045, .01); V.caixa((0, -.42, -.165), (.240, .150, .120), .045, .012); V.caixa((0, -.70, -.195), (.215, .140, .090), .045, .012); V.D += (.006 * V.ruido(.10, 9, 3) + .004 * V.ruido(.03, 4, 2)).astype(F); zz = V.eixos[2][None, None, :]; V.D = np.maximum(V.D, -(zz + .290)); C += t1 + t2 + [V.malha()]
    fio = [(0, -.262, 1.12), (0, -.250, .72), (0, -.222, .34), (0, -.206, .12)]; O = [placa(np.array([[(x, y - .012 - .012 * (1 - abs(x) / .032), q) for x in (-.032, -.016, 0, .016, .032)] for _, y, q in curva(fio, 12)]), .020), placa(np.array([[(x, y, q + .010 * (1 - abs(x) / .032)) for x in (-.032, -.016, 0, .016, .032)] for _, y, q in curva([(0, -.24, .036), (0, -.30, .034), (0, -.40, -.022), (0, -.56, -.034), (0, -.68, -.084), (0, -.80, -.092), (0, -.862, -.140), (0, -.866, -.270)], 10)]), .020)]; O += [poe(torno([(.24, -.03), (.330, -.025), (.342, .0), (.330, .025), (.24, .03)], 72), (0, .06, q)) for q in (1.125, .145)]; D, A, B = _sol((0, -.330, 1.275), .118); O += [D] + _raios((0, -.300, 1.30), .10, .34, 7, 12, 168, .072, .034, .66, .05)
    par_de_botas([([sola()], _couro(), 0), (C, pe, 0), (O, ou, 0), ([A], _ambar(), 0)], (((-.36, -.10, 0), (0, 0, 6)), ((.42, -.04, 0), (0, 0, -10)))); _luz(); foto(arg('saida'), lado=-22, cima=9)


def thor20_anel():
    """Anel do Juramento: quem usa promete uma vez só"""
    pe, ou = _pedra(3.4), _ouro(); a = np.linspace(-PI, PI, 200, endpoint=False); s = np.linspace(-1, 1, 24); r0, L = .60, []; w = lambda q: .135 + .075 * (.5 + .5 * np.sin(q)) ** 2; G = np.array([[(math.cos(q) * (r0 + .070 * (1 - abs(x) ** 3) + float(_goiva(q, x * .6, 7, 200, .014))), x * w(q), math.sin(q) * (r0 + .070 * (1 - abs(x) ** 3) + float(_goiva(q, x * .6, 7, 200, .014)))) for q in a] for x in s[::-1]]); objeto('aro', placa(G, .075, True), pe); O = [tubo_malha_([(math.cos(q) * (r0 + .022), l * (w(q) + .004), math.sin(q) * (r0 + .022)) for q in np.linspace(0, 2 * PI, 160)], [.024, .024], 9) for l in (-1, 1)]
    V = Volume((-.46, -.30, .52), (.46, .30, .92), .0075); V.caixa((0, 0, .72), (.330, .185, .080), .035, .02); V.caixa((0, 0, .64), (.240, .165, .06), .03, .05); V.rocha(.16, .012, .008, .014, 3, .3, .03); V.D += (.007 * V.ruido(.045, 3, 3)).astype(F); objeto('mesa', V.malha(), pe); c = np.array((0, -.045, .80)); D, A, B = _sol(c + (0, -.150, .02), .210); O += [D] + _raios(c + (0, .02, .0), .14, .62, 9, 6, 174, .115, .062, .66) + [placa(np.array([[(x, -.205 * k, zz) for x in np.linspace(-.35, .35, 24)] for k, zz in ((1, .772), (1, .800), (-1, .800), (-1, .772))]), .016)]
    for l in (-1, 1): O += [tubo_([(math.cos(q) * (r0 + .09), y, math.sin(q) * (r0 + .09)) for q, y in ((PI / 2 - l * .62, -.17), (PI / 2 - l * .80, -.19), (PI / 2 - l * 1.05, -.12), (PI / 2 - l * 1.40, -.02))], [.040, .038, .030, .006], 10, 8), _tacha_ouro((l * .27, -.180, .715), 0, .028)]
    objeto('ouro', solta(O), ou); objeto('ambar', A, _ambar(), False); objeto('contas', solta(B), m_luz('#ffc860', 1.3)); luz('POINT', (0, -.7, .95), (0, 0, 0), .5, '#ffc05a', .1); _luz(); foto(arg('saida'), lado=-24, cima=13)


def thor20_colar():
    """Medalha do Sol Baixo: a hora em que ele e a irmã voltavam para casa"""
    pe, ou = _pedra(2.6), _ouro(); a = np.linspace(-PI, PI, 160, endpoint=False); R = np.linspace(.001, 1, 40); f = lambda x, z: -.050 - .012 * (z > .0) + (.0 if z > -.02 else -.055 - .030 * math.sin(x * 7 + 1) * math.sin(z * 9)); G = np.array([[(math.cos(q) * r * .60, f(math.cos(q) * r, math.sin(q) * r) + float(_goiva(math.cos(q) * r * 2.4, math.sin(q) * r, 5, 260, .014)), math.sin(q) * r * .60) for q in a] for r in R]); objeto('disco', placa(G, .10, True), pe); O = [poe(aro((0, 0, 0), .625, .050, 'y', 120, 14), (0, -.02, 0)), poe(aro((0, 0, 0), .545, .014, 'y', 120, 10), (0, -.075, 0))] + _raios((0, -.085, -.02), .17, .335, 9, 8, 172, .088, .040, .70) + [_tacha_ouro((math.cos(q) * .625, -.060, math.sin(q) * .625), 0, .030) for q in np.linspace(0, 2 * PI, 16, endpoint=False) + .19]
    D, A, B = _sol((0, -.085, -.01), .165); O.append(_corta_z(D, -.018)); objeto('ambar', _corta_z(A, -.010), _ambar(), False); O += [tubo_([(-.52, -.105, -.022), (0, -.118, -.022), (.52, -.105, -.022)], [.020, .024, .020], 9, 8), poe(aro((0, 0, 0), .085, .032, 'y'), (0, -.01, .755))] + _raios((0, -.01, 0), .66, .30, 5, 234, 306, .085, .045, .72); rs = np.random.RandomState(2)
    for l in (-1, 1):
        c = curva([(.06 * l, .0, .80), (.28 * l, .03, 1.00), (.48 * l, .03, 1.26), (.62 * l, .0, 1.62)], 24); n = len(c)
        for k in range(6): i = int((k + .5) / 6 * (n - 1)); t = c[min(n - 1, i + 2)] - c[max(0, i - 2)]; g = math.degrees(math.atan2(t[2], t[0])); O.append(poe(placa(np.array([[(x, -.012 - .020 * (1 - (y / .062) ** 2), y * (1 - .35 * (abs(x) / .088) ** 3)) for x in np.linspace(-.088, .088, 9)] for y in np.linspace(-.062, .062, 7)]), .018), tuple(c[i]), (rs.uniform(-6, 6), -g, 0))); O.append(poe(aro((0, 0, 0), .030, .012, 'y'), tuple(c[min(n - 1, int((k + 1) / 6 * (n - 1)))] + (0, -.01, 0))))
    objeto('ouro', solta(O), ou); luz('POINT', (0, -.8, .1), (0, 0, 0), .6, '#ffc05a', .1); _luz(); foto(arg('saida'), lado=-14, cima=5)
def _corta_z(m, z0): v, f, at = m; v = np.array(v, F); v[:, 2] = np.maximum(v[:, 2], z0); return v, f, at
