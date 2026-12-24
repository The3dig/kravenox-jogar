# O Thornox em 3D, medido em cima da estátua do Rone (kravenox/3d/thornox-estatua-base.jpg):
# capuz azul com coroa de espinhos arredondados, rosto claro encaixado, olhos pretos, focinho,
# sorriso aberto, barriga em placas, braços curtos com três garras. 1 unidade = 100 pontos, 6 de
# altura, pés em z=0. x = direita de quem olha, y = para dentro da tela (costas), z = para cima.
# Só do Reino Quebrado Online: nada daqui entra no Quadros do Cisma.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from materiais import *

CAB, RCAB = np.array((0, .02, 4.18)), np.array((1.68, 1.46, 1.34))          # o capuz
ROS, RROS = np.array((0, -.10, 3.92)), np.array((1.44, 1.34, 1.12))         # o rosto, dentro dele
TRO, RTRO = np.array((0, .06, 1.88)), np.array((1.52, 1.32, 1.24))          # o tronco, um barril
BRACO = [(1.12, .02, 2.62), (1.62, -.06, 2.50), (2.05, -.14, 2.20)]; RBRACO = [.42, .50, .43]
PERNA = [(.72, .06, 1.02), (.78, .02, .64), (.78, .0, .34)]; RPERNA = [.58, .54, .50]
CAUDA = [(0, .72, 1.32), (0, 1.42, .94), (0, 2.06, .64), (0, 2.62, .60)]; RCAUDA = [.56, .43, .28, .09]
lado = lambda p, l: (p[0] * l, p[1], p[2])


def pele_em(V, x, z, atras=False):
    """profundidade da superfície em (x, z), vindo da frente (ou de trás)"""
    i, k = int(round((x - V.lo[0]) / V.h)), int(round((z - V.lo[2]) / V.h)); d = V.D[i, :, k]; j = np.nonzero(d < 0)[0]
    return V.eixos[1][(j[-1] if atras else j[0])] if len(j) else 0.0


def espinhos():
    """todos os espinhos: (base, ponta, raio). A coroa em volta do rosto é a da estátua"""
    e = []
    for i in range(12):
        t = math.radians(-24 + 20.7 * i); v = np.array((math.cos(t), .03, math.sin(t))); b = CAB + v * RCAB * .93; c = .50 + .10 * math.sin(t); e.append((b, b + v * (c + .10), .315))
    for fi, n, a0, a1, c in ((33, 9, -20, 200, .46), (62, 6, -18, 198, .43), (88, 1, 90, 90, .40)):      # fileiras para trás
        for i in range(n):
            t, f = math.radians(a0 + (a1 - a0) * (i + .5) / n if n > 1 else a0), math.radians(fi); v = np.array((math.cos(t) * math.cos(f), math.sin(f), math.sin(t) * math.cos(f))) if n > 1 else np.array((0, .95, .30)); b = CAB + v * RCAB * .93; e.append((b, b + v * (c + .10) + np.array((0, .05, .05)), .275))
    for i, z in enumerate((2.72, 2.20, 1.68)):                                                          # a espinha das costas e os lados
        y = TRO[1] + RTRO[1] * math.sqrt(max(.05, 1 - ((z - TRO[2]) / RTRO[2]) ** 2)); e.append(((0, y - .12, z), (0, y + .36, z + .18), .26))
        for l in (-1, 1):
            for q, k in ((.66, .24), (1.18, .23)):
                x = q * (1 - .06 * i) * l; y = TRO[1] + RTRO[1] * math.sqrt(max(.04, 1 - (x / RTRO[0]) ** 2 - ((z - .12 - TRO[2]) / RTRO[2]) ** 2)); n_ = np.array((x / RTRO[0] ** 2, (y - TRO[1]) / RTRO[1] ** 2, .10)); n_ /= np.linalg.norm(n_); b = np.array((x, y, z - .12)); e.append((b - n_ * .12, b + n_ * .36 + np.array((0, 0, .08)), k))
    c = curva(CAUDA, 10); r = np.interp(np.linspace(0, 1, len(c)), np.linspace(0, 1, 4), RCAUDA)
    for i in (9, 15, 21, 26): k = 1 - (i - 9) / 34; e.append(((*c[i][:2], c[i][2] + r[i] * .7), (0, c[i][1] + .16 * k, c[i][2] + r[i] + .38 * k), .185 * k + .02))
    return [(np.array(a, F), np.array(b, F), r_) for a, b, r_ in e]


