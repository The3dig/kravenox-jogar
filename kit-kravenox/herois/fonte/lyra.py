# A Lyra em 3D, pelo que o livro diz (cap. 10): "Uma menina. Parecia ter pouco mais de dez anos.
# Vestia um tecido branco antigo, quase coberto por raízes negras. Seus cabelos eram longos e
# prateados." Os olhos dourados, o cinto, o diadema e o cristal azul são os do herói do RPG. Ela ergue o
# cristal "como quem segura uma lanterna". É uma criança: vestido longo, mangas largas, nada justo.
# 1 unidade = 100 pontos, 6 de altura, pés em z=0. x = direita de quem olha, y = costas, z = para cima.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from materiais import *

CAB, RCAB = np.array((0, -.04, 4.56)), np.array((.97, .93, .98))
PULSO_D, PULSO_E = np.array((1.26, -.80, 2.72)), np.array((-1.24, -.26, 1.98))      # a direita ergue o cristal
CRISTAL = np.array((1.33, -1.05, 3.42))


def pele_em(V, x, z, atras=False):
    i, k = int(round((x - V.lo[0]) / V.h)), int(round((z - V.lo[2]) / V.h)); d = V.D[i, :, k]; j = np.nonzero(d < 0)[0]
    return V.eixos[1][(j[-1] if atras else j[0])] if len(j) else 0.0


def fora(v, f):
    c = np.asarray(v, np.float64); c = c - c.mean(0); q = c[np.asarray(f)]; return np.asarray(f)[:, ::-1] if np.einsum('ij,ij->i', q[:, 0], np.cross(q[:, 1], q[:, 2])).sum() < 0 else np.asarray(f)


def mecha(pts, larg, grossa, n=10, m=10, vira=None):
    """mecha de cabelo: fita grossa com uma aresta suave, larga no meio e fina na ponta. vira = para onde olha a face de fora"""
    c = curva(pts, n); k = len(c); t = np.linspace(0, 1, k); L = np.interp(t, np.linspace(0, 1, len(larg)), larg); tg = np.gradient(c, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True) + 1e-9; g = np.linspace(0, 2 * np.pi, m, endpoint=False); vs = []
    for i in range(k):
        o = vira(c[i]) if vira else np.array((0, -1, 0), F); o = o - tg[i] * (o @ tg[i]); o /= np.linalg.norm(o) + 1e-9; u = np.cross(tg[i], o); e = np.where(np.sin(g) > 0, 1.0, .45); vs.append(c[i] + (np.cos(g) * L[i])[:, None] * u + (np.sin(g) * L[i] * grossa * e * (1 - .35 * np.abs(np.cos(g)) ** 3))[:, None] * o)
    f = [x for i in range(k - 1) for j in range(m) for x in ((i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m), (i * m + j, (i + 1) * m + (j + 1) % m, (i + 1) * m + j))]; q = k * m; vs = np.concatenate(vs + [c[:1], c[-1:]]); f += [(q, (j + 1) % m, j) for j in range(m)] + [(q + 1, q - m + j, q - m + (j + 1) % m) for j in range(m)]; f = fora(vs, np.array(f)); return vs, f, {'comp': np.concatenate([np.repeat(t, m), [0, 1]])}


TC, TR = np.array((0, .05, 4.64)), np.array((1.10, 1.05, 1.08))      # a touca do cabelo: as mechas nascem coladas nela


def na_touca(q, graus, fora_=0.0):
    """ponto da touca: q = direção em volta (radianos, 90 graus = nuca), graus = quanto desce do alto"""
    t = math.radians(graus); return TC + np.array((math.cos(q) * math.sin(t), math.sin(q) * math.sin(t), math.cos(t))) * (TR + fora_)


