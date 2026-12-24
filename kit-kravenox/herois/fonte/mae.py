# A Mãe em 3D. No livro: "uma mulher de cabelos longos, olhos cansados e um sorriso triste" (Livro II, cap. 11);
# presa milênios na árvore de cristal branco (Livro I, cap. 23) e nas correntes do Entre (Livro II, cap. 12);
# e quando os filhos precisam "a mãe pegou uma antiga lâmina" (Livro II, cap. 13). O cabelo lilás, o diadema de
# ouro, os olhos dourados e o vestido creme são os do RPG. A mão esquerda estendida é o "Venha" que ela diz a
# Kravenox (Livro I, cap. 13). É uma mulher adulta: vestido longo fechado até o pescoço, trança no ombro.
# 1 unidade = 100 pontos, pés em z=0. x = direita de quem olha, y = costas, z = para cima.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from materiais import *
from scipy import ndimage
from lyra import mecha, fora, imagem
from placas import *
from rosto import m_rosto

CAB, RCAB = np.array((0, -.02, 4.88)), np.array((.80, .78, .86))
TC, TR = np.array((0, .045, 4.95)), np.array((.915, .895, .945))
OMB, COT_D, PUL_D = (.57, .03, 3.32), (1.04, .08, 2.76), np.array((1.26, -.60, 3.00))
COT_E, PUL_E = (-.98, .04, 2.70), np.array((-1.14, -.72, 2.52))
PUNHO, FIO = np.array((1.30, -.80, 3.06)), np.array((.13, -.10, .99)); FIO = FIO / np.linalg.norm(FIO)      # onde ela segura e para onde a lâmina aponta
FICHA = dict(janela=(-.92, .92, 3.95, 5.75), olho=(.348, 4.650, .204, .104, .004), reto=2.5, iris=(.110, .142, -.010, ('#5c3408', '#d2951e', '#ffe898')), luz='#ffcf70', cilio=.95, sombra=('#a2707c', .34), nariz=4.440, dobra='#a8787a',
             sobrancelha=([(.140, 4.892), (.30, 4.918), (.47, 4.894), (.620, 4.826)], [.015, .023, .017, .002], '#6d5a8c'), boca=dict(linha=[(-.122, 4.286), (-.055, 4.262), (0, 4.257), (.055, 4.262), (.122, 4.286)], cor='#7a3440', labio=('#bd626e', .82)), faces=('#e6a096', .17))


def corpo(passo=.024):
    """o que é pele: cabeça, pescoço e mãos (a direita fechada no cabo, a esquerda aberta e estendida)"""
    V = Volume((-1.75, -1.55, 2.10), (1.75, 1.0, 5.90), passo); V.bola(CAB, RCAB, 0); V.bola((0, -.22, 4.46), (.460, .52, .43), .25); V.bola((0, -.44, 4.115), (.130, .19, .125), .20)
    for l in (-1, 1): V.bola((.33 * l, -.40, 4.545), (.225, .27, .175), .18); V.bola((.80 * l, .03, 4.66), (.07, .14, .19), .05)
    V.bola((0, -.800, 4.485), (.040, .058, .056), .06); V.cone((0, .03, 4.08), (0, .05, 3.52), .180, .21, .08)
    d, e = PUNHO, FIO; b = np.cross(e, (0, -1, 0)); b /= np.linalg.norm(b); f = np.cross(e, b); f *= np.sign(-f[1])      # b = lado, f = frente
    V.cone(PUL_D + (-.02, .10, -.06), d + f * -.06, .100, .115, .04); V.bola(d - f * .055, (.125, .115, .150), .05)
    for k in (-.105, -.035, .035, .105): V.tubo([d + e * k - b * .10 - f * .04, d + e * k - b * .125 + f * .055, d + e * k - b * .03 + f * .125, d + e * k + b * .070 + f * .095, d + e * k + b * .095 + f * .015], [.044, .046, .046, .042, .036], .02, 7)
    V.tubo([d + e * .13 + b * .06 - f * .06, d + e * .165 + b * .07 + f * .04, d + e * .135 + b * .00 + f * .115], [.050, .046, .040], .03, 6)
    p = PUL_E; x = lambda a, b_, c: p + (a, b_, c); V.cone(x(.01, .16, .02), x(-.01, -.10, .02), .095, .098, .03); V.bola(x(-.01, -.22, .025), (.118, .165, .062), .05)
    for a, a1, y1, z1 in ((-.095, -.135, -.52, -.005), (-.032, -.048, -.58, .000), (.034, .042, -.57, .000), (.096, .125, -.50, -.005)): V.tubo([x(a, -.32, .03), x((a + a1) / 2, (y1 - .32) / 2 - .01, .045), x(a1, y1, z1)], [.044, .040, .024], .02, 6)
    V.tubo([x(.09, -.14, .04), x(.20, -.24, .075), x(.235, -.33, .10)], [.046, .041, .026], .03, 6)
    v, f_, _ = V.malha(solta=.002); return v, fora(v, f_), {'cabeca': (v[:, 2] > 3.98).astype(F)}


