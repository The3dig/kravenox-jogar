# ÚLTIMOS BICHOS (nível 215, chefe tmOssos; 2/1/2027): osso velho de bicho que ninguém conhece, couro cru, pelo ralo e um mundo pequeno guardado com cuidado.
from conjuntos import *
def _osso(mu=.0, e=1.6): return m_osso_velho('#5c4826', '#b89c68', '#fbeecc', '#0e0904', musgo=mu, esc=e)
def _couro(): return m_couro('#1a100a', '#4c3220', '#a47c54')
def _corda(): return m_tecido('#3c2a18', '#8c6c44', '#dcbc8c')
def _pelo(): return m_pena('#241c14', '#5c4a36', '#b49c74', '#1c140c')
def _pena(): return m_pena('#1c2a30', '#4c6c74', '#a8dce0', '#3c3424')
def _luz_(k=1.0): vitrine((0, 0, 0), 1.1, k, c_chave='#fff2da', c_borda='#d8e0e8', c_borda2='#c8b070', mundo='#1b1a17', f_mundo=.58)
def bicho(c, esc=1.0, giro=(0, 0, 0), olhos=3, focinho=.62, chifres='galho', sem=1, passo=.014):
    """caveira de um bicho que não existe: focinho comprido, olhos a mais, presas e chifre em galho. Olha para -y. Devolve (osso, chifres)"""
    V = Volume((-.52, -1.06, -.46), (.52, .48, .52), passo); V.bola((0, .02, .08), (.33, .36, .30), .06); V.tubo([(0, -.10, .02), (0, -.42, -.04), (0, -.42 - focinho * .62, -.12)], [.25, .185, .110], .10); V.tubo([(0, -.05, .26), (0, -.42, .16), (0, -.40 - focinho * .55, .00)], [.07, .055, .035], .06)
    for l in (-1, 1):
        V.tubo([(l * .24, -.16, -.02), (l * .33, -.02, -.04), (l * .28, .16, -.02)], [.055, .060, .050], .04); V.bola((l * .205, -.235, .125), (.105, .12, .085), .02, True)
        if olhos > 2: V.bola((l * .160, -.44, .085), (.060, .08, .050), .015, True)
        V.bola((l * .055, -.44 - focinho * .56, -.035), (.030, .07, .035), .012, True); V.bola((l * .25, .02, .17), (.05, .10, .07), .03, True)
    if olhos % 2: V.bola((0, -.30, .265), (.052, .09, .062), .015, True)
    V.D += (.010 * V.ruido(.10, sem, 4)).astype(F); L = [V.malha()]; y1 = -.44 - focinho * .56
    for l in (-1, 1):
        L += [espinho((l * .060, y1 + .05, -.16), (l * .085, y1 - .03, -.42), .038, (0, -.05, 0), 12, 9)] + [espinho((l * (.085 + .016 * k), y1 + .14 + .085 * k, -.165 + .006 * k), (l * (.095 + .016 * k), y1 + .13 + .085 * k, -.255 - .02 * (k % 2)), .024, (0, 0, 0), 8, 6) for k in range(5)]
    H = []
    for l in (-1, 1):
        if chifres == 'galho': H += [raiz([(l * .20, .10, .30), (l * .40, .14, .58), (l * .44, .12, .92), (l * .70, .06, 1.16)], [.062, .052, .040, .008], sem, 4, .12, 3, .08, 16, 16), espinho((l * .41, .13, .66), (l * .74, .04, .80), .036, (0, 0, .05), 12, 9), espinho((l * .44, .12, .88), (l * .26, .02, 1.16), .032, (0, 0, .03), 12, 9)]
        elif chifres == 'volta': H += [raiz([(l * .22, .08, .26), (l * .52, .14, .42), (l * .72, .04, .18), (l * .60, -.14, -.06), (l * .42, -.18, .06)], [.090, .080, .062, .040, .008], sem, 9, .10, 14, .14, 18, 18)]
        else: H += [espinho((l * .12, .06 + .08 * k, .34), (l * (.16 + .05 * k), .22 + .14 * k, .78 - .10 * k), .060 - .008 * k, (0, -.06, .04), 12, 10) for k in range(3)]
    return solta([poe(m, c, giro, esc) for m in L]), solta([poe(m, c, giro, esc) for m in H])


