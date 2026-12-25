# Conjunto das Correntes do Entre (Livro II, cap. 11, a Prisão entre Mundos: "não havia chão nem céu, apenas milhares de correntes").
# Aço azulado, frio e gasto; elos quebrados presos na peça; a luz azul só nas frestas
from bases import *

AZUL, HALO = '#4fa8ff', '#7fb4e8'
def _aco(f=.030, fer=.30): return m_ferro('#1a1f26', '#46515e', '#d6e2ee', fio='#75828f', f_fio=f, ferrugem=fer, c_fer='#4a2a18')
def _grosso(): return m_ferro('#14181d', '#3a434d', '#cbd8e4', ferrugem=.45, c_fer='#54301a', rug=(.34, .58))
def _luz(p, f): luz('POINT', p, (0, 0, 0), f, AZUL, .05)
def _zigue(t, s, cx=lambda t: .10 * np.sin(t * 19) + .07 * np.sin(t * 43), l=.030): return (np.abs(s - cx(t)) < l * (1 - .6 * t)).astype(F)


def lamina_elo():
    """espadão partido na ponta, com um elo gigante atravessado na lâmina; a rachadura do meio ainda acende"""
    aco, gr, couro = _aco(), _grosso(), m_couro('#0e0c0c', '#2a2320'); lam = m_lamina('#20262d', '#566270', '#b9c6d2', aceso=(AZUL, 7.0)); fim = lambda s: .10 + .10 * s + .05 * np.sin(s * 9 + 1) + .025 * np.sin(s * 23); rs = np.random.RandomState(8); N = [(q, rs.uniform(.05, .14), rs.uniform(.008, .018)) for q in rs.uniform(.1, .85, 7)]
    objeto('lamina', poe(lamina_reta(2.05, lambda t: .225 + .035 * math.sin(t * 3.0), .105, 340, 30, .40, .42, fim, lambda t: 1 - sum(p * np.clip(1 - np.abs(t - q) / l, 0, 1) for q, p, l in N), lambda t, s: _zigue(t, s) * (t > .16) * (t < .97)), (0, 0, -.32)), lam)
    G = [poe(elo_aberto(1.02, .36, .060, 20, .22), (0, 0, -.40), (90, 0, 0)), poe(elo(.52, .30, .056), (0, 0, .42), (0, 0, 90)), poe(elo(.46, .27, .050), (.21, -.02, .30), (70, 40, 20))]; D = [corrente([(.30, -.03, .16), (.42, -.10, -.10), (.44, -.12, -.44), (.34, -.12, -.72)], .23, .155, .030, 12, 3), poe(elo_aberto(.24, .16, .030, 46, .5), (.31, -.12, -.86), (90, 75, 10))]
    q = np.linspace(0, 1, 260); D.append(tubo_malha_([(math.cos(x * 34) * .082, math.sin(x * 34) * .082, -.48 - .56 * x) for x in q], [.017, .017], 7)); objeto('elos', solta(G + D), gr); objeto('cabo', tubo_([(0, 0, -.38), (0, 0, -1.10)], [.066, .060], 16, 8), couro); objeto('punho', solta([poe(aro((0, 0, 0), .070, .032), (0, 0, z)) for z in (-.44, -1.06)] + [poe(elo(.30, .24, .050), (0, 0, -1.24), (90, 90, 0)), placa(np.array([[(math.cos(a) * .27, math.sin(a) * .085, z) for a in np.linspace(0, 2 * np.pi, 50, endpoint=False)] for z in (-.20, -.27, -.35)]), .03, True)]), aco)
    _luz((0, -.16, .55), 1.6); _luz((0, -.16, 1.1), 1.2); gira_tudo(40); vitrine((0, 0, .1), 1.2, 1.05, c_borda2=HALO); foto(arg('saida'), (.30, 0, .22), 3.05, -10, 6)