def na_touca(q, graus, fora_=0.0):
    t = math.radians(graus); return TC + np.array((math.cos(q) * math.sin(t), math.sin(q) * math.sin(t), math.cos(t))) * (TR + fora_)


def gomo(c, e, n, a, b, comp):
    """um gomo da trança: gota achatada na direção e, com a frente em n"""
    c, e, n = (np.asarray(q, F) for q in (c, e, n)); e = e / np.linalg.norm(e); n = n - e * (n @ e); n /= np.linalg.norm(n); w = np.cross(e, n); i, j = np.linspace(0, np.pi, 11), np.linspace(0, 2 * np.pi, 12, endpoint=False); P = np.array([[c + e * a * -math.cos(q) + (w * math.cos(r) + n * math.sin(r) * .82) * b * math.sin(q) ** .8 for r in j] for q in i], F); v, f, at = pano(P, fecha=True); return v, fora(v, f), {'comp': np.full(len(v), comp, F)}


def cabelo():
    """lilás, ondulado, repartido no meio: as costas caem até a barra do vestido e uma trança grossa desce pelo ombro"""
    sai = lambda p: np.array((p[0], p[1] - TC[1], max(-.12, (p[2] - 4.85) * .9)), F); L = []; rs = np.random.RandomState(21); a, b = np.linspace(0, np.pi, 40), np.linspace(0, 2 * np.pi, 64, endpoint=False); P = np.array([[TC + TR * (math.sin(i) * math.cos(j), math.sin(i) * math.sin(j), math.cos(i)) for j in b] for i in a]); fr = P[..., 1] < -.18; P[..., 2] = np.where(fr & (P[..., 2] < 5.48), 5.48 + (P[..., 2] - 5.48) * .02, P[..., 2]); P[..., 1] = np.where(P[..., 2] < 5.49, np.maximum(P[..., 1], -.42), P[..., 1]); v, f, at = pano(P, fecha=True); L.append((v, fora(v, f), {'comp': np.clip((5.9 - v[:, 2]) / 5.6, 0, 1)}))
    r = lambda z: np.interp(z, [.3, 1.0, 1.8, 2.6, 3.3, 3.9, 4.5], [1.50, 1.32, 1.12, .94, .82, .80, .90])
    for cam, (n, fo, fim, w) in enumerate(((17, .00, .34, .225), (14, .06, .95, .220), (11, .11, 1.75, .20), (8, .15, 2.7, .18))):      # cascata ondulada, em quatro camadas
        for i in range(n):
            q = math.radians(np.interp(i, [0, n - 1], [-14, 194])) + rs.uniform(-.04, .04); d = np.array((math.cos(q), math.sin(q), 0)); la = abs(math.cos(q)); z1 = fim + .40 * la + rs.uniform(-.14, .14); t_ = np.array((-d[1], d[0], 0)); fa = i * 2.1 + cam * 1.3; on = lambda z: t_ * .085 * math.sin(z * 3.0 + fa) + d * .045 * math.sin(z * 3.0 + fa + 1.2); x0 = .05 if math.cos(q) > 0 else -.05; zs = [z for z in (4.0, 3.3, 2.6, 1.9, 1.2) if z > z1 + .35]
            L.append(mecha([(x0 * .4, .05 + .28 * math.sin(q), TC[2] + (TR[2] + fo) * .985), na_touca(q, 24, fo), na_touca(q, 48, fo), na_touca(q, 74, fo), na_touca(q, 100, fo)] + [TC * (1, 1, 0) + d * (r(z) + fo) + on(z) + (0, .03 + (4 - z) * .035, z) for z in zs] + [TC * (1, 1, 0) + d * (r(z1) + fo) + on(z1) * 1.4 + (0, .16, z1)], [.05, w * .72, w * .95, w, w] + [w * 1.02] * (len(zs) - 1) + [w * .84, .008], .50, 7, 10, sai))
    for l in (-1, 1):      # da risca do meio, passando pelas têmporas
        for gr, dz in ((-1.42, .03), (-1.12, .07), (-.78, .10)):
            q = gr if l > 0 else math.pi - gr; pts = [(.03 * l, -.10 + dz, TC[2] + TR[2] + .02), na_touca(q - .10 * l, 26, .045), na_touca(q + .18 * l, 50, .060), na_touca(q + .40 * l, 74, .055), (l * (.84 + dz * .3), -.30 + dz * 2.2, 4.46), (l * (.82 + dz * .5), -.18 + dz * 2.2, 4.10)]
            if l > 0: pts += [(l * (.80 + dz), -.36 + dz, 3.62), (l * (.70 + dz * 1.5), -.52 + dz * .8, 3.10), (l * (.62 + dz * 2), -.56 + dz * .8, 2.55 + dz * 5)]
            else: pts += [(l * .74, -.14 + dz, 3.92)]
            k = len(pts); L.append(mecha(pts, [.045, .13, .16, .165, .16, .145] + ([.13, .11, .008] if l > 0 else [.09]), .55, 9, 10, sai))
        q = -1.60 if l > 0 else math.pi + 1.60; L.append(mecha([(.02 * l, -.20, TC[2] + TR[2] * .99), na_touca(q + .26 * l, 34, .06), (l * .40, -.72, 5.22), (l * .655, -.62, 4.86), (l * .765, -.46, 4.44), (l * .74, -.38, 4.10)], [.035, .090, .105, .10, .080, .008], .55, 10, 10, sai))
    L.append(mecha([(0, -.50, 5.56), (0, -.18, 5.865), (0, .22, 5.895), (0, .62, 5.72), (0, .92, 5.28)], [.03, .055, .06, .055, .02], .6, 8, 8, sai))      # fecha a risca do meio
    c = curva([(-.80, -.02, 4.16), (-.80, -.28, 3.84), (-.66, -.50, 3.46), (-.52, -.60, 3.00), (-.50, -.62, 2.50), (-.56, -.74, 2.02)], 16); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]); n = 23
    for i in range(n):      # a trança
        t = (i + .4) / n; p = np.array([np.interp(t * s[-1], s, c[:, j]) for j in range(3)]); q = np.array([np.interp(min(1, t + .03) * s[-1], s, c[:, j]) for j in range(3)]); e = q - p; e /= np.linalg.norm(e); fr = np.array((-.45, -1, .1)); fr = fr - e * (fr @ e); fr /= np.linalg.norm(fr); w = np.cross(e, fr); k = 1 if i % 2 else -1; g = np.interp(t, [0, .15, .75, 1], [.90, 1.05, .92, .62]); L.append(gomo(p + w * k * .075 * g + fr * .02, e * .80 - w * k * .62, fr + w * k * .35, .185 * g, .098 * g, .45 + .4 * t))
    e = c[-1] - c[-4]; e /= np.linalg.norm(e)
    for k in range(5): a = 2 * math.pi * k / 5; o = np.array((math.cos(a), math.sin(a), 0)) * .055; L.append(mecha([c[-1] + o * .5, c[-1] + e * .16 + o * 1.5, c[-1] + e * .40 + o * .6], [.040, .058, .004], .8, 6, 7, sai)); L[-1][2]['comp'][:] = .92
    return junta(L)


