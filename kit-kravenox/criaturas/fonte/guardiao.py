# O Guardião do Limiar (25/12/2026), para o Reino Quebrado Online. O Rone: "quando a pessoa entra no limiar aparece um guardião falando 'sou o
# guardião do limiar, o que querem aqui??'". Criado para o jogo, não está no livro. Ele é um portal com corpo de gente: o rosto e o peito são
# folhas de porta quase fechadas, com luz do outro lado; as ombreiras e a coroa são pedras de um arco que se partiu.
#   $PY guardiao.py --saida=/tmp/g.png [--lado=-20 --cima=-6 --w=760 --h=860 --am=16]        a foto
#   $PY guardiao.py --glb=/tmp/guardiao.glb --altura=14 --tri=14000                          o modelo leve
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leve, bases
from rbase import *
from leve import *
fino = float(arg('passo', '0.0125')); PI = math.pi
limpa()

# ---------------------------------------------------------------- materiais
def m_portal(c0='#2f2e3a', c1='#747284', claro='#c6c6da', fundo='#07060c', luz_='#7a6aff', forca=2.4, musgo=.0, c_musgo='#2c3a34', esc=1.0):
    """pedra de portal: a rocha talhada de sempre, com as runas acesas (atributo 'runa')"""
    m = Material('portal'); n1, n2, n3 = m.barulho(2.2 * esc, 9, .70, .6), m.barulho(30 * esc, 8, .74), m.barulho(8 * esc, 8, .72, 1.2); q, o = m.quina(), ao(m, .22, 8); x = m.mistura(m.faixa(n1, .32, .68), cor(c0), cor(c1)); x = m.mistura(m.conta('MULTIPLY', m.faixa(n3, .5, .7), .55), x, cor(c0)); x = m.mistura(m.conta('MULTIPLY', m.faixa(q, .505, .57), m.faixa(n2, .3, .62, .35, 1)), x, cor(claro)); x = m.mistura(m.faixa(o, .16, .94, .98, 0), x, cor(fundo))
    if musgo: x = m.mistura(m.conta('MULTIPLY', m.faixa(m.conta('ADD', m.barulho(2.6 * esc, 8, .7, .8), m.conta('MULTIPLY', o, -.2)), .32, .44), musgo), x, cor(c_musgo))
    x = m.mistura(m.faixa(m.atributo('tom'), 0, 1, 0, .55), x, cor(c0)); v = m.no('TexVoronoi', {'Vector': m.no('VectorMath', {0: pos(m), 1: m.no('VectorMath', {0: m.no('TexNoise', {'Scale': 2.6 * esc, 'Detail': 5}).outputs[1], 1: (.42 / esc,) * 3}, operation='MULTIPLY').outputs[0]}, operation='ADD').outputs[0], 'Scale': 2.3 * esc}, feature='DISTANCE_TO_EDGE').outputs['Distance']; tr = m.conta('MULTIPLY', m.faixa(v, .016, .0), m.faixa(m.barulho(1.7 * esc, 2, .5), .46, .54)); x = m.mistura(m.conta('MULTIPLY', tr, .9), x, cor(fundo))
    r = m.faixa(m.atributo('runa'), .30, .70); x = m.mistura(r, x, cor('#0a0720')); p = m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(n2, .3, .7, .66, .92), 'Normal': m.relevo(m.conta('SUBTRACT', m.conta('ADD', m.conta('MULTIPLY', n2, .7), n3), m.conta('MULTIPLY', tr, 1.5)), .9, .022)}); e = m.no('Emission', {'Color': cor(luz_), 'Strength': m.conta('MULTIPLY', r, m.faixa(n1, .3, .7, forca * .55, forca * 1.15))}); return m.liga(m.no('AddShader', {0: p.outputs[0], 1: e.outputs[0]}).outputs[0])


PEDRA = m_portal('#26252f', '#6c6b7c', '#c8c8dc', luz_='#6c5cff', forca=3.4); PEDRA2 = m_portal('#26252f', '#6c6b7c', '#c8c8dc', luz_='#9a5cff', forca=3.4); ROSTO = m_portal('#a29cac', '#e8e2ee', '#ffffff', '#120e1c', esc=1.5, forca=0)
FERRO = m_ferro('#1b1e25', '#4a515e', '#c4ccda', '#050508', fio='#b8883a', f_fio=.026, rug=(.30, .52), ferrugem=.16); FERRO_LISO = m_ferro('#1b1e25', '#4a515e', '#c4ccda', '#050508', rug=(.30, .52), ferrugem=.16)
FERRO['tom'] = FERRO_LISO['tom'] = .60
OURO = m_ouro('#6a4614', '#c8943c', '#ffe6ac', zinabre=.25); MANTO = m_tecido('#0d0a1a', '#2a2148', '#6a5c98'); BREU = m_breu(); OURO['tom'] = .78; VIOLETA = m_luz('#9a50ff', 6.0); FRIA = m_luz('#8aa4ff', 4.2)