def cabelo():
    """longo e prateado: a touca, a franja que abre para os lados, as mechas do rosto e a cascata das costas"""
    sai = lambda p: np.array((p[0], p[1] - TC[1], max(-.15, (p[2] - 4.55) * .9)), F); L = []; rs = np.random.RandomState(7)
    a, b = np.linspace(0, np.pi, 40), np.linspace(0, 2 * np.pi, 64, endpoint=False); P = np.array([[TC + TR * (math.sin(i) * math.cos(j), math.sin(i) * math.sin(j), math.cos(i)) for j in b] for i in a]); frente = P[..., 1] < -.25; P[..., 2] = np.where(frente & (P[..., 2] < 5.10), 5.10 + (P[..., 2] - 5.10) * .02, P[..., 2]); P[..., 1] = np.where(P[..., 2] < 5.12, np.maximum(P[..., 1], -.55), P[..., 1]); v, f, at = pano(P, fecha=True); L.append((v, fora(v, f), {'comp': np.clip((5.7 - v[:, 2]) / 5, 0, 1)}))
    for cam, (n, fo, fim, w) in enumerate(((17, .00, .92, .235), (14, .055, 1.36, .23), (9, .09, 2.10, .20))):      # cascata das costas, em três camadas, até os joelhos
        for i in range(n):
            q = math.radians(np.interp(i, [0, n - 1], [-22, 202])) + rs.uniform(-.05, .05); d = np.array((math.cos(q), math.sin(q), 0)); la = abs(math.cos(q)); z1 = fim + .55 * la + rs.uniform(-.16, .16); on = .07 * math.sin(i * 2.1 + cam); r = lambda z: np.interp(z, [.8, 1.6, 2.6, 3.4, 4.2], [1.34, 1.20, 1.00, .92, 1.06]) + fo
            L.append(mecha([na_touca(q + .75, 1.5, fo), na_touca(q + .42, 15, fo + .012), na_touca(q + .06, 38, fo), na_touca(q, 70, fo), na_touca(q, 98, fo), TC * (1, 1, 0) + d * r(3.5) + (0, .04, 3.5), TC * (1, 1, 0) + d * (r(2.5) + on) + (0, .10, 2.5 if z1 < 2 else z1 + .5), TC * (1, 1, 0) + d * (r(z1) + on * 1.5) + (0, .16, z1)], [.045, w * .62, w * .88, w, w * 1.05, w, w * .85, .010], .50, 9, 10, sai))
    for l in (-1, 1):      # mechas da frente: caem ao lado do rosto e por cima dos ombros
        for q0, z1, w, dx in ((-.42, 1.72, .185, .02), (-.62, 2.26, .165, -.05), (-.22, 2.75, .15, .10)): q = q0 if l > 0 else math.pi - q0; L.append(mecha([na_touca(q, 2, .03), na_touca(q, 18, .045), na_touca(q, 42, .05), na_touca(q, 74, .06), na_touca(q, 100, .03), (l * (.98 + dx), -.42 + q0 * .35, 3.70), (l * (.88 + dx), -.56 + q0 * .35, 3.05), (l * (.80 + dx * 1.6), -.60 + q0 * .4, (3.05 + z1) / 2), (l * (.74 + dx * 1.6), -.62 + q0 * .4, z1)], [.045, w * .62, w, w * 1.1, w * 1.1, w * 1.15, w, w * .8, .010], .58, 9, 10, sai))
    for l in (-1, 1):      # franja: sai do meio e se abre, a de fora emoldura o olho
        for q0, gr, x1, z1, w, k in ((-1.50, 62, .17, 4.80, .150, .02), (-1.36, 60, .43, 4.70, .165, .05), (-1.16, 60, .70, 4.52, .160, .03), (-.96, 62, .88, 4.18, .135, .06)): q = q0 if l > 0 else math.pi - q0; y1 = CAB[1] - RCAB[1] * math.sqrt(max(.04, 1 - (x1 / 1.02) ** 2 - ((z1 - CAB[2]) / 1.05) ** 2)) - .055; m0 = na_touca(q, gr, .05); L.append(mecha([na_touca(q - .1 * l, 2, .03), na_touca(q - .05 * l, 16, .04 + k * .5), na_touca(q, 34, .05 + k), m0, (np.array((l * x1 * 1.04, y1 - .03, z1 + .22)) + m0 * .25) / 1.25, (l * x1 * (.97 if k > .04 else 1.05), y1, z1)], [.045, w * .66, w, w * 1.12, w * .85, .008], .50, 9, 10, sai))
    return junta(L)


