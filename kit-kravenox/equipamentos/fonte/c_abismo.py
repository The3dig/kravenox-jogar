# O conjunto do Abismo Carmesim (nível 180; pedido do MMO em 26/12/2026): cristal negro rachado, com brasa vermelha por dentro.
# A Noite Vermelha também é preta e vermelha, mas é bicho: casca, chifre e dente. Aqui tudo é lasca de cristal, com quina reta.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'reliquias', 'fonte'))
from rbase import *
PI, HALO = np.pi, '#c8301c'
def _negro(larg=.045, esc=1.8, forca=1.5, onde=None):
    """vidro negro: quase nada de cor na face, brilho seco da janela, vermelho muito fundo na beirada e a brasa só dentro das rachaduras"""
    m = Material('cristal_negro'); v = m.no('VectorMath', {0: pos(m), 1: m.no('VectorMath', {0: m.no('TexNoise', {'Scale': 2.4 * esc, 'Detail': 6, 'Roughness': .65}).outputs[1], 1: (.55 / esc,) * 3}, operation='MULTIPLY').outputs[0]}, operation='ADD').outputs[0]; d = m.no('TexVoronoi', {'Vector': v, 'Scale': esc}, feature='DISTANCE_TO_EDGE').outputs['Distance']; d2 = m.no('TexVoronoi', {'Vector': v, 'Scale': esc * 2.9}, feature='DISTANCE_TO_EDGE').outputs['Distance']; k = m.faixa(m.barulho(1.0 * esc, 3, .5), .42, .62)
    if onde: k = m.conta('MULTIPLY', m.conta('ADD', .35, m.conta('MULTIPLY', k, .65)), m.faixa(m.no('SeparateXYZ', {'Vector': pos(m)}).outputs[onde[0]], onde[1], onde[2]))
    f = m.conta('SUBTRACT', m.conta('MULTIPLY', k, larg), d); r, r2, r3 = m.faixa(f, -.008, .010), m.faixa(f, .0, larg * .75), m.conta('MULTIPLY', m.faixa(d2, .012, .0), k); n = m.barulho(26, 8, .74); c = m.conta('POWER', facing(m, .30), 2.2)
    x = m.mistura(c, cor('#020102'), cor('#2e060a')); x = m.mistura(m.conta('MULTIPLY', m.faixa(m.barulho(4, 8, .72, .8), .55, .72), .5), x, cor('#0e0709'))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(n, .3, .7, .04, .20), 'IOR': 1.7, 'Coat Weight': .6, 'Coat Roughness': .04, 'Emission Color': m.mistura(r2, cor('#c01004'), cor('#ff4a10')), 'Emission Strength': m.conta('ADD', m.conta('MULTIPLY', m.conta('ADD', m.conta('MULTIPLY', r, .55), m.conta('ADD', r2, m.conta('MULTIPLY', r3, .30))), forca), m.conta('MULTIPLY', c, .05)), 'Normal': m.relevo(m.conta('SUBTRACT', m.conta('MULTIPLY', n, .15), r), .55, .02)}).outputs[0])
def _ferro(): return m_ferro('#0c090c', '#2c2127', '#b49ca4', sujo='#030203', rug=(.22, .46))
def _brasa(k=1.0): return m_luz('#ff2206', k)
def _carvao(f=1.5): return m_brasa('#0c0404', '#2a0e0a', ('#d01804', '#ff8a28'), .16, 4.6, f, None, .10)
def _luz(k=1.0): vitrine((0, 0, 0), 1.1, k, c_chave='#ffe8e0', c_borda='#e8c4c8', c_borda2=HALO)
def _cacho(b, d, comp, r, n=5, abre=.5, sem=1):
    """um cacho de lascas que nasce de b na direção d"""
    rs = np.random.RandomState(sem); b, d = np.array(b, F), np.array(d, F); d /= np.linalg.norm(d); u = np.cross(d, (0, 1, .2)); u /= np.linalg.norm(u); w = np.cross(d, u); L = [cristal(tuple(b - d * .06), tuple(b + d * comp), r, 6, sem, .60, .60)]
    for k in range(n): a = 2 * PI * k / n + rs.uniform(-.3, .3); e = d + (u * math.cos(a) + w * math.sin(a)) * abre * rs.uniform(.6, 1.2); e /= np.linalg.norm(e); q = rs.uniform(.42, .78); L.append(cristal(tuple(b - d * .05 + (u * math.cos(a) + w * math.sin(a)) * r * .7), tuple(b + (u * math.cos(a) + w * math.sin(a)) * r * .7 + e * comp * q), r * rs.uniform(.45, .72), 5, sem * 7 + k, .58, .62))
    return L