def elmo_entre():
    """a cabeça de um preso: grade no rosto com a barra do meio arrebentada, coleira de grilhão e a corrente que sobrou"""
    aco, gr = _aco(.034), _grosso(); testa = lambda a: .30 + .05 * math.exp(-(a / .5) ** 2); q = lambda z: float(np.interp(z, [-.9, -.60, -.52, .22, .30, .6], [.22, .22, .74, .80, .80, .80])); L = [cupula(testa), *[lado_do_elmo(l, q, testa, lambda a: -.80 - .10 * math.exp(-(a / .5) ** 2)) for l in (-1, 1)]]
    for k, (z, r) in enumerate(((-.74, .03), (-.90, .10))): L.append(placa(np.array([[no_elmo(a, z + h, r + .10 * (-h) / .16 + .02) for a in np.linspace(-np.pi, np.pi, 110, endpoint=False)] for h in (-.16, -.08, 0)]), .038, True))
    objeto('chapas', solta(L, 0), aco); objeto('breu', forro_elmo(), m_breu()); G = [no_elmo_fio([(a, .34), (a * 1.02, 0), (a, -.58)], [.034, .034], .060) for a in (-.58, -.30, .30, .58)] + [no_elmo_fio([(-.84, z), (0, z), (.84, z)], [.030, .030], .085) for z in (-.17,)] + [no_elmo_fio([(0, .34), (.01, .20)], [.034, .034, .018], .060), tubo_malha_(curva([tuple(no_elmo(-.0, -.58, .06)), tuple(no_elmo(-.02, -.42, .08)), tuple(no_elmo(-.10, -.30, .26)), tuple(no_elmo(-.16, -.27, .42))], 8), [.034, .034, .030, .014], 9)]
    G += [no_elmo_fio([(-.90, .295), (-.4, .335), (0, .36), (.4, .335), (.90, .295)], [.040, .040], .035), no_elmo_fio([(-.80, -.60), (0, -.645), (.80, -.60)], [.040, .040], .045)]; G += bolinhas([no_elmo(a, z, .085) for a in (-.84, -.58, -.30, 0, .30, .58, .84) for z in (.33, -.62)], .036); G += bolinhas([no_elmo(a, .44, .035) for a in np.linspace(-2.6, 2.6, 13)], .030) + [no_elmo_fio([(0, .46), (0, .70), (0, .90)], [.050, .040, .020], .035)]
    corpo, arco = cadeado(); c = no_elmo(.42, -.92, .20); G += [poe(corpo, c, (-6, 0, 24), .72), poe(arco, c + np.array((0, 0, .0)), (-6, 0, 24), .72)]; b = no_elmo(-.75, -.90, .16); G += [corrente([tuple(b), tuple(b + (-.10, -.12, -.22)), tuple(b + (-.05, -.14, -.46))], .23, .155, .030, 14, 5), poe(elo_aberto(.24, .16, .030, 46, .5), b + np.array((-.02, -.14, -.60)), (80, 70, 0))]
    objeto('grade', solta(G), gr); olhos_frios(AZUL, .25, .05, -.56, 5.0, .075, .015, 10); _luz((0, -.45, .02), 1.6); vitrine((0, 0, -.1), 1.05, 1.0, c_borda2=HALO); foto(arg('saida'), (-.02, 0, -.16), 2.62, -28, 7)


