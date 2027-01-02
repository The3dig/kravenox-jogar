# KRAVENOX, nível 40, FOME ANTIGA ("Quem tem fome há tanto tempo aprende a esperar"; 2/1/2027): a casca do nível 20 ganhou boca. Dente amarelo, couro curtido de
# fumaça, e a brasa só lá no fundo da garganta. Nada de sangue.
from conjuntos import *
def _casca(f=.8): return m_lasca_negra(1.7, .030, f, (.56, .68), 2, '#050304', '#221618', '#a08878', (.28, .60))
def _dente(e=3): return m_osso_velho('#4c3014', '#b8965c', '#fbeec8', '#0c0602', esc=e)
def _goela(f=1.3): return m_brasa('#0a0101', '#300604', ('#a80e04', '#ff6a20'), .16, 3.2, f, None, .05)
def _couro(): return m_couro('#0c0705', '#35201a', '#8c6250')
def _raiz_s(): return m_espinho('#140c07', '#5c4028', '#c8a878', (.50, .82))
def _br(k=2.0): return m_luz('#ff3a0c', k)
def _luz_(k=1.05): vitrine((0, 0, 0), 1.1, k, c_chave='#ffeeda', c_borda='#dccfc8', c_borda2='#e8602c', mundo='#1c1715', f_mundo=.56)
def _dentes(P, sem=1):
    """P = [(raiz, ponta, grossura)]: dentes tortos, cada um com a sua idade"""
    rs = np.random.RandomState(sem); return [espinho(tuple(a), tuple(np.array(b, F) + rs.uniform(-.015, .015, 3)), r * rs.uniform(.85, 1.15), tuple(rs.uniform(-.02, .02, 3) + (0, -.02, 0)), 14, 11) for a, b, r in P]


def krav40_arma():
    """Presa que Pergunta: tem a forma de uma pergunta, e só aceita uma resposta"""
    P = [(0, 0, -.30), (.02, 0, .16), (.34, 0, .56), (.46, 0, 1.02), (.20, 0, 1.46), (-.26, 0, 1.46), (-.56, 0, 1.06)]; R = lambda t: .165 * (1 - t) ** .55 * (1 + .25 * math.exp(-((t - .05) / .06) ** 2)) + .005; objeto('presa', espinhao(P, R, 4, 260, 14, .55, .22, 0, .05, 3), _dente(1.4)); C, T, N, B = linha(P, 200); D = []
    for k, t in enumerate(np.linspace(.16, .80, 9)): i = int(t * 199); o = N[i] * np.sign(N[i] @ (C[i] - np.array((-.05, 0, 1.0)))); D.append((C[i] + o * R(t) * .6, C[i] + o * (R(t) + .15 - .010 * k) + T[i] * .06, .040 - .002 * k))
    objeto('dentinhos', solta(_dentes(D, 4)), _dente()); objeto('gengiva', solta([raiz([(-.02, 0, -.34), (.03, .0, -.10), (-.01, 0, .14), (.10, 0, .30)], [.150, .190, .165, .04], 5, 7, .20, 5, .16, 20, 24, .03)] + [raiz([(math.cos(a) * .12, math.sin(a) * .12, -.24), (math.cos(a + .5) * .17, math.sin(a + .5) * .16, .06), (math.cos(a + .9) * .13 + .08, math.sin(a + .9) * .12, .34)], [.040, .034, .006], int(a * 9), 4, .2, 4, .1, 12, 12) for a in np.linspace(0, 2 * PI, 6, endpoint=False)]), _casca()); objeto('cabo', solta([tubo_([(0, 0, -.34), (.02, 0, -.66), (0, 0, -1.02)], [.074, .084, .070], 16, 8)]), _couro()); q = np.linspace(0, 1, 170); objeto('tira', solta([tubo_malha_([(math.cos(x * 34) * .088, math.sin(x * 34) * .088, -.40 - .56 * x) for x in q], [.019, .019], 7)]), m_couro('#1c0c08', '#5c2c1c', '#c07c54')); objeto('ponto', solta([(lambda v, f, at: (v * (.125, .115, .125) + (0, 0, -1.30), f, {}))(*bolota_(1.0, 30, 20))]), _dente(2)); objeto('anel_ponto', solta([aro((0, 0, -1.04), .078, .030, 'z', 40, 10)] + [tubo_([(0, 0, -1.06), (0, 0, -1.20)], [.020, .020], 8, 3)]), _casca(.3)); objeto('fresta', solta([tubo_malha_([(x, -.092, z) for x, z in ((-.03, -.20), (.03, -.08), (-.02, .04), (.05, .18), (.16, .34))], [.014, .005], 7)]), _br(2.2)); gira_tudo(14); _luz_(); foto(arg('saida'), lado=-10, cima=6)