ZS = np.array([3.44, 3.32, 3.12, 2.80, 2.34, 2.22, 1.90, 1.30, .70, .10]); RX = np.array([.30, .40, .70, .70, .555, .56, .80, 1.12, 1.34, 1.50]); RY = np.array([.28, .36, .50, .55, .475, .48, .70, .98, 1.20, 1.36])
rvx, rvy = (lambda z: np.interp(-np.asarray(z), -ZS, RX)), (lambda z: np.interp(-np.asarray(z), -ZS, RY))      # raio do vestido na altura z


def grade_vestido(n=150, m=240):
    """os pontos do vestido: linhas da gola à barra, colunas em volta"""
    z = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, 10), ZS); a = np.linspace(0, 2 * np.pi, m, endpoint=False); X, Y = (ndimage.gaussian_filter1d(f(z), 3, mode='nearest') for f in (rvx, rvy)); P = np.zeros((n, m, 3), F); dobra = np.sin(a * 11 + .6 * np.sin(a * 3)) * .6 + np.sin(a * 17 + 1.3) * .3 + np.sin(a * 5 + .7) * .35
    for i in range(n): k = np.interp(z[i], [.1, 1.4, 2.15, 2.3, 2.6, 3.1], [.120, .095, .030, .016, .020, .004]); s = 1 + k * dobra; barra = np.interp(z[i], [.1, .6], [1, 0]) * (.05 * np.sin(a * 9 + 1) + .04 * np.sin(a * 23)); P[i] = np.stack([np.cos(a) * X[i] * s, np.sin(a) * Y[i] * s + .03, z[i] + barra], 1)
    return P, z, a


def vestido():
    """o tecido branco antigo: da gola ao chão, largo, com dobras e a barra gasta"""
    P, z, a = grade_vestido(); miolo = np.array([[(p[0] * q, p[1] * q, p[2] + .10 + .3 * (1 - q)) for p in P[-1]] for q in (.96, .6, .05)], F); v, f, at = pano(np.concatenate([P, miolo]), fecha=True); return v, fora(v, f), {'comp': np.clip((3.44 - v[:, 2]) / 3.3, 0, 1)}


def camada(z0, z1, g0, g1, folga, cauda=0.0, grossa=.035):
    """outra camada de pano por cima do vestido, entre duas alturas e dois ângulos (graus; -90 é a frente). Devolve o pano e as duas bordas"""
    P, z, a = grade_vestido(); li = np.nonzero((z <= z0) & (z >= z1))[0]; g = np.radians(np.linspace(g0, g1, 150)); co = (g % (2 * np.pi)) / (2 * np.pi) * len(a); i0 = np.floor(co).astype(int) % len(a); fr = (co - np.floor(co))[None, :, None]; Q = P[li][:, i0] * (1 - fr) + P[li][:, (i0 + 1) % len(a)] * fr; k = np.linspace(0, 1, len(li))[:, None]; s = 1 + (folga * (.55 + .45 * k)) / np.maximum(np.hypot(Q[..., 0], Q[..., 1]), .2); Q[..., :2] *= s[..., None]
    if cauda: at_ = np.clip(Q[..., 1] / 1.2, 0, 1) * k ** 2; Q[..., 1] += cauda * at_; Q[..., 2] = np.maximum(Q[..., 2] - .10 * at_, .045)
    D = Q.copy(); D[..., :2] *= (1 - grossa / np.maximum(np.hypot(Q[..., 0], Q[..., 1]), .2))[..., None]; v, f, at = pano(np.concatenate([Q, D[::-1]])); return (v, f, {'comp': np.clip((3.44 - v[:, 2]) / 3.3, 0, 1)}), Q