def arma_abismo180():
    """Presa do Abismo: uma lasca só, arrancada da parede; ela ainda está quente"""
    E = [(-.02, 0, -.12), (-.20, 0, .42), (-.22, 0, 1.00), (-.04, 0, 1.55), (.42, 0, 2.02)]; dn = lambda t: 1 - .30 * lascas(t * 2.6, 7, 4) * (t < .92); objeto('lamina', folha(E, lambda t: .50 * (1 - t) ** .70 * (1 - .35 * math.exp(-(t / .06) ** 2)) + .008, .150, 300, 30, None, dn), _negro(.050, 1.5, 1.7)); c = curva(E, 40); D = []
    for k in range(7): i = int((.10 + .105 * k) * (len(c) - 1)); tg = c[i + 1] - c[i - 1]; tg /= np.linalg.norm(tg); fo = np.array((-tg[2], 0, tg[0])); fo = fo if fo[0] < 0 else -fo; D.append(cristal(tuple(c[i] - fo * .05), tuple(c[i] + fo * (.30 - .028 * k) + tg * (.22 - .015 * k)), .078 - .006 * k, 5, k + 2, .5, .6))
    G = [cristal((0, 0, -.18), (l * x, y, z), r, 5, s, .55, .62) for l in (-1, 1) for x, y, z, r, s in ((.62, -.02, -.02, .098, 3), (.46, .06, -.36, .078, 5), (.36, -.10, .16, .066, 8))] + [cristal((0, 0, -1.04), (0, 0, -1.42), .100, 6, 4, .5, .6), cristal((.04, 0, -1.06), (.17, 0, -1.26), .055, 5, 6), cristal((-.04, 0, -1.06), (-.16, 0, -1.24), .050, 5, 9)]; objeto('lascas', solta(D + G), _negro(.040, 3.0, 1.4)); q = np.linspace(0, 1, 170); objeto('cabo', solta([tubo_([(0, 0, -.18), (0, 0, -1.08)], [.066, .060], 14, 6), tubo_malha_([(math.cos(x * 42) * .070, math.sin(x * 42) * .070, -.36 - .62 * x) for x in q], [.017, .017], 7)]), m_couro('#0c0405', '#30100f', '#7a3430')); objeto('aneis', solta([aro((0, 0, z), .082, .026, 'z', 50, 10) for z in (-.30, -1.02)]), _ferro()); luz('POINT', (-.1, -.5, .5), (0, 0, 0), .8, '#ff3a18', .1); gira_tudo(36); _luz(); foto(arg('saida'), lado=-10, cima=6)


def elmo_abismo180():
    """Elmo do Cristal Negro: o cristal cresceu na cabeça de quem não saiu a tempo"""
    ne = _negro(.040, 1.7, 1.5); testa = lambda a: .20 + .10 * math.exp(-(a / .5) ** 2); q = lambda z: float(np.interp(z, [-1, -.66, -.34, -.16, .00, .14, .24], [.13, .12, .13, .22, .60, .64, .36])); L = [cupula(testa, quina=.12), *[lado_do_elmo(l, q, testa, lambda a: -.80 - .14 * math.exp(-((abs(a) - .4) / .35) ** 2), quina=.12) for l in (-1, 1)]]; objeto('casco', solta(L, 0), ne); objeto('breu', forro_elmo(), m_breu()); C = []
    for a, z, d, h, r, s in ((0, .50, (0, -.42, 1), .78, .150, 3), (.42, .46, (.34, -.30, 1), .56, .115, 5), (-.42, .46, (-.34, -.30, 1), .66, .120, 7), (1.05, .42, (.70, -.05, 1), .62, .125, 9), (-1.05, .42, (-.70, -.05, 1), .48, .110, 11), (0, .86, (0, .10, 1), .84, .165, 13), (1.9, .55, (.62, .45, 1), .58, .120, 15), (-1.9, .55, (-.62, .45, 1), .66, .125, 17), (3.1, .60, (0, .80, 1), .60, .120, 19)): b = no_elmo(a, z, -.04, .1); d = np.array(d, F) / np.linalg.norm(d); C.append(cristal(tuple(b), tuple(b + d * h), r, 6, s, .58, .60)); C.append(cristal(tuple(b + (r * .6, 0, 0)), tuple(b + (r * .6, 0, 0) + (d + (.35, 0, -.1)) * h * .5), r * .55, 5, s + 1, .55, .6))
    for l in (-1, 1): C += [cristal(tuple(no_elmo(l * a, z, -.03, .1)), tuple(no_elmo(l * a, z, .0, .1) + np.array((l * .20, -.10, dz))), .082, 5, 21 + k, .5, .6) for k, (a, z, dz) in enumerate(((1.15, -.30, -.18), (1.35, -.56, -.26), (.70, -.74, -.24)))]
    objeto('lascas', solta(C), _negro(.045, 2.6, 1.5, (2, 1.7, .3))); objeto('ferro', solta([no_elmo_fio([(l * 1.0, .235), (l * .5, .27), (0, .335)], [.030, .038, .050], .050, quina=.12) for l in (-1, 1)] + [no_elmo_fio([(l * a, -.80 + .02 * k) for k, a in enumerate((2.6, 2.0, 1.4))], [.030, .030, .030], .045, quina=.12) for l in (-1, 1)]), _ferro()); objeto('beira', solta([no_elmo_fio([(l * (q(z) + .015), z) for z in (-.88, -.66, -.42, -.26, -.14, -.04, .05, .13)], [.020, .024, .024, .024, .024, .024, .022, .016], .046, 6, quina=.12) for l in (-1, 1)]), _ferro()); olhos_frios('#ff2408', .215, -.010, -.735, 9.0, .100, .024, 15); luz('POINT', (0, -.45, -.1), (0, 0, 0), .8, '#ff3010', .1); _luz(); foto(arg('saida'), lado=-24, cima=5)