def couraca_elos():
    """cota de malha argola por argola, duas correntes de navio cruzadas no peito e o cadeado aberto no meio"""
    aco, gr, couro = _aco(.036), _grosso(), m_couro('#0e0c0c', '#2a2320'); malha = m_ferro('#12161b', '#39424c', '#b9c7d4', rug=(.30, .5)); couraca(aco, couro, m_tecido('#050608', '#0c0f14', '#1c232c'), 2, 4, (.54, .58, .43), (-90, -48, -132, -10, -170), (1.36, 1.26), False, m_tecido('#080a0e', '#161d28', '#3a4a5c'), chapa=False)
    a = np.linspace(-1.05, 1.05, 90); T = np.linspace(0, 1, 34)[:, None]; topo = np.where(np.abs(a) < .55, .60 + .24 * (np.abs(a) / .55) ** 2, .84); pe = .30 - .10 * np.exp(-(a / .30) ** 2) + .06 * np.abs(a); objeto('alto', placa(no_tronco(np.broadcast_to(a, (34, 90)), topo + (pe - topo) * T, np.full((34, 90), .035)), .050), aco)
    objeto('malha', cota(lambda q, z, o: no_tronco(q, z, np.full(np.shape(q), o)), -1.9, 1.9, -.84, .52, 58, 27, .058, .0135, -.030), malha); S = lambda q, z, o=.10: tuple(no_tronco(q, z, o)); G = [corrente([S(1.10 * l, .66, .09), S(.62 * l, .42, .14), S(0, .02, .16 + .03 * l), S(-.62 * l, -.40, .12), S(-1.12 * l, -.70, .09)], .30, .205, .040, 8, 5 + l) for l in (-1, 1)]; corpo, arco = cadeado(); c = np.array(S(0, .02, .22)); G += [poe(corpo, c, (0, 6, 0), 1.0), poe(arco, c + np.array((.0, 0, .06)), (0, 6, 34), 1.0)]
    G += [corrente([S(q, -.79, .09) for q in np.linspace(-2.6, 2.6, 24)], .26, .17, .034, 6, 9)]; objeto('correntes', solta(G), gr); [_luz(tuple(c + (x, -.10, z)), .8) for x, z in ((0, -.02),)]; bola_de_luz(tuple(c + (0, -.085, -.03)), (.022, .02, .05), m_luz(AZUL, 9.0)); vitrine((0, 0, -.05), 1.15, 1.05, c_borda2=HALO); foto(arg('saida'), (0, 0, -.13), 2.86, -24, 8)


def grilhoes_entre():
    """as algemas continuam no pulso; a corrente é que não"""
    aco, gr, couro = _aco(.026), _grosso(), m_couro('#0e0c0c', '#2a2320'); L = mao_de_chapas(1.0, True, (((0, .01, .22), (0, .01, .70), .230, .330, .10, .04), ((0, .01, -.06), (0, .01, .16), .190, .225, .04, .05))); P = np.array([[(math.sin(a) * r, .01 - math.cos(a) * r, z) for a in np.linspace(0, 2 * np.pi, 80, endpoint=False)] for r, z in ((.300, .245), (.325, .22), (.330, .12), (.325, .02), (.300, -.005))]); G = [placa(P, .060, True)]
    for z in (.225, .015): G.append(tubo_([(math.sin(a) * .345, .01 - math.cos(a) * .345, z) for a in np.linspace(0, 2 * np.pi, 60)], [.026, .026], 9, 1))
    for z in (.18, .12, .06): G.append(poe(aro((0, 0, 0), .030, .024), (-.375, .01, z), (0, 0, 0)))
    corpo, arco = cadeado(); G += [poe(corpo, (.02, -.40, .10), (0, 0, 2), .62), poe(arco, (.02, -.40, .11), (0, 0, 2), .62)]; G += [poe(aro((0, 0, 0), .075, .026, 'x'), (.40, -.02, .12))]; G += [corrente([(.42, -.02, .06), (.50, -.07, -.18), (.52, -.10, -.42)], .24, .16, .031, 10, 7), poe(elo_aberto(.25, .165, .031, 48, .55), (.53, -.10, -.58), (85, 78, 0))]
    par_de_luvas([([luva_base(None)], couro, 0), (L, aco, 0), (G, gr, 0), (garras(.17, .80), gr, 0)], (.47, .02, .06), (4, 6, 12), (.312, .66)); [_luz((.45 * l, -.46, .14), .5) for l in (-1, 1)]; vitrine((0, 0, -.1), 1.0, 1.05, c_borda2=HALO); foto(arg('saida'), (0, 0, -.27), 2.36, -10, 9)