def manga(ombro, cot, pulso, queda):
    """manga larga: abre no punho e a boca pende para o chão"""
    c = curva([ombro, (np.array(ombro) + cot) / 2 + (0, .02, .06), cot, (np.array(cot) + pulso) / 2, pulso], 10); n, m = len(c), 40; t = np.linspace(0, 1, n); r = np.interp(t, [0, .25, .5, .75, 1], [.30, .275, .265, .33, .43]); tg = np.gradient(c, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); g = np.linspace(0, 2 * np.pi, m, endpoint=False); P = np.zeros((n + 3, m, 3), F); u = np.cross(tg[0], (0, 1, 0)); u /= np.linalg.norm(u)
    for i in range(n): u = u - tg[i] * (u @ tg[i]); u /= np.linalg.norm(u); w = np.cross(tg[i], u); p = c[i] + (np.cos(g)[:, None] * u + np.sin(g)[:, None] * w) * (r[i] * (1 + .035 * np.sin(g * 6 + i * .2)))[:, None]; k = np.clip((t[i] - .45) / .55, 0, 1) ** 1.6; cai = np.clip((c[i][2] - p[:, 2]) / r[i], 0, 1); p[:, 2] -= cai * queda * k; P[i] = p
    for j, q in enumerate((.94, .72, .30)): P[n + j] = P[n - 1] * q + c[-1] * (1 - q) - tg[-1] * (.02 + .16 * (1 - q))
    v, f, at = pano(P, fecha=True); return v, fora(v, f), {'comp': np.repeat(np.clip(np.arange(n + 3) / (n - 1), 0, 1), m)}


def corpo(passo=.024):
    """o que é pele: cabeça, pescoço, mãos e pés"""
    V = Volume((-1.75, -1.35, -.05), (1.75, 1.15, 5.75), passo); V.bola(CAB, RCAB, 0); V.bola((0, -.20, 4.02), (.62, .65, .46), .30); V.bola((0, -.38, 3.70), (.25, .32, .19), .24)
    for l in (-1, 1): V.bola((.45 * l, -.46, 4.08), (.32, .35, .28), .22); V.bola((.99 * l, .02, 4.38), (.10, .17, .22), .05)      # bochechas e orelhas
    V.bola((0, -.985, 4.21), (.055, .06, .045), .05); V.cone((0, .02, 3.75), (0, .03, 3.15), .25, .28, .08)
    d = PULSO_D; V.cone(d + (-.04, .10, -.02), d + (.02, -.12, .04), .13, .13, .03); V.bola(d + (.03, -.22, .06), (.17, .19, .085), .05)      # palma para cima, debaixo do cristal
    for x, y, z in ((-.10, -.42, .17), (.01, -.46, .19), (.12, -.43, .17), (.21, -.34, .15)): V.tubo([d + (x * .8 + .03, -.30, .07), d + (x + .03, y + .03, .08), d + (x + .03, y, z)], [.060, .055, .035], .02, 5)
    V.tubo([d + (-.12, -.18, .07), d + (-.21, -.26, .11), d + (-.23, -.30, .20)], [.062, .055, .035], .03, 5)
    e = PULSO_E; V.cone(e + (.02, .06, .14), e + (0, -.02, -.04), .13, .125, .03); V.bola(e + (-.02, -.06, -.18), (.10, .15, .17), .05)
    for y, z in ((-.17, -.42), (-.09, -.46), (-.01, -.45), (.06, -.40)): V.tubo([e + (-.02, y * .8, -.26), e + (-.03, y, z * .85), e + (.01, y - .02, z)], [.060, .054, .034], .02, 5)
    V.tubo([e + (.03, -.16, -.14), e + (.06, -.25, -.24), e + (.06, -.27, -.33)], [.060, .052, .034], .03, 5)
    V.D = np.maximum(V.D, -V.eixos[2][None, None, :] * np.ones_like(V.D)).astype(F); v, f, _ = V.malha(solta=.002); return v, fora(v, f), {'cabeca': (v[:, 2] > 3.5).astype(F)}


# ------------------------------------------------------------ o rosto, pintado como em boneco de vinil
RX0, RX1, RZ0, RZ1 = -1.05, 1.05, 3.45, 5.25


