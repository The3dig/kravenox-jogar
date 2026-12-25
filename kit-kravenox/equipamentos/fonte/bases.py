# Peças que servem a todos os conjuntos: ponta, coroa, anel, tronco, mão, bota, lâmina, elmo. Cada conjunto é um arquivo c_*.py
from forja import *
from scipy.interpolate import CubicSpline

def ponta(a, b, larg, grossa, curva_=(0, 0, 0), frente=(0, -1, 0), n=22, m=28, exp=1.25, afina=.85):
    """lâmina ou ponta de coroa: quatro quinas suaves, larga na base e fina na ponta"""
    a, b = np.array(a, F), np.array(b, F); t = np.linspace(0, 1, n); c = ((1 - t) ** 2)[:, None] * a + (2 * t * (1 - t))[:, None] * ((a + b) / 2 + np.array(curva_, F)) + (t ** 2)[:, None] * b; tg = np.gradient(c, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); g = np.linspace(0, 2 * np.pi, m, endpoint=False); k = (np.abs(np.cos(g)) ** exp + np.abs(np.sin(g)) ** exp) ** (-1 / exp); q = (1 - t) ** afina; V = []
    for i in range(n): f = np.array(frente, F); f = f - tg[i] * (f @ tg[i]); f /= np.linalg.norm(f); u = np.cross(tg[i], f); V.append(c[i] + (np.cos(g) * k * larg * q[i])[:, None] * u + (np.sin(g) * k * grossa * (.25 + .75 * q[i]) * min(1, q[i] * 6))[:, None] * f)
    V = np.concatenate(V + [c[:1], c[-1:]]); fs = [x for i in range(n - 1) for j in range(m) for x in ((i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m), (i * m + j, (i + 1) * m + (j + 1) % m, (i + 1) * m + j))]; A, B = n * m, n * m + 1; fs += [(A, (j + 1) % m, j) for j in range(m)] + [(B, (n - 1) * m + j, (n - 1) * m + (j + 1) % m) for j in range(m)]
    return V, np.array(fs), {'comp': np.concatenate([np.repeat(t, m), [0, 1]]).astype(F)}


def coroa_velha(anel, alto, n=10, sem=3, faixa=.22, frente=1.30, larg=.135, quebra=(3,)):
    """coroa gasta: faixa com frisos e arcos gravados, contas, pontas desiguais, uma quebrada. anel(g) = (lugar, para fora) na base; g em radianos, 0 = frente"""
    rs = np.random.RandomState(sem); G = np.linspace(0, 2 * np.pi, 160, endpoint=False); B = [(np.array(a, F), np.array(b, F)) for a, b in (anel(g) for g in G)]; cima = np.array((0, 0, 1), F); em = lambda g, h, o=0.0: (lambda a, b: np.array(a, F) + np.array(b, F) * (.05 * h + .02 * math.sin(math.pi * h) + o) + cima * faixa * h)(*anel(g)); L = [placa(np.array([[em(g, h) for g in G] for h in np.linspace(0, 1, 14)]), .030, True)]
    for h, r in ((.02, .034), (.98, .028), (.24, .010), (.76, .010)): q = [em(g, h, .014) for g in G]; L.append(tubo_(q + q[:1], [r, r], 9, 1))
    for k in range(4 * n): g = 2 * np.pi * (k + .5) / (4 * n); L.append(tubo_([em(g + d, h, .016) for d, h in ((-.055, .28), (-.042, .52), (0, .70), (.042, .52), (.055, .28))], [.009, .009], 6, 5)); L.append(poe(gema(.018, 1, 6, .4), em(g, .40, .022)))      # arcos góticos com uma conta em cada
    for k in range(n):
        g = 2 * np.pi * k / n; o = np.array(anel(g)[1], F); par = k % 2 == 0; h = alto * (frente if k == 0 else rs.uniform(.80, 1.05) * (1.0 if par else .66)); lado = np.cross(cima, o); lado /= np.linalg.norm(lado); a = em(g, .92, .004); w = larg * (1.12 if k == 0 else 1.0 if par else .72); p = a + o * (.10 + .16 * h) + lado * rs.uniform(-.05, .05) + cima * h
        if k in quebra: v, f, at = ponta(a, p, w, .040, tuple(o * .05), o); c = a + (p - a) * .52; e = (p - a) / np.linalg.norm(p - a); s = (v - c) @ e; v = v - np.outer(np.clip(s + .05 * np.sin((v @ lado) * 60), 0, None), e); L.append((v, f, at))
        else: L.append(ponta(a, p, w, .040, tuple(o * .05), o))
        L.append(tubo_([a + o * .036 + cima * .02, a + (p - a) * .45 + o * .036, a + (p - a) * .80 + o * .016], [.013, .010, .004], 6, 6))      # a nervura
        for s in (-1, 1): e = a + lado * w * .92 * s; L.append(ponta(e, e + lado * .085 * s + o * .06 + cima * h * .30, .045, .024, tuple(lado * .03 * s), o, 12, 14))
    return L