# ---------------------------------------------------------------- as runas: portas, chaves e degraus inventados (nenhum alfabeto de verdade)
def arco_(cx, cz, r, a0, a1, g=.0076, n=12): return [(cx + r * math.cos(math.radians(a)), cz + r * math.sin(math.radians(a)), g) for a in np.linspace(a0, a1, n)]
g_ = .0076
GLIFOS = [
    [arco_(0, .008, .052, 0, 180), [(-.052, .008, g_), (-.052, -.070, g_)], [(.052, .008, g_), (.052, -.070, g_)], [(0, .018, g_), (0, -.070, .007)]],
    [arco_(0, .036, .036, 0, 360, n=18), [(0, 0, g_), (0, -.078, g_)], [(0, -.046, g_), (.034, -.046, g_)], [(0, -.074, g_), (.024, -.074, g_)]],
    [arco_(-.024, 0, .062, 112, 248), arco_(.024, 0, .062, -68, 68), [(0, .020, .0105), (0, -.020, .0105)]],
    [[(-.058, -.066, g_), (-.058, -.022, g_), (-.010, -.022, g_), (-.010, .024, g_), (.044, .024, g_), (.044, .070, g_)], [(.040, -.050, .0105), (.041, -.050, .0105)]],
    [arco_(0, -.012, .066, 18, 162), [(-.040, -.046, .0105), (-.039, -.046, .0105)], [(0, -.058, .0105), (.001, -.058, .0105)], [(.040, -.046, .0105), (.041, -.046, .0105)]],
    [arco_(0, 0, .064, -40, 200), arco_(.0, 0, .030, 160, 400), [(0, 0, .010), (.001, 0, .010)]]]
def glifo(k, u, v, t=1.0): return np.min([ate_linha(u / t, v / t, P) for P in GLIFOS[k % len(GLIFOS)]], 0) * t


def aduelas(c, r0, r1, fundo, pedras, sem=1, runas=None, t=1.0, quina=.020, folga=.009, torto=.016, passo=fino, solto=(), gasta=.030):
    """pedras de um arco no plano xz, em volta de c. pedras = [(graus, graus)...]; solto = {pedra: (para fora, giro, y)}. Devolve a malha com o atributo 'runa'"""
    c = np.array(c, F); solto = dict(solto); R = r1 + max([abs(s[0]) for s in solto.values()] + [0]) + .10; V = Volume(c - (R, fundo / 2 + .10, R), c + (R, fundo / 2 + .10, R), passo); X, Y, Z = eixos_(V); X, Y, Z = X - c[0], Y - c[1], Z - c[2]; rs = np.random.RandomState(sem); U, W, K, fr = np.full(V.n, 9.0, F), np.full(V.n, 9.0, F), np.full(V.n, -1), np.zeros(V.n, F)
    for k, (a0, a1) in enumerate(pedras):
        m, h = math.radians((a0 + a1) / 2), math.radians(abs(a1 - a0) / 2); sai, gi, dy = solto.get(k, (rs.uniform(-torto, torto), rs.uniform(-1.6, 1.6), rs.uniform(-torto, torto))); rm = (r0 + r1) / 2 + sai; hr = (r1 - r0) / 2 * rs.uniform(.95, 1.05); px, pz = rm * math.cos(m), rm * math.sin(m); a = m - PI / 2 + math.radians(gi); dx, dz = X - px, Z - pz; u, v = dx * math.cos(a) + dz * math.sin(a), -dx * math.sin(a) + dz * math.cos(a)      # u = ao longo do arco, v = para fora
        meia = (rm - sai + v) * math.tan(h) - folga; q = quina * rs.uniform(.9, 1.5); qx, qy, qz = np.abs(u) - (meia - q), np.abs(Y - dy) - (fundo / 2 - q), np.abs(v) - (hr - q); d = (np.sqrt(np.maximum(qx, 0) ** 2 + np.maximum(qy, 0) ** 2 + np.maximum(qz, 0) ** 2) + np.minimum(np.maximum(qx, np.maximum(qy, qz)), 0) - q).astype(F); pe = d < V.D; V.D[pe] = d[pe]; U[pe], W[pe], K[pe], fr[pe] = u[pe], v[pe], k, dy - fundo / 2
    V.D += gasta * 1.5 * np.clip(V.ruido(.17, sem + 5, 2) - .26, 0, 1) + .011 * V.ruido(.11, sem + 7, 3); ru = np.zeros(V.n, F)
    for k, g in enumerate(runas if runas is not None else range(len(pedras))):
        if g is None: continue
        i = (K == k) & (Y < fr + .05); d = np.full(V.n, 9.0, F); d[i] = glifo(g, -U[i], W[i], t); s = np.maximum(d, Y - fr - .024); V.D = np.maximum(V.D, -s).astype(F); ru = np.maximum(ru, np.clip(.5 - (d - .001) / .010, 0, 1) * (Y < fr + .040))
    tom = np.concatenate([rs.uniform(0, 1, len(pedras)), [0]]).astype(F)[K]; return V.malha({'runa': ru, 'tom': tom})