def pinta_rosto(iris=('#6e3a06', '#d98a12', '#ffdc62')):
    """olhos dourados, cílios, sobrancelhas, boca e faces: imagem (cor + transparência) e o brilho da íris"""
    from PIL import Image as Im, ImageDraw, ImageFilter
    px = 1500; w, h = int((RX1 - RX0) * px), int((RZ1 - RZ0) * px); P = lambda x, z: ((x - RX0) * px, (RZ1 - z) * px); hx = lambda c: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)); cor_ = np.zeros((h, w, 3), F); alfa = np.zeros((h, w), F); luz_ = np.zeros((h, w), F)
    def masc(pts, borra=0): m = Im.new('L', (w, h), 0); ImageDraw.Draw(m).polygon([P(*p) for p in pts], fill=255); m = m.filter(ImageFilter.GaussianBlur(1.2 + borra * px)); return np.asarray(m).astype(F) / 255
    def poe(m, c):
        nonlocal cor_, alfa
        c = np.array(hx(c), F) / 255 if isinstance(c, str) else c; a = m + alfa * (1 - m); cor_ = np.where(a[..., None] > 1e-4, (c * m[..., None] + cor_ * (alfa * (1 - m))[..., None]) / np.maximum(a, 1e-4)[..., None], cor_); alfa = a
    el = lambda cx, cz, rx, rz, n=60, g=0.0: [(cx + rx * math.cos(t) * math.cos(g) - rz * math.sin(t) * math.sin(g), cz + rx * math.cos(t) * math.sin(g) + rz * math.sin(t) * math.cos(g)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]; s = np.linspace(-1, 1, 50); yy = RZ1 - (np.arange(h) + .5) / px
    def risco(c, e): c = np.array(c); d = np.gradient(c, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); n = np.stack([-d[:, 1], d[:, 0]], 1) * np.interp(np.linspace(0, 1, len(c)), np.linspace(0, 1, len(e)), e)[:, None]; return list(map(tuple, c + n)) + list(map(tuple, (c - n)[::-1]))
    for l in (-1, 1):
        poe(masc(el(.62 * l, 4.03, .17, .095), .035) * .24, '#ee8f86')                                     # faces coradas
        cx, cz = .430 * l, 4.335; cima = [(cx + .232 * q * l, cz + .205 * (1 - abs(q) ** 3.0) + .062 * q) for q in s]; baixo = [(cx + .222 * q * l, cz - .188 * (1 - abs(q) ** 2.8) + .054 * q) for q in s]; olho = masc(cima + baixo[::-1]); poe(olho, '#fdfaf6'); poe(olho * masc([(x, z + .02) for x, z in cima] + [(x, z - .075) for x, z in cima][::-1], .02) * .55, '#8d8fae')      # sombra da pálpebra
        ix, iz = cx - .012 * l, cz - .002; iris_ = masc(el(ix, iz, .155, .200)) * olho; g = np.clip((iz + .200 - yy) / .400, 0, 1)[:, None]; a, b, c = (np.array(hx(q), F) / 255 for q in iris); poe(iris_, (a * (1 - g / .5) + b * g / .5 if False else np.where(g < .55, a + (b - a) * g / .55, b + (c - b) * (g - .55) / .45))[:, None, :] * np.ones((1, w, 1), F)); luz_ = np.maximum(luz_, iris_ * g)
        aro = masc(el(ix, iz, .155, .200)) - masc(el(ix, iz, .133, .178)); poe(np.clip(aro, 0, 1) * olho * .75, '#4a2404'); poe(masc(el(ix, iz + .010, .060, .094)) * olho, '#1e0d03'); poe(masc(el(ix - .052, iz + .096, .052, .059)) * olho, '#ffffff'); poe(masc(el(ix + .056, iz - .092, .025, .030)) * olho, '#fff6d8'); luz_ *= 1 - masc(el(ix, iz + .010, .060, .094))
        poe(masc(risco([(x, z + .012) for x, z in cima], [.010, .027, .040, .042, .016])), '#201c30'); f = cima[-1]
        for dx, dz, k in ((.085, .044, .018),): poe(masc(risco([(f[0] - .03 * l, f[1] + .012), (f[0] + dx * .5 * l, f[1] + dz * .35), (f[0] + dx * l, f[1] + dz)], [k, k * .7, .001])), '#3d3850')
        poe(masc(risco(baixo[18:47], [.001, .008, .010, .001])) * .9, '#4d4258'); poe(masc(risco([(x, z + .068) for x, z in cima[8:44]], [.001, .007, .007, .001])) * .55, '#b98c80')
        poe(masc(risco([(cx - .205 * l, 4.665), (cx - .02 * l, 4.735), (cx + .21 * l, 4.760)], [.016, .022, .004])), '#666f92')      # sobrancelha
    poe(masc(el(0, 4.155, .040, .016), .010) * .5, '#d98d7c'); poe(masc(risco([(-.095, 3.900), (-.05, 3.893), (0, 3.891), (.05, 3.893), (.095, 3.900)], [.003, .010, .012, .010, .003])), '#a2434c'); poe(masc(el(0, 3.835, .060, .012), .010) * .35, '#d9857c')
    return np.dstack([cor_, alfa]), luz_


def imagem(nome, a, cor_=True):
    im = bpy.data.images.new(nome, a.shape[1], a.shape[0], alpha=True); im.colorspace_settings.name = 'sRGB' if cor_ else 'Non-Color'; im.alpha_mode = 'CHANNEL_PACKED'; im.pixels.foreach_set(np.ascontiguousarray(a[::-1], F).ravel()); im.update(); im.pack(); return im


_rosto = {}
def m_pele(e=1.0, brilho=0.0, iris=('#6e3a06', '#d98a12', '#ffdc62')):
    """pele clara com o rosto pintado, projetado de frente"""
    a, lz = pinta_rosto(iris); m = Material('pele'); n = m.barulho(5, 4, .5); c = m.mistura(m.faixa(n, .3, .7), cor('#f3cdb2'), cor('#fbdcc6')); s = m.no('SeparateXYZ', {'Vector': m.no('NewGeometry').outputs['Position']}).outputs; vx = m.no('CombineXYZ', {'X': m.faixa(s[0], RX0 * e, RX1 * e), 'Y': m.faixa(s[2], RZ0 * e, RZ1 * e)}).outputs[0]; t = m.no('TexImage', {'Vector': vx}, extension='CLIP'); t.image = imagem('rosto', a); frente = m.conta('MULTIPLY', m.faixa(s[1], -.30 * e, -.36 * e), m.atributo('cabeca')); c = m.mistura(m.conta('MULTIPLY', t.outputs['Alpha'], frente), c, t.outputs['Color']); c = m.mistura(m.faixa(m.quina(), .42, .49, .35, 0), c, cor('#c07a66'))
    ent = {'Base Color': c, 'Roughness': .48, 'Subsurface Weight': .16, 'Subsurface Radius': (.9, .35, .22), 'Subsurface Scale': .10}
    if brilho: l = m.no('TexImage', {'Vector': vx}, extension='CLIP'); l.image = imagem('iris', np.dstack([lz] * 3 + [np.ones_like(lz)]), False); ent.update({'Emission Color': cor('#ffc23a'), 'Emission Strength': m.conta('MULTIPLY', m.conta('MULTIPLY', l.outputs['Color'], frente), brilho)})
    return m.liga(m.no('BsdfPrincipled', ent).outputs[0])


def m_cabelo(c0='#4f5b82', c1='#99a7c8', c2='#e2e9f7'):
    m = Material('cabelo'); p = m.no('NewGeometry').outputs['Position']; fio = m.no('VectorMath', {0: p, 1: (13, 13, 1.1)}, operation='MULTIPLY').outputs[0]; n = m.no('TexNoise', {'Scale': 1.0, 'Detail': 5, 'Roughness': .6, 'Vector': fio}).outputs[0]; c = m.mistura(m.faixa(n, .30, .70), cor(c0), cor(c1)); c = m.mistura(m.faixa(m.quina(), .505, .56, 0, .75), c, cor(c2)); c = m.mistura(m.faixa(m.quina(), .40, .49, .75, 0), c, cor('#353b5a'))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': c, 'Roughness': .30, 'Coat Weight': .30, 'Coat Roughness': .20, 'Normal': m.relevo(n, .25, .02)}).outputs[0])


def m_tecido(c0='#d9cfba', c1='#fbf7ec', velho='#a5957a'):
    m = Material('tecido'); n = m.barulho(3.5, 6, .6, .3); c = m.mistura(m.faixa(n, .3, .7), cor(c0), cor(c1)); c = m.mistura(m.faixa(m.conta('ADD', m.atributo('comp'), m.conta('MULTIPLY', m.barulho(7, 6, .65), .22)), .92, 1.14, 0, .85), c, cor(velho)); c = m.mistura(m.faixa(m.quina(), .40, .49, .55, 0), c, cor('#7d7088'))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': c, 'Roughness': .82, 'Sheen Weight': .35, 'Normal': m.relevo(m.barulho(60, 5, .6), .22, .008)}).outputs[0])


def estudio_lyra(g=0.0, alvo=(0, .2, 3)):
    r = math.radians(g); R = lambda x, y, z: (x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r), z)
    luz('AREA', R(-3.0, -7.4, 9.0), alvo, 1050, '#fff4ea', 4.0); luz('AREA', R(3.4, -8.0, 3.6), alvo, 300, '#e4ecff', 5.0); luz('AREA', R(-5.6, 6.2, 5.0), alvo, 1700, '#7fd0ff', 1.8); luz('AREA', R(5.6, 6.2, 5.4), alvo, 1700, '#ffe0a0', 1.8)
    w = bpy.data.worlds.new('mundo'); bpy.context.scene.world = w; w.use_nodes = True; fu = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); fu.inputs[0].default_value = cor('#8a98b8'); fu.inputs[1].default_value = .30