ZS = np.array([3.84, 3.62, 3.42, 3.06, 2.62, 2.44, 2.06, 1.40, .72, .06]); RX = np.array([.235, .30, .60, .525, .405, .45, .615, .92, 1.22, 1.52]); RY = np.array([.225, .285, .40, .465, .345, .385, .545, .88, 1.20, 1.52])
rvx, rvy = (lambda z: np.interp(-np.asarray(z), -ZS, RX)), (lambda z: np.interp(-np.asarray(z), -ZS, RY))      # raio do vestido na altura z


def grade_vestido(n=170, m=260):
    """os pontos do vestido: linhas da gola à barra, colunas em volta; a cauda se estende um pouco atrás"""
    z = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, 10), ZS); a = np.linspace(0, 2 * np.pi, m, endpoint=False); X, Y = (ndimage.gaussian_filter1d(f(z), 3, mode='nearest') for f in (rvx, rvy)); P = np.zeros((n, m, 3), F); dobra = np.sin(a * 12 + .6 * np.sin(a * 3)) * .6 + np.sin(a * 19 + 1.3) * .3 + np.sin(a * 5 + .7) * .30
    for i in range(n): k = np.interp(z[i], [.06, 1.4, 2.2, 2.5, 2.8, 3.2], [.110, .080, .030, .010, .012, .003]); s = 1 + k * dobra; cd = np.interp(z[i], [.06, 1.3], [1, 0]) ** 1.6 * np.clip(np.sin(a), 0, 1) * .42; P[i] = np.stack([np.cos(a) * X[i] * s, np.sin(a) * Y[i] * s + .03 + cd, np.maximum(z[i] + np.interp(z[i], [.06, .5], [1, 0]) * .03 * np.sin(a * 12 + 1), .03)], 1)
    return P, z, a