def com_base(m, lugar, dedos, palma, esc=1.0):
    """leva uma mão (dedos para -z, palma para +y) para o mundo: 'dedos' e 'palma' = para onde apontam"""
    z = -np.array(dedos, F); z /= np.linalg.norm(z); y = np.array(palma, F); y -= z * (y @ z); y /= np.linalg.norm(y); M = np.stack([np.cross(y, z), y, z], 1); return ((np.asarray(m[0], F) * esc) @ M.T + np.array(lugar, F), m[1], m[2] if len(m) > 2 else {})


# ---------------------------------------------------------------- o tronco
_z = [-.10, .20, .34, .50, .75, 1.00, 1.22, 1.42, 1.58, 1.70]; _rx = [.56, .50, .47, .49, .60, .72, .79, .74, .56, .36]; _ry = [.44, .38, .35, .36, .43, .49, .50, .44, .34, .26]
def S(a, z, o=0.0):
    """ponto do tronco: a = graus (0 é a frente, + é a direita de quem olha), z = altura, o = quanto sai"""
    a, z = np.radians(np.asarray(a, float)), np.asarray(z, float); rx, ry = np.interp(z, _z, _rx), np.interp(z, _z, _ry); s, c = np.sin(a), np.cos(a); n = np.stack([s / rx, -c / ry, 0 * a + 0 * z], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); return np.stack([rx * s, -ry * c, z + 0 * a], -1) + n * np.asarray(o, float)[..., None]
def chapa(a0, a1, z0, z1, o=0.0, n=40, m=60, g=.034):
    """chapa colada no tronco. z0 e z1 podem ser funções do ângulo"""
    a = np.linspace(a0, a1, m); f = lambda z: np.array([z(q) for q in a]) if callable(z) else np.full(m, z); t = np.linspace(0, 1, n)[:, None]; return placa(S(np.broadcast_to(a, (n, m)), f(z0) + (f(z1) - f(z0)) * t, np.full((n, m), o)), g)


