# A Seraphyne em 3D, pelo que o livro diz dela: "vestia uma armadura negra, e longos cabelos prateados
# caíam sobre seus ombros. Na testa trazia a mesma marca que Kravenox carregara." Os olhos roxos e a marca
# vermelha são os do herói do RPG. Na palma, "uma pequena escuridão girava, inquieta". É uma mulher
# adulta e altiva: armadura fechada até o pescoço, saia longa aberta na frente para andar.
# 1 unidade = 100 pontos, pés em z=0. x = direita de quem olha, y = costas, z = para cima.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from materiais import *
from scipy import ndimage
from lyra import mecha, fora, imagem
from placas import *
from rosto import m_rosto

CAB, RCAB = np.array((0, -.02, 4.88)), np.array((.80, .78, .86))
OMB, COT_D, PUL_D, COT_E, PUL_E = (.60, .03, 3.34), (1.05, .10, 2.76), (1.20, -.60, 2.86), (-1.02, .08, 2.70), (-1.17, -.16, 2.08)
ESFERA = np.array((1.25, -1.00, 3.46))
ANCA, JOE, TOR = (.25, .03, 2.06), (.30, -.03, 1.16), (.32, .07, .34)
FICHA = dict(janela=(-.92, .92, 3.95, 5.75), olho=(.352, 4.665, .208, .128, .052), reto=2.6, iris=(.118, .158, .004, ('#240a4a', '#7a2fe0', '#e0b4ff')), luz='#a04cff', cilio=1.0, sombra=('#6a3f86', .42), nariz=4.445,
             sobrancelha=([(.150, 4.862), (.33, 4.925), (.50, 4.960), (.640, 4.940)], [.016, .024, .018, .002], '#565074'), boca=dict(linha=[(-.118, 4.272), (-.05, 4.262), (0, 4.264), (.06, 4.266), (.128, 4.292)], cor='#5e2238', labio=('#a4506a', .85)), faces=('#d98a9a', .16))


def corpo(passo=.024):
    """o que é pele: só a cabeça; o resto é armadura"""
    V = Volume((-1.05, -1.10, 3.70), (1.05, 1.0, 5.90), passo); V.bola(CAB, RCAB, 0); V.bola((0, -.22, 4.47), (.455, .52, .42), .24); V.bola((0, -.45, 4.13), (.125, .19, .125), .20)
    for l in (-1, 1): V.bola((.325 * l, -.41, 4.555), (.205, .26, .165), .17); V.bola((.80 * l, .03, 4.66), (.07, .14, .19), .05)
    V.bola((0, -.800, 4.485), (.040, .060, .060), .06); V.cone((0, .03, 4.05), (0, .05, 3.72), .19, .21, .08); v, f, _ = V.malha(solta=.002); return v, fora(v, f), {'cabeca': (v[:, 2] > 3.98).astype(F)}