def vestido():
    P, z, a = grade_vestido(); miolo = np.array([[(p[0] * q, p[1] * q, p[2] + .10 + .3 * (1 - q)) for p in P[-1]] for q in (.96, .6, .05)], F); v, f, at = pano(np.concatenate([P, miolo]), fecha=True); return v, fora(v, f), {'comp': np.clip((3.84 - v[:, 2]) / 3.78, 0, 1)}


def camada(z0, z1, g0, g1, folga, cauda=0.0, grossa=.035):
    """outra camada de pano por cima do vestido, entre duas alturas e dois ângulos (graus; -90 é a frente). Devolve o pano e a grade"""
    P, z, a = grade_vestido(); li = np.nonzero((z <= z0) & (z >= z1))[0]; g = np.radians(np.linspace(g0, g1, 160)); co = (g % (2 * np.pi)) / (2 * np.pi) * len(a); i0 = np.floor(co).astype(int) % len(a); fr = (co - np.floor(co))[None, :, None]; Q = P[li][:, i0] * (1 - fr) + P[li][:, (i0 + 1) % len(a)] * fr; k = np.linspace(0, 1, len(li))[:, None]; s = 1 + (folga * (.55 + .45 * k)) / np.maximum(np.hypot(Q[..., 0], Q[..., 1]), .2); Q[..., :2] *= s[..., None]
    if cauda: at_ = np.clip(Q[..., 1] / 1.3, 0, 1) * k ** 2; Q[..., 1] += cauda * at_; Q[..., 2] = np.maximum(Q[..., 2] - .10 * at_, .045)
    D = Q.copy(); D[..., :2] *= (1 - grossa / np.maximum(np.hypot(Q[..., 0], Q[..., 1]), .2))[..., None]; v, f, at = pano(np.concatenate([Q, D[::-1]])); t = np.broadcast_to(k, Q.shape[:2]); return (v, f, {'comp': np.concatenate([t, t[::-1]]).ravel().astype(F)}), Q


