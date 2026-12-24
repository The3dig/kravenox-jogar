# A Erya em 3D, pelo que o livro diz (Livro II, cap. 1): "A menina ergueu a cabeça. Teria uns oito anos,
# cabelos escuros e olhos brancos." O vestido verde-escuro e a marca verde são os do RPG. A quinta marca é a
# do fim do Livro I: quatro marcas em volta "e, no centro delas, uma quinta". O livro que ela carrega é
# onde as frases aparecem sozinhas. É uma criança: vestido longo e largo até o chão, mangas largas, gola alta.
# 1 unidade = 100 pontos, pés em z=0. x = direita de quem olha, y = costas, z = para cima.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from materiais import *
from scipy import ndimage
from lyra import mecha, fora, imagem, manga
from rosto import m_rosto

CAB, RCAB = np.array((0, -.04, 4.02)), np.array((.95, .91, .95))
TC, TR = np.array((0, .05, 4.10)), np.array((1.065, 1.03, 1.05))
OMB, COT_D, PUL_D = (.44, .03, 2.70), (.92, .02, 2.18), np.array((1.20, -.64, 2.42))
COT_E, PUL_E = (-.88, .00, 2.12), np.array((-.84, -.66, 1.98))
MARCA, LIVRO = np.array((1.28, -.94, 3.10)), np.array((-.98, -1.02, 2.40))      # a marca flutua na mão direita; o livro, na esquerda
FICHA = dict(janela=(-1.02, 1.02, 2.96, 4.74), olho=(.405, 3.830, .218, .168, .034), reto=2.8, iris=(.146, .176, .000, ('#7d988f', '#edf7f3', '#ffffff')), branco='#d3dedb', pupila='#cfe2da', luz='#eafff7', cilio=1.05, sombra=('#2c3d3b', .40), nariz=3.610, dobra='#8f7470',
             sobrancelha=([(.185, 4.085), (.35, 4.140), (.52, 4.150), (.665, 4.110)], [.012, .019, .015, .002], '#14151b'), boca=dict(linha=[(-.090, 3.398), (-.04, 3.388), (0, 3.387), (.05, 3.392), (.104, 3.416)], cor='#6e2f3a', labio=('#c07a80', .55)), faces=('#e2908a', .17))


def na_touca(q, graus, fora_=0.0):
    """ponto da touca: q = direção em volta (radianos, 90 graus = nuca), graus = quanto desce do alto"""
    t = math.radians(graus); return TC + np.array((math.cos(q) * math.sin(t), math.sin(q) * math.sin(t), math.cos(t))) * (TR + fora_)