def sapatos():
    L = []
    for l in (-1, 1): a, b = np.linspace(0, np.pi, 16), np.linspace(0, 2 * np.pi, 24, endpoint=False); P = np.array([[(.36 * l + .19 * math.sin(i) * math.cos(j), -1.02 + .38 * math.sin(i) * math.sin(j), max(.005, .13 + .15 * math.cos(i))) for j in b] for i in a]); v, f, at = pano(P, fecha=True); L.append((v, fora(v, f), at))
    return junta(L)


def guarda(passo):
    f = '/tmp/lyra-corpo-%s.npz' % passo
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(os.path.abspath(__file__)):
        d = {}; T = {'pele': corpo(float(passo)), 'cabelo': cabelo(), 'sapatos': sapatos(), 'tecido': junta([vestido(), manga((.50, .03, 3.10), (.98, .06, 2.52), PULSO_D + (-.03, .13, -.03), .62), manga((-.50, .03, 3.10), (-1.00, .02, 2.54), PULSO_E + (.02, .08, .16), .20)])}
        for nome, (v, fa, at) in T.items(): d[nome + '|v'], d[nome + '|f'] = v, fa; d.update({nome + '|a|' + k: x for k, x in at.items()})
        np.savez(f + '.tmp.npz', **d); os.replace(f + '.tmp.npz', f)
    d = np.load(f); return {n: (d[n + '|v'], d[n + '|f'], {k.split('|')[2]: d[k] for k in d.files if k.startswith(n + '|a|')}) for n in dict.fromkeys(k.split('|')[0] for k in d.files)}


if __name__ == '__main__':
    ps = guarda(arg('passo', '0.024')); limpa(); objeto('pele', ps['pele'], m_pele()); objeto('cabelo', ps['cabelo'], m_cabelo()); objeto('tecido', ps['tecido'], m_tecido()); g = float(arg('lado', '0')); estudio_lyra(g); W = int(arg('w', '700')); al = arg('alvo', '')
    fotografa(arg('saida', '/tmp/lyra.png'), W, W, (0, -.3, 4.40) if al == 'rosto' else (0, .1, 2.95), 3.1 if al == 'rosto' else 6.7, int(arg('am', '16')), g, float(arg('cima', '2')))