def manga(ombro, cot, pulso, raios, queda):
    """manga justa em cima e aberta no punho, com a boca pendendo"""
    c = curva([ombro, (np.array(ombro) + cot) / 2 + (0, .02, .04), cot, (np.array(cot) + pulso) / 2, pulso], 10); n, m = len(c), 40; t = np.linspace(0, 1, n); r = np.interp(t, np.linspace(0, 1, len(raios)), raios); tg = np.gradient(c, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); g = np.linspace(0, 2 * np.pi, m, endpoint=False); P = np.zeros((n + 3, m, 3), F); u = np.cross(tg[0], (0, 1, 0)); u /= np.linalg.norm(u)
    for i in range(n): u = u - tg[i] * (u @ tg[i]); u /= np.linalg.norm(u); w = np.cross(tg[i], u); p = c[i] + (np.cos(g)[:, None] * u + np.sin(g)[:, None] * w) * (r[i] * (1 + .03 * np.sin(g * 6 + i * .2)))[:, None]; k = np.clip((t[i] - .52) / .48, 0, 1) ** 1.7; cai = np.clip((c[i][2] - p[:, 2]) / r[i], 0, 1); p[:, 2] -= cai * queda * k; P[i] = p
    for j, q in enumerate((.94, .72, .30)): P[n + j] = P[n - 1] * q + c[-1] * (1 - q) - tg[-1] * (.02 + .16 * (1 - q))
    v, f, at = pano(P, fecha=True); return v, fora(v, f), {'comp': np.repeat(np.clip(np.arange(n + 3) / (n - 1), 0, 1), m) * .55}


R_D, R_E = [.235, .200, .185, .215, .30], [.235, .200, .190, .255, .40]
MANGAS = {'d': (OMB, COT_D, PUL_D + (-.02, .10, -.05)), 'e': ((-OMB[0], OMB[1], OMB[2]), COT_E, PUL_E + (.01, .16, .01))}


def sapatos():
    L = []
    for l in (-1, 1): a, b = np.linspace(0, np.pi, 16), np.linspace(0, 2 * np.pi, 24, endpoint=False); P = np.array([[(.28 * l + .145 * math.sin(i) * math.cos(j), -1.36 + .34 * math.sin(i) * math.sin(j), max(.005, .09 + .10 * math.cos(i))) for j in b] for i in a]); v, f, at = pano(P, fecha=True); L.append((v, fora(v, f), at))
    return junta(L)


# ------------------------------------------------------------ materiais
def m_creme(c0='#dccfb6', c1='#f8f0de', claro='#ffffff', barra='#c4ad86', fundo='#85718a', acende=0.0, luz_='#ffb090'):
    """o pano creme do vestido"""
    m = Material('tecido'); n = m.barulho(3.5, 6, .6, .3); c = m.mistura(m.faixa(n, .3, .7), cor(c0), cor(c1)); t = m.atributo('comp'); c = m.mistura(m.faixa(m.conta('ADD', t, m.conta('MULTIPLY', m.barulho(6, 5, .6), .16)), .78, 1.12, 0, .8), c, cor(barra)); c = m.mistura(m.faixa(m.quina(), .505, .57, 0, .5), c, cor(claro)); c = m.mistura(m.faixa(m.quina(), .40, .49, .6, 0), c, cor(fundo)); ent = {'Base Color': c, 'Roughness': .76, 'Sheen Weight': .35, 'Normal': m.relevo(m.barulho(60, 5, .6), .22, .008)}
    if acende: ent.update({'Emission Color': cor(luz_), 'Emission Strength': m.conta('MULTIPLY', m.faixa(t, .76, 1.02), acende)})
    return m.liga(m.no('BsdfPrincipled', ent).outputs[0])