def malha_(passo=.024):
    """a roupa de baixo: malha escura do pescoço aos pés, com luvas de garra"""
    V = Volume((-1.60, -1.42, -.04), (1.70, .95, 4.10), passo); V.cone((0, .035, 4.02), (0, .05, 3.42), .235, .27, 0); V.bola((0, .0, 3.08), (.53, .38, .44), .12); V.bola((0, -.12, 3.06), (.42, .29, .26), .14); V.bola((0, .02, 2.62), (.365, .28, .36), .16); V.bola((0, .04, 2.18), (.49, .385, .34), .16)
    for l in (-1, 1):
        x = lambda p: (p[0] * l, p[1], p[2]); V.cone((.26 * l, .04, 3.36), (.58 * l, .03, 3.33), .22, .20, .12); V.tubo([x(ANCA), (.28 * l, -.01, 1.62), x(JOE)], [.270, .225, .158], .08); V.tubo([x(JOE), (.315 * l, .06, .80), x(TOR)], [.158, .165, .100], .05)
        V.tubo([(.32 * l, .17, .20), (.33 * l, -.08, .19), (.345 * l, -.44, .10), (.35 * l, -.74, .045)], [.115, .130, .090, .018], .05); V.cone((.32 * l, .22, .22), (.32 * l, .27, .03), .070, .040, .04)
    V.tubo([OMB, (.86, .08, 3.04), COT_D], [.180, .158, .138], .08); V.tubo([COT_D, (1.15, -.26, 2.79), PUL_D], [.138, .140, .092], .05); V.tubo([(-OMB[0], OMB[1], OMB[2]), (-.86, .07, 3.02), COT_E], [.180, .158, .138], .08); V.tubo([COT_E, (-1.12, -.02, 2.38), PUL_E], [.138, .140, .092], .05)
    d = np.array(PUL_D); V.bola(d + (.01, -.20, .03), (.118, .165, .062), .05)      # palma para cima, debaixo da esfera
    for k in (-.095, -.032, .034, .098): V.tubo([d + (k, -.32, .04), d + (k * 1.5, -.49, .07), d + (k * 1.75, -.58, .19), d + (k * 1.6, -.56, .33)], [.043, .038, .030, .004], .02, 6)
    V.tubo([d + (-.10, -.14, .05), d + (-.23, -.22, .10), d + (-.27, -.30, .20), d + (-.24, -.35, .30)], [.044, .040, .030, .004], .03, 6)
    e = np.array(PUL_E); V.bola(e + (-.01, -.04, -.19), (.070, .125, .150), .05)
    for y, z in ((-.13, -.33), (-.065, -.37), (.0, -.36), (.06, -.31)): V.tubo([e + (-.01, y - .02, -.28), e + (-.045, y * 1.25 - .04, z - .05), e + (-.015, y * 1.4 - .09, z - .20), e + (.045, y * 1.4 - .13, z - .31)], [.043, .037, .029, .004], .02, 6)
    V.tubo([e + (.02, -.13, -.13), e + (.06, -.23, -.23), e + (.07, -.28, -.35), e + (.05, -.29, -.45)], [.044, .039, .029, .004], .03, 6)
    V.D = np.maximum(V.D, -V.eixos[2][None, None, :] * np.ones_like(V.D)).astype(F); v, f, _ = V.malha(solta=.002); return v, fora(v, f), {}


ZT = np.array([2.02, 2.28, 2.62, 2.86, 3.10, 3.34, 3.50]); TX, TF, TB = np.array([.60, .53, .43, .50, .59, .60, .46]), np.array([.48, .43, .36, .45, .51, .45, .33]), np.array([.48, .45, .35, .38, .42, .44, .36])      # contorno do tronco: lado, frente, costas


def no_tronco(a, z, mais=0.0):
    """ponto do tronco na direção a (radianos, -90 graus é a frente) e altura z"""
    a, z = np.broadcast_arrays(np.asarray(a, F), np.asarray(z, F)); rx = np.interp(z, ZT, TX) + mais; ry = np.where(np.sin(a) < 0, np.interp(z, ZT, TF), np.interp(z, ZT, TB)) + mais; return np.stack([np.cos(a) * rx, np.sin(a) * ry + .02, z], -1)


raio_saia = lambda z: (np.interp(-np.asarray(z), [-2.28, -2.0, -1.4, -.7, -.1], [.55, .66, .92, 1.16, 1.36]), np.interp(-np.asarray(z), [-2.28, -2.0, -1.4, -.7, -.1], [.46, .56, .84, 1.14, 1.42]))