def sulcos(V):
    """as linhas entre as placas da barriga, coladas na superfície"""
    larg = lambda z: .98 * math.sqrt(max(.05, 1 - ((z - 1.90) / 1.42) ** 2)); s = lambda x, z: (x, pele_em(V, x, z) + .006, z); L = []
    zs = np.linspace(.86, 2.90, 24); L.append([s(0, z) for z in zs])
    for l in (-1, 1): L.append([s(larg(z) * l, z) for z in zs])
    for z in (2.24, 1.52): L.append([s(x, z + .05 * (x / 1.3) ** 2) for x in np.linspace(-1.30, 1.30, 44)])
    L.append([s(x, .86 - .03 * math.cos(x * 2)) for x in np.linspace(-larg(.86), larg(.86), 14)])
    return L


def esculpe(passo=.03):
    V = Volume((-3.05, -2.05, -.12), (3.05, 3.1, 6.35), passo)
    V.bola(CAB, RCAB, 0); V.bola(TRO, RTRO, .05); V.bola((0, .04, 2.66), (1.32, 1.04, .50), .20)
    V.tubo(CAUDA, RCAUDA, .24)
    for l in (-1, 1):
        V.tubo([lado(p, l) for p in BRACO], RBRACO, .13); V.bola((2.08 * l, -.16, 2.15), (.44, .42, .42), .10)
        V.tubo([lado(p, l) for p in PERNA], RPERNA, .13); V.bola((.82 * l, -.14, .24), (.56, .62, .25), .12)
        for x, y, k in ((.56, -.62, .235), (.98, -.60, .235)): V.bola((x * l, y, .19), (k, .52, .195), .07); V.cone((x * l, y - .30, .17), (x * l * 1.02, y - .56, .12), .15, .07, .07)
        for a, b in (((2.30, -.18, 2.30), (2.80, -.24, 2.36)), ((2.30, -.24, 2.02), (2.70, -.34, 1.76)), ((2.06, -.26, 1.84), (2.22, -.38, 1.42))): V.cone(lado(a, l), lado(b, l),   .215, .055, .08)
    esp = espinhos()
    for a, b, r in esp: V.cone(a, b, r, .055, .075)
    # a abertura do capuz, com a borda macia
    V.bola((0, -1.45, 3.92), (1.52, 1.0, 1.11), .055, tira=True)
    V.tubo([(-1.24, -.66, 3.50), (-1.00, -.90, 3.15), (-.55, -1.09, 2.93), (0, -1.13, 2.885), (.55, -1.09, 2.93), (1.00, -.90, 3.15), (1.24, -.66, 3.50)], [.03, .075, .095, .10, .095, .075, .03], .11, 8)      # o queixo do capuz
    V.D = np.maximum(V.D, -V.eixos[2][None, None, :] * np.ones_like(V.D)).astype(F)      # sola reta
    for l in (-1, 1):                                                                      # o vão entre os dedos
        for x in (.77,): V.tubo([(x * l, -1.20, .10), (x * l, -.98, .30), (x * l, -.62, .44)], [.045, .045, .02], .05, 8, tira=True)
    L = sulcos(V)
    for c in L: V.tubo(c[::2] + [c[-1]], [.036, .036], .03, 2, tira=True)
    V.D += .0022 * V.ruido(.07, 3, 2) + .006 * V.ruido(.7, 9, 1)
    v, f, _ = V.malha(); at = {}
    sl = np.concatenate([curva(c, 16) for c in L]); d, i = cKDTree(sl).query(v); at['sulco'] = np.exp(-(d / .046) ** 2); at['clarao'] = np.clip(np.exp(-(d / .062) ** 2) + .34 * np.exp(-(d / .17) ** 2), 0, 1); at['longe'] = np.clip(np.linalg.norm(sl[i] - np.array((0, -1.1, 2.35)), axis=1) / 2.0, 0, 1)
    larg = .98 * np.sqrt(np.clip(1 - ((v[:, 2] - 1.90) / 1.42) ** 2, .05, 1)); m = lambda x, k=.03: np.clip(.5 - x / k * .5, 0, 1)
    at['barriga'] = m(np.abs(v[:, 0]) - larg) * m(v[:, 2] - 2.94, .08) * m(.84 - v[:, 2], .05) * m(v[:, 1] + .35, .1) * m(3.0 - v[:, 2] * 0 - 3.0)
    p = np.zeros(len(v), F)
    for a, b, r in esp:
        ab = b - a; t = np.clip((v - a) @ ab / (ab @ ab), 0, 1); dd = np.linalg.norm(v - a - ab * t[:, None], axis=1); p = np.maximum(p, np.where(dd < r * (1 - t) + .09, t, 0))
    at['ponta'] = p; ps = {'corpo': (v, f, at)}
    # ---- rosto: convexo, com a boca rasgada num sorriso
    R = Volume((-1.5, -1.6, 2.7), (1.5, -.20, 5.15), passo * .75); R.bola(ROS, RROS, 0); x, z = R.eixos[0][:, None, None], R.eixos[2][None, None, :]
    A, B = np.sqrt(x ** 2 + (z - 3.60) ** 2) - .50, .80 - np.sqrt(x ** 2 + (z - 4.24) ** 2); boca = np.maximum(A, B); fundo = np.maximum(boca, (R.eixos[1][None, :, None] + 1.02)); R.tira(np.broadcast_to(fundo, R.D.shape).astype(F), np.s_[:, :, :], .035)
    v, f, _ = R.malha(); fica = v[:, 1] < -.42; n = np.cumsum(fica) - 1; ff = f[fica[f].all(1)]; v, f = v[fica], n[ff]
    d2 = np.maximum(np.sqrt(v[:, 0] ** 2 + (v[:, 2] - 3.60) ** 2) - .50, .80 - np.sqrt(v[:, 0] ** 2 + (v[:, 2] - 4.24) ** 2)); ys = ROS[1] - RROS[1] * np.sqrt(np.clip(1 - (v[:, 0] / RROS[0]) ** 2 - ((v[:, 2] - ROS[2]) / RROS[2]) ** 2, 0, 1)); ps['rosto'] = (v, f, {'boca': np.clip((v[:, 1] - ys - .012) / .03, 0, 1) * (d2 < .03)})
    return ps