def ubi_armadura():
    """Couraça dos Mundos Acabados: cada osso é de um bicho diferente, e todos eram o último"""
    co, os_ = _couro(), _osso(); objeto('forro', forro(), m_breu()); objeto('couro', solta([peito(), costas()], 0), co); K, H = bicho((0, -.50, .34), .80, (64, 0, 0), 3, .56, 'nada', 3, .013); objeto('caveira', K, os_); C = []
    for l in (-1, 1):
        for k in range(6): z = .30 - .155 * k; w = 1.22 - .05 * k; C.append(espinhao([tuple(no_tronco(l * 1.60, z + .15, .05)), tuple(no_tronco(l * w, z + .10, .13)), tuple(no_tronco(l * .62, z + .02, .17)), tuple(no_tronco(l * (.16 + .03 * k), z - .09, .15))], lambda t: .060 * (1 - t * .45) * (1 - t ** 6) + .004, 5, 60, 6, .72, .5, 0, .03, k + 3))
        b, h = bicho((l * .92, -.06, .66), .62, (8, l * -14, l * 52), 2 if l < 0 else 3, .40, 'galho' if l < 0 else 'volta', 5 + l, .015); objeto('ombro', b, os_); objeto('chifre', h, _osso(.0, 2.4))
        C += [espinho(tuple(no_tronco(l * a, .74, -.02)), tuple(no_tronco(l * a, .74, -.02) + np.array((l * math.sin(a) * .16, -math.cos(a) * .12, h_))), .040, (0, 0, -.03), 12, 9) for a, h_ in ((1.3, .24), (1.9, .34), (2.5, .42))]
    objeto('costelas', solta(C), os_); objeto('espinha', solta([poe(aro_osso(.14, .060), (0, 0, 0), (0, 0, 0))] and [poe((lambda v, f, at: (v * (.070, .060, .052), f, {}))(*bolota_(1.0, 18, 12)), tuple(no_tronco(0, .0 - .135 * k, .11))) for k in range(6)]), os_); F_ = []
    for k, g in enumerate(np.linspace(-1.35, 1.35, 9)): b = np.array((math.sin(g) * .64, -math.cos(g) * .47 + .02, -.82)); F_ += dedo_de_osso([tuple(b), tuple(b + (math.sin(g) * .05, -.04, -.26 - .05 * (k % 2))), tuple(b + (math.sin(g) * .09, -.04, -.46 - .10 * (k % 2)))], .046)
    objeto('fraldas', solta(F_), os_); P, N = [], []
    for a in np.linspace(-PI, PI, 64, endpoint=False): o = np.array((math.sin(a), -math.cos(a) * .78, 0)); P.append(o * .61 + (0, .02, -.80)); N.append(o + (0, 0, -.5))
    objeto('pelo', solta(pelos(P, N, .24, .030, 4, (0, 0, -.9), 2)), _pelo()); objeto('cordas', solta([tubo_malha_([tuple(no_tronco(a, -.76 + s * .03 + .010 * math.sin(a * 26 + s), .075)) for a in np.linspace(0, 2 * PI, 160)], [.020, .020], 7) for s in (-1, 1)] + [no_peito([(l * 1.3, .36), (l * .8, .48), (l * .36, .40)], [.016, .016, .016], .07) for l in (-1, 1)]), _corda()); _luz_(); foto(arg('saida'), lado=-16, cima=8)


def ubi_luvas():
    """Garras de um Bicho Manso: nunca arranharam ninguém; as pontas ainda estão redondas"""
    co, os_ = _couro(), _osso(.0, 2.2); G, K, P, N = [], [], [], []
    for p, r in ossos_da_mao():
        e = (p[3] - p[2]) / np.linalg.norm(p[3] - p[2]); G.append(tubo_([tuple(p[3] - e * .10 + (0, -.02, 0)), tuple(p[3] + e * .08 + (0, -.07, 0)), tuple(p[3] + e * .22 + (0, -.06, 0)), tuple(p[3] + e * .32 + (0, .02, 0)), tuple(p[3] + e * .34 + (0, .04, 0))], [r * .95, r * .98, r * .80, r * .50, r * .18], 16, 8))
        for i in range(3): K.append(poe(aro_osso(np.linalg.norm(p[i + 1] - p[i]) * .96, r * .86), *entre_(p[i] + (0, -r * .95, 0), p[i + 1] + (0, -r * .95, 0))))
    for k in range(5): x = -.20 + .10 * k; K.append(poe(aro_osso(.40, .046), *entre_(np.array((x, -.175 + .25 * x * x, .0)), np.array((x * 1.1, -.155 + .25 * x * x, -.44)))))
    for z in np.linspace(.16, .74, 8):
        for a in np.linspace(0, 2 * PI, 22, endpoint=False): r = float(np.interp(z, [.1, .74], [.215, .330])); o = np.array((math.cos(a), math.sin(a), 0)); P.append(o * r + (0, .01, z)); N.append(o * .6 + (0, 0, -.5))
    cu = cano((0, .01, .10), (0, .01, .78), .205, .325, (0, -1, 0), 0, 0, 0, 1, 20, 60, .03); par_de_luvas([([luva_base(None), cu], co, 0), (pelos(P, N, .20, .030, 5, (0, 0, -.7), 1), _pelo(), 0), (G, os_, 0), (K, os_, 0), ([tubo_malha_([(math.cos(a) * .262, .01 + math.sin(a) * .262, .20 + s * .035 + .010 * math.sin(a * 18 + s)) for a in np.linspace(0, 2 * PI, 90)], [.018, .018], 7) for s in (-1, 0, 1)] + [tubo_([(.10, -.27, .20), (.16, -.32, .02), (.12, -.31, -.14)], [.016, .014, .010], 7, 8)], _corda(), 0)], lugar=(.50, .02, .02), boca=(.315, .74)); _luz_(1.05); foto(arg('saida'), lado=-8, cima=8)


