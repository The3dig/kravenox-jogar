# O Thornox em 3D. "Kravenox e Thornox têm o mesmo corpo: um é a sombra, o outro é a luz"
# (universo/personagens/thornox.md): as medidas são as do kravenox3d.py, com o azul e os olhos dourados
# do herói do RPG. O que muda é a presença: mandíbula forte, cenho firme, boca fechada, juba de
# espinhos, ombros largos e placas de armadura no peito. Não é bonzinho nem bobo: é o Guardião.
# (A primeira versão, copiada da estátua, foi recusada pelo Rone em 23/12/2026; está em ../antes.)
# 1 unidade = 100 pontos, 6 de altura, pés em z=0. x = direita de quem olha, y = costas, z = para cima.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from materiais import *

CAB, RCAB = np.array((0, -.04, 4.25)), np.array((1.41, 1.27, 1.23))
BRACO = [(1.06, .05, 2.90), (1.56, .0, 2.50), (1.88, -.08, 2.00), (1.96, -.20, 1.58)]; RBRACO = [.40, .41, .385, .35]
PERNA = [(.72, .12, 1.42), (.84, .02, .92), (.82, .0, .42)]; RPERNA = [.50, .43, .39]
CAUDA = [(0, .50, 1.40), (0, 1.20, .98), (0, 2.00, .55), (0, 2.80, .30), (0, 3.45, .34)]; RCAUDA = [.56, .43, .29, .165, .03]
lado = lambda p, l: (p[0] * l, p[1], p[2])
rot_y = lambda g: np.array(Matrix.Rotation(math.radians(g), 3, 'Y'))


def pele_em(V, x, z, atras=False):
    """profundidade da superfície em (x, z), vindo da frente (ou de trás)"""
    i, k = int(round((x - V.lo[0]) / V.h)), int(round((z - V.lo[2]) / V.h)); d = V.D[i, :, k]; j = np.nonzero(d < 0)[0]
    return V.eixos[1][(j[-1] if atras else j[0])] if len(j) else 0.0


def espinhos():
    """(base, ponta, raio): a coroa em volta do rosto, a juba para trás, a espinha, a cauda e os braços"""
    e = []; pt = lambda b, v, c, r, cai=(0, 0, 0): e.append((np.array(b, F), np.array(b, F) + np.array(v) * c + np.array(cai), r))
    for i in range(11):
        t = math.radians(-22 + 22.4 * i); v = np.array((math.cos(t), .02, math.sin(t))); alto = max(0, math.sin(t)); pt(CAB + v * RCAB * .92, v, .62 + .22 * alto, .215 + .02 * alto, (0, .06 + .05 * alto, .04))
    for fi, n, a0, a1, c, r in ((32, 10, -20, 200, .66, .20), (60, 7, -18, 198, .58, .185), (86, 1, 90, 90, .5, .18)):
        for i in range(n):
            t, f = math.radians(a0 + (a1 - a0) * (i + .5) / n if n > 1 else a0), math.radians(fi); v = np.array((math.cos(t) * math.cos(f), math.sin(f), math.sin(t) * math.cos(f))) if n > 1 else np.array((0, .95, .30)); pt(CAB + v * RCAB * .92, v, c, r, (0, .10, .05))
    for i, z in enumerate((3.02, 2.58, 2.12, 1.70)):
        pt((0, .96 - .03 * i, z), (0, 1, .55), .50 - .03 * i, .19)
        for l in (-1, 1): pt((.56 * l, .84 - .02 * i, z - .18), (.35 * l, .85, .35), .42, .15)
    c = curva(CAUDA, 10); r = np.interp(np.linspace(0, 1, len(c)), np.linspace(0, 1, 5), RCAUDA)
    for i in range(12, 37, 5): k = 1 - (i - 12) / 40; pt((0, c[i][1], c[i][2] + r[i] * .8), (0, .5, 1), .38 * k, .14 * k + .02)
    for l in (-1, 1):
        for a, b in (((1.30, .16, 3.18), (.62, .25, .72)), ((1.72, .16, 2.80), (.86, .22, .42)), ((2.08, .10, 2.20), (.95, .20, .15)), ((2.16, .06, 1.72), (.95, .20, .05))): pt(lado(a, l), lado(b, l), .44 if a[0] < 1.8 else .34, .15 if a[0] < 1.8 else .125)
    return e