def cabelo():
    """preto, liso e muito comprido: franja reta em cima dos olhos, mechas cortadas ao lado do rosto e as costas até os pés"""
    sai = lambda p: np.array((p[0], p[1] - TC[1], max(-.15, (p[2] - 4.0) * .9)), F); L = []; rs = np.random.RandomState(4)
    a, b = np.linspace(0, np.pi, 40), np.linspace(0, 2 * np.pi, 64, endpoint=False); P = np.array([[TC + TR * (math.sin(i) * math.cos(j), math.sin(i) * math.sin(j), math.cos(i)) for j in b] for i in a]); fr = P[..., 1] < -.25; P[..., 2] = np.where(fr & (P[..., 2] < 4.52), 4.52 + (P[..., 2] - 4.52) * .02, P[..., 2]); P[..., 1] = np.where(P[..., 2] < 4.54, np.maximum(P[..., 1], -.52), P[..., 1]); v, f, at = pano(P, fecha=True); L.append((v, fora(v, f), {'comp': np.clip((5.1 - v[:, 2]) / 4.7, 0, 1)}))
    r = lambda z: np.interp(z, [.3, 1.2, 2.2, 3.0, 3.8], [1.38, 1.16, .92, .86, 1.03])
    for cam, (n, fo, fim, w) in enumerate(((17, .00, .34, .235), (14, .055, .86, .225), (10, .095, 1.60, .20))):      # cascata das costas, em três comprimentos, com a ponta cortada
        for i in range(n):
            q = math.radians(np.interp(i, [0, n - 1], [-16, 196])) + rs.uniform(-.03, .03); d = np.array((math.cos(q), math.sin(q), 0)); la = abs(math.cos(q)); z1 = fim + .20 * la + rs.uniform(-.05, .05); on = .022 * math.sin(i * 2.1 + cam)
            L.append(mecha([na_touca(q + .55, 1.5, fo), na_touca(q + .28, 15, fo + .010), na_touca(q + .04, 38, fo), na_touca(q, 70, fo), na_touca(q, 98, fo), TC * (1, 1, 0) + d * (r(3.0) + fo) + (0, .03, 3.0), TC * (1, 1, 0) + d * (r(1.9 if z1 < 1.5 else 2.3) + fo + on) + (0, .08, 1.9 if z1 < 1.5 else 2.3), TC * (1, 1, 0) + d * (r(z1) + fo + on) + (0, .13, z1)], [.045, w * .62, w * .90, w, w * 1.04, w, w * .98, w * .62], .42, 9, 10, sai))
    for l in (-1, 1):      # ao lado do rosto: uma mecha curta de corte reto e duas compridas que caem no peito
        for q0, z1, w, dx, fi in ((-.60, 2.92, .180, -.035, .72), (-.34, 2.02, .175, .035, .60), (-.10, 1.52, .165, .10, .50)): q = q0 if l > 0 else math.pi - q0; L.append(mecha([na_touca(q, 2, .03), na_touca(q, 18, .045), na_touca(q, 42, .05), na_touca(q, 74, .055), na_touca(q, 100, .02), (l * (.955 + dx), -.40 + q0 * .34, 3.34), (l * (.90 + dx), -.47 + q0 * .34, 3.0 if z1 < 2.8 else 3.12), (l * (.86 + dx * 1.3), -.50 + q0 * .36, z1)], [.045, w * .62, w, w * 1.08, w * 1.08, w * 1.05, w, w * fi], .52, 9, 10, sai)); L[-1] = so_longo(L[-1], .42 if z1 > 2.5 else .85)
    for i, (x1, z1, w) in enumerate(((-.70, 4.115, .150), (-.47, 4.165, .150), (-.235, 4.150, .145), (0, 4.175, .145), (.235, 4.150, .145), (.47, 4.165, .150), (.70, 4.115, .150))):      # franja reta
        y = lambda x, z: CAB[1] - RCAB[1] * math.sqrt(max(.04, 1 - (x / 1.0) ** 2 - ((z - CAB[2]) / 1.03) ** 2)) - .060; q = -math.pi / 2 + x1 * .95; k = .012 * (i % 2); L.append(mecha([na_touca(q * .4 - .94, 2, .03), na_touca(q, 20, .045 + k), na_touca(q, 40, .055 + k), na_touca(q, 58, .050 + k), (x1 * 1.02, y(x1, z1 + .20) - .035 - k, z1 + .20), (x1, y(x1, z1) - .012 - k, z1)], [.045, w * .70, w, w * 1.06, w * 1.02, w * .74], .42, 9, 10, sai)); L[-1] = so_longo(L[-1])
    return junta(L)


def so_longo(m, k=.42): return m[0], m[1], {'comp': m[2]['comp'] * k}


ZS = np.array([3.08, 2.96, 2.74, 2.44, 2.04, 1.93, 1.62, 1.10, .58, .07]); RX = np.array([.275, .35, .61, .61, .505, .51, .73, 1.02, 1.23, 1.38]); RY = np.array([.26, .325, .45, .49, .43, .435, .64, .90, 1.10, 1.26])
rvx, rvy = (lambda z: np.interp(-np.asarray(z), -ZS, RX)), (lambda z: np.interp(-np.asarray(z), -ZS, RY))      # raio do vestido na altura z


def grade_vestido(n=150, m=240):
    """os pontos do vestido: linhas da gola à barra, colunas em volta"""
    z = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, 10), ZS); a = np.linspace(0, 2 * np.pi, m, endpoint=False); X, Y = (ndimage.gaussian_filter1d(f(z), 3, mode='nearest') for f in (rvx, rvy)); P = np.zeros((n, m, 3), F); dobra = np.sin(a * 9 + .5 * np.sin(a * 3)) * .6 + np.sin(a * 15 + 1.3) * .3 + np.sin(a * 4 + .7) * .30
    for i in range(n): k = np.interp(z[i], [.08, 1.15, 1.80, 1.95, 2.25, 2.70], [.110, .088, .028, .014, .016, .004]); s = 1 + k * dobra; P[i] = np.stack([np.cos(a) * X[i] * s, np.sin(a) * Y[i] * s + .03, z[i] + np.interp(z[i], [.08, .5], [1, 0]) * .03 * np.sin(a * 9 + 1)], 1)
    return P, z, a


def vestido():
    P, z, a = grade_vestido(); miolo = np.array([[(p[0] * q, p[1] * q, p[2] + .10 + .3 * (1 - q)) for p in P[-1]] for q in (.96, .6, .05)], F); v, f, at = pano(np.concatenate([P, miolo]), fecha=True); return v, fora(v, f), {'comp': np.clip((3.08 - v[:, 2]) / 3.0, 0, 1)}