def caveira(lugar=(0, 0, 0), giro=(0, 0, 0), esc=1.0, mat=None, passo=.0115, **k): o = objeto('caveira', poe(cranio(passo, **k), lugar, giro, esc), mat or m_osso_velho()); return o


def aro_do_anel(mat, r=.62, alto=.24, baixo=.13, grossa=.060, m=150):
    """a chapa do aro: larga em cima, estreita embaixo. O furo aponta para y; o alto é z"""
    w = lambda a: baixo + (alto - baixo) * (.5 + .5 * math.sin(a)) ** 1.6; A = np.linspace(0, 2 * np.pi, m, endpoint=False); P = np.array([[(math.cos(a) * r, s * w(a), math.sin(a) * r) for a in A] for s in np.linspace(1, -1, 16)]); return placa(P, grossa, True), w


def dedo_de_osso(pts, r): c = [np.array(p, F) for p in pts]; L = []; [L.extend([poe(aro_osso(np.linalg.norm(c[i + 1] - c[i]), r * (1 - .13 * i)), *entre_(c[i], c[i + 1]))]) for i in range(len(c) - 1)]; return L


def entre_(a, b): d = (b - a) / np.linalg.norm(b - a); q = mathutils.Vector((0, 0, 1)).rotation_difference(mathutils.Vector([float(x) for x in d])).to_euler(); return tuple(a), tuple(math.degrees(x) for x in q)


def aro_osso(comp, r): z = np.array([0, .10, .22, .5, .78, .90, 1.0]) * comp; q = np.array([.72, 1.18, .82, .62, .80, 1.12, .70]) * r; t = np.linspace(0, 1, 22); a = np.linspace(0, 2 * np.pi, 14, endpoint=False); R = np.interp(t, z / comp, q); P = np.array([[(R[i] * math.cos(g), R[i] * math.sin(g) * .9, t[i] * comp) for g in a] for i in range(22)]); v = np.concatenate([P.reshape(-1, 3), [(0, 0, 0)], [(0, 0, comp)]]).astype(F); f = [x for i in range(21) for j in range(14) for x in ((i * 14 + j, i * 14 + (j + 1) % 14, (i + 1) * 14 + (j + 1) % 14), (i * 14 + j, (i + 1) * 14 + (j + 1) % 14, (i + 1) * 14 + j))] + [(308, (j + 1) % 14, j) for j in range(14)] + [(309, 294 + j, 294 + (j + 1) % 14) for j in range(14)]; return v, np.array(f), {'comp': np.full(len(v), .6, F)}      # uma falange: larga nas juntas


TRONCO = CubicSpline([-1.10, -.80, -.45, -.10, .25, .50, .72, .86, 1.0], [(.64, .45), (.585, .395), (.645, .43), (.755, .49), (.855, .545), (.875, .535), (.775, .46), (.58, .38), (.40, .33)])
def no_tronco(a, z, o=0.0):
    """ponto do peito: a = ângulo (0 é a frente), z = altura, o = quanto sai da pele"""
    a, z = np.asarray(a, float), np.asarray(z, float); r = TRONCO(z); sa, ca = np.sin(a), np.cos(a); b = np.where(ca > 0, 1, 0); g = lambda x: np.exp(-x ** 2); k = 1 + b * (.075 * g((np.abs(a) - .50) / .34) * g((z - .34) / .21) + .040 * g(a / .075) * np.clip((.62 - z) * 6, 0, 1) - .035 * g((np.abs(a) - .22) / .16) * g((z + .42) / .30)); x, y = r[..., 0] * np.sign(sa) * np.abs(sa) ** .92, -r[..., 1] * np.sign(ca) * np.abs(ca) ** .92; n = np.stack([sa / r[..., 0], -ca / r[..., 1], 0 * a], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); return np.stack([x * k, y * k, z], -1) + n * np.asarray(o)[..., None]