def couraca_abismo180():
    """Couraça Carmesim: o peito rachou por dentro e ninguém conseguiu apagar"""
    couraca(_negro(.040, 1.5, 1.4), m_couro('#100405', '#3a1012', '#8a3a36'), None, 2, 5, (.60, .62, .48), trapos=m_tecido('#3a0408', '#8c0e16', '#e0504a')); objeto('friso', solta([no_peito([(-1.45, .20), (-1.0, .30), (-.5, .52), (0, .44), (.5, .52), (1.0, .30), (1.45, .20)], [.018, .022, .026, .030, .026, .022, .018], .050)] + [no_peito([(a * 1.5, -.70) for a in np.linspace(-1, 1, 9)], [.022, .022], .052)]), _ferro()); L = []; ne = _negro(.050, 1.9, 1.7); c = no_tronco(0, -.02, .02)
    for a, h, r, s in ((90, .62, .135, 3), (52, .44, .095, 5), (128, .48, .100, 7), (14, .46, .090, 9), (166, .42, .090, 11), (-28, .40, .085, 13), (208, .44, .088, 15), (-90, .74, .130, 17), (-58, .44, .085, 19), (-122, .46, .085, 21)): d = np.array((math.cos(math.radians(a)), -.34, math.sin(math.radians(a)))); d /= np.linalg.norm(d); L.append(cristal(tuple(c - d * .05), tuple(c + d * h + (0, .10, 0)), r, 6, s, .56, .60))
    objeto('peito_aceso', solta(L), ne); rs = np.random.RandomState(4); objeto('nucleo', solta([poe(gema(rs.uniform(.055, .085), .95, 6, .45), tuple(c + (rs.uniform(-.09, .09), -.10 + rs.uniform(-.03, .03), rs.uniform(-.09, .09))), tuple(rs.uniform(0, 180, 3))) for _ in range(12)]), _carvao(1.7), False); O = []
    for l, k in ((-1, 1.0), (1, .72)): O += _cacho((l * .80, .02, .72), (l * .55, -.05, 1), .74 * k, .150 * k, 6, .55, 4 + l) + _cacho((l * 1.12, .02, .52), (l * 1.0, -.08, .55), .52 * k, .120 * k, 4, .5, 14 + l)
    objeto('ombros', solta(O), _negro(.045, 2.4, 1.5)); [objeto('risca', no_peito([(l * a0, z0), (l * a1, z1), (l * a2, z2)], [.002, .008, .002], .050), _brasa(1.1)) for l in (-1, 1) for a0, z0, a1, z1, a2, z2 in ((.30, .10, .62, .22, 1.02, .16), (.30, -.10, .66, -.16, 1.05, -.06), (.24, -.30, .52, -.46, .84, -.52))]; luz('POINT', tuple(c + (0, -.32, 0)), (0, 0, 0), 2.2, '#ff3a18', .1); _luz(); foto(arg('saida'), lado=-20, cima=8)