def camada(z0, z1, g0, g1, folga, cauda=0.0, grossa=.035):
    """outra camada de pano por cima do vestido, entre duas alturas e dois ângulos (graus; -90 é a frente). Devolve o pano e a grade"""
    P, z, a = grade_vestido(); li = np.nonzero((z <= z0) & (z >= z1))[0]; g = np.radians(np.linspace(g0, g1, 150)); co = (g % (2 * np.pi)) / (2 * np.pi) * len(a); i0 = np.floor(co).astype(int) % len(a); fr = (co - np.floor(co))[None, :, None]; Q = P[li][:, i0] * (1 - fr) + P[li][:, (i0 + 1) % len(a)] * fr; k = np.linspace(0, 1, len(li))[:, None]; s = 1 + (folga * (.55 + .45 * k)) / np.maximum(np.hypot(Q[..., 0], Q[..., 1]), .2); Q[..., :2] *= s[..., None]
    if cauda: at_ = np.clip(Q[..., 1] / 1.2, 0, 1) * k ** 2; Q[..., 1] += cauda * at_; Q[..., 2] = np.maximum(Q[..., 2] - .10 * at_, .045)
    D = Q.copy(); D[..., :2] *= (1 - grossa / np.maximum(np.hypot(Q[..., 0], Q[..., 1]), .2))[..., None]; v, f, at = pano(np.concatenate([Q, D[::-1]])); t = np.broadcast_to(k, Q.shape[:2]); return (v, f, {'comp': np.concatenate([t, t[::-1]]).ravel().astype(F)}), Q


def corpo(passo=.024):
    """o que é pele: cabeça, pescoço e mãos"""
    V = Volume((-1.45, -1.35, 1.55), (1.75, 1.15, 5.15), passo); c = CAB[2]; V.bola(CAB, RCAB, 0); V.bola((0, -.20, c - .53), (.60, .63, .44), .30); V.bola((0, -.38, c - .83), (.235, .30, .17), .24)
    for l in (-1, 1): V.bola((.44 * l, -.45, c - .46), (.31, .34, .26), .22); V.bola((.97 * l, .02, c - .17), (.09, .16, .21), .05)      # bochechas e orelhas
    V.bola((0, -.960, c - .335), (.046, .052, .040), .05); V.cone((0, .02, 3.28), (0, .03, 2.80), .225, .25, .08)
    for l, d in ((1, PUL_D), (-1, PUL_E)):      # as duas palmas para cima: uma leva a marca, a outra o livro
        x = lambda a, b, c_: d + (a * l, b, c_); V.cone(x(-.03, .10, -.02), x(.02, -.12, .04), .115, .115, .03); V.bola(x(.03, -.20, .06), (.150, .170, .078), .05)
        for a, b, z in ((-.09, -.37, .15), (.01, -.41, .17), (.11, -.38, .15), (.19, -.30, .13)): V.tubo([x(a * .8 + .03, -.27, .07), x(a + .03, b + .03, .08), x(a + .03, b, z)], [.054, .050, .032], .02, 5)
        V.tubo([x(-.11, -.16, .07), x(-.19, -.23, .11), x(-.21, -.27, .19)], [.056, .050, .032], .03, 5)
    v, f, _ = V.malha(solta=.002); return v, fora(v, f), {'cabeca': (v[:, 2] > 3.12).astype(F)}


def sapatos():
    L = []
    for l in (-1, 1): a, b = np.linspace(0, np.pi, 16), np.linspace(0, 2 * np.pi, 24, endpoint=False); P = np.array([[(.30 * l + .165 * math.sin(i) * math.cos(j), -1.13 + .34 * math.sin(i) * math.sin(j), max(.005, .10 + .12 * math.cos(i))) for j in b] for i in a]); v, f, at = pano(P, fecha=True); L.append((v, fora(v, f), at))
    return junta(L)


# ------------------------------------------------------------ materiais
def m_verde(c0='#0d2618', c1='#1c4a30', claro='#4f9a72', barra='#0a1a10', fundo='#04100a', acende=0.0, luz_='#2fe890'):
    """o pano verde-escuro; barra = a cor perto do chão; acende = quanto a barra brilha"""
    m = Material('tecido'); n = m.barulho(3.5, 6, .6, .3); c = m.mistura(m.faixa(n, .3, .7), cor(c0), cor(c1)); t = m.atributo('comp'); c = m.mistura(m.faixa(m.conta('ADD', t, m.conta('MULTIPLY', m.barulho(6, 5, .6), .16)), .74, 1.12, 0, .9), c, cor(barra)); c = m.mistura(m.faixa(m.quina(), .505, .57, 0, .55), c, cor(claro)); c = m.mistura(m.faixa(m.quina(), .40, .49, .7, 0), c, cor(fundo)); ent = {'Base Color': c, 'Roughness': .74, 'Sheen Weight': .45, 'Sheen Tint': cor('#8fe0b4'), 'Normal': m.relevo(m.barulho(60, 5, .6), .22, .008)}
    if acende: ent.update({'Emission Color': cor(luz_), 'Emission Strength': m.conta('MULTIPLY', m.faixa(t, .72, 1.02), acende)})
    return m.liga(m.no('BsdfPrincipled', ent).outputs[0])