liso = lambda x: (lambda t: t * t * (3 - 2 * t))(np.clip(x, 0, 1))
def peito(z_gola=.60, z_cava=.30, bico=.15, n=70, m=150, grossa=.050, z_pe=-.80, folga=0.0):
    a = np.linspace(-1.78, 1.78, m); q = np.abs(a); topo = np.where(q < .55, z_gola + (.84 - z_gola) * (q / .55) ** 2, np.where(q < .92, .84, .84 - (.84 - z_cava) * liso((q - .92) / .62))); pe = z_pe - bico * np.exp(-(a / .34) ** 2); T = np.linspace(0, 1, n)[:, None]; return placa(no_tronco(np.broadcast_to(a, (n, m)), topo + (pe - topo) * T, np.full((n, m), folga)), grossa)
def costas(n=50, m=110, grossa=.045): a = np.linspace(1.66, 2 * np.pi - 1.66, m); q = np.abs(a - np.pi); topo = np.where(q < .9, .86, .86 - .55 * liso((q - .9) / .6)); T = np.linspace(0, 1, n)[:, None]; return placa(no_tronco(np.broadcast_to(a, (n, m)), topo + (-.80 - topo) * T), grossa)
def forro(): a, z = np.meshgrid(np.linspace(0, 2 * np.pi, 80), np.linspace(-.98, .92, 50)); P = no_tronco(a, z, np.full(a.shape, -.070)); P = np.concatenate([P, P[-1:] * np.array((0, 0, 1)) - np.array((0, 0, .16))]); return pano(P)
def no_peito(pts, r, o=.05, m=9, n=8): P = curva([(a, z, 0) for a, z in pts], n); return tubo_malha_(no_tronco(P[:, 0], P[:, 1], np.full(len(P), o)), r, m)
def tubo_malha_(c, r, m=9): return tubo_([tuple(q) for q in c], r, m, 1)
def trapo(a, b, comp, sem=1, n=60, m=70, dobra=.05, cai=(0, 0, -1), frente=(0, -1, 0)):
    """pano rasgado que pende de a até b"""
    rs = np.random.RandomState(sem); a, b, cai, fr = (np.array(q, F) for q in (a, b, cai, frente)); u = np.linspace(0, 1, m); f = rs.uniform(0, 6.28, 6); L = comp * (.74 + .16 * np.sin(u * 5 + f[0]) + .10 * np.sin(u * 13 + f[1]) - .18 * np.abs(np.sin(u * 21 + f[2])) ** 3 - .10 * np.abs(np.sin(u * 47 + f[3])) ** 6); v = np.linspace(0, 1, n)[:, None]; d = dobra * v ** .8 * (np.sin(u * 17 + f[4]) + .5 * np.sin(u * 31 + f[5] + v * 2)); return pano((a + (b - a) * u[None, :, None]) + cai * (L * v)[..., None] + fr * (d + .05 * v)[..., None])


def ombreira(l, R=(.56, .60, .44), n=5, passo=20, c=(.78, 0, .47), abre=.10): return [casca((c[0] * l, c[1], c[2] - .012 * k), tuple(q * (1.03 - .012 * k) for q in R), -30 + passo * k, -30 + passo * k + passo + 17, -84, 84, 10, l, abre, 26, 60, .038) for k in range(n)]
def rebites(P, r=.022): return [poe(gema(r, .8, 7, .5), p, (90, 0, 0)) for p in P]


