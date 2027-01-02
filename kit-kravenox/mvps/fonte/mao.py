# Uma mão colossal que desce, saindo de uma rachadura no ar: dedos longos, pele de noite sem estrela, partes do contorno que somem. As pontas dos dedos tocam o chão.
#   $PY mao.py --ver=/tmp/m.png [--px=420 --am=8 --passo=.032]        $PY mao.py --glb=PASTA
import functools
from figura import *; from monta import _co
h = float(arg('passo', '.0210')); limpa(); rs = np.random.RandomState(23); ALT = 6.0

# ---------------------------------------------------------------- a mão: osso grande, junta nodosa, tendão esticado
V = vol((-2.45, -1.75, -.05), (2.45, 1.60, 5.60), h); PUL = [(0, 1.20, 5.05), (.02, .72, 4.92), (.03, .32, 4.40), (.02, .14, 3.95)]; V.tubo(PUL, [.46, .43, .37, .40], .10)
NOS = [(-.66, -.06, 2.98), (-.22, -.15, 2.80), (.22, -.15, 2.82), (.62, -.03, 3.02)]; V.bola((0, .08, 3.55), (.66, .27, .66), .20)
for x, y, z in NOS: V.tubo([(x * .30, .16, 4.18), (x * .72, .02, 3.60), (x, y, z)], [.17, .165, .19], .10); V.bola((x, y - .02, z), (.225, .225, .215), .06)
DED = [[(-.66, -.06, 2.98), (-1.16, -.66, 2.28), (-1.44, -.80, 1.20), (-1.34, -.50, .42)], [(-.22, -.15, 2.80), (-.46, -.94, 2.08), (-.60, -1.20, 1.06), (-.52, -.92, .40)], [(.22, -.15, 2.82), (.46, -.98, 2.14), (.60, -1.28, 1.10), (.54, -1.00, .40)], [(.62, -.03, 3.02), (1.12, -.62, 2.40), (1.40, -.80, 1.34), (1.34, -.52, .46)], [(-.50, .12, 3.80), (-1.22, .02, 3.42), (-1.84, -.34, 2.72), (-2.02, -.60, 1.96)]]
UN = []; FIM = [(-1.20, -.20, .0), (-.42, -.60, .0), (.44, -.68, .0), (1.20, -.22, .0), (-1.96, -.72, 1.30)]
for i, P in enumerate(DED):
    k = 1.0 if i < 4 else 1.10; P = [p3(*q) for q in P]
    for a, b, ra, rm, rb in zip(P[:-1], P[1:], (.170, .158, .140), (.140, .122, .112), (.158, .140, .105)): V.tubo([tuple(a), tuple((a + b) / 2), tuple(b)], [ra * k, rm * k, rb * k], .05, 6)
    for q, r in zip(P[1:3], (.192, .170)): V.bola(tuple(q), r * k, .05)
    [V.tubo([tuple(P[j] + (P[j + 1] - P[j]) * t + p3(0, .0, 0)) for t in (.1, .5, .9)], [.05, .04, .05], .05, 3) for j in range(3)]; d = unit(p3(*FIM[i]) - P[3]); UN.append(espinho(tuple(P[3] - d * .10), FIM[i], .088 * k, tuple(p3(0, -.06, .02)), 14, 10))
# tendões no dorso e pregas nas juntas
for (x, y, z), P in zip(NOS, DED): V.tubo([(x * .25, .36, 4.30), (x * .60, .31, 3.75), (x * .92, .19, 3.16), (x * 1.06, .10, 2.94)], [.045, .050, .052, .03], .05)
for P in DED:
    for q0, q1, q2 in ((P[0], P[1], P[2]), (P[1], P[2], P[3])): a, b, c = p3(*q0), p3(*q1), p3(*q2); e = unit(c - a); n = unit(b - (a + c) / 2); s_ = unit(np.cross(e, n)); [V.tubo([tuple(b + e * dz + n * .155 * math.cos(w) + s_ * .175 * math.sin(w)) for w in np.linspace(-.9, .9, 6)], [.004, .013, .013, .004], .012, 3, True) for dz in (-.060, -.02, .025, .065)]