def krav40_capacete():
    """Elmo da Boca Fechada: fechou a boca para não assustar ninguém, e assustou mais"""
    ca = _casca(); te = lambda a: -.10 + .10 * math.exp(-(a / .45) ** 2) - .25 * max(0, abs(a) - 1.5); cu = cupula(te, quina=.10, o=.02, grossa=.07); a = np.linspace(-2.05, 2.05, 110); T = np.linspace(0, 1, 40)[:, None]; z0, z1 = -.34 - .05 * np.cos(a) + .10 * np.abs(a) ** 2 / 4, -.99 + .10 * (np.abs(a) / 2.05) ** 2; Z = z0 + (z1 - z0) * T; quei = placa(no_elmo(np.broadcast_to(a, Z.shape), Z, .050 + .07 * np.exp(-(a / .5) ** 2) * np.sin(PI * T), .14), .070); objeto('casco', solta([cu, quei], 0), ca); objeto('breu', forro_elmo(-.07), m_breu()); D = []
    for k, x in enumerate(np.linspace(-1.62, 1.62, 15)): b, e = no_elmo(x, te(x) + .03, .050, .10), no_elmo(x, -.43 - .05 * math.cos(x) + .08 * (k % 2), .085, .10); D.append((b, e, .068 if k % 2 == 0 else .050))
    for k, x in enumerate(np.linspace(-1.52, 1.52, 14)): zb = float(np.interp(x, a, z0)); b, e = no_elmo(x, zb - .05, .070, .10), no_elmo(x, -.10 - .03 * (k % 2), .060, .10); D.append((b, e, .060 if k % 2 else .046))
    objeto('dentes', solta(_dentes(D, 5)), _dente()); objeto('goela', placa(no_elmo(*np.meshgrid(np.linspace(-1.7, 1.7, 60), np.linspace(-.05, -.50, 20)), np.full((20, 60), -.030)), .01), _goela(1.2)); S = []
    for k, (x, z, h, r, dx) in enumerate(((0, .66, .62, .110, 0), (.42, .62, .46, .090, .34), (-.42, .62, .54, .095, -.40), (.9, .48, .36, .080, .6), (-.9, .48, .30, .075, -.6), (2.6, .55, .40, .085, .2), (-2.6, .55, .44, .085, -.2))): b = no_elmo(x, z, -.02, .1); S.append(espinhao([tuple(b), tuple(b + (dx * .2, .05, h * .5)), tuple(b + (dx * .55 + .04 * (-1) ** k, .16, h))], lambda t, r=r: r * (1 - t) ** .9 + .003, 5, 40, 5, .85, .2, k * 30, .12, k))
    objeto('espinhos', solta(S), ca); objeto('sobrancelha', solta([no_elmo_fio([(l * 1.25, .16), (l * .75, .12), (l * .16, -.01)], [.030, .060, .050], .045, quina=.10) for l in (-1, 1)]), ca); objeto('olhos', solta([tubo_malha_([tuple(no_elmo(l * x, z, .068, .10)) for x, z in ((.34, .045), (.46, .068), (.60, .085))], [.020, .006], 8) for l in (-1, 1)]), _br(3.0)); _luz_(); foto(arg('saida'), lado=-20, cima=4)