def bolinha(c, r, giro=0.0, n=20, m=28):
    """elipsoide em malha, girado em volta de z (graus), para olhos, focinho e língua"""
    a, b = np.linspace(0, np.pi, n), np.linspace(0, 2 * np.pi, m, endpoint=False); P = np.array([[(math.sin(i) * math.cos(j), math.sin(i) * math.sin(j), math.cos(i)) for j in b] for i in a], F) * np.array(r, F); g = math.radians(giro)
    P = P @ np.array([[math.cos(g), math.sin(g), 0], [-math.sin(g), math.cos(g), 0], [0, 0, 1]], F) + np.array(c, F); v, f, at = pano(P, fecha=True); return v, f, at


def miudezas():
    y = lambda x, z: ROS[1] - RROS[1] * math.sqrt(1 - (x / RROS[0]) ** 2 - ((z - ROS[2]) / RROS[2]) ** 2); e, b = [], []
    for l in (-1, 1): x, z = .66 * l, 4.12; o = bolinha((x, y(x, z) + .015, z), (.195, .085, .290), 25 * l); o[2]['iris'] = np.clip(np.sqrt(((o[0][:, 0] - x) / (.195 * math.cos(math.radians(25)))) ** 2 + ((o[0][:, 2] - z) / .290) ** 2), 0, 1); o[2]['baixo'] = np.clip(((o[0][:, 2] - z) / .290 + 1) / 2, 0, 1); e.append(o); b.append(bolinha((x - .055, y(x, z) - .062, z + .125), (.052, .022, .078), 25 * l, 10, 14))
    return {'olhos': junta(e), 'brilhos': junta(b), 'focinho': bolinha((0, y(0, 3.80) - .010, 3.80), (.250, .155, .165)), 'lingua': bolinha((0, -1.02, 3.20), (.25, .17, .125))}


# ------------------------------------------------------------ materiais da foto e do assado
AZUL, BARRIGA, ROSTO = ('#1a4b80', '#2c6ba8'), ('#3a7db2', '#5e9fca'), ('#e3b984', '#f3d5a6')