V = Volume((-.92, -.62, -.34), (.92, .60, 1.86), fino * 1.3); X, Y, Z = eixos_(V); rx, ry = np.interp(Z, _z, _rx), np.interp(Z, _z, _ry); V.D = np.minimum(V.D, ((np.sqrt((X / rx) ** 2 + (Y / ry) ** 2) - 1) * np.minimum(rx, ry) * .9)).astype(F); V.D = np.maximum(V.D, np.maximum(Z - 1.70, -.32 - Z)).astype(F); V.cone((-.62, .06, 1.34), (.62, .06, 1.34), .26, .26, .08); V.cone((0, .03, 1.50), (0, .0, 1.84), .23, .19, .06); V.D += .010 * V.ruido(.16, 4, 3) + .012; objeto('tronco', V.malha(), FERRO_LISO)
topo = lambda a: 1.485 - .235 * (abs(a) / 66) ** 2.3; pe_porta = lambda a: .600 + .10 * (abs(a) / 66) ** 1.4
objeto('porta', solta([chapa(1.0 * l, 64 * l, topo, pe_porta, .020, 60, 60, .040) for l in (-1, 1)]), FERRO)
# o umbral: pedras em volta das duas folhas
c_ = [S(-72, z, .035) for z in np.linspace(.62, 1.22, 5)] + [S(a, 1.555 - .285 * (abs(a) / 72) ** 2.3, .035) for a in np.linspace(-66, 66, 12)] + [S(72, z, .035) for z in np.linspace(1.22, .62, 5)]; c_ = curva(c_, 10); d_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(c_, axis=0), axis=1))]); em = lambda s: np.array([np.interp(s * d_[-1], d_, c_[:, k]) for k in range(3)]); W = Volume((-.94, -.66, .48), (.94, .10, 1.72), fino); NP = 17
for k in range(NP): a, b = em((k + .05) / NP), em((k + .95) / NP); W.viga(a, b, .062 + .010 * (k % 2) + .022 * (k == NP // 2), .070 + .012 * (k == NP // 2), .020, .0)
W.D += .006 * W.ruido(.09, 3, 3) + .022 * np.clip(W.ruido(.15, 9, 2) - .35, 0, 1); objeto('umbral', W.malha({'tom': np.clip(.5 + .8 * W.ruido(.24, 11, 1), 0, 1)}), PEDRA)
objeto('luz_porta', placa(S(np.broadcast_to(np.linspace(-1.5, 1.5, 6), (40, 6)), np.linspace(1.44, .64, 40)[:, None] * np.ones((1, 6)), np.full((40, 6), .006)), .012), m_luz('#7a4cff', 1.8))
# dobradiças, tranca e fechadura
D = []; T = []
for l in (-1, 1):
    for z in (1.265, .800):
        t = np.linspace(0, 1, 44); larg = np.interp(t, [0, .60, .74, .84, 1], [.052, .040, .078, .040, .002]); P = np.stack([S((62 - 44 * t) * l, z + larg * s, np.full(44, .062)) for s in np.linspace(-1, 1, 9)], 0); D.append(placa(P, .026)); T += [poe(gema(.022, .8, 8, .5), tuple(S(l * (62 - 44 * q), z, .088)), (90, 0, 62 * l * .7)) for q in (.08, .28, .48)]
tranca = [chapa(-47, 47, 1.090, 1.000, .085, 12, 60, .040)] + [chapa(l * 30 - 4, l * 30 + 4, 1.150, .940, .112, 20, 12, .034) for l in (-1, 1)] + [chapa(l * 45 - 3, l * 45 + 3, 1.118, .972, .112, 16, 10, .040) for l in (-1, 1)]; objeto('ferragem', solta(D + tranca), FERRO); objeto('cravos', solta(T), OURO)
yc, zc = -.49, 1.045; buraco = lambda X, Z, s=0.0: np.minimum(np.sqrt(X ** 2 + (Z - zc - .062) ** 2) - .074 - s, np.maximum(np.abs(X) - s - (.030 + .046 * np.clip((zc + .055 - Z) / .19, 0, 1)), np.maximum(Z - zc - .062, zc - .150 - s - Z)))
K = Volume((-.33, yc - .28, zc - .33), (.33, yc + .02, zc + .33), fino * .62); X, Y, Z = eixos_(K); r = np.sqrt(X ** 2 + (Z - zc) ** 2); g = np.arctan2(Z - zc, X); K.D = np.maximum(r - (.248 + .012 * np.cos(g * 8)), np.abs(Y - yc + .085) - .062).astype(F); K.D = np.minimum(K.D, np.sqrt((r - .228) ** 2 + (Y - yc + .150) ** 2) - .026).astype(F); K.D = np.minimum(K.D, np.maximum(np.abs(buraco(X, Z, .012)) - .012, np.abs(Y - yc + .150) - .022)).astype(F); K.D = np.maximum(K.D, -np.maximum(buraco(X, Z), Y - yc + .030)).astype(F); objeto('fechadura', K.malha(), OURO)
L = Volume((-.14, yc - .17, zc - .19), (.14, yc - .02, zc + .17), fino * .6); X, Y, Z = eixos_(L); L.D = np.maximum(buraco(X, Z, .004), np.abs(Y - yc + .095) - .022).astype(F); objeto('luz_fechadura', L.malha(), VIOLETA); objeto('parafusos', solta([poe(gema(.024, .8, 6, .5), (math.cos(a) * .190, yc - .146, zc + math.sin(a) * .190), (90, 0, 0)) for a in np.linspace(0, 2 * PI, 8, endpoint=False) + PI / 8]), FERRO_LISO)
# a barriga, o cinto, as chaves e o saiote de lajes
objeto('barriga', solta([chapa(-84, 84, z, z - .175, o, 16, 80, .036) for z, o in ((.66, -.010), (.535, .008), (.41, .026))]), FERRO); objeto('cinto', solta([tubo_malha_(S(np.linspace(-180, 180, 90), .255, .045), [.052, .052], 12)]), FERRO_LISO); objeto('fivela', solta([poe(aro((0, 0, 0), .098, .026, 'y', 50, 12), tuple(S(0, .255, .105))), poe(gema(.060, .7, 8, .5), tuple(S(0, .255, .115)), (90, 0, 0))] + [poe(gema(.030, .8, 6, .5), tuple(S(a, .255, .100)), (90, 0, a)) for a in (-62, -46, -30, 30, 46, 62)]), OURO)
def chave(comp=.46, r=.075, sem=0): L = [aro((0, 0, -r), r, .020, 'y', 40, 10), poe(bolota_(.034, 14, 10), (0, 0, -2 * r - .02)), tubo_([(0, 0, -2 * r), (0, 0, -2 * r - comp)], [.022, .020], 10, 4)] + [poe(gema(.024, 1.2, 6, .5), (0, 0, -2 * r - comp - .012), (180, 0, 0))]; z = -2 * r - comp; return L + [placa(np.array([[(.012 + a * w, 0, z + b) for a in (0, .5, 1)] for b in (z0, (z0 + z1) / 2, z1)]), .036) for w, z0, z1 in ((.110, .010, .046), (.075 + .03 * (sem % 2), .062, .092), (.110, .108, .140))]
arg_ = S(-40, .250, .265); objeto('chaves', solta([aro(tuple(arg_ - (0, 0, .075)), .088, .016, 'y', 50, 10)] + [poe(solta(chave(c, .066, k)), tuple(arg_ + (dx, -.030 * k, -.135)), (-13 + 4 * k, g, gz)) for k, (c, dx, g, gz) in enumerate(((.34, .03, -9, 24), (.40, -.02, 6, -22), (.28, -.07, 20, 12)))]), OURO)
Q = Volume((-1.34, -1.24, -.98), (1.34, 1.16, .30), fino * 1.3); rs = np.random.RandomState(8); TQ, KQ = np.zeros(Q.n, F), 0
for f_ in range(5):
    n_, zm, of = 11 + f_, .100 - .225 * f_, .075 + .062 * f_ + .012 * f_ ** 2; gt = np.array(mathutils.Euler((math.radians(-7 - 2 * f_), 0, 0)).to_matrix())
    for k in range(n_):
        if f_ > 1 and rs.uniform() < .10: continue
        a = (k + .5 * (f_ % 2) + rs.uniform(-.06, .06)) * 360 / n_ - 180; j_ = rs.uniform(-.020, .035)
        if abs(a) > 132: continue      # atrás é o manto
        p, p1, p2 = S(a, zm, of + j_), S(a - 180 / n_, zm, of), S(a + 180 / n_, zm, of); e = np.radians(a); x = p2 - p1; w_ = np.linalg.norm(x) / 2; x /= np.linalg.norm(x); G_ = np.stack([x, np.cross((0, 0, 1), x), (0, 0, 1)], 1) @ gt @ np.array(mathutils.Euler([math.radians(g) for g in rs.uniform(-3.5, 3.5, 3)]).to_matrix()); an_ = Q.D.copy() if False else None; Q.caixa(p + (0, 0, rs.uniform(-.012, .012)), (w_ * .955, .085 + rs.uniform(-.01, .02), .106 * rs.uniform(.94, 1.03)), .024, .0, G_)
Q.D += .011 * Q.ruido(.11, 3, 3) + .050 * np.clip(Q.ruido(.19, 9, 2) - .24, 0, 1); objeto('lajes', Q.malha({'tom': np.clip(.5 + .9 * Q.ruido(.26, 12, 1), 0, 1)}, solta=.002), PEDRA)
a = np.linspace(-150, 150, 160); objeto('forro', para_fora(pano(np.stack([S(a, z, o + .018 * np.sin(np.radians(a) * 26)) for z, o in ((.24, .02), (-.05, .05), (-.40, .14), (-.92, .30))], 0))), MANTO)

# ---------------------------------------------------------------- o manto, só atrás (z do jogo negativo)
u, t = np.meshgrid(np.linspace(-1, 1, 150), np.linspace(0, 1, 90)); w = u * (.88 + .46 * t ** .8); y = .30 + .10 * np.cos(u * PI / 2) + .20 * t + (.030 + .060 * t) * (np.sin(u * 17 + 1 + t * 1.2) + .5 * np.sin(u * 31 - t * 2)) - .16 * np.abs(u) ** 6 * (1 - t); z = 1.60 + .10 * np.cos(u * PI / 2) - t * (2.40 - .16 * lascas(u, 5, 4) * (np.abs(u) > .2)); xr, yr = np.interp(z, _z, _rx), np.interp(z, _z, _ry); y = np.maximum(y, yr * np.sqrt(np.clip(1 - (w / xr) ** 2, 0, 1)) + .075 + .03 * np.abs(np.sin(u * 17 + 1))); objeto('manto', para_fora(pano(np.stack([w, y, z], 2))), MANTO)
# ---------------------------------------------------------------- as ombreiras: pedaços de arco, com cinta de ferro
OMB = (.95, .02, 1.18); O_ = aduelas(OMB, .300, .625, .68, [(98, 121), (72, 98), (44, 72), (15, 44), (-15, 15)], 21, [4, 0, 1, 2, 3], 1.42, .028, .010, .024)
OE = aduelas(OMB, .300, .625, .68, [(98, 121), (72, 98), (44, 72), (15, 44)], 47, [2, 5, 1, 0], 1.42, .028, .010, .030, gasta=.045); LE = cacos([(OMB[0] + math.cos(math.radians(a)) * r, -.22, OMB[2] + math.sin(math.radians(a)) * r) for a, r in ((4, .50), (-8, .42), (2, .62), (-16, .55), (-22, .44), (-30, .52))], (.030, .075), 6, (.0, .06), (1, 0, -.4))      # a do outro lado perdeu a última pedra
def cinta(y, r, a0, a1, larg=.050): a = np.radians(np.linspace(a0, a1, 60)); return placa(np.array([[(OMB[0] + math.cos(q) * r, y + s, OMB[2] + math.sin(q) * r) for q in a] for s in np.linspace(-larg, larg, 7)]), .030)
C_, CE = [cinta(.02, .655, 122, -16, .066)], [cinta(.02, .655, 122, 14, .066)]; R_ = [poe(gema(.028, .8, 8, .5), (OMB[0] + math.cos(math.radians(q)) * .692, .02, OMB[2] + math.sin(math.radians(q)) * .692), (0, 90 - q, 0)) for q in (108, 85, 58, 30, 0)]
# ---------------------------------------------------------------- os braços
E, PU = np.array((1.38, .12, .70)), np.array((1.44, -.44, .60)); B0 = np.array((1.02, .03, 1.12)); e1 = E - B0; BR = [cano(tuple(B0 + e1 * a), tuple(B0 + e1 * b), r0, r1, (.3, -1, 0), 0, .03, 0, 1, 14, 50, .030) for a, b, r0, r1 in ((.80, .05, .205, .235), (.62, .34, .222, .200), (.98, .60, .200, .215))]
fo = PU - E; AN = [cano(tuple(E + fo * a), tuple(E + fo * b), r0, r1, (0, 0, 1), tp, pe_, .012, 1, 26, 60, .034) for a, b, r0, r1, tp, pe_ in ((.02, .52, .205, .250, 0, .05), (.44, .98, .250, .205, .02, .02))]; BO = [poe(aro((0, 0, 0), r, g, 'y', 60, 12), tuple(E + fo * q), (6, 0, -4)) for q, r, g in ((.02, .215, .026), (.985, .212, .030))]; CO = [poe(casca((0, 0, 0), (.25, .25, .24), 0, 84, -84, 84, 10, 1, .05, 26, 50, .036), tuple(E + (.02, .04, .0)), (0, 0, 78)), ponta(tuple(E + (.05, .22, .0)), tuple(E + (.12, .52, .10)), .085, .070, (0, 0, .05), (0, 0, 1), 14, 14)]
MI = Volume((.76, -.66, .30), (1.74, .44, 1.40), fino * 1.4); MI.tubo([tuple(B0), tuple(E)], [.185, .175], .03); MI.bola(tuple(E), .185, .03); MI.tubo([tuple(E), tuple(PU)], [.180, .175], .03)
PB = aduelas((0, 0, 0), .238, .318, .150, [(k * 36 + 2, k * 36 + 34) for k in range(10)], 31, [None] * 10, 1, .014, .006, .008); eix = fo / np.linalg.norm(fo); q_ = mathutils.Vector((0, 1, 0)).rotation_difference(mathutils.Vector([float(x) for x in eix])).to_matrix(); PB = (np.asarray(PB[0]) @ np.array(q_).T + E + fo * .50, PB[1], PB[2])
bases.DEDOS = (((-.215, .0, -.50), (.250, .175, .140), -.27, .078), ((-.075, -.030, -.560), (.285, .195, .150), -.085, .083), ((.072, -.030, -.550), (.270, .185, .150), .10, .082), ((.208, .0, -.480), (.215, .150, .125), .30, .073))
_oss = bases.ossos_da_mao; bases.ossos_da_mao = lambda curvas=(3, 17, 34): _oss(curvas)[:4] + [([np.array(q) for q in ((-.225, .02, -.16), (-.395, .0, -.300), (-.505, .015, -.455), (-.560, .075, -.585))], .086)]
MAO = mao_de_chapas(1.0, True, (((0, .01, .10), (0, .01, .34), .205, .250, .06, .06), ((0, .01, -.04), (0, .01, .16), .196, .215, .05, .05))); LV = Volume((-.70, -.30, -1.36), (.56, .62, .52), .0135); LV.tubo([(0, .01, .42), (0, .01, .28), (0, 0, .05), (0, 0, -.12)], [.200, .200, .165, .170], .05); LV.caixa((0, .005, -.32), (.255, .105, .215), .10, .08); [LV.tubo([tuple(q) for q in p], [r, r * .95, r * .86, r * .74], .035) for p, r in bases.ossos_da_mao()]; LV.D += .013; PALMA = LV.malha(); GAR = bases.garras(.17, .92, .02); LUGAR, DED, PAL, ESC = PU + fo * .10, (.07, -.80, -.60), (.02, .60, -.80), .92; MAO, GAR = [com_base(m, LUGAR, DED, PAL, ESC) for m in MAO], [com_base(m, LUGAR, DED, PAL, ESC) for m in GAR]; PALMA = com_base(PALMA, LUGAR, DED, PAL, ESC)
def par(nome, d, mat, e=None): objeto(nome, junta([(a, b, c) for a, b, c in (d, espelho(e if e is not None else d))]), mat)      # os dois lados numa peça só: assa na metade do tempo
par('ombro_pedra', O_, PEDRA2, OE); objeto('ombro_lasca', espelho(solta(LE)), PEDRA2); par('ombro_cinta', solta(C_), FERRO, solta(CE)); par('ombro_cravo', solta(R_), OURO, solta(R_[:4])); par('braco_miolo', MI.malha(), FERRO_LISO); par('braco', solta(BR), FERRO); par('antebraco', solta(AN + CO), FERRO); par('pulseira', PB, PEDRA); par('braco_ouro', solta(BO), OURO); par('palma', PALMA, FERRO_LISO); par('mao', solta(MAO), FERRO); par('garra', solta(GAR), FERRO_LISO)

# ---------------------------------------------------------------- a cabeça: elmo de portal, máscara de duas folhas e o queixo solto
C = np.array((0, .0, 2.10)); H = Volume((-.46, -.52, 1.60), (.46, .46, 2.66), fino * .9); H.bola((0, .03, 2.13), (.300, .335, .385), .02); H.bola((0, .06, 1.92), (.270, .290, .26), .10); H.cone((0, .05, 1.86), (0, .05, 1.66), .235, .260, .06); H.tubo([(0, -.29, 2.36), (0, -.16, 2.52), (0, .06, 2.565), (0, .28, 2.42), (0, .36, 2.18)], [.022, .034, .040, .034, .020], .03); H.bola((0, -.36, 2.04), (.228, .20, .330), .02, True); [H.tubo([(.300 * l, -.02, 2.26), (.312 * l, .0, 2.08), (.285 * l, -.05, 1.88)], [.018, .026, .018], .015) for l in (-1, 1)]; H.D += .004 * H.ruido(.10, 3, 3); objeto('elmo', H.malha(), FERRO_LISO)
ar = [(-.232, -.215, 1.80), (-.250, -.245, 1.98), (-.236, -.275, 2.16), (-.170, -.315, 2.315), (0, -.345, 2.405), (.170, -.315, 2.315), (.236, -.275, 2.16), (.250, -.245, 1.98), (.232, -.215, 1.80)]; objeto('elmo_ouro', solta([tubo_(ar, [.026, .030, .034, .030, .026], 11, 12)] + [poe(gema(.045, .8, 8, .5), (0, -.372, 2.425), (62, 0, 0))]), OURO)
def fresta(z): return .008 + .030 * np.clip(np.sin(PI * np.clip((z - 1.80) / .56, 0, 1)), 0, 1) ** 1.6      # sem o corte, um seno de -1e-16 virava NaN e quebrava a máscara
M_ = Volume((-.30, -.46, 1.66), (.30, -.02, 2.44), fino * .62); X, Y, Z = eixos_(M_); M_.bola((0, -.11, 2.075), (.222, .265, .325), .01); [M_.bola((l * .096, -.385, 2.120), (.066, .060, .036), .05, True) for l in (-1, 1)]; [M_.tubo([(l * .020, -.372, 2.185), (l * .095, -.355, 2.205), (l * .175, -.285, 2.170)], [.014, .020, .010], .03) for l in (-1, 1)]; [M_.bola((l * .118, -.30, 1.955), (.070, .075, .055), .05) for l in (-1, 1)]; M_.D = M_.D if LEVE else np.maximum(M_.D, -(M_.D + .055)).astype(F); M_.D = np.maximum(M_.D, np.maximum(Y + .13, 1.885 + .10 * np.abs(X) - Z)).astype(F); M_.D = np.maximum(M_.D, fresta(Z) - np.abs(X)).astype(F); M_.D += .003 * M_.ruido(.08, 3, 3); [M_.tubo(p, [.007, .005, .001], .002, 10, True) for p in ([(.03, -.375, 2.24), (.09, -.365, 2.29), (.12, -.33, 2.34)], [(-.03, -.38, 2.02), (-.10, -.36, 1.99), (-.13, -.335, 1.92)], [(.03, -.378, 2.00), (.075, -.365, 1.93)])]; objeto('mascara', M_.malha(), ROSTO)
J = Volume((-.30, -.48, 1.56), (.30, .02, 1.96), fino * .62); X, Y, Z = eixos_(J); J.bola((0, -.125, 1.835), (.205, .245, .185), .01); J.bola((0, -.300, 1.735), (.085, .085, .060), .05); J.D = J.D if LEVE else np.maximum(J.D, -(J.D + .055)).astype(F); J.D = np.maximum(J.D, np.maximum(Y + .06, Z - (1.868 + .10 * np.abs(X)))).astype(F); J.D = np.maximum(J.D, (.006 + .012 * np.clip((Z - 1.70) / .14, 0, 1)) - np.abs(X)).astype(F); J.D += .003 * J.ruido(.08, 6, 3); objeto('queixo', J.malha(), ROSTO)
objeto('breu', solta([((np.asarray(b[0]) * np.array((.185, .20, .335), F) + np.array((0, -.095, 2.02), F)), b[1], b[2]) for b in (bolota_(1.0, 30, 20),)]), BREU); zz = np.linspace(1.70, 2.35, 50); yf = lambda z: -.11 - .262 * np.sqrt(np.clip(1 - ((z - 2.075) / .325) ** 2, .02, 1)); lz = np.array([[(s * (fresta(z) + .006) * (1 if z > 1.88 else .6), (yf(z) if z > 1.88 else -.125 - .238 * math.sqrt(max(.05, 1 - ((z - 1.835) / .185) ** 2))) + .020, z) for s in (-1, -.4, .4, 1)] for z in zz]); objeto('luz_rosto', placa(lz, .010), FRIA)
objeto('gola', solta([cano((0, .03, 1.50), (0, .02, 1.72), .335, .268, (0, -1, 0), .07, .05, .0, .92, 18, 70, .036), cano((0, .03, 1.40), (0, .03, 1.56), .440, .345, (0, -1, 0), .05, .06, .0, .86, 16, 80, .036)]), FERRO)
# ---------------------------------------------------------------- a coroa: o arco que se partiu, com a pedra do meio solta no ar
for o in bpy.data.objects:
    if o.name.split('.')[0] in ('elmo', 'elmo_ouro', 'mascara', 'queixo', 'breu', 'luz_rosto'): o.scale = (.87,) * 3; o.location = (0, 0, 1.70 * .13)
CA = (0, .15, 2.07); PC = [(-24, -2), (-2, 20), (20, 42), (42, 63), (72, 93), (103, 122), (122, 143), (143, 164), (164, 185), (185, 206)]; objeto('coroa', aduelas(CA, .445, .690, .215, PC, 5, [3, 1, 5, 2, 0, 4, 2, 5, 1, 3], 1.15, .022, .008, .014, solto={4: (.150, 13, -.03)}.items(), gasta=.045), PEDRA)
objeto('coroa_lasca', solta(cacos([(CA[0] + math.cos(math.radians(a)) * r, .13, CA[2] + math.sin(math.radians(a)) * r) for a, r in ((66, .66), (69, .76), (97, .62), (100, .74), (98, .84), (68, .56))], (.030, .062), 4, (.0, .05), (0, 0, 1))), PEDRA)
objeto('coroa_ferro', solta([placa(np.array([[(CA[0] + math.cos(math.radians(q)) * .427, CA[1] + s, CA[2] + math.sin(math.radians(q)) * .427) for q in np.linspace(a0, a1, 60)] for s in np.linspace(-.075, .075, 7)]), .026) for a0, a1 in ((-24, 60), (106, 206))]), FERRO)

importancia(tronco=(.35, .4), porta=(1.3, 1.3), luz_porta=(.25, .4), ferragem=(1.2, 1.2), cravos=(.5, .6), fechadura=(1.5, 1.7), luz_fechadura=(.4, .6), parafusos=(.5, .6), barriga=(.8, .9), cinto=(.5, .6), fivela=(.7, .8), chaves=(10, 1.2), lajes=(1.6, .85), forro=(.3, .3), manto=(.6, .35), ombro_pedra=(2.2, 1.8), ombro_cinta=(1.1, .8), ombro_cravo=(.4, .5), ombro_lasca=(.5, .5), braco_miolo=(.55, .4), braco=(1.2, .8), antebraco=(1.9, 1.1), pulseira=(1.1, .6), braco_ouro=(1, .7), palma=(1.2, .6), mao=(4.0, 1.3), garra=(3, .7), elmo=(1.1, 1.1), elmo_ouro=(3, 1.1), mascara=(1.8, 2.2), queixo=(1.0, 2.0), breu=(.2, .2), luz_rosto=(.5, .9), gola=(.7, .8), coroa=(2.2, 2.0), coroa_lasca=(.5, .6), coroa_ferro=(.6, .7))
[bpy.data.objects[n].__setitem__('escondido', 1) for n in ('lajes', 'umbral')]
if not LEVE:
    luz('POINT', (0, -.95, 1.08), (0, 0, 0), 5, '#8a5cff', .08); luz('POINT', (0, -.85, 2.06), (0, 0, 0), 3, '#8aa4ff', .05); vitrine((0, 0, 1.25), 2.0, .95, c_borda='#a8b8ff', c_borda2='#a070ff', mundo='#1c1a2c')
fotografa(arg('saida', '/tmp/guardiao.png'), int(arg('w', '700')), int(arg('h', '760')), (0, 0, 1.03), float(arg('vista', '4.0')), int(arg('am', '12')), float(arg('lado', '0')), float(arg('cima', '-4')), .35, 'AgX')