def passos_nada():
    """tornozeleiras de preso, a corrente rompida entre as duas, e lascas do nada debaixo da sola"""
    aco, gr, couro = _aco(.028), _grosso(), m_couro('#0e0c0c', '#2a2320'); L = bota_de_placas(None); L[-1] = joelheira(); P = np.array([[(math.sin(a) * r, .055 - math.cos(a) * r, z) for a in np.linspace(0, 2 * np.pi, 80, endpoint=False)] for r, z in ((.262, .33), (.285, .31), (.290, .21), (.285, .11), (.262, .09))]); G = [placa(P, .055, True)] + [tubo_([(math.sin(a) * .300, .055 - math.cos(a) * .300, z) for a in np.linspace(0, 2 * np.pi, 60)], [.022, .022], 9, 1) for z in (.315, .105)] + [poe(aro((0, 0, 0), .065, .024, 'x'), (0, -.30, .20), (0, 0, 90))]
    D = [poe(corrente([(-.86 + .9 * 0, 0, 0), (0, 0, 0)], .01, .01, .001), (0, 0, -9))][:0]; C = [bota_base(), sola()]; par_de_botas([(C, couro, 0), (L, aco, 0), (G, gr, 0)]); objeto('corrente', solta([corrente([(-.30, -.46, .16), (-.18, -.62, -.02), (.0, -.66, -.10)], .20, .135, .026, 10, 3), poe(elo_aberto(.21, .14, .026, 48, .5), (.10, -.68, -.13), (70, 20, 0)), corrente([(.40, -.42, .17), (.42, -.56, .0), (.44, -.62, -.16)], .20, .135, .026, 10, 4)]), gr)
    cr = m_cristal('#020810', '#3f8fd8', .7, .5, .05, .4); rs = np.random.RandomState(4); S = []
    for bx, by, gz in ((-.30, -.10, 5), (.38, -.06, -9)):
        for k in range(9): y = -.86 + k * .135; x = rs.uniform(-.12, .12); q = np.array((x, y, 0)); g = math.radians(gz); S.append(cristal((bx + q[0] * math.cos(g) - q[1] * math.sin(g), by + q[0] * math.sin(g) + q[1] * math.cos(g), -.29), (bx + q[0] * math.cos(g) - q[1] * math.sin(g) + rs.uniform(-.05, .05), by + q[0] * math.sin(g) + q[1] * math.cos(g), -.29 - rs.uniform(.06, .17)), rs.uniform(.05, .09), 5, k))
    objeto('nada', solta(S, .6), cr, False); [_luz((x, -.35, -.46), 2.2) for x in (-.3, .38)]; vitrine((.05, 0, .45), 1.05, 1.05, c_borda2=HALO); foto(arg('saida'), (.10, -.14, .46), 2.34, -38, 14)


def anel_elo():
    """uma volta de corrente fechada num anel; o último elo rachou e é por ali que a luz sai"""
    aco, gr = _aco(.020, .2), _grosso(); r = .60; C = [(math.cos(a) * r, 0, math.sin(a) * r) for a in np.linspace(math.radians(118), math.radians(422), 40)]; G = [corrente(C, .30, .215, .046, 0, 2)]; A, w = aro_do_anel(None, r - .045, .11, .10, .040); topo = [poe(elo(.62, .42, .085), (0, 0, .70), (90, 0, 0)), poe(elo(.36, .27, .055), (.32, 0, .56), (0, 50, 0)), poe(elo(.36, .27, .055), (-.32, 0, .56), (0, -50, 0))]; objeto('corrente', solta(G + topo), gr); objeto('dentro', A, aco); fresta = m_luz(AZUL, 14.0)
    pts = [(-.03, -.092, .86), (.02, -.098, .90), (-.015, -.085, .945), (.02, -.05, .99), (-.01, 0, 1.005)]; objeto('fresta', tubo_(pts, [.006, .015, .016, .012, .005], 7, 6), fresta); objeto('fresta', tubo_([(.02, -.098, .90), (.07, -.09, .925), (.10, -.07, .955)], [.010, .008, .003], 6, 5), fresta); objeto('pedra', poe(gema(.150, .6, 8, .5), (0, -.02, .70), (75, 0, 0)), m_pedra('#020812', '#1c5fb4', .8), False); objeto('engaste', poe(aro((0, 0, 0), .150, .024), (0, -.01, .70), (75, 0, 0)), aco)
    _luz((0, -.14, .92), .5); vitrine((0, 0, .2), .85, 1.0, c_borda2=HALO); foto(arg('saida'), (0, 0, .17), 2.05, -32, 22)