DEDOS = (((-.205, -.01, -.50), (.235, .165, .135), -.12, .073), ((-.070, -.035, -.555), (.265, .185, .145), -.03, .078), ((.070, -.035, -.545), (.250, .175, .145), .05, .077), ((.200, -.01, -.475), (.195, .140, .120), .15, .068))
def ossos_da_mao(curvas=(4, 15, 27)):
    """os pontos das juntas de cada dedo, e do polegar"""
    R = []
    for b, comp, abre, r in DEDOS:
        p = [np.array(b, float)]; [p.append(p[-1] + c * np.array((math.sin(abre), math.sin(math.radians(g)) * math.cos(abre), -math.cos(math.radians(g)) * math.cos(abre)))) for c, g in zip(comp, curvas)]; R.append((p, r))
    R.append(([np.array(q) for q in ((-.225, .02, -.17), (-.365, -.02, -.335), (-.425, -.015, -.505), (-.425, .04, -.640))], .080)); return R


def luva_base(mat, passo=.0125):
    V = Volume((-.62, -.30, -1.30), (.48, .62, 1.02), passo); V.tubo([(0, .01, .42), (0, .01, .28), (0, 0, .05), (0, 0, -.12)], [.200, .200, .165, .170], .05); V.caixa((0, .005, -.32), (.255, .105, .215), .10, .08)
    for p, r in ossos_da_mao(): V.tubo([tuple(q) for q in p], [r, r * .95, r * .86, r * .74], .035)
    return V.malha()


def pe_(s): """centro e raios do pé, do tornozelo (0) ao bico (1)"""; return np.stack([0 * s, np.interp(s, [0, .3, .65, 1], [.10, -.12, -.42, -.74]), np.interp(s, [0, .3, .65, 1], [.02, -.03, -.115, -.175])], -1), np.interp(s, [0, .3, .65, .9, 1], [.185, .185, .165, .115, .05]), np.interp(s, [0, .3, .65, .9, 1], [.20, .175, .125, .080, .045])
def canela(z): return np.interp(z, [0, .18, .45, .78, 1.05, 1.25], [.190, .172, .215, .280, .262, .255])


def bota_base(passo=.0125): V = Volume((-.42, -.92, -.32), (.42, .50, 1.36), passo); V.tubo([(0, .05, 1.34), (0, .09, .80), (0, .06, .42), (0, .05, .16), (0, .05, -.02)], [.232, .262, .195, .150, .165], .06); V.tubo([(0, .17, -.08), (0, -.12, -.05), (0, -.42, -.12), (0, -.74, -.18)], [.165, .172, .150, .055], .06); z = V.eixos[2][None, None, :]; V.D = np.maximum(V.D, -(z + .235)); return V.malha()
def sola(e=.030): a = np.linspace(0, 2 * np.pi, 80, endpoint=False); y = -.285 - .53 * np.cos(a); w = np.interp(y, [-.82, -.70, -.42, -.10, .12, .25], [.02, .115, .185, .150, .150, .03]); P = np.array([[(np.sin(a[i]) * w[i] / max(abs(np.sin(a[i])), .35) * k, y[i] * k + (1 - k) * -.285, z) for i in range(80)] for k, z in ((.001, -.205), (1.0, -.205), (1.03, -.225), (1.03, -.285), (1.0, -.300), (.001, -.300))]); return pano(P, fecha=False)


def bota_de_placas(fio, joelho=1.12, lames=7):
    """as chapas: canela com quina, panturrilha, joelheira e o pé em lâminas que se cobrem"""
    L = []; a = np.linspace(-1.95, 1.95, 90); T = np.linspace(0, 1, 50)[:, None]; topo = joelho + .13 * np.exp(-(a / .5) ** 2); pe = .13 + .05 * np.abs(a) - .07 * np.exp(-(a / .4) ** 2); z = topo + (pe - topo) * T; R = canela(z) + .040 + .040 * np.exp(-(a / .10) ** 2) * liso((z - .1) * 4); L.append(placa(np.stack([np.sin(a) * R, .06 - np.cos(a) * R * 1.04, z], 2), .034)); a = np.linspace(1.80, 2 * np.pi - 1.80, 60); z = 1.02 + (.20 - 1.02) * T; R = canela(z) + .030; L.append(placa(np.stack([np.sin(a) * R, .06 - np.cos(a) * R, z * np.ones_like(a)], 2), .028))
    for k in range(lames): s = np.linspace(k / lames * .90, min(1, k / lames * .90 + .235), 16)[:, None]; a = np.linspace(-1.95, 1.95, 60); c, rx, rz = pe_(s[:, 0]); o = .040 - .0022 * k; s0 = (s - s[0]) / (s[-1] - s[0]); av = -.045 * np.exp(-(a / .5) ** 2) * s0; L.append(placa(np.stack([np.sin(a) * (rx[:, None] + o), c[:, 1:2] + av, c[:, 2:3] + np.cos(a) * (rz[:, None] + o)], 2), .024))
    L.append(casca((0, -.09, joelho + .12), (.30, .30, .27), 0, 86, -78, 78, 0, 1, 0, 24, 44, .034)); L[-1] = poe(L[-1], (0, 0, 0), (0, 0, 0)); return L