def ubi_botas():
    """Patas do Mundo de Pássaros: lá o céu acabou antes do chão"""
    co, os_ = _couro(), _osso(.0, 2.0); rs = np.random.RandomState(4)
    for p, g in (((-.40, -.04, 0), 8), ((.46, .0, 0), -10)):
        M = lambda m: poe(m, p, (0, 0, g)); D, U_, Pn, Ca = [], [], [], []; D.append(raiz([(0, .10, .62), (0, .02, .30), (0, -.02, -.02)], [.110, .085, .105], 3, 8, .10, 12, .10, 24, 22))
        for x, y, h in ((-.34, -.62, 1.0), (.0, -.80, 1.0), (.34, -.62, 1.0), (.04, .46, .8)): a, b = np.array((0, -.02, -.06)), np.array((x, y, -.20)); D.append(raiz([tuple(a), tuple(a + (b - a) * .40 + (0, 0, .07)), tuple(a + (b - a) * .72 + (0, 0, .0)), tuple(b)], [.088, .078, .066, .050], int(abs(x) * 10) + 3, 7, .12, 10, .16, 20, 18)); d = (b - a) / np.linalg.norm(b - a); U_.append(espinhao([tuple(b - d * .04), tuple(b + d * .14 + (0, 0, .07)), tuple(b + d * .28 + (0, 0, .02)), tuple(b + d * .34 + (0, 0, -.12))], lambda t: .062 * (1 - t) ** .75 + .003, 5, 40, 6, .9, .5))
        objeto('pata', M(solta(D)), m_osso_velho('#2c2418', '#7c6a48', '#dcc89c', '#080502', esc=3)); objeto('unhas', M(solta(U_)), os_); objeto('perna', M(solta([cano((0, .09, .46), (0, .07, 1.20), .150, .285, (0, -1, 0), .05, .05, 0, 1, 24, 60, .034)])), co); objeto('boca', M(placa(np.array([[(math.cos(a) * r, .07 + math.sin(a) * r, z) for a in np.linspace(0, 2 * PI, 40)] for r, z in ((.27, 1.18), (.001, 1.04))]), .004)), m_breu())
        for j in range(4):      # penas em camadas, do joelho para baixo
            for k in range(11): a = 2 * PI * k / 11 + .28 * (j % 2); z = 1.16 - .17 * j; R = .285 - .038 * j; o = np.array((math.cos(a), math.sin(a), 0)); b = o * R + (0, .08, z); h = .46 - .03 * j; c = [tuple(b), tuple(b + o * .075 + (0, 0, -h * .5)), tuple(b + o * .060 + (0, 0, -h))]; Ca.append(tubo_(c, [.010, .004], 6, 6)); t = np.linspace(0, 1, 18)[:, None]; u = np.linspace(-1, 1, 9)[None]; cc = curva(c, 9)[:18]; cc = np.stack([np.interp(np.linspace(0, 1, 18), np.linspace(0, 1, len(cc)), cc[:, i]) for i in range(3)], 1); la = np.array((-math.sin(a), math.cos(a), 0)); w = .082 * np.sin(PI * np.clip(t * .88 + .10, 0, 1)) ** .7; PP = cc[:, None] + la * (u * w)[..., None] + o * (-.022 * u ** 2)[..., None] + np.array((0, 0, 1)) * (-.05 * np.abs(u))[..., None]; m_ = placa(PP, .007); Pn.append((m_[0], m_[1], {'sulco': np.tile(np.linspace(0, 6, 18)[:, None], 9).ravel()[:0]} if False else {}))
        objeto('penas', M(solta(Pn)), _pena()); objeto('calamos', M(solta(Ca)), os_); objeto('amarra', M(solta([tubo_malha_([(math.cos(a) * .300, .07 + math.sin(a) * .300, 1.14 + s * .034 + .010 * math.sin(a * 16 + s)) for a in np.linspace(0, 2 * PI, 90)], [.019, .019], 7) for s in (-1, 0, 1)])), _corda()); objeto('ossinhos', M(solta([poe(aro_osso(.17, .030), *entre_(np.array((math.sin(a) * .31, .07 - math.cos(a) * .31, 1.10)), np.array((math.sin(a) * .34, .07 - math.cos(a) * .35, .92)))) for a in (-.7, -.25, .2, .65)])), os_)
    _luz_(); foto(arg('saida'), lado=-16, cima=9)