def chave_entre():
    """a chave que não abre: a argola é uma cela com grade, e os dentes foram fundidos num bloco"""
    aco, gr = _aco(.022, .35), _grosso(); L = [aro((0, 0, .52), .30, .052, 'y', 90, 14), aro((0, 0, .52), .215, .020, 'y', 70, 10)] + [tubo_([(x, 0, .52 - math.sqrt(.30 ** 2 - x * x)), (x, 0, .52 + math.sqrt(.30 ** 2 - x * x))], [.020, .020], 8, 4) for x in (-.14, 0, .14)] + [tubo_([(-.30, 0, .52), (.30, 0, .52)], [.018, .018], 8, 4)]; L += [ponta((math.cos(a) * .33, 0, .52 + math.sin(a) * .33), (math.cos(a) * .47, 0, .52 + math.sin(a) * .47), .050, .034, (0, 0, 0), (0, -1, 0), 12, 14) for a in np.radians((0, 45, 135, 180))]
    L += [tubo_([(0, 0, .22), (0, 0, -.98)], [.060, .052], 16, 10)] + [poe(aro((0, 0, 0), .064, .026), (0, 0, z)) for z in (.17, .09, -.30, -.94)]; V = Volume((-.02, -.12, -.96), (.52, .12, -.42), .0085); V.caixa((.24, 0, -.69), (.21, .050, .20), .018, .01); [V.caixa((.42, 0, z), (.07, .09, .022), .008, .010, None, True) for z in (-.58, -.80)]; [V.caixa((x, 0, -.50), (.018, .09, .055), .008, .010, None, True) for x in (.16, .30)]; [V.bola((x, y, z), r, .06) for x, y, z, r in ((.36, -.03, -.66, .075), (.20, .02, -.86, .07), (.44, 0, -.74, .06), (.30, -.04, -.76, .06), (.12, -.03, -.60, .055))]; V.D += .006 * V.ruido(.09, 4, 2); L.append(V.malha()); objeto('chave', solta(L), aco)
    fr = m_luz(AZUL, 12.0); objeto('fresta', tubo_([(.10, -.062, -.52), (.17, -.075, -.62), (.15, -.075, -.70), (.25, -.095, -.76), (.24, -.075, -.88)], [.004, .012, .013, .012, .004], 7, 7), fr); objeto('fresta', tubo_([(.17, -.075, -.62), (.27, -.075, -.60), (.35, -.10, -.64)], [.009, .008, .003], 6, 5), fr); objeto('corrente', solta([corrente([(.05 * l, 0, .94), (.22 * l, .03, 1.10), (.42 * l, .02, 1.28), (.60 * l, 0, 1.52)], .19, .13, .025, 10, 3 + l) for l in (-1, 1)] + [aro((0, 0, .90), .062, .022, 'x')]), gr)
    _luz((.24, -.20, -.70), .7); gira_tudo(-9); vitrine((0, 0, .1), .95, 1.0, c_borda2=HALO); foto(arg('saida'), (.05, 0, .19), 2.62, -20, 6)