def m_lilas(pontas=0.0, c0='#6d5a9a', c1='#a892d0', c2='#dccff2', fundo='#4a3c70', c_pontas='#ffb89a'):
    """cabelo lilás; pontas = a luz da manhã subindo pelas ondas"""
    m = Material('cabelo'); p = m.no('NewGeometry').outputs['Position']; fio = m.no('VectorMath', {0: p, 1: (13, 13, 1.4)}, operation='MULTIPLY').outputs[0]; n = m.no('TexNoise', {'Scale': 1.0, 'Detail': 5, 'Roughness': .6, 'Vector': fio}).outputs[0]; c = m.mistura(m.faixa(n, .30, .70), cor(c0), cor(c1)); c = m.mistura(m.faixa(m.quina(), .505, .56, 0, .75), c, cor(c2)); c = m.mistura(m.faixa(m.quina(), .40, .49, .75, 0), c, cor(fundo)); ent = {'Base Color': c, 'Roughness': .40, 'Coat Weight': .12, 'Coat Roughness': .25, 'Normal': m.relevo(n, .28, .02)}
    if pontas: t = m.faixa(m.atributo('comp'), .55, 1.0); ent.update({'Base Color': m.mistura(m.conta('MULTIPLY', t, .6), c, cor('#ffd9c8')), 'Emission Color': cor(c_pontas), 'Emission Strength': m.conta('MULTIPLY', m.conta('POWER', t, 1.5), pontas)})
    return m.liga(m.no('BsdfPrincipled', ent).outputs[0])


def estudio_mae(g=0.0, alvo=(0, .2, 3)):
    r = math.radians(g); R = lambda x, y, z: (x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r), z)
    luz('AREA', R(-3.0, -7.4, 9.0), alvo, 980, '#fff2e6', 4.0); luz('AREA', R(3.4, -8.0, 3.2), alvo, 300, '#efe4ff', 5.0); luz('AREA', R(-5.6, 6.0, 5.0), alvo, 2300, '#c49cff', 1.8); luz('AREA', R(5.6, 6.0, 5.6), alvo, 2300, '#ffc0a0', 1.8)
    w = bpy.data.worlds.new('mundo'); bpy.context.scene.world = w; w.use_nodes = True; fu = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); fu.inputs[0].default_value = cor('#a898b4'); fu.inputs[1].default_value = .32


def guarda(passo):
    f = '/tmp/mae-corpo-%s.npz' % passo
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(os.path.abspath(__file__)):
        d = {}; T = {'pele': corpo(float(passo)), 'cabelo': cabelo(), 'sapatos': sapatos(), 'tecido': junta([vestido(), manga(*MANGAS['d'], R_D, .34), manga(*MANGAS['e'], R_E, .70)])}
        for nome, (v, fa, at) in T.items(): d[nome + '|v'], d[nome + '|f'] = v, fa; d.update({nome + '|a|' + k: x for k, x in at.items()})
        np.savez(f + '.tmp.npz', **d); os.replace(f + '.tmp.npz', f)
    d = np.load(f); return {n: (d[n + '|v'], d[n + '|f'], {k.split('|')[2]: d[k] for k in d.files if k.startswith(n + '|a|')}) for n in dict.fromkeys(k.split('|')[0] for k in d.files)}


if __name__ == '__main__':
    ps = guarda(arg('passo', '0.030')); limpa(); objeto('pele', ps['pele'], m_rosto(FICHA, 1.0, .20, ('#eccab2', '#f9dfcc'), '#b4766a')); objeto('cabelo', ps['cabelo'], m_lilas()); objeto('tecido', ps['tecido'], m_creme()); objeto('sapatos', ps['sapatos'], m_creme('#8a7450', '#b89c70'))
    g = float(arg('lado', '0')); a = arg('alvo', 'corpo'); c, h = ((0, 0, 4.75), 2.7) if a == 'rosto' else ((0, 0, 3.0), 6.7); estudio_mae(g, (0, .2, 3.4)); W = int(arg('w', '700')); fotografa(arg('saida', '/tmp/mae.png'), W, W, c, h, int(arg('am', '12')), g, float(arg('cima', '2')))