def ubi_anel():
    """Mundinho de Bolso: um mundo inteiro, do tamanho que dá para proteger"""
    os_ = _osso(.0, 2.4); A = [raiz([(math.cos(a) * (.60 + .018 * math.sin(a * 5 + o)), .055 * math.cos(a * 4 + o), math.sin(a) * (.60 + .018 * math.sin(a * 5 + o))) for a in np.linspace(PI / 2 + .42, PI / 2 + 2 * PI - .42, 16)], [.070, .078, .082, .078, .070], 3 + int(o), 5, .14, 6, .10, 14, 16, .02) for o in (0, 2.6)]; c = np.array((0, 0, .88)); G = []
    for l in (-1, 1):      # dois bichos compridos deram a volta e seguram o mundo com as patas
        for k, (x1, z1, y1) in enumerate(((.33, 1.04, -.14), (.345, .86, -.20), (.30, .70, -.16), (.33, 1.00, .16), (.34, .80, .18))): b = np.array((l * .30, .0, .54)); e = np.array((l * x1 * .86, y1, z1)); G.append(espinhao([tuple(b), tuple(b + (l * .14, y1 * .6, (z1 - .54) * .45)), tuple((b + e) / 2 + (l * .16, y1 * .5, .06)), tuple(e)], lambda t: .048 * (1 - t) ** .6 + .004, 5, 40, 5, .9, .5, 0, .03, k))
    objeto('aro', solta(A + G), os_); m = Material('mundinho'); n1, n2 = m.barulho(3.4, 10, .62, 1.0), m.barulho(13, 9, .7); z = m.no('SeparateXYZ', {'Vector': pos(m)}).outputs[2]; x = m.mistura(m.faixa(n1, .47, .50), cor('#0c3c78'), m.mistura(m.faixa(n2, .35, .65), cor('#2c7c34'), cor('#a89c54'))); x = m.mistura(m.conta('MULTIPLY', m.faixa(n1, .50, .485), m.faixa(n1, .44, .485)), x, cor('#3cb4c8')); x = m.mistura(m.conta('MAXIMUM', m.faixa(z, 1.085, 1.13), m.faixa(z, .68, .64)), x, cor('#eef6ff')); nu = m.faixa(m.barulho(4.6, 9, .64, 2.0, m.no('VectorMath', {0: pos(m), 1: (1, 1, 1.7)}, operation='MULTIPLY').outputs[0]), .54, .66); x = m.mistura(m.conta('MULTIPLY', nu, .9), x, cor('#ffffff')); k = facing(m, .34); mu = m.liga(m.no('AddShader', {0: m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(n1, .47, .50, .18, .8), 'Normal': m.relevo(m.conta('MULTIPLY', n2, m.faixa(n1, .48, .52)), .5, .02)}).outputs[0], 1: m.no('Emission', {'Color': cor('#5cc0ff'), 'Strength': m.conta('MULTIPLY', m.conta('POWER', k, 2.6), 1.1)}).outputs[0]}).outputs[0]); objeto('mundo', (lambda v, f, at: (v * .262 + c, f, {}))(*bolota_(1.0, 90, 60)), mu); objeto('lua', poe(bolota_(.048, 20, 14), tuple(c + (.315, -.20, .20))), m_rocha('#4c4c50', '#a4a4a8', '#f4f4f4', esc=5)); luz('POINT', tuple(c + (-.3, -.7, .3)), (0, 0, 0), .8, '#e8f4ff', .2); _luz_(); foto(arg('saida'), lado=-16, cima=10)