def folha(eixo, larg, grossa=.050, n=260, m=26, desenho=None, dentes=None):
    """lâmina curva: eixo = pontos do dorso; larg(t) = largura; o fio fica do lado de dentro da curva. desenho(t, s) = gravação de 0 a 1"""
    c = curva(eixo, 60); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]); t = np.linspace(0, 1, n); c = np.stack([np.interp(t * d[-1], d, c[:, k]) for k in range(3)], 1); tg = np.gradient(c, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); den = np.cross(tg, (0, 1, 0)); den /= np.linalg.norm(den, axis=1, keepdims=True); w = np.array([larg(q) for q in t]); s = np.concatenate([np.linspace(0, .60, m // 2, endpoint=False), np.linspace(.60, 1, m // 2)]); th = np.where(s < .60, grossa * (1 - .25 * s), grossa * .85 * (1 - s) / .40); th[0] *= .7; w2 = w if dentes is None else w * dentes(t); lado = lambda y: c[:, None] + den[:, None] * (s[None] * w2[:, None])[..., None] + np.array((0, 1, 0)) * (y * th[None] * np.clip(w / w.max() * 2.2, .15, 1)[:, None] / 2)[..., None]
    P = np.concatenate([lado(-1), lado(1)[:, ::-1]], 1); S = np.concatenate([s, s[::-1]]); v, f, at = pano(P, fecha=True); T_, S_ = np.meshgrid(t, S, indexing='ij'); g = desenho(T_, S_) if desenho else 0 * T_; return v, f, {'comp': S_.ravel().astype(F), 'sulco': g.ravel().astype(F)}


# ---------------------------------------------------------------- elmos: a cabeça é uma superfície; a abertura do rosto muda de um para outro
ELMO = CubicSpline([-1.0, -.72, -.40, -.05, .30, .60, .80, .93, 1.0], [(.52, .56), (.55, .62), (.60, .70), (.65, .79), (.655, .80), (.57, .70), (.40, .50), (.22, .28), (.02, .03)])
def no_elmo(a, z, o=0.0, quina=.07):
    """ponto do elmo: a = ângulo (0 é a frente), z = altura, o = quanto sai. quina = a aresta que desce da testa ao queixo"""
    a, z = np.asarray(a, float), np.asarray(z, float); a, z = np.broadcast_arrays(a, z); r = ELMO(np.clip(z, -1, 1)); sa, ca = np.sin(a), np.cos(a); k = 1 + quina * np.exp(-(a / .17) ** 2) * np.clip((.80 - z) * 3, 0, 1); d = (ELMO(np.clip(z + .02, -1, 1)) - ELMO(np.clip(z - .02, -1, 1)))[..., 0] / .04; x, y = r[..., 0] * np.sign(sa) * np.abs(sa) ** .95 * k, -r[..., 1] * np.sign(ca) * np.abs(ca) ** .95 * k; n = np.stack([sa / np.maximum(r[..., 0], .05), -ca / np.maximum(r[..., 1], .05), -d * 1.4], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); return np.stack([x, y, z], -1) + n * np.asarray(o, float)[..., None] * np.ones(a.shape + (1,))
def cupula(testa, n=60, m=150, o=0.0, grossa=.045, topo=.985, quina=.07): a = np.linspace(-np.pi, np.pi, m, endpoint=False); zb = np.array([testa(q) for q in a]); T = np.linspace(1, 0, n)[:, None] ** 1.0; return placa(no_elmo(np.broadcast_to(a, (n, m)), zb + (topo - zb) * T, o, quina), grossa, True)
def lado_do_elmo(l, dentro, cima, baixo, fim=np.pi, n=64, m=74, o=0.0, grossa=.045, quina=.07): T, U = np.linspace(0, 1, n)[:, None], np.linspace(0, 1, m)[None]; f = lambda g: np.vectorize(g)(U * fim); z = f(cima) + (f(baixo) - f(cima)) * T; d = np.vectorize(dentro)(z); p = placa(no_elmo(d + (fim - d) * U, z, o, quina), grossa); return p if l > 0 else espelho(p)
def forro_elmo(o=-.10): a, z = np.meshgrid(np.linspace(0, 2 * np.pi, 60), np.linspace(-1.0, .90, 40)); return pano(no_elmo(a, z, o, 0))
def no_elmo_fio(pts, r, o=.05, m=9, n=8, quina=.07): P = curva([(a, z, 0) for a, z in pts], n); return tubo_malha_(no_elmo(P[:, 0], P[:, 1], o, quina), r, m)
def olhos_frios(c, x=.24, z=.06, y=-.50, forca=6.0, larg=.085, alto=.020, giro=12): m = m_luz(c, forca); [bola_de_luz((x * l, y, z), (larg, .02, alto), m, (0, giro * l, 0)) for l in (-1, 1)]
def bolinhas(P, r=.020): return [poe(aro((0, 0, 0), r * .52, r * .52, 'z', 12, 8, 1.1), p) for p in P]


# ---------------------------------------------------------------- correntes grandes, cota de malha, cadeado, espada
def elo_aberto(comp, larg, g, vao=38, torto=.35, m=40):
    """um elo arrebentado: falta um pedaço de um lado e a ponta abriu"""
    t = np.linspace(math.radians(vao), 2 * math.pi - math.radians(vao * .3), m); c, s = np.cos(t), np.sin(t); reto = max(comp - larg, 0) / 2; k = np.linspace(1, 0, m) ** 3; P = np.stack([c * larg / 2 + np.sign(c) * reto * np.clip(np.abs(c) * 3, 0, 1) + k * larg * torto, s * larg / 2 + k * larg * torto * .8, k * larg * .25], 1); return tubo_([tuple(q) for q in P], [g * .55] + [g] * 12 + [g * .6], 12, 1)
def cota(S, a0, a1, z0, z1, na, nz, r=.036, g=.0085, o=.02, cond=None):
    """malha de ferro, argola por argola, por cima da superfície S(a, z, o)"""
    v0, f0, _ = aro((0, 0, 0), r, g, 'z', 12, 5); V, Fs, base = [], [], 0; Z = np.linspace(z0, z1, nz); da = (a1 - a0) / na
    for j, z in enumerate(Z):
        A = a0 + (np.arange(na) + (.5 if j % 2 else 0)) * da
        if cond: A = A[[bool(cond(q, z)) for q in A]]
        if not len(A): continue
        P, Q, R = S(A, np.full(A.shape, z), o), S(A + .01, np.full(A.shape, z), o), S(A, np.full(A.shape, z + .01), o); u = Q - P; u /= np.linalg.norm(u, axis=1, keepdims=True); w = R - P; w -= u * (u * w).sum(1, keepdims=True); w /= np.linalg.norm(w, axis=1, keepdims=True); n = np.cross(u, w); t = math.radians(34 if j % 2 else -34); w2, n2 = w * math.cos(t) + n * math.sin(t), n * math.cos(t) - w * math.sin(t); V.append((P[:, None] + v0[None, :, :1] * u[:, None] + v0[None, :, 1:2] * w2[:, None] + v0[None, :, 2:3] * n2[:, None]).reshape(-1, 3)); Fs.append((f0[None] + (np.arange(len(A)) * len(v0))[:, None, None] + base).reshape(-1, 3)); base += len(A) * len(v0)
    v = np.concatenate(V).astype(F); return v, np.concatenate(Fs), {'comp': np.zeros(len(v), F)}


def cadeado(passo=.0085):
    """corpo de cadeado velho com o buraco da chave, e o arco à parte. Largura 0,4, olhando para -y"""
    V = Volume((-.30, -.20, -.34), (.30, .20, .24), passo); V.caixa((0, 0, -.05), (.20, .085, .19), .055, .01); V.caixa((0, -.085, -.05), (.145, .030, .135), .03, .012); V.bola((0, -.13, -.02), (.034, .09, .034), .006, True); V.caixa((0, -.13, -.085), (.014, .09, .055), .008, .006, None, True); return V.malha(), tubo_([(-.125, 0, .10), (-.13, 0, .24), (-.085, 0, .345), (0, 0, .385), (.085, 0, .345), (.13, 0, .24), (.125, 0, .10)], [.038, .038], 12, 8)


def lamina_reta(comp, larg, grossa=.075, n=300, m=30, vinco=.42, fundo=.45, fim=None, dentes=None, desenho=None):
    """lâmina de dois gumes subindo em z a partir da origem; larg(t) = meia largura; vinco = largura do sulco do meio; fim(s) = quanto a ponta foi quebrada em cada lugar da largura"""
    s = np.linspace(-1, 1, m * 2 + 1); t = np.linspace(0, 1, n); q = np.abs(s); th = np.where(q < .62, 1 - .10 * q, (1 - q) / .38 * .94) * grossa / 2; th = th * (1 - fundo * np.exp(-(s / vinco) ** 4)) if vinco else th; w = np.array([larg(x) for x in t]); w2 = w if dentes is None else w * dentes(t); alto = comp * (1 - (fim(s) if fim else 0 * s)); Z = t[:, None] * alto[None]; X = s[None] * w2[:, None]; af = np.clip(w / w.max() * 2, .1, 1)[:, None]; lado = lambda y: np.stack([X, y * th[None] * af, Z], 2); P = np.concatenate([lado(-1), lado(1)[:, ::-1]], 1); S_ = np.concatenate([s, s[::-1]]); T_, S2 = np.meshgrid(t, S_, indexing='ij'); v, f, _ = pano(P, fecha=True); g = desenho(T_, S2) if desenho else 0 * T_; b = np.concatenate([P[-1], [P[-1].mean(0)]]); k = len(S_); v2 = np.concatenate([v, b]); f2 = np.concatenate([f, [(len(v) + j, len(v) + (j + 1) % k, len(v) + k) for j in range(k)]]); return v2, f2, {'comp': np.concatenate([np.abs(S2).ravel(), np.full(k + 1, .3)]).astype(F), 'sulco': np.concatenate([g.ravel(), np.zeros(k + 1)]).astype(F)}


def gira_tudo(graus, eixo=1, menos=()): [setattr(o, 'rotation_euler', tuple(math.radians(graus) if i == eixo else 0 for i in range(3))) for o in bpy.data.objects if o.type == 'MESH' and o.name.split('.')[0] not in menos]
def couraca(fe, couro, forro_=None, gola=2, ombros=5, R=(.56, .60, .44), fraldas=(-90, -50, -130, -12, -168), pontas=(1.48, 1.36), cinto=True, trapos=None, chapa=True, abre=.10):
    """a couraça de base: peito, costas, gola, ombreiras, fraldas e pano rasgado. Cada conjunto põe o seu por cima"""
    objeto('forro', forro(), forro_ or m_breu()); L = [peito(), costas()] if chapa else [costas()]; [L.append(placa(np.array([[(math.sin(a) * r, -math.cos(a) * r * .84 + .02, z - .07 * math.cos(a) + b) for a in np.linspace(0, 2 * np.pi, 90, endpoint=False)] for r, z in ((q + .13, .76), (q + .05, .83), (q, .90), (q + .02, .965))][::-1]), .034, True)) for q, b in ((.44, -.05), (.385, .035))[:gola]]
    if ombros: L += ombreira(1, R, ombros, abre=abre) + ombreira(-1, R, ombros, abre=abre)
    raio = lambda z: (.60 + .10 * (-.78 - z), .42 + .12 * (-.78 - z)); L += [lamina(g, -.80, -pontas[1] if abs(g + 90) > 20 else -pontas[0], raio, 21, .36, .14, .036) for g in fraldas]; objeto('chapas', solta(L, 0), fe)
    if cinto: objeto('cinto', placa(np.array([[no_tronco(a, z, .045) for a in np.linspace(0, 2 * np.pi, 90, endpoint=False)] for z in (-.74, -.80, -.86)]), .03, True), couro)
    if trapos: [objeto('trapo', trapo((math.sin(a) * .62, -math.cos(a) * .44, -.84), (math.sin(b) * .62, -math.cos(b) * .44, -.84), 1.02, s, dobra=.04), trapos) for a, b, s in ((-.95, -.05, 3), (.0, .95, 5), (-1.9, -.9, 8), (.9, 1.9, 9))]


def par_de_luvas(partes, lugar=(.44, .02, .02), giro=(4, 7, 15), boca=(.350, .70)):
    """partes = [(malhas, material, comp)...] da mão direita; a esquerda é o espelho"""
    for l in (-1, 1):
        p, g = (lugar[0] * l, lugar[1] * l, lugar[2]), (giro[0], giro[1] * l, giro[2] * l)
        for M, mat, k in partes: m = solta(M, k); objeto('luva', poe(m if l > 0 else espelho(m), p, g), mat)
        if boca: objeto('boca', poe(pano(np.array([[(math.cos(a) * r, .01 + math.sin(a) * r, z) for a in np.linspace(0, 2 * np.pi, 40)] for r, z in (boca, (.001, boca[1] - .12))])), p, g), m_breu())
def mao_de_chapas(dedo=1.0, dorso=True, punhos=(((0, .01, .14), (0, .01, .74), .205, .370, .20, .10), ((0, .01, .02), (0, .01, .27), .196, .262, .07, .07), ((0, .01, -.06), (0, .01, .12), .190, .222, .05, .05))):
    L = [cano(a, b, ra, rb, (0, -1, 0), tp, pe, 0, 1.0, 34, 70, .030) for a, b, ra, rb, tp, pe in punhos]
    if dorso:
        for k, (z0, z1) in enumerate(((.02, -.21), (-.15, -.37), (-.31, -.56))): u = np.linspace(-1, 1, 40); q = np.linspace(0, 1, 18)[:, None]; w = .245 + .038 * k; P = np.stack([w * u * (1 + .06 * q), -(.132 + .012 * q + .038 * (1 - u ** 2)) + .16 * np.abs(u) ** 5, z0 + (z1 - z0) * q - .05 * (1 - u ** 2) * q], 2); L.append(placa(P, .028))
    for p, r in ossos_da_mao():
        for i in range(3): a, b = p[i], p[i + 1]; e = (b - a) / np.linalg.norm(b - a); L.append(cano(a - e * .005, b + e * .022, r * 1.30 * (1 - .09 * i) * dedo, r * 1.16 * (1 - .09 * i) * dedo, (0, -1, 0), .01, .040, .006, 1.0, 14, 34, .016))
    return L
def garras(comp=.24, larg=.86, sobe=.05): return [ponta(p[3] - (e := (p[3] - p[2]) / np.linalg.norm(p[3] - p[2])) * .03, p[3] + e * comp + np.array((0, sobe, 0)), r * larg, r * larg * .70, (0, -.045, 0), (0, -1, 0), 16, 18) for p, r in ossos_da_mao()]
def par_de_botas(partes, lugares=(((-.30, -.10, 0), (0, 0, 5)), ((.38, -.06, 0), (0, 0, -9))), boca=True):
    for p, g in lugares:
        for M, mat, k in partes: objeto('bota', poe(solta(M, k), p, g), mat)
        if boca: objeto('boca', poe(pano(np.array([[(math.cos(a) * r, .05 + math.sin(a) * r, z) for a in np.linspace(0, 2 * np.pi, 40)] for r, z in ((.250, 1.30), (.001, 1.12))])), p, g), m_breu())
def joelheira(z=1.20, y=-.115): m = casca((0, 0, 0), (.30, .30, .27), 0, 86, -78, 78, 0, 1, 0, 24, 44, .034); return poe(m, (0, y, z), (0, 0, -90))