def sulcos(V):
    """as linhas entre as placas do peito e da barriga, coladas na superfície"""
    s = lambda x, z: (x, pele_em(V, x, z) + .004, z); L = [[(0, 3.02), (0, 2.6), (0, 2.1), (0, 1.6), (0, 1.22)], [(-1.02, 2.40), (-.55, 2.50), (0, 2.44), (.55, 2.50), (1.02, 2.40)], [(-.96, 2.03), (-.5, 1.99), (0, 1.97), (.5, 1.99), (.96, 2.03)], [(-.88, 1.62), (-.5, 1.56), (0, 1.54), (.5, 1.56), (.88, 1.62)],
        [(-.60, 3.10), (-.95, 2.92), (-1.04, 2.40), (-.99, 1.95), (-.84, 1.52), (-.50, 1.24), (0, 1.16), (.50, 1.24), (.84, 1.52), (.99, 1.95), (1.04, 2.40), (.95, 2.92), (.60, 3.10)]]
    return [[s(*p) for p in curva([(a, 0, b) for a, b in c], 8)[:, [0, 2]]] for c in L]


def para_fora(v, f):
    """faces viradas para fora: sem isso o material troca quina com dobra (a boca saía clara por dentro)"""
    c = np.asarray(v, np.float64); c = c - c.mean(0); q = c[np.asarray(f)]; return f[:, ::-1] if np.einsum('ij,ij->i', q[:, 0], np.cross(q[:, 1], q[:, 2])).sum() < 0 else f