X, Y, Z = np.meshgrid(*V.eixos, indexing='ij', sparse=True); LIS = V.D.copy()
# o contorno que some: mordidas de nada, com beirada rasgada
FD = np.zeros(V.n, F); N1 = V.ruido(.62, 5, 3); CORTE = [((.98, -.18, 3.45), .48), ((1.40, -.84, 1.72), .30), ((-.56, .44, 4.10), .40), ((.56, -1.26, .84), .20), ((-1.66, -.22, 2.98), .22), ((-1.46, -.62, .88), .20), ((.34, .86, 4.60), .34), ((-.52, -1.12, 1.66), .16)]
for c, r in CORTE: d = np.sqrt((X - c[0]) ** 2 + (Y - c[1]) ** 2 + (Z - c[2]) ** 2) - r + .34 * r * 2 * N1; V.D = np.maximum(V.D, -d).astype(F); FD = np.maximum(FD, np.clip(1 - d / .17, 0, 1)).astype(F)
LISAS['mao'] = [V.malha(solta=.002)[:2]]; V.D += (.010 * V.ruido(.16, 3, 3) + .005 * V.ruido(.05, 9, 2)).astype(F)
def m_noite():
    """pele de noite sem estrela: quase preta, um azul fundo só na quina; perto do que some, vira nada com um fio de luz fria"""
    m = Material('noite'); n1, n2, n3 = m.barulho(1.6, 7, .64, .8), m.barulho(17, 7, .70), m.barulho(60, 5, .6); q = m.quina(); x = m.mistura(m.faixa(n1, .30, .72), cor('#020206'), cor('#0b0d1e')); x = m.mistura(m.faixa(q, .515, .62, 0, .85), x, cor('#3a4378')); x = m.mistura(m.faixa(q, .36, .48, .85, 0), x, cor('#000001')); f = m.faixa(m.atributo('fenda'), .05, .95); x = m.mistura(m.conta('MULTIPLY', f, .95), x, cor('#000000')); k = m.conta('MULTIPLY', m.faixa(m.conta('ABSOLUTE', m.conta('SUBTRACT', m.conta('ADD', m.atributo('fenda'), m.conta('MULTIPLY', m.conta('SUBTRACT', n2, .5), .55)), .52)), .10, .0), m.faixa(n1, .35, .6, .2, 1))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(n2, .3, .7, .55, .80), 'Specular IOR Level': .30, 'Emission Color': cor('#4a3cff'), 'Emission Strength': m.conta('MULTIPLY', k, .55), 'Normal': m.relevo(m.conta('ADD', n2, m.conta('MULTIPLY', n3, .5)), .35, .012)}).outputs[0])
NOITE = m_noite(); objeto('mao', V.malha({'fenda': FD}, solta=.002), NOITE); objeto('unhas', junta(UN), m_chifre('#020205', '#10121f', '#59629a', .5)); L = []
for c, r in CORTE:      # o que sobra da beirada: lascas indo embora
    for k in range(int(20 * r) + 2): d = unit(rs.normal(0, 1, 3) * (1, .8, 1) + np.array(c) * (.5, .2, 0)); p = np.array(c) + d * r * rs.uniform(.55, 1.55); t = rs.uniform(.028, .085) * (1.25 - .5 * np.linalg.norm(p - c) / r); L.append(cristal(tuple(p - d * t), tuple(p + d * t * 1.3 + rs.normal(0, t * .5, 3)), t * .62, 4, rs.randint(999), .5, .6))
objeto('lascas', solta(L), m_caco('#010104', '#0d1024', veio='#3a2cff', forca=.5, raiz=.30, fio='#4e5a9c', f_fio=.8, claro='#a8b0ff'), False)

# ---------------------------------------------------------------- a rachadura no ar: inclinada para quem olha, com o fundo sem fundo
CR = p3(0, 1.02, 5.02); NR = unit(p3(0, -1, .62)); UR = p3(1, 0, 0); WR = np.cross(UR, NR); WR = WR if WR[2] > 0 else -WR; no_ar = lambda x, y, o=0.0: CR + UR * x + WR * y + NR * o; rz = np.random.RandomState(41)
def contorno():      # a boca do rasgo: comprida, torta, com lascas de tamanhos diferentes (nada de estrela)
    P = []
    for lado in (1, -1):
        x = -2.15
        while x < 2.15: u = x / 2.25; y = (.70 * (1 - abs(u) ** 1.7) + .05) * (1 + rz.uniform(-.24, .20)) + (rz.uniform(.10, .30) if rz.uniform() < .22 else 0); P.append((lado, x + rz.uniform(-.05, .05), lado * y + .16 * math.sin(x * 1.3) + .05 * x)); x += rz.uniform(.12, .34)
    a = [(x, y) for l, x, y in P if l > 0]; b = [(x, y) for l, x, y in P if l < 0][::-1]; return np.array([(-2.42, -.24)] + a + [(2.46, .36)] + b)
BO = contorno(); n = len(BO); CE_ = p3(0, .05, 0)[:2]
def anel(r0, r1, o0, o1, c0, c1, sub=5, lin=5):
    i = np.arange(n * sub); k, t = i // sub, (i % sub) / sub; B = BO[k] * (1 - t[:, None]) + BO[(k + 1) % n] * t[:, None]; s_ = np.linspace(0, 1, lin); return pano(np.array([[no_ar(*(CE_ + (q - CE_) * (r0 + (r1 - r0) * w)), o0 + (o1 - o0) * w) for q in B] for w in s_]), comp=np.repeat(np.linspace(c0, c1, lin)[:, None], len(B), 1), fecha=True)