def luvas_abismo180():
    """Garras do Cristal Rachado: cada dedo termina numa lasca do poço"""
    fe = _ferro(); L = mao_de_chapas(1.02); G = [cristal(tuple(p[3] - (e := (p[3] - p[2]) / np.linalg.norm(p[3] - p[2])) * .06), tuple(p[3] + e * (.44 if k < 4 else .32) + np.array((0, .06, 0))), r * 1.10, 5, k + 3, .50, .62) for k, (p, r) in enumerate(ossos_da_mao())]; S = []
    for x, z, h, r, s in ((.27, .30, .44, .085, 3), (.31, .52, .52, .100, 5), (.36, .74, .46, .090, 7), (-.26, .36, .34, .072, 9), (-.32, .62, .42, .085, 11)): S.append(cristal((x * .86, .03, z), (x + np.sign(x) * h * .66, .08, z + h * .86), r, 5, s, .52, .62))
    N = [cristal(tuple(p[0] + (0, -r * .6, .0)), tuple(p[0] + (0, -r * 1.2 - .20, .13)), r * .80, 5, 21 + k, .5, .6) for k, (p, r) in enumerate(ossos_da_mao()[:4])] + [cristal((x, -.16, -.10 - .10 * abs(x)), (x * 1.5, -.42, .06), .062, 5, 31 + k, .5, .6) for k, x in enumerate((-.12, .02, .15))]; ne = _negro(.045, 3.0, 1.5); par_de_luvas([([luva_base(None)], m_couro('#0c0304', '#2c0c0d', '#74302c'), 0), (L[:3], _negro(.040, 2.2, 1.4), 0), (L[3:], fe, 0), (G, _negro(.050, 3.2, 1.9, (2, -.55, -1.25)), 0), (S + N, ne, 0)], boca=(.352, .70)); [luz('POINT', (.42 * l, -.7, -.9), (0, 0, 0), .8, '#ff3a18', .2) for l in (-1, 1)]; _luz(); foto(arg('saida'), lado=-10, cima=9)


def botas_abismo180():
    """Passos da Escadaria: a cada degrau o Abismo fica mais fundo; estas já desceram todos"""
    fe, ne = _ferro(), _negro(.040, 2.2, 1.4); L = bota_de_placas(None, lames=6); L[-1] = joelheira(); R = lambda z: float(canela(z)); D, V_ = [], []
    W = Volume((-.32, -.92, -.30), (.32, .16, 1.14), .0115)      # uma escada de verdade, do bico do pé até o joelho
    for k in range(8):
        z = -.13 + .150 * k; y = float(np.interp(z, [-.13, .02, .17, .32, .62, .95], [-.60, -.46, -.35, -.29, -.30, -.33])); W.caixa((0, y, z), (.225 - .010 * k, .155, .052), .004, .003); V_.append(tubo_([(-.19 + .010 * k, y - .115, z - .066), (0, y - .135, z - .066), (.19 - .010 * k, y - .115, z - .066)], [.004, .015, .004], 7, 6))
    W.D += (.010 * W.ruido(.10, 5, 5)).astype(F); [W.bola(c, r, .01, True) for c, r in (((.20, -.72, -.08), .055), ((-.19, -.52, .22), .050), ((.17, -.44, .52), .050), ((-.15, -.46, .82), .045))]; D = [W.malha()]
    S = [cristal((0, -.34, 1.14), (0, -.56, 1.78), .115, 6, 3, .55, .6), cristal((.13, -.28, 1.14), (.30, -.44, 1.52), .078, 5, 5, .55, .6), cristal((-.13, -.28, 1.14), (-.28, -.44, 1.58), .080, 5, 7, .55, .6), cristal((0, .30, .30), (0, .60, .70), .085, 5, 9, .55, .6), cristal((.05, .30, .16), (.10, .56, .36), .060, 5, 11, .55, .6)] + [cristal((x, -.66, -.16), (x * 1.7, -1.04 + abs(x) * .7, -.24), .066, 5, 13 + k, .5, .6) for k, x in enumerate((-.10, 0, .10))]
    par_de_botas([([bota_base(), sola()], m_couro('#0c0304', '#2c0c0d', '#74302c'), 0), (L[:2], ne, 0), (L[2:], fe, 0), (D, _negro(.036, 2.4, 1.3), 0), (V_, _brasa(1.9), 0), (S, _negro(.045, 3.0, 1.5), 0)]); luz('POINT', (.1, -1.0, .5), (0, 0, 0), .9, '#ff3a18', .3); _luz(); foto(arg('saida'), lado=-22, cima=8)