def armadura():
    """as chapas, uma por uma"""
    L = []; q = np.linspace(-1, 1, 110); a = np.radians(-90 + 82 * q); k = np.degrees(a) + 90; t = np.linspace(0, 1, 60)[:, None]; lob = lambda w: np.exp(-(k / w) ** 2); s = lambda x, u, v: np.clip((x - u) / (v - u), 0, 1) ** 2 * (3 - 2 * np.clip((x - u) / (v - u), 0, 1))
    zt = 3.48 - .17 * lob(22) - .34 * s(np.abs(k), 52, 80); zb = 2.70 - .20 * lob(19); z = zt + (zb - zt) * t; P = no_tronco(a, z, .035); P[..., :2] *= (1 + .070 * lob(6.5) * np.sin(np.pi * np.clip(t * 1.05, 0, 1)) ** .6)[..., None]; L.append(placa(P, .050))      # peitoral com quilha
    a2 = np.radians(90 + 78 * q); zt = 3.46 - .06 * lob(24) - .32 * s(np.abs(k), 52, 80); zb = 2.66 - .14 * lob(22); z = zt + (zb - zt) * t; L.append(placa(no_tronco(a2, z, .030), .045))      # costas
    g = np.linspace(0, 2 * np.pi, 130, endpoint=False); fr = np.exp(-((np.degrees(np.arctan2(np.cos(g + np.pi / 2), -np.sin(g))) if False else np.degrees(np.angle(np.exp(1j * (g + np.pi / 2))))) / 26) ** 2)
    for i in range(3): z0, z1 = 2.72 - .13 * i, 2.545 - .13 * i; tt = np.linspace(0, 1, 16)[:, None]; z = z0 + (z1 - z0) * tt - .10 * fr; L.append(placa(no_tronco(g, z, .018 + .012 * i + .018 * tt), .030, volta=True))      # cintura em lâminas
    for l in (-1, 1):
        c = (.72 * l, .03, 3.32); L.append(casca(c, (.370, .365, .310), 36, 88, -72, 72, 18, l, .20)); L.append(casca(c, (.425, .405, .355), 4, 60, -74, 74, 20, l, .22)); L.append(casca(c, (.475, .440, .405), -40, 28, -72, 72, 26, l, .32))      # ombreiras em três camadas
        for i, (u, h, r) in enumerate(((26, .74, .100), (58, .54, .080), (88, .36, .060))): an = math.radians(u); b = np.array(c) + (math.sin(an) * .50 * l, 0, math.cos(an) * .42); d = np.array((math.sin(an * .72) * l, .10, math.cos(an * .72))); v, f, at = espinho(b - d * .10, b + d * h, r, (0, .04, .10), 16, 12); L.append((v, f, {'borda': np.interp(at['comp'] if 'comp' in at else np.linspace(0, 1, len(v)), [0, .55, .70, 1], [.3, .3, .0, .0]).astype(F)}))      # espinhos que sobem dos ombros
        cot, pul = (COT_D, PUL_D) if l > 0 else (COT_E, PUL_E); cot, pul = np.array(cot, F), np.array(pul, F); e = cot - pul; e /= np.linalg.norm(e); fo = np.array((l * 1.0, .35, -.15 if l > 0 else .1)); L.append(cano(pul + e * .02, cot - e * .10, .118, .188, fo, .20, .05, .012, 1.0, 36, 56, .034)); L.append(casca(cot + (.02 * l, .03, .02), (.185, .185, .175), 25, 128, -62, 62, 12, l, .06, 24, 40, .034))      # manoplas e cotovelos
        ombro = np.array((OMB[0] * l, OMB[1], OMB[2])); m = ombro + (cot - ombro) * .60; e = cot - ombro; e /= np.linalg.norm(e); L.append(cano(m - e * .10, m + e * .10, .178, .184, fo, 0, 0, .006, 1.0, 14, 48, .026))      # braçadeira
        x = lambda p: np.array((p[0] * l, p[1], p[2]), F); L.append(cano(x(TOR) + (0, 0, .04), x(JOE) + (0, 0, -.12), .128, .196, (.12 * l, -1, 0), .22, .05, .022, 1.0, 40, 60, .036)); L.append(cano(x(JOE) + (0, .01, .16), x(JOE) + (-.012 * l, .025, .50), .205, .250, (.25 * l, -1, 0), .16, .10, 0, 1.0, 24, 56, .034))      # caneleiras e coxotes
        j = x(JOE) + (0, -.05, .02); P = []; v, u = np.linspace(-1, 1, 34), np.linspace(-1, 1, 34)[:, None]; r2 = np.sqrt(np.clip(1 - .55 * v ** 2 - .55 * u ** 2, .02, 1)); P = np.stack([j[0] + .165 * v * (1 - .32 * np.abs(u) ** 1.6), j[1] - .175 * r2, j[2] + .215 * u * (1 - .10 * v ** 2) + .02], 2); L.append(placa(P, .034)); v, f, at = espinho(j + (0, -.17, .04), j + (0, -.32, .26), .050, (0, 0, .02), 12, 8); L.append((v, f, {'borda': np.zeros(len(v), F)}))      # joelheiras
        for i in range(3): y0 = -.20 - .16 * i; a_ = np.radians(np.linspace(-14, 194, 30)); tt = np.linspace(0, 1, 12)[:, None]; r = .152 - .030 * i - .022 * tt; P = np.stack([.335 * l + .008 * l * i + np.cos(a_) * r, (y0 - .20 * tt - .05 * np.sin(a_) * tt) * np.ones_like(a_), np.maximum(.025, (.125 - .030 * i - .020 * tt) + np.sin(a_) * (r * .78))], 2); L.append(placa(P, .022))      # sapatos de lâminas
        for gr, z1, w, ab in ((-90 + 31 * l, 1.52, 23, .10), (-90 + 76 * l, 1.40, 23, .16), (-90 + 121 * l, 1.52, 22, .16)): L.append(lamina(gr, 2.30, z1, lambda z: (np.interp(z, [1.4, 2.0, 2.3], [.74, .62, .565]), np.interp(z, [1.4, 2.0, 2.3], [.62, .52, .475])), w, .42, ab, .038))      # escarcelas
    # gola alta, aberta na frente
    a = np.radians(np.linspace(-52, 232, 120)); t = np.linspace(0, 1, 30)[:, None]; ab = np.abs(np.degrees(a) - 90) / 142; h = .50 - .10 * (1 - ab) ** 2 + .08 * np.exp(-((ab - .80) / .14) ** 2); r = .30 + .20 * t ** 1.5; P = np.stack([np.cos(a) * r * 1.02, np.sin(a) * r * .92 + .05, 3.44 + h * t], 2); L.append(placa(P, .030)); return junta(L)


