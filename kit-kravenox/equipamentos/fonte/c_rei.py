# O conjunto do Rei do Vazio (nível 300, o último do jogo; pedido do MMO em 26/12/2026): preto absoluto, bordas de luz branca, coroa e ausência no lugar do metal.
# Combina com a Lâmina do Rei do Vazio. A regra: a peça é um buraco com forma de peça. Só a beirada tem luz, e o que falta fica flutuando.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'reliquias', 'fonte'))
from rbase import *
PI, HALO = np.pi, '#cfd6ee'
EM_3D = False      # na cabeça do herói (inteiro_glb.py) a luz da beirada é pintada na quina: a do ícone depende do ângulo de quem olha, e isso não se assa
def _quina(M, m):
    """marca as duas quinas de uma ponta (feita com m lados) para o fio de luz"""
    if not EM_3D: return M
    v, f, at = M; g = np.linspace(0, 2 * PI, m, endpoint=False); return v, f, {**at, 'borda': np.concatenate([np.tile((1 - np.abs(np.cos(g))) * .42, (len(v) - 2) // m), [0, 0]]).astype(F)}
def _corta(M, z, acima=True):
    """a malha sem o que passa da altura z"""
    v, f, at = M; v, f = np.asarray(v), np.asarray(f); ok = (v[:, 2] <= z) if acima else (v[:, 2] >= z); return v, f[ok[f].all(1)], at
def _caco(p, d, h, l, y=.026): d = np.array(d, F) / np.linalg.norm(d); return _quina(ponta(tuple(np.array(p, F) - d * h * .5), tuple(np.array(p, F) + d * h * .5), l, y, (0, 0, 0), (0, -1, 0), 12, 10, 1.0, .6), 10)
def _ausencia(forca=1.5, exp=3.0, fio=0.0):
    """não devolve luz nenhuma; só a beirada, onde o mundo recomeça, fica branca"""
    fio = fio or (2.6 if EM_3D else 0.0); m = Material('ausencia'); f = facing(m, .32); n = m.barulho(7, 7, .7, .6); k = m.conta('MULTIPLY', m.conta('POWER', f, exp * .80), m.faixa(n, .22, .72, .35, 1.25)); d = m.atributo('borda'); e = m.conta('ADD', k, m.conta('MULTIPLY', m.faixa(d, .020, .006), fio)) if fio else k
    return m.liga(m.no('BsdfPrincipled', {'Base Color': cor('#010102'), 'Roughness': 1.0, 'Specular IOR Level': 0.0, 'Emission Color': m.mistura(f, cor('#8f9ad0'), cor('#ffffff')), 'Emission Strength': m.conta('MULTIPLY', e, forca * 1.45)}).outputs[0])
def _preto(): return _ausencia(1.0, 1.9)
def _branca(k=2.6): return m_luz('#f2f5ff', k)
def _luz(k=.62): vitrine((0, 0, 0), 1.1, k, c_chave='#eef0ff', c_borda='#ffffff', c_borda2='#c4ccf4', mundo='#0e1018', f_mundo=.35)
def _coroa(R, alto, n=11, sem=3, larg=.115, falta=(), incl=.10, y=.86):
    """pontas de coroa em volta de um aro; as de 'falta' estão partidas, e o pedaço ficou no ar"""
    rs = np.random.RandomState(sem); L, S = [], []
    for k in range(n):
        a = 2 * PI * k / n - PI / 2; o = np.array((math.cos(a), math.sin(a) * y, 0)); h = alto * rs.uniform(.74, 1.0) * (1.22 if k == 0 else 1.0); b = o * R; e = o * (R + incl * h) + np.array((0, 0, h)); fr = tuple(np.array((math.cos(a), math.sin(a), 0)))
        if k in falta: q = .46; m_ = b + (e - b) * q; L.append(_quina(ponta(tuple(b), tuple(m_ + rs.uniform(-.03, .03, 3)), larg, .050, tuple(o * .03), fr, 16, 16, .55, .55), 16)); g = o * .05 + np.array((rs.uniform(-.05, .05), 0, .10)); S.append(_quina(ponta(tuple(m_ + g), tuple(e + g * 1.3), larg * .62, .040, tuple(o * .02), fr, 16, 14, 1.2, .8), 14))
        else: L.append(_quina(ponta(tuple(b), tuple(e), larg, .055, tuple(o * .05), fr, 26, 18, 1.25, .85), 18))
    return L, S


def arma_rei300():
    """Cetro do Rei do Vazio: no alto, o buraco que ele deixou no lugar do sol"""
    au = _ausencia(1.7, 2.6); q = np.linspace(0, 1, 200); L = [raiz([(0, 0, -1.55), (.012, 0, -.9), (-.012, 0, -.2), (0, 0, .50)], [.060, .050, .054, .080], 3, 5, .10, 5, .06, 20, 24)] + [tubo_malha_([(math.cos(x * 15 + o) * (.070 + .02 * x), math.sin(x * 15 + o) * (.070 + .02 * x), -1.35 + 1.75 * x) for x in q], [.020, .016], 8) for o in (0, PI)]; C, S = _coroa(.40, .74, 9, 4, .115, (2, 6), .32, 1.0); up = lambda M, z: [poe(m, (0, 0, z)) for m in M]; objeto('haste', solta(L + up(C, .62) + [ponta((math.cos(a) * .06, math.sin(a) * .06, .40), (math.cos(a) * .40, math.sin(a) * .40, .66), .110, .045, (math.cos(a) * .07, math.sin(a) * .07, -.09), (math.cos(a), math.sin(a), 0), 20, 16, .9, .5) for a in np.linspace(.3, 2 * PI + .3, 6, endpoint=False)] + [ponta((0, 0, -1.50), (0, 0, -1.92), .085, .070, (0, 0, 0), (0, -1, 0), 16, 16)] + [ponta((math.cos(a) * .05, 0, -1.46), (math.cos(a) * .22, 0, -1.26), .060, .030, (math.cos(a) * .04, 0, -.03), (0, -1, 0), 14, 12) for a in (0, PI)]), au); objeto('soltas', solta(up(S, .62) + [_caco((.36, -.1, 1.66), (.5, 0, 1), .22, .07), _caco((-.30, 0, 1.74), (-.4, 0, 1), .18, .06), _caco((.08, .1, 1.90), (.1, 0, 1), .20, .06)]), au)
    objeto('aro', solta([poe(aro((0, 0, 0), .405, .030, 'z', 90, 10), (0, 0, .665))]), _preto()); objeto('fios', solta([poe(aro((0, 0, 0), .437, .007, 'z', 90, 8), (0, 0, z)) for z in (.645, .690)] + [poe(aro((0, 0, 0), .078, .008, 'z', 40, 8), (0, 0, z)) for z in (-1.38, -.62, .36)]), _branca(2.4)); objeto('buraco', poe(bolota_(.235, 70, 46), (0, 0, .98)), m_breu()); objeto('eclipse', poe(aro((0, 0, 0), .243, .011, 'y', 110, 8), (0, .02, .98)), _branca(4.5)); luz('POINT', (0, .25, .98), (0, 0, 0), 2.0, '#ffffff', .1); gira_tudo(32); _luz(); foto(arg('saida'), lado=-10, cima=8)


def elmo_rei300():
    """Coroa do Rei do Vazio: a coroa ficou; a cabeça, não"""
    au = _ausencia(1.6, 2.7); C, S = _coroa(.66, 1.06, 11, 7, .165, (3, 8), .16, 1.10); up = lambda M, z: [poe(m, (0, 0, z)) for m in M]; objeto('pontas', solta(up(C, .26)), au); objeto('soltas', solta(up(S, .26) + [_caco((.66, -.2, 1.62), (.3, 0, 1), .26, .10), _caco((-.74, -.1, 1.52), (-.3, 0, 1), .22, .09), _caco((-.30, -.4, 1.78), (-.1, 0, 1), .24, .09), _caco((.32, -.3, 1.86), (.15, 0, 1), .18, .07)]), au); objeto('faixa', placa(np.array([[(math.cos(a) * r, math.sin(a) * r * 1.10, z + .05 * math.cos(a + PI / 2)) for a in np.linspace(0, 2 * PI, 120, endpoint=False)] for r, z in ((.672, .34), (.700, .24), (.690, .12), (.665, .04))]), .045, True), _preto()); objeto('fios', solta([tubo_malha_([(math.cos(a) * r, math.sin(a) * r * 1.10, z + .05 * math.cos(a + PI / 2)) for a in np.linspace(0, 2 * PI, 130)], [.0085, .0085], 7) for r, z in ((.690, .345), (.712, .195), (.690, .045))]), _branca(2.6)); objeto('joia', poe(bolota_(.105, 50, 34), (0, -.775, .215)), m_breu()); objeto('anel_da_joia', poe(aro((0, 0, 0), .112, .010, 'y', 70, 8), (0, -.790, .215)), _branca(4.0))
    testa = lambda a: .10; q = lambda z: float(np.interp(z, [-1, -.70, -.40, -.20, .0, .12], [.30, .30, .40, .52, .60, .50])); objeto('sombra', solta([lado_do_elmo(l, q, testa, lambda a: -.72 - .24 * math.exp(-((abs(a) - .55) / .35) ** 2), quina=.10) for l in (-1, 1)], 0), _ausencia(1.2, 3.4)); objeto('breu', forro_elmo(-.08), m_breu()); V_ = [_quina(ponta(tuple(no_elmo(l * a, -.70, .0, .1)), tuple(no_elmo(l * a, -.70, .04, .1) + np.array((l * .06, 0, -h))), .16, .030, (0, 0, 0), (l * math.sin(a), -math.cos(a), 0), 18, 14, 1.1, .8), 14) for l in (-1, 1) for a, h in ((.62, .46), (1.05, .62), (1.50, .50), (1.95, .66))]; objeto('farrapos', solta(V_), _ausencia(1.3, 3.0)); m = _branca(7.0); [bola_de_luz((l * .215, -.735, -.16), (.115, .02, .022), m, (0, 16 * l, 0)) for l in (-1, 1)]; luz('POINT', (0, -.5, -.15), (0, 0, 0), .35, '#ffffff', .1); _luz(.7); foto(arg('saida'), lado=-22, cima=8)


def couraca_rei300():
    """Manto do Rei do Vazio: ninguém o veste; ele só guarda o formato de quem vestiu"""
    au = _ausencia(1.35, 2.8); G = []
    for k, a in enumerate(np.linspace(-2.5, 2.5, 11)): o = np.array((math.sin(a), -math.cos(a) * .86, 0)); h = .46 + .34 * (abs(a) / 2.5) ** 1.3; G.append(ponta(tuple(o * .40 + (0, 0, .70)), tuple(o * (.60 + .10 * abs(a) / 2.5) + (0, .06, .74 + h)), .150, .034, tuple(o * .08), tuple(np.array((math.sin(a), -math.cos(a), 0))), 24, 16, 1.2, .82))
    objeto('gola', solta(G), au); objeto('dentro', forro(), m_breu()); objeto('ombros', solta(ombreira(1, (.64, .64, .50), 4, 23, (.76, 0, .44), .18) + ombreira(-1, (.64, .64, .50), 4, 23, (.76, 0, .44), .18), 0), au); U_, V2 = np.meshgrid(np.linspace(-1, 1, 260), np.linspace(0, 1, 90)); A_ = PI + U_ * 2.62; bar = 1.0 - .16 * lascas(U_ * 5.0, 5, 5) - .10 * lascas(U_ * 13, 9, 7); q = V2 * bar; R_ = .64 + .50 * q ** 1.15 + (.060 * np.sin(A_ * 11 + 1.2 * np.sin(A_ * 3)) + .030 * np.sin(A_ * 23 + 2)) * q ** .7; objeto('manto', placa(np.stack([np.sin(A_) * R_ * (1.10 - .12 * (1 - q)), -np.cos(A_) * R_ * .78, .74 - .26 * np.abs(np.sin(A_)) ** 1.5 * (1 - q) - 2.45 * q], 2), .020), _ausencia(1.5, 2.2))
    objeto('peito', solta([peito()], 0), _ausencia(.8, 3.6)); objeto('fios', solta([no_peito([(l * .10, .52), (l * .16, .16), (l * .10, -.24), (l * .03, -.62)], [.003, .010, .010, .003], .052) for l in (-1, 1)] + [no_peito([(l * a0, z0), (l * a1, z1), (l * a2, z2)], [.002, .009, .002], .052) for l in (-1, 1) for a0, z0, a1, z1, a2, z2 in ((.20, .30, .60, .40, 1.05, .30), (.20, .04, .62, .06, 1.10, .00))]), _branca(1.6)); c = no_tronco(0, .10, .10); objeto('buraco', poe(bolota_(.150, 60, 40), tuple(c)), m_breu()); objeto('eclipse', poe(aro((0, 0, 0), .158, .011, 'y', 90, 8), tuple(c + (0, -.05, 0))), _branca(4.5)); C, S = _coroa(.20, .20, 7, 3, .060, (), .25, .5); objeto('coroinha', solta([poe(m, tuple(c + (0, -.05, .14))) for m in C]), au); _luz(.68); foto(arg('saida'), lado=-16, cima=7)


def luvas_rei300():
    """Mãos do Rei do Vazio: o que elas tocaram ainda está faltando"""
    au = _ausencia(1.6, 2.6); L = mao_de_chapas(1.0, True, (((0, .01, .02), (0, .01, .30), .200, .262, .08, .07), ((0, .01, -.06), (0, .01, .14), .192, .225, .05, .05))); G = garras(.40, .90, .06); rs = np.random.RandomState(4); S = []
    for k in range(17): a = rs.uniform(0, 2 * PI); z = .40 + .050 * k; r = .26 + .11 * (z - .3) + rs.uniform(-.03, .05); b = np.array((math.cos(a) * r, math.sin(a) * r, z)); S.append(ponta(tuple(b), tuple(b + (math.cos(a) * .05, math.sin(a) * .05, rs.uniform(.12, .27))), .085 * (1.25 - (z - .4)), .028, (0, 0, 0), (math.cos(a), math.sin(a), 0), 14, 12, 1.0, .5))
    F_ = [poe(aro((0, 0, 0), r, .0085, 'z', 60, 8), (0, .01, z)) for r, z in ((.268, .315), (.232, .045))] + [tubo_([tuple(p[i] + (0, -r * 1.35, 0)) for i in (0, 1)], [.007, .004], 6, 4) for p, r in ossos_da_mao()[:4]]; par_de_luvas([([_corta(luva_base(None), .24)], m_breu(), 0), (L, au, 0), (G, _ausencia(2.0, 2.2), 0), (S, au, 0), (F_, _branca(2.4), 0)], boca=None); _luz(.66); foto(arg('saida'), lado=-10, cima=9)


def botas_rei300():
    """Passos do Rei do Vazio: o chão se lembra delas e recua"""
    au = _ausencia(1.6, 2.6); L = bota_de_placas(None, joelho=.86, lames=6); L = L[2:-1]; R = lambda z: float(canela(z)); rs = np.random.RandomState(8); S = []; T = np.linspace(0, 1, 30)[:, None]; a = np.linspace(-1.95, 1.95, 80); topo = .74 + .10 * lascas(a * 1.3, 4, 6); pe = .13 + .05 * np.abs(a) - .07 * np.exp(-(a / .4) ** 2); z = topo + (pe - topo) * T; r = canela(z) + .040 + .034 * np.exp(-(a / .10) ** 2); L.append(placa(np.stack([np.sin(a) * r, .06 - np.cos(a) * r * 1.04, z], 2), .034)); a2 = np.linspace(1.80, 2 * PI - 1.80, 50); tp = .70 + .10 * lascas(a2 * 1.3, 9, 6); z = tp + (.20 - tp) * T; r = canela(z) + .030; L.append(placa(np.stack([np.sin(a2) * r, .06 - np.cos(a2) * r * 1.04, z], 2), .034))
    for k in range(20): g = rs.uniform(0, 2 * PI); z0 = .84 + .036 * k; q = R(min(1.2, z0)) + .05 + rs.uniform(-.03, .05); b = np.array((math.sin(g) * q, .06 - math.cos(g) * q, z0)); S.append(ponta(tuple(b), tuple(b + (math.sin(g) * .04, -math.cos(g) * .04, rs.uniform(.12, .28))), .092 * (1.25 - .7 * (z0 - .84)), .028, (0, 0, 0), (math.sin(g), -math.cos(g), 0), 14, 12, 1.0, .5))
    E = [ponta((0, -.70, -.16), (0, -1.06, -.17), .110, .060, (0, 0, .05), (0, 0, 1), 18, 16)] + [ponta((l * .19, .10, .22), (l * .34, .40, .52), .085, .028, (l * .05, 0, -.04), (l, 0, 0), 18, 14) for l in (-1, 1)]; F_ = [tubo_([(math.sin(g) * (R(zz) + .050), .06 - math.cos(g) * (R(zz) + .050) * 1.04, zz + .05 * abs(g)) for g in np.linspace(-1.6, 1.6, 30)], [.002, .009, .009, .009, .002], 6, 2) for zz in (.30, .52)] + [tubo_([(0, -.285 - .53 * math.cos(g), -.305) if 0 else (float(np.interp(-.285 - .53 * math.cos(g), [-.82, -.70, -.42, -.10, .12, .25], [.02, .115, .185, .150, .155, .03])) * (1 if g < PI else -1) * 1.10, -.285 - .56 * math.cos(g), -.300) for g in np.linspace(0, 2 * PI, 70)], [.009, .009], 6, 1)]
    par_de_botas([([_corta(bota_base(), .66), sola()], m_breu(), 0), (L + E, au, 0), (S, au, 0), (F_, _branca(2.6), 0)]); _luz(.68); foto(arg('saida'), lado=-22, cima=9)


def anel_rei300():
    """Anel do Rei do Vazio: em volta do dedo fica o que o dedo não pode mais tocar"""
    A, w = aro_do_anel(None, .60, .25, .13, .070); objeto('aro', A, _ausencia(1.4, 2.6)); C, S = _coroa(.30, .46, 9, 5, .100, (2, 6), .26, 1.0); up = lambda M, z: [poe(m, (0, 0, z)) for m in M]; au = _ausencia(1.8, 2.4); objeto('coroa', solta(up(C + S, .64) + [_caco((.30, -.1, 1.36), (.4, 0, 1), .15, .05), _caco((-.27, 0, 1.42), (-.4, 0, 1), .13, .045)]), au); objeto('base', poe(torno([(.12, 0), (.27, .02), (.315, .07), (.300, .12), (.20, .12)], 70), (0, 0, .57)), _preto()); objeto('fios', solta([tubo_([(math.cos(a) * .655, s * w(a) * .97, math.sin(a) * .655) for a in np.linspace(0, 2 * PI, 90)], [.0085, .0085], 7, 1) for s in (-1, 1)] + [poe(aro((0, 0, 0), .318, .0085, 'z', 80, 8), (0, 0, .645))]), _branca(2.6)); objeto('buraco', poe(bolota_(.175, 60, 40), (0, 0, .92)), m_breu()); objeto('eclipse', poe(aro((0, 0, 0), .183, .011, 'y', 100, 8), (0, .02, .92), (0, 0, -22)), _branca(4.5)); objeto('riscos', solta([tubo_([(math.cos(a + d) * .672, y * w(a) * .7, math.sin(a + d) * .672) for y, d in ((-1, -.05), (0, .03), (1, .06))], [.002, .008, .002], 6, 6) for a in np.radians((160, 184, 208, 232, 256, 284, 308, 332, 356))]), _branca(1.8)); _luz(.66); foto(arg('saida'), lado=-24, cima=15)


def colar_rei300():
    """Olhos do Rei do Vazio: dois olhos brancos, sem pupila; não piscam"""
    au = _ausencia(1.8, 2.4); O, W = [], []
    for l in (-1, 1):
        ct = lambda u: (.42 + .36 * math.cos(u), .050 * math.sin(u) * (1.25 - .45 * math.cos(u)) - (.018 if math.sin(u) < 0 else 0) * math.sin(u) + .17 * (math.cos(u) * .5 + .5) ** 1.4); am = lambda u, k=1.0: (l * (.42 + (ct(u)[0] - .42) * k), 0, .055 + (ct(u)[1] - .055) * k); O.append(placa(np.array([[(am(u, k)[0], y, am(u, k + kz)[2]) for u in np.linspace(0, 2 * PI, 90, endpoint=False)] for k, kz, y in ((.99, 0, -.040), (1.07, .35, -.080), (1.15, .80, -.045), (1.20, 1.05, .02))]), .026, True)); W.append(pano(np.array([[(l * .42 + (am(u)[0] - l * .42) * r, -.050 * (1 - r * r) - .012, .055 + (am(u)[2] - .055) * r) for u in np.linspace(0, 2 * PI, 70)] for r in np.linspace(.001, .97, 12)])))
        O += [ponta((l * x, -.02, z), (l * x2, -.02, z2), g, .040, (l * .03, 0, cz), (0, -1, 0), 20, 14, 1.2, .8) for x, z, x2, z2, g, cz in ((.74, .20, 1.22, .62, .120, -.06), (.58, .20, .84, .80, .110, -.02), (.36, .13, .44, .74, .100, 0), (.66, .06, .98, -.10, .085, .04), (.42, -.03, .56, -.46, .085, 0), (.20, -.03, .24, -.40, .070, 0))]
    O += [ponta((0, -.02, .06), (0, -.02, 1.02), .135, .050, (0, 0, 0), (0, -1, 0), 24, 16, 1.2, .85), ponta((0, -.02, -.02), (0, -.02, -.80), .115, .045, (0, 0, 0), (0, -1, 0), 22, 16, 1.2, .85)]; objeto('moldura', solta(O), au); [objeto('olho', x, _branca(5.5)) for x in W]; objeto('ponte', poe(bolota_(.085, 40, 26), (0, -.05, .07)), m_breu()); objeto('anel_ponte', poe(aro((0, 0, 0), .092, .010, 'y', 60, 8), (0, -.07, .07)), _branca(3.2)); objeto('corrente', solta([aro((l * .80, 0, .82), .060, .022, 'y') for l in (-1, 1)] + [corrente([(l * .80, 0, .88), (l * .84, .03, 1.10), (l * .84, .02, 1.32), (l * .78, 0, 1.62)], .17, .115, .022, 10, 3 + l) for l in (-1, 1)]), _preto()); luz('POINT', (0, -.8, .05), (0, 0, 0), .4, '#ffffff', .1); _luz(.85); foto(arg('saida'), lado=-8, cima=5)