def esculpe(passo=.03):
    V = Volume((-2.75, -1.95, -.12), (2.75, 3.75, 6.35), passo)
    # a cabeça do irmão, com a mandíbula mais quadrada
    V.bola(CAB, RCAB, 0); V.bola((0, -.22, 3.62), (1.15, 1.02, .62), .22); V.bola((0, -1.02, 3.84), (.52, .35, .27), .22); V.bola((0, -.88, 3.30), (.62, .30, .20), .20)
    for l in (-1, 1): V.bola((.88 * l, -.42, 3.46), (.33, .46, .28), .20)
    # tronco heroico: peito largo, cintura, costas e ombros
    V.bola((0, .04, 2.02), (1.10, .92, 1.10), .15); V.bola((0, -.02, 2.76), (1.20, .86, .58), .22); V.bola((0, .52, 2.45), (.92, .60, 1.00), .30)
    V.tubo(CAUDA, RCAUDA, .22)
    for l in (-1, 1):
        V.bola((1.24 * l, .04, 2.92), (.50, .47, .42), .14); V.tubo([lado(p, l) for p in BRACO], RBRACO, .13); V.bola((1.93 * l, -.27, 1.45), (.36, .34, .33), .10)
        V.tubo([(2.09 * l, -.36, 1.38), (2.14 * l, -.50, 1.10), (1.98 * l, -.60, .95), (1.70 * l, -.62, .92)], [.21, .18, .12, .015], .06)
        V.tubo([(2.09 * l, -.08, 1.34), (2.16 * l, -.12, 1.06), (2.05 * l, -.16, .93), (1.87 * l, -.20, .89)], [.19, .16, .11, .015], .06)
        V.tubo([(1.73 * l, -.44, 1.52), (1.50 * l, -.55, 1.45), (1.45 * l, -.58, 1.27), (1.54 * l, -.60, 1.10)], [.18, .14, .10, .015], .06)
        V.tubo([lado(p, l) for p in PERNA], RPERNA, .14); V.bola((.92 * l, -.24, .24), (.48, .62, .25), .10)
        for a, b in (((1.14, -.28, .23), (1.62, -.60, .09)), ((1.04, -.58, .22), (1.38, -1.04, .08)), ((.80, -.66, .22), (.96, -1.22, .08))): V.cone(lado(a, l), lado(b, l), .175, .03, .06)
        # cenho: firme, quase reto; o do Kravenox despenca para o meio
        V.tubo([(1.25 * l, -.46, 4.62), (.95 * l, -.84, 4.62), (.57 * l, -1.09, 4.47), (.25 * l, -1.20, 4.24)], [.04, .125, .165, .11], .22)
    V.cone((0, -.40, 1.12), (0, -.46, .73), .17, .01, .06); esp = espinhos()
    for a, b, r in esp: V.cone(a, b, r, .028, .06)
    V.D = np.maximum(V.D, -V.eixos[2][None, None, :] * np.ones_like(V.D)).astype(F)      # sola reta
    V.bola((0, -.12, 2.12), (1.03, .92, 1.04), .035)                                     # o degrau das placas
    L = sulcos(V)
    for c, r in zip(L, (.036, .040, .034, .034, .030)): V.tubo(c[::2] + [c[-1]], [r, r], .02, 2, tira=True)
    # olhos fundos, narinas e a boca fechada: a mesma boca larga do irmão, cerrada e segura
    for l in (-1, 1):
        V.bola((.70 * l, -1.14, 4.14), (.345, .25, .240), .04, tira=True, giro=rot_y(-25 * l)); V.bola((.125 * l, pele_em(V, .125 * l, 3.80) + .01, 3.80), (.035, .05, .06), .02, tira=True, giro=rot_y(32 * l))
    lab = [(-1.09, 3.66), (-.92, 3.565), (-.52, 3.485), (0, 3.455), (.52, 3.485), (.92, 3.565), (1.09, 3.66)]; bp = [(x, pele_em(V, x, z) + .015, z) for x, z in lab]; V.tubo(bp, [.012, .040, .052, .055, .052, .040, .012], .022, 10, tira=True)
    baixo = [(-.86, 3.40), (-.48, 3.32), (0, 3.295), (.48, 3.32), (.86, 3.40)]; V.tubo([(x, pele_em(V, x, z) + .03, z) for x, z in baixo], [.02, .060, .070, .060, .02], .06, 8)
    # a runa da testa: um losango e um risco que sobe até a coroa
    s_ = lambda x, z: (x, pele_em(V, x, z) + .004, z); runa = [[s_(*q) for q in ((0, 4.60), (.135, 4.83), (0, 5.06), (-.135, 4.83), (0, 4.60))], [s_(0, z) for z in (5.06, 5.17, 5.28, 5.38)]]
    for c in runa: V.tubo(c, [.031, .031], .012, 1 if len(c) == 5 else 3, tira=True)
    V.D += .0030 * V.ruido(.08, 3, 2) + .007 * V.ruido(.6, 9, 1)
    v, f, _ = V.malha(); f = para_fora(v, f); at = {}; reta = lambda c: np.concatenate([np.linspace(a, b, 24) for a, b in zip(np.array(c, F)[:-1], np.array(c, F)[1:])]); sl = np.concatenate([curva(c, 10) for c in L] + [reta(c) for c in runa]); d, i = cKDTree(sl).query(v); at['sulco'] = np.exp(-(d / .046) ** 2); at['clarao'] = np.clip(np.exp(-(d / .043) ** 2) + .30 * np.exp(-(d / .15) ** 2), 0, 1); at['longe'] = np.where(sl[i][:, 2] > 4.4, .15, np.clip(np.linalg.norm(sl[i] - np.array((0, -.95, 2.45)), axis=1) / 1.55, 0, 1))
    m = lambda x, k=.05: np.clip(.5 - x / k * .5, 0, 1); at['barriga'] = m((np.sqrt((v[:, 0] / 1.03) ** 2 + ((v[:, 2] - 2.12) / 1.04) ** 2) - 1) * .9, .06) * m(v[:, 1] + .30, .1)
    p = np.zeros(len(v), F)
    for a, b, r in esp: ab = b - a; t = np.clip((v - a) @ ab / (ab @ ab), 0, 1); p = np.maximum(p, np.where(np.linalg.norm(v - a - ab * t[:, None], axis=1) < r * (1 - t) + .07, t, 0))
    at['ponta'] = p; ps = {'corpo': (v, f, at)}; y = lambda x, z: pele_em(V, x, z)
    ps['presas'] = junta([espinho((x, y(x, z + .07) + .06, z + .03), (x * .99, y(x, z - .06) - .03, z - c), r, (0, -.012, 0), 10, 8) for x, z, c, r in ((-.80, 3.53, .13, .050), (-.50, 3.49, .22, .068), (.50, 3.49, .22, .068), (.80, 3.53, .13, .050))])
    # olhos: amendoados, acesos, a pálpebra de cima cortada pelo cenho
    ol = []
    for l in (-1, 1):
        a = np.linspace(0, np.pi, 19); b = np.linspace(0, 2 * np.pi, 30, endpoint=False); P = np.array([[(.295 * math.sin(i) * math.cos(j), -.10 * math.cos(i), .195 * math.sin(i) * math.sin(j)) for j in b] for i in a]); ir = np.sqrt((P[..., 0] / .295) ** 2 + (P[..., 2] / .195) ** 2); P = P @ rot_y(-25 * l).T + np.array((.705 * l, -1.045, 4.150)); P[..., 2] = np.minimum(P[..., 2], 4.105 + (np.abs(P[..., 0]) - .44) * .60); v_, f_, a_ = pano(P.astype(F), fecha=True); a_['iris'] = np.clip(ir, 0, 1).ravel(); ol.append((v_, f_, a_))
    ps['olhos'] = junta(ol); return ps