def krav40_armadura():
    """Casca Faminta: a barriga aprendeu a falar antes dele"""
    ca = _casca(); couraca(ca, _couro(), None, 1, 5, (.58, .62, .46), (-90, -50, -130, -12, -168), (1.34, 1.28), False, m_tecido('#0a0605', '#2c1c16', '#7c5c4c')); lab = lambda x: -.06 - .20 * (x / .95) ** 2 * .9; M, g = [], np.linspace(-1.0, 1.0, 60); ab = lambda x: .235 * max(0, 1 - (abs(x) / 1.02) ** 2.2) + .004; objeto('goela', placa(np.array([[no_tronco(x, lab(x) + ab(x) * v, .054) for x in g] for v in np.linspace(1, -1, 16)]), .006), _goela(1.5)); objeto('beicos', solta([tubo_malha_([tuple(no_tronco(x, lab(x) + s * (ab(x) + .030) + .012 * math.sin(x * 21 + s), .075)) for x in np.linspace(-1.06, 1.06, 70)], [.052, .052], 12) for s in (-1, 1)] + [no_peito([(l * 1.02, lab(1.02)), (l * 1.18, lab(1.0) - .10), (l * 1.34, lab(1.0) - .07)], [.050, .034, .010], .06) for l in (-1, 1)]), ca); D = []
    for k, x in enumerate(np.linspace(-.90, .90, 13)): D.append((no_tronco(x, lab(x) + ab(x) + .02, .075), no_tronco(x * 1.02, lab(x) - ab(x) * (.35 if k % 2 == 0 else -.05), .125), .060 if k % 2 == 0 else .046))
    for k, x in enumerate(np.linspace(-.82, .82, 12)): D.append((no_tronco(x, lab(x) - ab(x) - .02, .075), no_tronco(x * 1.02, lab(x) + ab(x) * (.30 if k % 2 else -.10), .115), .055 if k % 2 else .042))
    objeto('dentes', solta(_dentes(D, 7)), _dente()); S = []
    for l in (-1, 1):
        for k, (x, y, z, dx, h, r) in enumerate(((.60, -.05, .78, .05, .48, .100), (.86, -.04, .74, .30, .62, .115), (1.10, .0, .54, .55, .34, .095), (1.14, .0, .32, .50, -.04, .075))): b = np.array((l * x, y, z)); S.append(espinhao([tuple(b), tuple(b + (l * dx * .35, -.03, h * .5)), tuple(b + (l * dx * .9, .0, h))], lambda t, r=r: r * (1 - t) ** .9 + .003, 5, 40, 5, .85, .2, k * 30, .14, k + 3))
    objeto('espinhos', solta(S), ca); objeto('veias', solta([no_peito([(l * .22, .48), (l * .34, .34), (l * .26, .24)], [.010, .008, .002], .054) for l in (-1, 1)]), _br(1.2)); luz('POINT', (0, -.95, -.10), (0, 0, 0), 1.2, '#ff5a20', .1); _luz_(); foto(arg('saida'), lado=-14, cima=6)


def krav40_luvas():
    """Dedos de Raiz Seca: procuraram água tão fundo que esqueceram de voltar"""
    ra, ca = _raiz_s(), _casca(); R, U_ = [], []; rs = np.random.RandomState(4)
    for k, (p, r) in enumerate(ossos_da_mao()):
        e = (p[3] - p[2]) / np.linalg.norm(p[3] - p[2]); Q_ = [tuple(p[0] + (0, .02, .22)), tuple(p[0]), tuple(p[1] + (0, -.06, 0)), tuple(p[2] + (0, -.03, 0)), tuple(p[3] + (0, -.02, 0)), tuple(p[3] + e * .24 + (rs.uniform(-.04, .04), .04, 0))]; R.append(raiz(Q_, [r * 1.05, r * 1.15, r * 1.02, r * .95, r * .74, r * .10], k + 3, 6, .22, 5, .22, 12, 20, .03))
        for j in (1, 2): R.append(raiz([tuple(p[j]), tuple(p[j] + (rs.uniform(-.10, .10), -.10, -.10)), tuple(p[j] + (rs.uniform(-.16, .16), -.08, -.26))], [r * .34, r * .22, .004], 20 + k + j, 3, .2, 3, .1, 8, 10))
    for k in range(11): a = 2 * PI * k / 11; o = lambda q, rr: (math.cos(a + q) * rr, .01 + math.sin(a + q) * rr, 0); R.append(raiz([tuple(np.array(o(.0, .125)) + (0, 0, -.30)), tuple(np.array(o(.5, .195)) + (0, 0, .05)), tuple(np.array(o(1.1, .235)) + (0, 0, .42)), tuple(np.array(o(1.5, .300 + .05 * (k % 3))) + (0, 0, .80 + .10 * rs.uniform(-1, 1)))], [.060, .074, .066, .012], 40 + k, 6, .22, 5, .16, 20, 16, .03))
    S = [_lasca_c(a, z, h, rs) for a, z, h in ((-.5, .18, .46), (.35, .10, .52), (1.2, .22, .40), (-1.3, .20, .44))]; par_de_luvas([([luva_base(None)], m_couro('#0c0805', '#2c1e14', '#6c5038'), 0), (R, ra, 0), (S, ca, 0), (_dentes([(p[0] + (0, -r * .9, 0), p[0] + (0, -r * 1.3 - .15, .09), r * .55) for p, r in ossos_da_mao()[:4]], 6), _dente(), 0)], lugar=(.50, .02, .02), boca=(.215, .60)); _luz_(1.1); foto(arg('saida'), lado=-8, cima=8)