def saial():
    """a saia longa: sai do cinto, aberta na frente, com a barra rasgada em pontas"""
    n, m = 120, 300; g = np.linspace(-44, 224, m); a = np.radians(g); t = np.linspace(0, 1, n)[:, None]; dobra = np.sin(a * 13 + .5 * np.sin(a * 4)) * .6 + np.sin(a * 23 + 1) * .25; pt = np.abs(((g + 44) / 268 * 11) % 1 - .5) * 2; h = 2.20 - (.62 * np.exp(-((np.abs(g - 90) - 134) / 34) ** 2) + .34 * pt ** 1.2 * (.7 + .3 * np.sin(g * .21)))
    z = 2.26 - (h - .06) * t; rx, ry = raio_saia(z); k = 1 + (.010 + .085 * t) * dobra; P = np.stack([np.cos(a) * rx * k, np.sin(a) * ry * k + .03 + .16 * np.clip(np.sin(a), 0, 1) * t ** 2, z], 2); n_ = np.stack([np.cos(a), np.sin(a), a * 0], 1)[None]; D = P - n_ * .028; G = np.concatenate([P, D[::-1]]); v, f, at = pano(G); T = np.broadcast_to(t, (n, m)); return v, fora(v, f), {'comp': np.concatenate([T, T[::-1]]).ravel().astype(F), 'lado': np.concatenate([T * 0, T * 0 + 1]).ravel().astype(F)}


TC, TR = np.array((0, .045, 4.94)), np.array((.905, .885, .930))


def na_touca(q, graus, fora_=0.0):
    t = math.radians(graus); return TC + np.array((math.cos(q) * math.sin(t), math.sin(q) * math.sin(t), math.cos(t))) * (TR + fora_)