# ------------------------------------------------------------ materiais da foto e do assado
AZUL, BARRIGA = ('#122a6c', '#2a55ae'), ('#3563b8', '#6f9fe6')


def m_corpo():
    """couro de pedra azul: manchas suaves, quinas gastas, dobras fundas; as placas são mais claras e lisas"""
    m = Material('pele'); n1, n2 = m.barulho(3.0, 7, .60, .4), m.barulho(28, 8, .7); c = m.mistura(m.faixa(n1, .3, .72), cor(AZUL[0]), cor(AZUL[1])); n = m.barulho(4, 6, .58); c = m.mistura(m.atributo('barriga'), c, m.mistura(m.faixa(n, .3, .7), cor(BARRIGA[0]), cor(BARRIGA[1]))); q = m.quina()
    c = m.mistura(m.faixa(m.atributo('ponta'), .35, 1.0, 0, .55), c, cor('#8fb6f4')); c = m.mistura(m.faixa(q, .505, .57, 0, .8), c, cor('#86aef0')); c = m.mistura(m.faixa(q, .41, .49, .9, 0), c, cor('#060d26')); c = m.mistura(m.conta('MULTIPLY', m.atributo('sulco'), .85), c, cor('#050b22'))
    p = m.no('BsdfPrincipled', {'Base Color': c, 'Roughness': m.faixa(n2, .3, .7, .40, .64), 'Normal': m.relevo(m.conta('ADD', n2, m.conta('MULTIPLY', m.barulho(80, 4, .6), .4)), .30, .012)}); return m.liga(p.outputs[0])


def m_liso(c, rug=.12, verniz=.8):
    m = Material('liso'); return m.liga(m.no('BsdfPrincipled', {'Base Color': cor(c), 'Roughness': rug, 'Coat Weight': verniz, 'Coat Roughness': .04}).outputs[0])


def m_olhos(f=1.0, meio='#fff0a0', borda='#ff9a08'):
    m = Material('olho'); r = m.atributo('iris'); return m.liga(m.no('Emission', {'Color': m.mistura(m.faixa(r, .15, .85), cor(meio), cor(borda)), 'Strength': f}).outputs[0])


def m_presas(): return m_osso('#8d8778', '#f1ead8')


def guarda(passo):
    """o corpo é o mesmo em todas as formas: esculpe uma vez e guarda"""
    f = '/tmp/thx-corpo-%s.npz' % passo
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(os.path.abspath(__file__)):
        d = {}
        for nome, (v, fa, at) in esculpe(float(passo)).items(): d[nome + '|v'], d[nome + '|f'] = v, fa; d.update({nome + '|a|' + k: x for k, x in at.items()})
        np.savez(f + '.tmp.npz', **d); os.replace(f + '.tmp.npz', f)
    d = np.load(f); return {n: (d[n + '|v'], d[n + '|f'], {k.split('|')[2]: d[k] for k in d.files if k.startswith(n + '|a|')}) for n in dict.fromkeys(k.split('|')[0] for k in d.files)}


def estudio_thx(g=0.0, alvo=(0, .2, 3)):
    """a luz do cartaz do irmão, ao contrário: branca no alto, borda dourada de um lado e azul do outro"""
    r = math.radians(g); R = lambda x, y, z: (x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r), z)
    luz('AREA', R(-3.0, -7.4, 9.4), alvo, 2300, '#fff6ea', 4.5); luz('AREA', R(2.8, -8.0, 3.0), alvo, 560, '#dfe8ff', 5.0); luz('AREA', R(-5.6, 6.2, 5.0), alvo, 2300, '#5a9cff', 1.6); luz('AREA', R(5.6, 6.2, 5.4), alvo, 2700, '#ffbe4a', 1.6)
    w = bpy.data.worlds.new('mundo'); bpy.context.scene.world = w; w.use_nodes = True; fu = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); fu.inputs[0].default_value = cor('#2e3854'); fu.inputs[1].default_value = .42


if __name__ == '__main__':
    ps = guarda(arg('passo', '0.03')); limpa(); objeto('corpo', ps['corpo'], m_corpo()); objeto('presas', ps['presas'], m_presas()); objeto('olhos', ps['olhos'], m_olhos()); g = float(arg('lado', '0')); estudio_thx(g)
    W = int(arg('w', '700')); al = arg('alvo', ''); fotografa(arg('saida', '/tmp/thx.png'), W, W, (0, -.3, 4.15) if al == 'rosto' else (0, .1, 3.05), 3.7 if al == 'rosto' else 6.9, int(arg('am', '20')), g, float(arg('cima', '2')))