AN = ((1.0, .90, .0, -.03, 1.0, .72), (.90, .34, -.03, -.40, .55, .0), (.34, .02, -.40, -.48, .0, .0)); leve_ = [anel(*q, sub=1, lin=2) for q in AN]; LEVES['rasgo'] = (np.concatenate([q[0] for q in leve_]), np.concatenate([np.asarray(q[1]) + z for q, z in zip(leve_, np.cumsum([0] + [len(q[0]) for q in leve_[:-1]]))]))
def m_rasgo():
    m = Material('rasgo'); k = m.atributo('comp'); n_ = m.barulho(2.4, 8, .68, 2.2); b = m.conta('MULTIPLY', m.conta('POWER', m.faixa(k, .60, 1.0), 1.8), m.faixa(n_, .25, .65, .45, 1.0)); f = m.conta('MULTIPLY', m.faixa(k, .0, .50), m.conta('POWER', m.faixa(n_, .46, .82), 1.8)); return m.liga(m.no('BsdfPrincipled', {'Base Color': cor('#020108'), 'Roughness': .8, 'Specular IOR Level': .1, 'Emission Color': m.mistura(b, cor('#3a1ec8'), cor('#d6ceff')), 'Emission Strength': m.conta('ADD', m.conta('MULTIPLY', b, 1.9), m.conta('MULTIPLY', f, .40))}).outputs[0])
objeto('rasgo', solta([anel(*q) for q in AN]), m_rasgo()); RA = []
def trinca(P, r):      # fita fina que afina até sumir
    P = np.array(P); c = np.array([no_ar(*q, .01) for q in P]); d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); w = np.stack([UR * -q[1] + WR * q[0] for q in d]); t = np.linspace(0, 1, len(P)); g = (r * (1 - t) ** .75 + .003)[:, None]; RA.append(placa(np.stack([c - w * g, c, c + w * g], 1), .010))
for k in rz.choice(np.arange(n), 15, replace=False).tolist() + [0, len([1 for q in BO if q[1] > -9]) // 2]:
    q = BO[k].copy(); d = unit(q - CE_ + rz.uniform(-.25, .25, 2)); P = [q - d * .04]; L_ = rz.uniform(.35, .95)
    for z in range(5): d = unit(d + rz.uniform(-.75, .75, 2)); P.append(P[-1] + d * L_ / 5)
    trinca(P, .026)
    if L_ > .6: z = P[2]; d2 = unit(unit(P[3] - P[1]) @ np.array([[.5, .86], [-.86, .5]]) * (1 if k % 2 else 1)); trinca([z, z + d2 * .12, z + d2 * .20 + rz.uniform(-.06, .06, 2), z + d2 * .32], .014)
objeto('trincas', solta(RA), m_luz('#9c90ff', 1.3)); VI = []
for i in range(15):      # cacos de ar quebrado, boiando perto da beirada
    q = BO[rz.randint(n)]; c = no_ar(*(CE_ + (q - CE_) * rz.uniform(1.06, 1.38)), rz.uniform(-.05, .40)); t = rz.uniform(.08, .20); g = rz.uniform(0, 2 * PI); u_, v_ = UR * math.cos(g) + WR * math.sin(g), -UR * math.sin(g) + WR * math.cos(g); R_ = np.array(mathutils.Euler(rz.uniform(-.8, .8, 3)).to_matrix()); e = [R_ @ x for x in (u_ * t * rz.uniform(1.0, 2.0), v_ * t * rz.uniform(.35, .9), -u_ * t * rz.uniform(.4, .9), -v_ * t * rz.uniform(.2, .7))]; nn = unit(np.cross(e[0] - e[2], e[1] - e[3])) * .016; VI.append((np.array([c + x for x in e] + [c + nn, c - nn]), np.array([(j, (j + 1) % 4, 4) for j in range(4)] + [((j + 1) % 4, j, 5) for j in range(4)]), {'comp': np.array([0, 0, 0, 0, 1, 1.0])}))
objeto('vidros', solta(VI), m_caco('#04030c', '#161430', veio='#5c4cf0', forca=.9, raiz=.34, fio='#9890e0', f_fio=.8, claro='#cfc8ff'), False)

P = np.concatenate([_co(o) for o in bpy.data.objects if o.type == 'MESH']); z0 = min(q[2] for q in FIM[:4]); K_ = ALT / P[:, 2].max(); arruma(lambda v, n: v * K_)
if __name__ == '__main__':
    print('peças', len(bpy.data.objects), 'escala', round(K_, 4), 'caixa', (P.min(0) * K_).round(2), (P.max(0) * K_).round(2))
    if arg('glb'):
        exporta('mvp_mao', arg('glb'), None, dict(mao=5600, unhas=190, lascas=900, trincas=420, vidros=130), [(('mao', 'unhas'), .050), (('rasgo',), .020), (('trincas', 'vidros', 'lascas'), .008)], (), dict(mao=1.0, rasgo=.55, trincas=.7, vidros=.8, lascas=.6), (), int(arg('tex', '1024')), {}, None, 1.0, sim=(), fundo=.40)
    if arg('ver'): confere_e_mostra(arg('ver'), int(arg('px', '420')), int(arg('am', '8')))