def m_vinil(claro, escuro, rug=.48, extra=None):
    """vinil fosco de estátua: cor com manchas suaves, quinas claras, poros miúdos"""
    m = Material('vinil'); n1, n2 = m.barulho(2.4, 5, .55, .3), m.barulho(34, 6, .65); c = m.mistura(m.faixa(n1, .3, .7), cor(escuro), cor(claro)); q = m.quina()
    if extra: c = extra(m, c)
    c = m.mistura(m.faixa(q, .505, .56, 0, .35), c, cor('#ffffff'), 'SOFT_LIGHT'); c = m.mistura(m.faixa(q, .40, .485, .55, 0), c, cor('#0a1424'))
    p = m.no('BsdfPrincipled', {'Base Color': c, 'Roughness': m.faixa(n2, .3, .7, rug - .06, rug + .10), 'Normal': m.relevo(n2, .22, .010), 'Subsurface Weight': .06, 'Subsurface Radius': (.4, .3, .25), 'Subsurface Scale': .12}); return m, p


def m_corpo():
    def extra(m, c):
        n = m.barulho(3, 5, .55); b = m.mistura(m.faixa(n, .3, .7), cor(BARRIGA[0]), cor(BARRIGA[1])); c = m.mistura(m.atributo('barriga'), c, b); return m.mistura(m.conta('MULTIPLY', m.atributo('sulco'), .70), c, cor('#0d2c52'))
    m, p = m_vinil(AZUL[1], AZUL[0], .46, extra); return m.liga(p.outputs[0])


def m_rosto():
    m, p = m_vinil(ROSTO[1], ROSTO[0], .55, lambda m, c: m.mistura(m.atributo('boca'), c, cor('#35120e'))); return m.liga(p.outputs[0])


def m_liso(c, rug=.12, verniz=.8):
    m = Material('liso'); return m.liga(m.no('BsdfPrincipled', {'Base Color': cor(c), 'Roughness': rug, 'Coat Weight': verniz, 'Coat Roughness': .04}).outputs[0])


def guarda(passo):
    """o corpo é o mesmo em todas as formas: esculpe uma vez e guarda"""
    f = '/tmp/thx-corpo-%s.npz' % passo
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(os.path.abspath(__file__)):
        d = {}
        for nome, (v, fa, at) in {**esculpe(float(passo)), **miudezas()}.items(): d[nome + '|v'], d[nome + '|f'] = v, fa; d.update({nome + '|a|' + k: x for k, x in at.items()})
        np.savez(f + '.tmp.npz', **d); os.replace(f + '.tmp.npz', f)
    d = np.load(f); r = {}
    for n in dict.fromkeys(k.split('|')[0] for k in d.files): r[n] = (d[n + '|v'], d[n + '|f'], {k.split('|')[2]: d[k] for k in d.files if k.startswith(n + '|a|')})
    return r


def estudio_thx(g=0.0, alvo=(0, .2, 3)):
    """luz do irmão: branca quente no alto, borda dourada de um lado e azul do outro"""
    r = math.radians(g); R = lambda x, y, z: (x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r), z)
    luz('AREA', R(-3.4, -7.2, 9.2), alvo, 1500, '#fff4e4', 4.5); luz('AREA', R(4.0, -8.0, 3.2), alvo, 480, '#dfeaff', 5.0); luz('AREA', R(-5.6, 6.2, 5.0), alvo, 1900, '#6fb0ff', 1.8); luz('AREA', R(5.6, 6.2, 5.4), alvo, 2300, '#ffcf6a', 1.8)
    w = bpy.data.worlds.new('mundo'); bpy.context.scene.world = w; w.use_nodes = True; fu = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); fu.inputs[0].default_value = cor('#8fa6c8'); fu.inputs[1].default_value = .34


def poe_corpo(ps, e=1.0):
    k = lambda n: (np.asarray(ps[n][0]) * e, ps[n][1], ps[n][2])
    return [objeto('corpo', k('corpo'), m_corpo()), objeto('rosto', k('rosto'), m_rosto()), objeto('olhos', k('olhos'), m_liso('#0b0a0d')), objeto('focinho', k('focinho'), m_liso('#1a1416', .3, .4)), objeto('lingua', k('lingua'), m_liso('#b4584c', .4, .3)), objeto('brilhos', k('brilhos'), m_luz('#ffffff', 1.0))]


if __name__ == '__main__':
    ps = guarda(arg('passo', '0.03')); limpa(); poe_corpo(ps); g = float(arg('lado', '0')); estudio_thx(g)
    W = int(arg('w', '700')); fotografa(arg('saida', '/tmp/thx.png'), W, W, (0, .1, 3.05), 7.2, int(arg('am', '20')), g, float(arg('cima', '4')))