def cabelo():
    """liso e prateado, repartido no meio: a testa aparece, com a marca; as costas caem até o quadril"""
    sai = lambda p: np.array((p[0], p[1] - TC[1], max(-.12, (p[2] - 4.85) * .9)), F); L = []; rs = np.random.RandomState(11); a, b = np.linspace(0, np.pi, 40), np.linspace(0, 2 * np.pi, 64, endpoint=False); P = np.array([[TC + TR * (math.sin(i) * math.cos(j), math.sin(i) * math.sin(j), math.cos(i)) for j in b] for i in a]); fr = P[..., 1] < -.18; P[..., 2] = np.where(fr & (P[..., 2] < 5.46), 5.46 + (P[..., 2] - 5.46) * .02, P[..., 2]); P[..., 1] = np.where(P[..., 2] < 5.47, np.maximum(P[..., 1], -.42), P[..., 1]); v, f, at = pano(P, fecha=True); L.append((v, fora(v, f), {'comp': np.clip((5.9 - v[:, 2]) / 5, 0, 1)}))
    r = lambda z: np.interp(z, [1.6, 2.4, 3.2, 3.8, 4.4], [.98, .88, .74, .74, .88])
    for cam, (n, fo, fim, w) in enumerate(((16, .00, 1.72, .205), (13, .050, 2.10, .195), (8, .085, 2.70, .175))):      # cascata das costas
        for i in range(n):
            q = math.radians(np.interp(i, [0, n - 1], [-12, 192])) + rs.uniform(-.04, .04); d = np.array((math.cos(q), math.sin(q), 0)); la = abs(math.cos(q)); z1 = fim + .42 * la + rs.uniform(-.14, .14); on = .045 * math.sin(i * 2.1 + cam); x0 = .06 if math.cos(q) > 0 else -.06
            L.append(mecha([(x0 * .4, .05 + .28 * math.sin(q), TC[2] + (TR[2] + fo) * .985), na_touca(q, 24, fo), na_touca(q, 48, fo), na_touca(q, 74, fo), na_touca(q, 100, fo), TC * (1, 1, 0) + d * (r(4.0) + fo) + (0, .04, 4.0), TC * (1, 1, 0) + d * (r(3.0) + fo + on) + (0, .10, 3.0), TC * (1, 1, 0) + d * (r(z1) + fo + on * 1.5) + (0, .16, z1)], [.05, w * .72, w * .95, w, w, w, w * .8, .008], .46, 9, 10, sai))
    for l in (-1, 1):      # as mechas que saem da risca do meio, passam ao lado do rosto e pousam no peito
        for gr, x1, z1, w, dz in ((-1.50, .66, 3.36, .135, .02), (-1.32, .82, 2.62, .160, .05), (-1.06, .96, 2.96, .160, .09), (-.74, 1.02, 3.16, .155, .10)):
            q = gr if l > 0 else math.pi - gr; L.append(mecha([(.03 * l, -.10 + dz, TC[2] + TR[2] + .02), na_touca(q - .10 * l, 26, .045), na_touca(q + .16 * l, 50, .055), na_touca(q + .34 * l, 72, .050), (l * (.80 + dz * .6), -.44 + dz * 1.6, 4.48), (l * (.76 + dz * .8), -.42 + dz * 1.4, 4.02), (l * (x1 * .92), -.50 + dz, 3.50), (l * x1 * .80, -.60 + dz * .8, z1)], [.045, w * .8, w, w, w * .95, w * .85, w * .62, .008], .52, 9, 10, sai))
        q = -1.62 if l > 0 else math.pi + 1.62; L.append(mecha([(.02 * l, -.22, TC[2] + TR[2] * .99), na_touca(q + .22 * l, 34, .06), (l * .34, -.74, 5.22), (l * .60, -.70, 4.86), (l * .705, -.58, 4.42), (l * .66, -.60, 4.06)], [.035, .085, .100, .095, .070, .006], .55, 10, 10, sai))      # franja repartida
    return junta(L)


# ------------------------------------------------------------ materiais
def m_malha(c0='#15111d', c1='#2b2340'):
    m = Material('malha'); n = m.barulho(6, 6, .6); v = m.no('TexVoronoi', {'Vector': m.no('NewGeometry').outputs['Position'], 'Scale': 15}, feature='DISTANCE_TO_EDGE').outputs['Distance']; x = m.mistura(m.faixa(n, .3, .7), cor(c0), cor(c1)); x = m.mistura(m.faixa(v, .0, .05, .7, 0), x, cor('#08060c')); x = m.mistura(m.faixa(m.quina(), .505, .57, 0, .5), x, cor('#574a78')); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': .50, 'Metallic': .25, 'Normal': m.relevo(m.faixa(v, 0, .07), .35, .012)}).outputs[0])


def m_saial(c0='#120e19', c1='#2a2239', barra='#4a2a86', forro=('#2a1050', '#5a2aa8'), acende=0.0):
    m = Material('saial'); t = m.atributo('comp'); n = m.barulho(4, 6, .6, .3); x = m.mistura(m.faixa(n, .3, .7), cor(c0), cor(c1)); x = m.mistura(m.faixa(m.quina(), .505, .56, 0, .6), x, cor('#5b4f7c')); x = m.mistura(m.faixa(t, .62, 1.02, 0, .85), x, cor(barra)); y = m.mistura(t, cor(forro[0]), cor(forro[1])); x = m.mistura(m.atributo('lado'), x, y); ent = {'Base Color': x, 'Roughness': .66, 'Sheen Weight': .45, 'Sheen Tint': cor('#a48fe0'), 'Normal': m.relevo(m.barulho(60, 5, .6), .2, .008)}
    if acende: ent.update({'Emission Color': cor('#9a50ff'), 'Emission Strength': m.conta('MULTIPLY', m.faixa(t, .70, 1.0), acende)})
    return m.liga(m.no('BsdfPrincipled', ent).outputs[0])


