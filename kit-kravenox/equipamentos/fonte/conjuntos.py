# Peças que os dez conjuntos dos chefes novos dividem (2/1/2027): manto, flâmula, pingo, pelo, bloco de pedra, tira de corrente e cortes na malha.
from faccoes import *
from faccoes import _trinca
def manto_(abre=2.62, comp=2.45, R0=.64, dR=.50, rasgo=(.16, .10), sem=5, z0=.74, dobra=1.0, larg=1.0, cai=.26, n=90, m=260, o=0.0):
    """pano grande que cai dos ombros, com dobras e barra rasgada; abre = até onde ele vem para a frente (pi = fecha)"""
    U_, V2 = np.meshgrid(np.linspace(-1, 1, m), np.linspace(0, 1, n)); A_ = PI + U_ * abre; bar = 1.0 - rasgo[0] * lascas(U_ * 5.0, sem, 5) - rasgo[1] * lascas(U_ * 13, sem + 4, 7); q = V2 * bar; R_ = R0 + o + dR * q ** 1.15 + dobra * (.060 * np.sin(A_ * 11 + 1.2 * np.sin(A_ * 3)) + .030 * np.sin(A_ * 23 + 2)) * q ** .7; return placa(np.stack([np.sin(A_) * R_ * (1.10 - .12 * (1 - q)) * larg, -np.cos(A_) * R_ * .78, z0 - cai * np.abs(np.sin(A_)) ** 1.5 * (1 - q) - comp * q], 2), .022)
def flamula(a, b, rumo, comp, sem=1, n=60, m=40, onda=.07, fenda=.30):
    """bandeirola rasgada presa entre a e b, voando para rumo"""
    rs = np.random.RandomState(sem); a, b, d = (np.array(q, F) for q in (a, b, rumo)); d /= np.linalg.norm(d); u = np.linspace(0, 1, m); f = rs.uniform(0, 6.28, 4); L = comp * (1 - fenda * np.exp(-((u - .5) / .16) ** 2) - .14 * lascas(u * 2.2, sem, 5)); v = np.linspace(0, 1, n)[:, None]; w = onda * v ** .8 * (np.sin(v * 7 + f[0] + u * 2) + .5 * np.sin(v * 13 + f[1])); return placa((a + (b - a) * u[None, :, None]) * (1 - .0 * v[..., None]) + d * (L * v)[..., None] + np.array((0, -1, 0)) * w[..., None] + np.array((0, 0, 1)) * (.05 * np.sin(v * 5 + f[2]) * v)[..., None], .016)
def bloco(c, meia, giro=(0, 0, 0), sem=1, torto=.06):
    """pedra talhada de seis lados, com os cantos gastos"""
    rs = np.random.RandomState(sem); n = 7; L = []; q = np.linspace(-1, 1, n); G = np.array([[(x, y) for x in q] for y in q]); m_ = np.array(meia, F); cant = rs.uniform(-torto, torto, (8, 3)); id_ = lambda s: int((s[0] > 0) * 4 + (s[1] > 0) * 2 + (s[2] > 0))
    def dobra(P): r = np.linalg.norm(P, axis=-1, keepdims=True); Q = P / np.maximum(np.abs(P).max(-1, keepdims=True), 1e-6); k = .88 + .12 / np.maximum(r / 1.0, .6); w = np.zeros_like(P); [w.__iadd__(cant[id_(s)] * np.prod([(1 + P[..., i:i + 1] * s[i]) / 2 for i in range(3)], 0)) for s in [(a, b, c_) for a in (-1, 1) for b in (-1, 1) for c_ in (-1, 1)]]; return P * np.minimum(1, 1.0 - .055 * np.clip(r - 1.25, 0, 1) * 2) + w
    for ax in range(3):
        for s in (-1, 1): P = np.zeros((n, n, 3)); o = [i for i in range(3) if i != ax]; P[..., ax] = s; P[..., o[0]] = G[..., 0]; P[..., o[1]] = G[..., 1]; v, f, _ = pano(dobra(P) * m_); L.append((v, fora(v, f), {}))
    return poe(solta(L, 0), c, giro)
def corta_faces(M, fica):
    """a malha só com as faces em que fica(x, y, z) é verdade nos três cantos"""
    v, f, at = M; v, f = np.asarray(v), np.asarray(f); ok = fica(v[:, 0], v[:, 1], v[:, 2]); return v, f[ok[f].all(1)], at
def goteja(p, comp, r=.03, sem=1):
    """um fio que escorre e acaba em gota"""
    rs = np.random.RandomState(sem); p = np.array(p, F); q = rs.uniform(-.02, .02, 2); return [tubo_([tuple(p + (0, 0, r)), tuple(p + (q[0], 0, -comp * .4)), tuple(p + (q[1], 0, -comp * .85)), tuple(p + (q[1], 0, -comp))], [r, r * .55, r * .40, r * .85], 10, 6), (lambda v, f, at: (v * (1, 1, 1.35) + p + (q[1], 0, -comp - r * .6), f, {}))(*bolota_(r * 1.15, 16, 12))]
def pelos(P, N, comp=.16, r=.035, sem=1, cai=(0, 0, -.45), dens=1):
    """tufos de pelo nos pontos P, para fora (N)"""
    rs = np.random.RandomState(sem); L = []
    for p, n in zip(P, N):
        for _ in range(dens): d = np.array(n, F) + rs.normal(0, .35, 3) + cai; d /= np.linalg.norm(d); h = comp * rs.uniform(.6, 1.3); p_ = np.array(p, F) + rs.normal(0, .02, 3); L.append(espinho(tuple(p_ - d * r), tuple(p_ + d * h), r * rs.uniform(.7, 1.2), tuple(np.array(cai) * h * .5 + rs.normal(0, .02, 3)), 8, 6))
    return L
def estrela4(c, r, g=.03, fino=.16, giro=0.0): return [ponta(tuple(c), tuple(np.array(c, F) + np.array((math.cos(a), 0, math.sin(a))) * (r if k % 2 == 0 else r * .42)), r * fino, g, (0, 0, 0), (0, -1, 0), 14, 12, 1.1, 1.0) for k, a in enumerate(np.linspace(0, 2 * PI, 8, endpoint=False) + PI / 2 + giro)]
def tronco_inteiro(mat, pecas=True, gola=1): return [peito(), costas()] if pecas else [costas()]
def cinto_(mat, z=-.80, g=.06): return objeto('cinto', placa(np.array([[no_tronco(a, zz, .045) for a in np.linspace(0, 2 * np.pi, 90, endpoint=False)] for zz in (z + g, z, z - g)]), .03, True), mat)
def no_torso(P, o=.05): return [no_tronco(a, z, o) for a, z in P]