def _lasca_c(a, z, h, rs):
    from c_vkr import _lasca; o = np.array((math.sin(a), -math.cos(a), 0)); return _lasca(tuple(o * .245 + (0, .01, z)), tuple(o * .34 + (0, .01, z + h)), .15, .040, tuple(o), int(a * 10) + 40, 26, 18, .04)


def krav40_botas():
    """Rastro de Cinza Quente: dá para saber por onde ele passou, e há quanto tempo"""
    from c_vkr import _lasca; ca = _casca(); rs = np.random.RandomState(5); S = []
    for k in range(11): a = -1.7 + 3.4 * (k % 6) / 5 + (.28 if k > 5 else 0); al = k > 5; o = np.array((math.sin(a), -math.cos(a), 0)); R = .225 + .050 * al; S.append(_lasca(tuple(o * R + (0, .06, .14 + .44 * al)), tuple(o * (R + .09) + (0, .06, .76 + .48 * al + rs.uniform(-.06, .08))), .150, .042, tuple(o), 61 + k, 28, 18, .02))
    L = bota_de_placas(None, lames=6); G = _dentes([((x, -.64, -.18), (x * 1.5, -.96 + abs(x), -.24), .060) for x in (-.10, 0, .10)] + [((0, -.38, 1.08), (0, -.66, 1.34), .075), ((0, .28, .25), (0, .56, .36), .060)], 8); Ci, Br = [], []
    for k in range(46): t = rs.uniform(0, 2 * PI); y = -.285 - .60 * math.cos(t); w = float(np.interp(y, [-.90, -.70, -.42, -.10, .12, .32], [.04, .16, .24, .21, .20, .06])); p = (math.copysign(w, math.sin(t)) * rs.uniform(.6, 1.35), y, -.30 + rs.uniform(-.01, .03)); r = rs.uniform(.030, .080); m_ = (lambda v, f, at: (v * np.array((1, 1, .62)) * r * (1 + .25 * np.sin(v[:, :1] * 5 + k)) + p, f, {}))(*bolota_(1.0, 12, 9)); (Br if k % 4 == 0 else Ci).append(m_)
    par_de_botas([([bota_base(), sola()], _couro(), 0), (L[2:-1], ca, 0), (S, ca, 0), (G, _dente(), 0), (Ci, m_rocha('#26242a', '#6c6870', '#c4c0c8', '#08070a', esc=5), 0), (Br, m_brasa('#1a0402', '#3c0c06', ('#d01c04', '#ffa030'), .30, 8.0, 2.2, None, .1), 0), ([tubo_malha_([(.10 * math.sin(h * 9), -.315 - .02 * h, h) for h in np.linspace(.20, 1.0, 30)], [.014, .004], 7)], _br(1.8), 0)]); [luz('POINT', (x, -.7, -.22), (0, 0, 0), 1.0, '#ff6a20', .2) for x in (-.3, .4)]; _luz_(); foto(arg('saida'), lado=-18, cima=9)


def krav40_anel():
    """Anel do Osso Roído: roeram por dentro também"""
    V = Volume((-.92, -.30, -.90), (.92, .30, .96), .0105); a = np.linspace(0, 2 * PI, 30); rs = np.random.RandomState(7); V.tubo([(math.cos(t) * .62, 0, math.sin(t) * .62) for t in a], [.135 + .020 * math.sin(t * 2 + 1) for t in a], .02)
    for l in (-1, 1): V.bola((l * .30, 0, .66), (.20, .17, .17), .06)
    for k, (g, s) in enumerate(((20, 1), (48, 1), (118, 1), (150, 1), (205, 1), (238, 1), (300, 1), (330, 1), (70, 0), (180, 0), (270, 0))):      # mordidas em pares
        t = math.radians(g); R_ = .80 if s else .455
        for d in (-.10, .0, .10): V.bola((math.cos(t + d) * R_, rs.uniform(-.10, .06), math.sin(t + d) * R_), (.060, .085, .060), .012, True)
    V.D += (.008 * V.ruido(.10, 5, 4)).astype(F); objeto('osso', V.malha(), _dente(1.6)); D = [((l * .42, -.02, .76), (l * .30, -.06, 1.06), .060) for l in (-1, 1)] + [((l * .22, -.02, .78), (l * .17, -.06, 1.20), .070) for l in (-1, 1)] + [((0, -.02, .78), (0, -.06, 1.02), .055)]; objeto('dentes', solta(_dentes(D, 3)), _dente()); objeto('tendao', solta([raiz([(math.cos(t) * (.62 + .02 * math.sin(t * 5)), -.15 + .03 * math.cos(t * 7), math.sin(t) * (.62 + .02 * math.sin(t * 5))) for t in np.linspace(3.4, 5.9, 12)], [.016, .024, .020, .010], 4, 4, .2, 4, .1, 10, 10)]), _casca(.4)); objeto('brasa', solta([tubo_malha_([(x, -.155, z) for x, z in ((-.13, .68), (-.05, .62), (.03, .69), (.12, .63))], [.012, .004], 7)]), _br(1.8)); _luz_(); foto(arg('saida'), lado=-18, cima=9)