def m_preto(pontas=0.0, c0='#040406', c1='#0f1016', c2='#2c333c', c_pontas='#3df0a0', meio='#1c7a55'):
    """cabelo preto: brilho baixo e fios finos; pontas = quanto a luz da marca sobe por ele"""
    m = Material('cabelo'); p = m.no('NewGeometry').outputs['Position']; fio = m.no('VectorMath', {0: p, 1: (15, 15, .9)}, operation='MULTIPLY').outputs[0]; n = m.no('TexNoise', {'Scale': 1.0, 'Detail': 5, 'Roughness': .6, 'Vector': fio}).outputs[0]; c = m.mistura(m.faixa(n, .30, .70), cor(c0), cor(c1)); c = m.mistura(m.faixa(m.quina(), .505, .56, 0, .8), c, cor(c2)); c = m.mistura(m.faixa(m.quina(), .40, .49, .8, 0), c, cor('#010102')); ent = {'Base Color': c, 'Roughness': .40, 'Specular IOR Level': .42, 'Normal': m.relevo(n, .30, .02)}
    if pontas: t = m.faixa(m.atributo('comp'), .58, 1.0); ent.update({'Base Color': m.mistura(m.conta('MULTIPLY', t, .8), c, cor(meio)), 'Emission Color': cor(c_pontas), 'Emission Strength': m.conta('MULTIPLY', m.conta('POWER', t, 1.6), pontas)})
    return m.liga(m.no('BsdfPrincipled', ent).outputs[0])


def estudio_erya(g=0.0, alvo=(0, .2, 3)):
    r = math.radians(g); R = lambda x, y, z: (x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r), z)
    luz('AREA', R(-3.0, -7.4, 9.0), alvo, 1250, '#fff6ea', 4.0); luz('AREA', R(3.4, -8.0, 3.2), alvo, 430, '#e2fff2', 5.0); luz('AREA', R(-5.6, 6.0, 5.0), alvo, 2700, '#4dffb0', 1.8); luz('AREA', R(5.6, 6.0, 5.6), alvo, 2300, '#ffeebc', 1.8)
    w = bpy.data.worlds.new('mundo'); bpy.context.scene.world = w; w.use_nodes = True; fu = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); fu.inputs[0].default_value = cor('#9aa6ae'); fu.inputs[1].default_value = .42


def guarda(passo):
    f = '/tmp/erya-corpo-%s.npz' % passo
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(os.path.abspath(__file__)):
        d = {}; T = {'pele': corpo(float(passo)), 'cabelo': cabelo(), 'sapatos': sapatos(), 'tecido': junta([vestido(), so_longo(manga(OMB, COT_D, PUL_D + (-.03, .12, -.03), .50), .62), so_longo(manga((-OMB[0], OMB[1], OMB[2]), COT_E, PUL_E + (.02, .12, -.03), .46), .62)])}
        for nome, (v, fa, at) in T.items(): d[nome + '|v'], d[nome + '|f'] = v, fa; d.update({nome + '|a|' + k: x for k, x in at.items()})
        np.savez(f + '.tmp.npz', **d); os.replace(f + '.tmp.npz', f)
    d = np.load(f); return {n: (d[n + '|v'], d[n + '|f'], {k.split('|')[2]: d[k] for k in d.files if k.startswith(n + '|a|')}) for n in dict.fromkeys(k.split('|')[0] for k in d.files)}


if __name__ == '__main__':
    ps = guarda(arg('passo', '0.030')); limpa(); objeto('pele', ps['pele'], m_rosto(FICHA, 1.0, .35, ('#ecc9b0', '#f7dcc8'), '#b0745f')); objeto('cabelo', ps['cabelo'], m_preto()); objeto('tecido', ps['tecido'], m_verde()); objeto('sapatos', ps['sapatos'], m_verde('#0a1410', '#15261d'))
    g = float(arg('lado', '0')); a = arg('alvo', 'corpo'); c, h = ((0, 0, 3.95), 2.7) if a == 'rosto' else ((0, 0, 2.65), 6.0); estudio_erya(g, (0, .2, 3.0)); W = int(arg('w', '700')); fotografa(arg('saida', '/tmp/erya.png'), W, W, c, h, int(arg('am', '12')), g, float(arg('cima', '2')))