def m_fios(c0='#3b3758', c1='#8280a6', c2='#d3d0e8', fundo='#231f38', pontas=0.0, c_pontas='#8a3cff'):
    m = Material('cabelo'); p = m.no('NewGeometry').outputs['Position']; fio = m.no('VectorMath', {0: p, 1: (14, 14, 1.0)}, operation='MULTIPLY').outputs[0]; n = m.no('TexNoise', {'Scale': 1.0, 'Detail': 5, 'Roughness': .6, 'Vector': fio}).outputs[0]; c = m.mistura(m.faixa(n, .30, .70), cor(c0), cor(c1)); c = m.mistura(m.faixa(m.quina(), .505, .56, 0, .8), c, cor(c2)); c = m.mistura(m.faixa(m.quina(), .40, .49, .75, 0), c, cor(fundo)); ent = {'Base Color': c, 'Roughness': .30, 'Coat Weight': .25, 'Coat Roughness': .20, 'Normal': m.relevo(n, .30, .02)}
    if pontas: t = m.faixa(m.atributo('comp'), .55, 1.0); ent.update({'Base Color': m.mistura(m.conta('MULTIPLY', t, .7), c, cor(c_pontas)), 'Emission Color': cor(c_pontas), 'Emission Strength': m.conta('MULTIPLY', t, pontas)})
    return m.liga(m.no('BsdfPrincipled', ent).outputs[0])


def estudio_sera(g=0.0, alvo=(0, .2, 3)):
    r = math.radians(g); R = lambda x, y, z: (x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r), z)
    luz('AREA', R(-3.0, -7.4, 9.0), alvo, 1150, '#fff2ee', 4.0); luz('AREA', R(3.4, -8.0, 3.2), alvo, 420, '#ddd6ff', 5.0); luz('AREA', R(-5.6, 6.0, 5.0), alvo, 2600, '#a06cff', 1.8); luz('AREA', R(5.6, 6.0, 5.6), alvo, 2200, '#d8e2ff', 1.8)
    w = bpy.data.worlds.new('mundo'); bpy.context.scene.world = w; w.use_nodes = True; fu = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); fu.inputs[0].default_value = cor('#8f86b8'); fu.inputs[1].default_value = .42


def guarda(passo):
    f = '/tmp/seraphyne-corpo-%s.npz' % passo; aqui = os.path.dirname(os.path.abspath(__file__)); velho = max(os.path.getmtime(os.path.join(aqui, x)) for x in ('seraphyne.py', 'placas.py'))
    if not os.path.exists(f) or os.path.getmtime(f) < velho:
        d = {}
        for nome, (v, fa, at) in {'pele': corpo(float(passo)), 'cabelo': cabelo(), 'malha': malha_(float(passo)), 'armadura': armadura(), 'saial': saial()}.items(): d[nome + '|v'], d[nome + '|f'] = v, fa; d.update({nome + '|a|' + k: x for k, x in at.items()})
        np.savez(f + '.tmp.npz', **d); os.replace(f + '.tmp.npz', f)
    d = np.load(f); return {n: (d[n + '|v'], d[n + '|f'], {k.split('|')[2]: d[k] for k in d.files if k.startswith(n + '|a|')}) for n in dict.fromkeys(k.split('|')[0] for k in d.files)}


if __name__ == '__main__':
    ps = guarda(arg('passo', '0.030')); limpa(); objeto('pele', ps['pele'], m_rosto(FICHA, 1.0, .35)); objeto('cabelo', ps['cabelo'], m_fios()); objeto('malha', ps['malha'], m_malha()); objeto('armadura', ps['armadura'], m_metal('#0f0c15', '#262035', '#7a6fa0', '#c9cee2')); objeto('saial', ps['saial'], m_saial())
    g = float(arg('lado', '0')); a = arg('alvo', 'corpo'); c, h = ((0, 0, 4.75), 2.7) if a == 'rosto' else ((0, 0, 3.0), 6.7); estudio_sera(g, (0, .2, 3.4)); W = int(arg('w', '700')); fotografa(arg('saida', '/tmp/sera.png'), W, W, c, h, int(arg('am', '12')), g, float(arg('cima', '2')))