def anel_abismo180():
    """Anel da Brasa Antiga: um carvão do fundo, que já estava aceso quando a primeira cidade foi feita"""
    ne = _negro(.034, 3.4, 1.4); A = aro((0, 0, 0), .60, .105, 'y', 11, 5, 1.25); C = []
    for k, a in enumerate(np.linspace(.35, 2 * PI + .35, 7, endpoint=False)): c, s = math.cos(a), math.sin(a); C.append(cristal((c * .15, s * .15, .58), (c * .33, s * .33, 1.06 + .20 * ((k * 3) % 4) / 3), .082, 5, k + 2, .60, .58))
    C += [cristal((math.cos(a) * .60, 0, math.sin(a) * .60), (math.cos(a - d) * .92, y, math.sin(a - d) * .92), .062, 5, 11 + k, .5, .6) for k, (a, d, y) in enumerate(((2.55, .20, -.04), (.62, -.18, -.03), (3.25, .22, .03), (-.12, -.22, .04)))]; objeto('aro', solta([A] + C), ne); rs = np.random.RandomState(6); B = [poe(gema(rs.uniform(.10, .15), .95, 6, .45), (rs.uniform(-.09, .09), rs.uniform(-.09, .09), .82 + rs.uniform(-.07, .12)), tuple(rs.uniform(0, 180, 3))) for _ in range(9)]; objeto('carvao', solta(B), _carvao(1.3), False); objeto('fio', solta([_ for s in (-1, 1) for _ in [tubo_([(math.cos(a) * .60, s * .128, math.sin(a) * .60) for a in np.linspace(0, 2 * PI, 12)], [.006, .006], 6, 1)]]), _brasa(1.1)); luz('POINT', (0, 0, .92), (0, 0, 0), 1.6, '#ff4a18', .05); luz('POINT', (0, -.5, 1.05), (0, 0, 0), .35, '#ff4a18', .1); _luz(); foto(arg('saida'), lado=-26, cima=16)


def colar_abismo180():
    """Coração do Cristal Negro: ele bate uma vez por século"""
    V = Volume((-.70, -.48, -1.00), (.70, .48, .72), .0095); V.bola((-.20, .0, .12), (.33, .27, .34), .02); V.bola((.21, .02, .18), (.28, .25, .30), .06); V.cone((-.02, 0, .02), (.05, .0, -.74), .30, .035, .10); V.rocha(.30, .055, .030, .030, 6, .20, .05); V.D += (.006 * V.ruido(.10, 5, 3)).astype(F); objeto('coracao', V.malha(), _negro(.065, 2.0, 2.0, (2, -.85, .10))); C = [cristal(b, p, r, 6, s, .58, .62) for b, p, r, s in (((-.22, 0, .32), (-.40, .02, .82), .100, 3), ((-.06, -.02, .34), (-.10, -.04, .74), .082, 5), ((.14, 0, .34), (.20, .0, .92), .105, 7), ((.30, .02, .28), (.52, .0, .66), .080, 9), ((-.40, -.04, .10), (-.74, -.08, .30), .070, 11), ((.40, -.02, .06), (.72, -.06, .16), .066, 13), ((-.18, -.22, -.10), (-.34, -.46, .10), .062, 15), ((.18, -.22, -.18), (.34, -.44, -.36), .058, 17))]; objeto('lascas', solta(C), _negro(.042, 3.0, 1.5)); fe = _ferro(); objeto('garra', solta([poe(aro((0, 0, 0), .10, .034, 'y'), (.03, .03, .98))] + [tubo_([(.03 + l * .05, .05, .92), (l * .30, .16, .62), (l * .47, .14, .20), (l * .36, .10, -.24), (l * .14, .06, -.56)], [.042, .038, .032, .024, .006], 10, 10) for l in (-1, 1)]), fe); objeto('corrente', solta([corrente([(.03 + .05 * l, 0, 1.06), (.03 + .24 * l, .03, 1.24), (.03 + .44 * l, .02, 1.40), (.03 + .62 * l, 0, 1.62)], .17, .115, .023, 10, 3 + l) for l in (-1, 1)]), fe); luz('POINT', (0, -.7, -.1), (0, 0, 0), .8, '#ff3a18', .1); _luz(); foto(arg('saida'), lado=-14, cima=5)