def krav40_colar():
    """Olho que Não Dorme: alguém precisa ficar de vigia enquanto ele finge que dorme"""
    ca = _casca(); m = Material('olho'); p = m.no('SeparateXYZ', {'Vector': pos(m)}).outputs; r = m.conta('POWER', m.conta('ADD', m.conta('MULTIPLY', p[0], p[0]), m.conta('MULTIPLY', p[2], p[2])), .5); n = m.barulho(9, 8, .7, .6); x = m.mistura(m.faixa(r, .175, .190), m.mistura(m.faixa(m.conta('ADD', r, m.conta('MULTIPLY', n, .10)), .10, .22), cor('#ffc23c'), cor('#8c1404')), m.mistura(n, cor('#5c4630'), cor('#c8b48c'))); pu = m.faixa(m.conta('ADD', m.conta('MULTIPLY', m.conta('ABSOLUTE', p[0]), 4.2), m.conta('ABSOLUTE', p[2])), .172, .160); x = m.mistura(pu, x, cor('#020101')); em = m.conta('MULTIPLY', m.faixa(r, .185, .172), m.conta('SUBTRACT', 1.0, pu)); objeto('olho', (lambda v, f, at: (v * (.30, .26, .30), f, {}))(*bolota_(1.0, 70, 46)), m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': .08, 'Coat Weight': 1.0, 'Coat Roughness': .03, 'Emission Color': x, 'Emission Strength': m.conta('MULTIPLY', em, .9)}).outputs[0])); Pa = []
    for s in (-1, 1): u, v = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(0, 1, 26)); fe = .145 * (1 - np.abs(u) ** 2.4); ang = np.arcsin(np.clip(fe / .34, -1, 1)) + (PI * .62 - np.arcsin(np.clip(fe / .34, -1, 1))) * v; X = u * .44 * (1 - .18 * v); Rz = np.sqrt(np.clip(1 - (u * .96) ** 2, .02, 1)) * .345 + .030; Pa.append(placa(np.stack([X, -np.cos(ang) * Rz * .92, s * np.sin(ang) * Rz], 2), .055))
    objeto('palpebras', solta(Pa, 0), ca); D = []
    for s in (-1, 1):
        for k, u in enumerate(np.linspace(-.84, .84, 11)): z = .145 * (1 - abs(u) ** 2.4) + .03; y = -math.sqrt(max(.02, 1 - (u * .96) ** 2)) * .36; D.append(((u * .43, y + .02, s * z), (u * .50, y - .14, s * (z + .10 + .07 * (1 - abs(u)))), .034))
    objeto('cilios', solta(_dentes(D, 9)), _dente()); S = [espinhao([(math.cos(t) * .38, .04, math.sin(t) * .36), (math.cos(t) * .50, .02, math.sin(t) * .48), (math.cos(t + .14) * .64, .0, math.sin(t + .14) * .62)], lambda q: .060 * (1 - q) ** .9 + .003, 5, 30, 5, .85, .2, 20, .1, int(t * 9)) for t in (.15, .75, 2.35, 3.0, 3.65, 4.25, 4.71, 5.2, 5.75)]; objeto('espinhos', solta(S), ca); z0 = .44; objeto('cordao', solta([aro((0, .02, z0 + .05), .070, .026, 'y')] + [tubo_([(l * .04, .02, z0 + .10), (l * .26, .03, z0 + .40), (l * .48, .02, z0 + .68), (l * .62, 0, z0 + .98)], [.026, .026], 9, 12) for l in (-1, 1)]), _couro()); objeto('dentes_cordao', solta(_dentes([((l * x, .0, z0 + z), (l * (x + .03), -.06, z0 + z - .20), .034) for l in (-1, 1) for x, z in ((.18, .28), (.32, .48), (.46, .66))], 11)), _dente()); luz('POINT', (0, -.9, .1), (0, 0, 0), .5, '#ffc070', .2); _luz_(); foto(arg('saida'), lado=-10, cima=5)
