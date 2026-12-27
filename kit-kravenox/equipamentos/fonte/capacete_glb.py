# O capacete que aparece na cabeça do herói: a mesma escultura do ícone vira uma casca leve, com a cor e o brilho assados numa textura só.
#   $PY capacete_glb.py --peca=krav20_capacete --saida=/tmp/c3 [--cota=2800 --tex=512]        O Rone (26/12/2026): "alguma chance desses hat lindos
#   quando equipados mudar a aparência". Medida combinada com a conversa do MMO: origem no meio da cabeça, na altura da barra; +Y para cima e +Z para a frente
#   (o exportador vira o eixo); raio 1 = a volta da cabeça com o cabelo nessa altura. O vão do rosto fica livre: quem aparece ali é o herói.
import sys, os, math, time; T0 = time.time(); AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
import numpy as np, bpy, bmesh, mathutils; from scipy import ndimage; from scipy.spatial import cKDTree
from fazer import PECAS; from forja import arg, limpa
F = np.float32; lin = lambda c: np.where(c <= .04045, c / 12.92, ((np.maximum(c, 0) + .055) / 1.055) ** 2.4); srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-7) ** (1 / 2.4) - .055)
# por peça: z0 = altura da barra na escultura; esc = (x, frente, cima) para a cabeça ficar redonda de raio 1; fora = o que não vai (o escuro de dentro, os olhos do ícone)
# casca = nomes que viram uma casca só (os outros são só simplificados); cota = triângulos de cada grupo; vox = o grão da casca
CAB = dict(np.load(AQ + '/cabecas.npz')); CENTRO = -.30; CAB['gente'] = np.maximum.reduce([CAB[k] for k in ('lyra', 'seraphyne', 'erya', 'mae')]); CAB['fera'] = np.maximum(CAB['kravenox'], CAB['thornox'])      # os dois tipos de cabeça do jogo
def na_grade(g, t, p):      # lê uma grade (altura -60 a 90 graus, volta de -180 a 180) nas direções pedidas
    n, m = g.shape; y = np.clip((np.degrees(p) + 60) / 150 * (n - 1), 0, n - 1); x = (t + math.pi) / (2 * math.pi) * m - .5; return ndimage.map_coordinates(np.concatenate([g[:, -2:], g, g[:, :2]], 1), [y, np.mod(x, m) + 2], order=1, mode='nearest')
def polar(v): d = v - (0, 0, CENTRO); r = np.linalg.norm(d, axis=1); return np.arctan2(d[:, 0], -d[:, 1]), np.arcsin(np.clip(d[:, 2] / np.maximum(r, 1e-6), -1, 1)), r, d / np.maximum(r, 1e-6)[:, None]
def miolo_do_elmo(C):
    """o lado de dentro do elmo do ícone, na mesma grade da cabeça"""
    from scipy.interpolate import griddata; from bases import no_elmo; a, z = np.meshgrid(np.linspace(-math.pi, math.pi, 120), np.linspace(-1.0, .995, 90)); s = (no_elmo(a, z, -.045, .0).reshape(-1, 3) - (0, 0, C['z0'])) * C['esc']; t, p, r, _ = polar(s); T = np.concatenate([t - 2 * math.pi, t, t + 2 * math.pi]); P = np.tile(p, 3); R = np.tile(r, 3); gt = (np.arange(96) + .5) / 96 * 2 * math.pi - math.pi; gp = np.radians(np.linspace(-60, 90, 60)); GT, GP = np.meshgrid(gt, gp); g = griddata((T, P), R, (GT, GP), 'linear'); f = griddata((T, P), R, (GT, GP), 'nearest'); return np.where(np.isnan(g), f, g)
def veste(v, C, G):
    """o mesmo elmo, moldado na cabeça do herói: a pele no lugar do miolo, e tudo o que estava por fora continua por fora"""
    t, p, r, d = polar(v); o = r - na_grade(G, t, p); o = np.minimum(o, .16) * C.get('sai', .85) + np.maximum(o - .16, 0) * C.get('longe', 1.0)      # a placa cola na pele; o espinho guarda o tamanho dele
    return np.array((0, 0, CENTRO)) + d * (na_grade(CAB[C['heroi']], t, p) * (1 + C.get('folga', .03)) + o)[:, None]
ELMO_ = dict(z0=.10, esc=(1.50, 1.24, 1.06), fora=('breu', 'sphere'), miolo=True)
def _anel(z, raio):      # chapéu aberto (faixa, tiara, coroa): empurra tudo para fora do cabelo, na altura de cada ponto
    def f(v, C):
        x, y, h = v.T; a = np.arctan2(x, -y); r = np.hypot(x, y); g = CAB[C['heroi']]; alt = np.clip(h, -1.6, z + .05); R = np.full(len(v), .5)
        for _ in range(14): ph = np.arctan2(alt - CENTRO, R); R = na_grade(g, a, ph) * np.cos(ph)      # raio da cabeça nessa altura
        R = np.where(h > z, np.maximum(R, 0), R); n = R * (1 + C.get('folga', .03)) + (r - raio); n = np.where(r < raio * .55, r * R / raio, n); return np.stack([np.sin(a) * n, -np.cos(a) * n, h], 1)
    return f
def pele(C, a, z, o=0.0):
    """ponto na pele (ou no cabelo) no ângulo a (0 = frente) e na altura z, o = quanto para fora"""
    a, z = np.broadcast_arrays(np.asarray(a, float), np.asarray(z, float)); g = CAB[C['heroi']]; R = np.full(a.shape, .5)
    for _ in range(16): ph = np.arctan2(z - CENTRO, R); R = na_grade(g, a.ravel(), ph.ravel()).reshape(a.shape) * np.cos(ph)
    if C.get('reto') and (z < C['reto']).any():      # máscara: do nariz para baixo ela desce reta, em vez de afundar no queixo e no cabelo
        zr = C['reto']; Rz = np.linalg.norm(pele({**C, 'reto': None, 'folga': 0}, a, np.maximum(z, zr))[..., :2], axis=-1); R = np.where(z < zr, np.maximum(R, Rz * (1 - .10 * (zr - np.minimum(z, zr)))), R)
    n = R * (1 + C.get('folga', .03)) + o; return np.stack([np.sin(a) * n, -np.cos(a) * n, z], -1)
def barra(C, a):
    """altura da barra de baixo em cada ângulo (graus): com máscara, a frente desce até o queixo e as bochechas sobem para a nuca"""
    J = C['janela']; return np.interp(a, [70, 80, 96, 108], [J['frente'], J['frente'] * .82 + J['fundo'] * .18, J['fundo'] * .85 + J['frente'] * .15, J['fundo']]) if 'frente' in J else np.full(np.shape(a), float(J['fundo']))
def campo(p, C, stub=0.0):
    """quanto falta para o corte: positivo fica, negativo sai (a janela do rosto e tudo o que passa do pescoço)"""
    J = C['janela']; a = np.abs(np.degrees(np.arctan2(p[:, 0], -p[:, 1]))); topo = np.interp(a / J['ang'], [0, .22, .45, .66, .84, .93, .98, 1.0], J['topo'] + np.array([.075, .062, .020, -.002, -.030, -.10, -.22, -.60])) - stub
    s = np.maximum(p[:, 2] - topo, np.radians(a - J['ang'] + .4) * np.hypot(p[:, 0], p[:, 1])); m = J.get('mascara'); s = np.maximum(s, m - p[:, 2]) if m else s; return np.minimum(s, p[:, 2] - barra(C, a))
def recorta(o, C, stub=0.0, sobra=.06):
    """corte grosso: tira só as faces bem para dentro da janela (o corte fino vem no fim, em apara)"""
    me = o.data; n = len(me.polygons); c = np.empty(n * 3, F); me.polygons.foreach_get('center', c); w = campo(c.reshape(-1, 3), C, stub) < -sobra
    if not w.any(): return
    bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[bm.faces[i] for i in np.nonzero(w)[0]], context='FACES'); bm.to_mesh(me); bm.free(); me.update()
def apara(o, C, stub=0.0):
    """27/12: corte fino na malha já leve: parte cada triângulo na linha certa, senão a beirada sai em dente de serra"""
    me = o.data; v = malha(o); T = np.array([list(q.vertices) for q in me.polygons], int); s = campo(v, C, stub)
    if not len(T) or (s[T] >= 0).all(): return
    V = [tuple(q) for q in v]; L = []; feito = {}
    def meio(a, b):
        k = (min(a, b), max(a, b))
        if k not in feito:
            x, y = v[k[0]].astype(float), v[k[1]].astype(float); f0, f1 = s[k[0]], s[k[1]]
            for _ in range(12):      # acha o ponto da linha dentro da aresta
                m = (x + y) / 2; f = float(campo(m[None], C, stub)[0]); (x, f0), (y, f1) = ((m, f), (y, f1)) if f * f0 > 0 else ((x, f0), (m, f))
            feito[k] = len(V); V.append(tuple((x + y) / 2))
        return feito[k]
    for q in T:
        d = s[q] >= 0
        if d.all(): L.append(tuple(q)); continue
        if not d.any(): continue
        P = []
        for k in range(3):
            a, b = q[k], q[(k + 1) % 3]
            if s[a] >= 0: P.append(a)
            if (s[a] >= 0) != (s[b] >= 0): P.append(meio(a, b))
        L += [(P[0], P[k], P[k + 1]) for k in range(1, len(P) - 1)]
    m = bpy.data.meshes.new('aparada'); m.from_pydata(V, [], [tuple(int(z) for z in q) for q in L]); m.validate(); m.update(); o.data = m; o.matrix_world = mathutils.Matrix.Identity(4)
def no_casco(C, a, z, o=0.0):
    """ponto em cima do casco inteiro (antes do corte): a beirada nova assenta nele, e não na pele, para não sobrar fresta"""
    dg = bpy.context.evaluated_depsgraph_get(); B = [mathutils.bvhtree.BVHTree.FromObject(q, dg) for q in INTEIRO if q.name.startswith('x_') and 'tampa' not in q.name]; pe = np.linalg.norm(pele(C, a, z)[:, :2], axis=1); R = np.full(len(a), np.nan)
    for i, (x, h) in enumerate(zip(a, z)):
        d = np.array((math.sin(x), -math.cos(x), 0)); D = [q.ray_cast(mathutils.Vector(d * 3 + (0, 0, float(h))), mathutils.Vector(-d))[3] for q in B]; D = [3 - q for q in D if q is not None and 3 - q > pe[i] - .03]
        if D: R[i] = max(D)
    ok = ~np.isnan(R); R = np.interp(np.arange(len(R)), np.nonzero(ok)[0], R[ok]) if ok.any() else pe + .08; R = np.minimum(R, pe + .30); k = np.pad(R, 3, mode='edge'); R = np.convolve(k, np.ones(7) / 7, 'valid'); R = np.maximum(R, pe + .03) + o; return np.stack([np.sin(a) * R, -np.cos(a) * R, z], -1)
def rima(C):
    """a beirada nova: um tubo em volta da janela e outro na barra de trás"""
    from forja import solta; from bases import tubo_malha_; from oficina import objeto as ob, curva; bpy.context.view_layer.update(); J = C['janela']; A = math.radians(J['ang']); tp, fu = J['topo'], J['fundo']; r = C.get('r_rima', .050); m = J.get('mascara'); q = [(-A, m or fu), (-A * 1.0, (m or fu) * .55), (-A * .98, tp - .22), (-A * .84, tp - .03), (-A * .45, tp + .02), (0, tp + .075)]; P = curva([(a, z, 0) for a, z in q + [(-a, z) for a, z in q[-2::-1]]], 10); b = np.linspace(-math.pi, math.pi, 121) if m else np.linspace(A, 2 * math.pi - A, 60); zb = barra(C, np.abs(np.degrees((b + math.pi) % (2 * math.pi) - math.pi)))
    L = [tubo_malha_(no_casco(C, P[:, 0], P[:, 1], -.015), [r * .9, r, r, r, r * .9], 10), tubo_malha_(no_casco(C, b, zb, -.015), [r * .9, r * .9], 9)]
    if m: g = np.linspace(-A, A, 40); L += [tubo_malha_(no_casco(C, g, np.full(40, m), -.01), [r * .8, r * .8], 9)]
    ob('rima', solta(L), C['rima']())
def _fora_da_pele(v, C, o):      # pano que veste: o lado de fora passa da pele e o de dentro vai junto, com a mesma grossura (senão os dois se encostam e a pintura sai preta)
    a = np.arctan2(v[:, 0], -v[:, 1]); r = np.hypot(v[:, 0], v[:, 1]); z = v[:, 2]; m = np.linalg.norm(pele(C, a, np.clip(z, -1.4, 1.2), o)[:, :2], axis=1); I = np.clip(((a + math.pi) / (2 * math.pi) * 60).astype(int), 0, 59); K = np.clip(((z + 1.8) / 3.6 * 48).astype(int), 0, 47); g = np.zeros((48, 60)); np.maximum.at(g, (K, I), r); g = ndimage.gaussian_filter(ndimage.maximum_filter(g, 3, mode=('nearest', 'wrap')), 1.0, mode=('nearest', 'wrap'))
    d = np.maximum(m - g[K, I], 0) * np.clip((.80 - z) / .30, 0, 1); n = r + d; w = v.copy(); w[:, 0], w[:, 1] = np.sin(a) * n, -np.cos(a) * n; return w
def _laco_atras(n, v):      # o laço da Lyra vai para trás da cabeça, prendendo o cabelo
    if n in ('fita', 'desfiado', 'no', 'bordado', 'gota'): q = np.ones(len(v), bool)
    elif n == 'fio': q = (v[:, 2] > .12) & (v[:, 1] < -.95)
    else: return v
    w = v.copy(); w[q] = (v[q] * (-1, -1, 1)) + (.30, .10, .10); return w
def _m(nome, *a, **k):      # material só na hora (a cena é limpa antes)
    def f(): import rbase; return getattr(rbase, nome)(*a, **k)
    return f
def _boca(desce):      # a boca costurada do ícone desce até a boca do herói, sem mudar a distância da pele; a faixa do pescoço sai
    def f(v, C):
        a = np.arctan2(v[:, 0], -v[:, 1]); z = v[:, 2]; ra = lambda h: np.linalg.norm(pele(C, a, np.clip(h, -1.9, 1.2))[:, :2], axis=1); k = np.clip((-.30 - z) / .12, 0, 1) * np.clip((1.9 - np.abs(a)) / .35, 0, 1); h = z - desce * k; r = np.hypot(v[:, 0], v[:, 1]); n = np.where(k > 0, ra(h) + np.clip(r - ra(z), .02, .30), r); return np.stack([np.sin(a) * n, -np.cos(a) * n, h], 1)
    return f
def _sem_pescoco(n, v): w = v.copy(); w[:, 2] -= 9.0 * ((v[:, 2] < -.45) & (n == 'faixas')); return w
sys.path.insert(0, os.path.join(AQ, '..', '..', 'reliquias', 'fonte'))
ACO, OURO, FERRO = _m('m_ferro', '#23262c', '#5a6068', '#e6ebf2', rug=(.20, .40)), _m('m_ouro', '#6e420e', '#cc8a26', '#ffd070', zinabre=.05), _m('m_ferro', '#120c0c', '#3a2a28', '#b8a098', rug=(.25, .5))
G_ = dict(ELMO_, dois_lados=True, z0=.24, fora=('breu', 'sphere', 'fenda', 'furo'), heroi='todos', janela=dict(ang=61, topo=-.05, fundo=-.66), vox=.030, fecha=.030, folga=.035, sai=.80, metal=.16, claro=.74, sat=1.3, brilho=1.0, rima=ACO)      # os que servem em qualquer herói
BOCA_ = dict(G_, tinta={'faixas': 3.2, 'linha': 4.0}, casca=('elmo',), avesso=('faixas',), ajeita=_sem_pescoco, cota={'casca': 1100, 'faixas': 460, 'linha': 200, 'rima': 460}, r_rima=.034, metal=.10, claro=1.0, rima=_m('m_couro', '#0c0c10', '#2a2a30', '#6a6a74'))
CFG = {
    'coroa_sepulcral': dict(z0=.74, esc=(1.46, 1.17, 1.28), fora=('caveira', 'cranio', 'sphere', 'osso', 'dentes', 'mandibula'), heroi='todos', molda=_anel(.05, .97), avesso=('coroa',), cota={'coroa': 1900, 'pedra': 30, 'engaste': 180}, metal=.35, claro=1.0, sat=1.3, brilho=1.0, folga=.03),
    'elmo_entre': dict(G_, casca=('chapas',), toco={'grade': .17}, cota={'casca': 1100, 'grade': 420, 'rima': 420}),
    'coroa_templo': dict(G_, casca=('chapas',), cota={'casca': 800, 'bronze': 260, 'espinhos': 1150, 'rima': 330}, rima=_m('m_ouro', '#3a2010', '#8a5a2a', '#e0b070', zinabre=.2)),
    'capuz_leitor': dict(dois_lados=True, z0=.46, esc=(2.05, 1.66, 1.42), fora=('sphere', 'fecho', 'marcador', 'beirada', 'costura'), avesso=('capuz',), heroi='todos', janela=dict(ang=58, topo=.27, fundo=-.92), molda=lambda v, C: _fora_da_pele(v, C, .05), casca=('capuz',), vox=.036, cota={'casca': 1500, 'rima': 420}, metal=.0, claro=1.15, brilho=1.0, folga=.04, rima=_m('m_couro', '#120904', '#3a2012', '#8a6040')),
    'elmo_semrosto': dict(G_, janela=dict(ang=61, topo=.035, fundo=-.66), fora=('breu', 'sphere', 'espelho'), casca=('chapas',), avesso=('aros',), cota={'casca': 1000, 'aros': 820, 'pano': 60, 'rima': 380}, metal=.30, sat=1.15, claro=.66),
    'elmo_escolha': dict(G_, janela=dict(ang=61, topo=.015, fundo=-.66), casca=('chapas',), avesso=('asa',), cota={'casca': 1000, 'asa': 330, 'chifre': 90, 'ouro': 420, 'rima': 360}, rima=OURO, metal=.15, claro=.92),
    # a máscara fica na boca e os olhos ficam livres: as duas cabeças do jogo têm a boca em alturas diferentes, por isso são dois arquivos
    'elmo_sem_boca': dict(BOCA_, claro=1.25, reto=-1.05, heroi='gente', molda=_boca(.62), janela=dict(ang=61, topo=-.05, fundo=-.66, mascara=-1.16, frente=-1.62)),
    'elmo_sem_boca_fera': dict(BOCA_, reto=-.95, peca='elmo_sem_boca', heroi='fera', molda=_boca(.42), janela=dict(ang=61, topo=-.05, fundo=-.66, mascara=-1.00, frente=-1.46)),
    'elmo_eclipse': dict(G_, casca=('casca',), rigido=('lua', 'coroa', 'chamas'), redondo='lua', fora=('breu', 'sphere', 'mandibulas', 'dentes'), cota={'casca': 1050, 'chifres': 420, 'lua': 120, 'coroa': 160, 'chamas': 220, 'rima': 330}, rima=_m('m_ferro', '#1a0406', '#5a141a', '#e08a80', rug=(.2, .4)), metal=.2),
    'elmo_gigante_cinzas': dict(G_, casca=('ferro',), cota={'casca': 1100, 'chifres': 260, 'aco': 460, 'rima': 330}, metal=.15),
    'elmo_guardiao': dict(G_, casca=('aco',), avesso=('ouro',), cota={'casca': 1000, 'ouro': 900, 'rima': 340}, rima=OURO, metal=.30, claro=.70),
    'elmo_abismo180': dict(G_, casca=('casco',), cota={'casca': 950, 'lascas': 620, 'ferro': 220, 'beira': 0, 'rima': 330}, rima=FERRO, metal=.15, claro=1.1),
    'elmo_rei300': dict(z0=.12, esc=(1.46, 1.34, 1.24), fora=('sphere', 'sombra', 'breu', 'farrapos'), heroi='todos', molda=_anel(.05, .97), cota={'pontas': 900, 'soltas': 380, 'faixa': 420, 'fios': 420, 'joia': 60, 'anel_da_joia': 60}, metal=.1, claro=1.0, brilho=1.0, folga=.03),
    'thor20_capacete': dict(ELMO_, z0=.20, heroi='thornox', avesso=('raios',), casca=('pedra',), vox=.026, fecha=.030, cota={'pedra': 1250, 'casca': 1250, 'raios': 330, 'sol': 160, 'ambar': 26, 'riscos': 40, 'ouro': 420}, metal=.35, claro=.86, sat=1.55, brilho=1.0, sai=.75, folga=.03),
    'lyra20_capacete': dict(z0=-.12, esc=(1.36, 1.36, 1.30), fora=('breu', 'sphere'), heroi='lyra', molda=_anel(.05, 1.0), ajeita=_laco_atras, baixo=('la', 'borlas'), cota={'fita': 1150, 'desfiado': 130, 'no': 170, 'bordado': 0, 'gota': 20, 'fio': 0}, ext=.085, metal=.05, claro=.85, brilho=1.0, folga=.02),
    'sera20_capacete': dict(dois_lados=True, z0=.0, esc=(1.42, 1.34, 1.30), fora=('breu', 'sphere'), heroi='seraphyne', molda=_anel(.05, .93), cota={'penas': 1500, 'calamo': 180, 'diadema': 420, 'lua': 120, 'fio_da_lua': 0, 'gotas': 96, 'geada': 0}, metal=.35, claro=1.3, brilho=1.0, folga=.03),
    'erya20_capacete': dict(z0=.0, esc=(1.42, 1.36, 1.30), fora=('breu', 'sphere'), heroi='erya', molda=_anel(.05, .90), baixo=('folhas0', 'folhas1', 'folhas2'), folha=(3, 3), dois_lados=True, cota={'galhos': 560, 'musgo': 50, 'flor': 40}, metal=.0, claro=1.05, brilho=1.0, folga=.02, quina=180, ang=80),
    'mae20_capacete': dict(ELMO_, z0=.22, heroi='mae', casca=('pano', 'ferro'), vox=.026, fecha=.030, cota={'casca': 1150, 'pontas': 440, 'no': 130, 'rebites': 0, 'costura': 0, 'corrente': 230, 'chave': 50}, metal=.25, claro=1.05, brilho=1.0, sai=.80, folga=.035, quina=70),
    'krav20_capacete': dict(ELMO_, z0=.25, heroi='kravenox', casca=('casca',), vox=.024, fecha=.040, cota={'casca': 1150, 'espinhos': 1050}, metal=.0, claro=.47, brilho=1.0, sai=.66, longe=1.05, folga=.02),
}
def malha(o):
    me = o.data; n = len(me.vertices); v = np.empty(n * 3, F); me.vertices.foreach_get('co', v); M = np.array(o.matrix_world); return v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
def aplica(o, tipo, **k):
    m = o.modifiers.new('m', tipo); [setattr(m, a, b) for a, b in k.items()]; bpy.context.view_layer.objects.active = o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.modifier_apply(modifier=m.name)
def junta_(L, nome):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active = L[0]; bpy.ops.object.join() if len(L) > 1 else None; o = bpy.context.view_layer.objects.active; o.name = nome; return o
def copia(o, nome): c = o.copy(); c.data = o.data.copy(); c.name = nome; bpy.context.scene.collection.objects.link(c); return c
def esculpe(peca, C):
    """monta a escultura do ícone sem luz nem foto e põe na medida da cabeça"""
    peca = C.get('peca', peca); mod = sys.modules[PECAS[peca].__module__]; [setattr(mod, n, lambda *a, **k: None) for n in ('vitrine', 'foto', 'luz') if hasattr(mod, n)]; mod.EM_3D = True; limpa(); G = miolo_do_elmo(C) if C.get('miolo') else None; PECAS[peca](); L = []
    for o in list(bpy.data.objects):
        if o.type != 'MESH' or any(o.name.lower().startswith(f) for f in C['fora']) or (o.data.materials and o.data.materials[0].name.split('.')[0] in C.get('fora_mat', ())): bpy.data.objects.remove(o); continue
        v = malha(o); eixo = C.get('redondo'); eixo = malha(bpy.data.objects[eixo]).mean(0) if eixo and eixo in bpy.data.objects and o.name.split('.')[0] in C.get('rigido', ()) else None; v = (v - (0, 0, C['z0'])) * C['esc'] if eixo is None else (eixo - (0, 0, C['z0'])) * C['esc'] + (v - eixo) * 1.22; f = C.get('ajeita'); v = f(o.name.split('.')[0], v) if f else v
        if o.name.split('.')[0] in C.get('avesso', ()): bpy.context.view_layer.objects.active = o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.0004); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT'); v = (malha(o) - (0, 0, C['z0'])) * C['esc']      # facetas viradas para dentro assavam pretas
        if G is not None: v = v + (veste(np.array([[0, 0, 1.05]]), C, G) - (0, 0, 1.05)) if o.name.split('.')[0] in C.get('rigido', ()) else veste(v, C, G)
        v = C['molda'](v, C) if C.get('molda') else v; o.matrix_world = mathutils.Matrix.Identity(4); o.data.vertices.foreach_set('co', v.astype(F).ravel()); o.data.update(); L.append(o); n_ = o.name.split('.')[0]
        if n_ in C.get('tinta', {}) and o.data.materials: TINTA[o.data.materials[0].node_tree.as_pointer()] = C['tinta'][n_]
    if C.get('janela') and G is not None:      # tampa o furo do alto da cúpula
        from oficina import objeto as ob; from bases import bolota_; q = next(o for o in L if o.name.split('.')[0] in C['casca']); m = np.asarray(bolota_(1.0, 26, 16)[0]); f = bolota_(1.0, 26, 16); z = CENTRO + CAB[C['heroi']][-1].mean() * (1 + C.get('folga', .03)); ob('tampa', (m * (.13, .13, .055) + (0, 0, z + .030), f[1], {}), q.data.materials[0]); L.append(bpy.data.objects['tampa']); INTEIRO.append(copia(bpy.data.objects['tampa'], 'x_tampa'))
    if C.get('janela'):
        for o in list(L):
            n = o.name.split('.')[0]
            if n in C.get('casca', ()): INTEIRO.append(copia(o, 'x_' + n))      # o casco inteiro, para virar casca antes do corte
            recorta(o, C, C.get('toco', {}).get(n, 0.0))
            if not len(o.data.polygons): bpy.data.objects.remove(o); L.remove(o)
        rima(C); L.append(bpy.data.objects['rima'])
    return L
def so_o_que_se_ve(o, C, n=90, passo=1):
    """apaga as faces que ninguém vê: raios de todos os lados, com a cabeça do herói no lugar"""
    me = o.data; dg = bpy.context.evaluated_depsgraph_get(); bv = mathutils.bvhtree.BVHTree.FromObject(o, dg); cb = CAB[C['heroi']];
    ct, cp = np.meshgrid((np.arange(96) + .5) / 96 * 2 * math.pi - math.pi, np.radians(np.linspace(-60, 90, 60))); cv = np.stack([np.sin(ct) * np.cos(cp), -np.cos(ct) * np.cos(cp), np.sin(cp)], -1) * (cb * .99)[..., None] + (0, 0, CENTRO); ix = lambda i, j: i * 96 + j % 96; cabeca = mathutils.bvhtree.BVHTree.FromPolygons(cv.reshape(-1, 3).tolist(), [q for i in range(59) for j in range(96) for q in ((ix(i, j), ix(i, j + 1), ix(i + 1, j + 1)), (ix(i, j), ix(i + 1, j + 1), ix(i + 1, j)))])
    g = (1 + 5 ** .5) / 2; D = []
    for i in range(n): z = 1 - 1.62 * (i + .5) / n; t = 2 * math.pi * i / g; r = math.sqrt(max(0, 1 - z * z)); D.append((r * math.cos(t), r * math.sin(t), z))      # de cima até um pouco por baixo
    c = np.array([p.center for p in me.polygons]); no = np.array([p.normal for p in me.polygons]); ve = np.zeros(len(c), bool)
    ti, pi_, ri, _ = polar(c); dentro = ri < na_grade(cb, ti, pi_) * .985      # o que está debaixo da pele ninguém vê
    for d in D:
        q = np.nonzero(~ve & ~dentro & (no @ np.array(d) > .02))[0]; dv = mathutils.Vector(d)
        for i in q:
            p = c[i] + no[i] * .004
            if bv.ray_cast(mathutils.Vector(p), dv)[0] is None and cabeca.ray_cast(mathutils.Vector(p), dv)[0] is None: ve[i] = True
    # uma beirada de folga, para não abrir fresta
    bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); viz = ve.copy()
    for _ in range(2):
        novo = viz.copy()
        for f in bm.faces:
            if viz[f.index]:
                for e in f.edges:
                    for h in e.link_faces: novo[h.index] = True
        viz = novo
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if not viz[f.index]], context='FACES'); bm.to_mesh(me); bm.free(); me.update(); print(o.name, 'faces', len(c), '->', len(me.polygons), flush=True)
BAIXO, INTEIRO = [], []
def _recria(n, v, f, C):
    """a peça em malha pobre, refeita depois da limpeza. Com C['folha'] = (linhas, colunas), cada folha já sai com o seu quadrado de textura inteiro"""
    me = bpy.data.meshes.new('b_' + n); me.from_pydata(v.tolist(), [], [list(q) for q in f]); fo = C.get('folha')
    if fo: li = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li); k = li % (fo[0] * fo[1]); w = li // (fo[0] * fo[1]); u = np.stack([(k % fo[1]) / (fo[1] - 1) * .05 + w % 14 * .07, (k // fo[1]) / (fo[0] - 1) * .10 + w // 14 * .12], 1); me.uv_layers.new(name='UVMap').data.foreach_set('uv', u.astype(F).ravel()); a = me.attributes.new('pronta', 'INT', 'FACE'); a.data.foreach_set('value', np.ones(len(me.polygons), np.int32))
    o = bpy.data.objects.new('b_' + n, me); bpy.context.scene.collection.objects.link(o); BAIXO.append(o)
def _so_sem_uv(o):
    bpy.ops.object.mode_set(mode='OBJECT'); a = o.data.attributes.get('pronta')
    if a: v = np.zeros(len(o.data.polygons), np.int32); a.data.foreach_get('value', v); [o.data.vertices.foreach_set('select', np.zeros(len(o.data.vertices), bool)), o.data.edges.foreach_set('select', np.zeros(len(o.data.edges), bool)), o.data.polygons.foreach_set('select', v == 0)]
    bpy.ops.object.mode_set(mode='EDIT')
def leve(L, C):
    G = {}
    for o in L: n = o.name.split('.')[0]; G.setdefault('casca' if n in C.get('casca', ()) or n == 'tampa' else n, []).append(o)
    R = []
    for n, l in G.items():
        if n in C.get('baixo', ()): c = junta_([copia(o, 'l') for o in BAIXO if o.name.split('.')[0].replace('b_', '', 1) == n], 'leve_' + n); c.data.materials.clear()
        else:
            c = junta_([copia(o, 'l') for o in (INTEIRO if n == 'casca' and INTEIRO else l)], 'leve_' + n); c.data.materials.clear()
            if n == 'casca':
                c.data.remesh_voxel_size = C['vox']; bpy.context.view_layer.objects.active = c; aplica(c, 'REMESH', mode='VOXEL', voxel_size=C['vox']); f_ = C.get('fecha', 0)
                if f_: aplica(c, 'DISPLACE', strength=f_, mid_level=0); aplica(c, 'REMESH', mode='VOXEL', voxel_size=C['vox']); aplica(c, 'DISPLACE', strength=-f_ * .9, mid_level=0); aplica(c, 'REMESH', mode='VOXEL', voxel_size=C['vox'])      # incha e murcha: some a fresta entre as placas
                aplica(c, 'TRIANGULATE'); aplica(c, 'DECIMATE', ratio=min(1.0, 11000 / max(1, len(c.data.polygons)))); recorta(c, C) if C.get('janela') else None; so_o_que_se_ve(c, C)
            elif n in C.get('esconde', ()): so_o_que_se_ve(c, C, 60)
            if o_ := c.data.uv_layers: [c.data.uv_layers.remove(q) for q in list(o_)]
            aplica(c, 'WELD', merge_threshold=.0006); aplica(c, 'TRIANGULATE'); q = C['cota'].get(n, 100)
            if q == 0: bpy.data.objects.remove(c); continue      # fica só na textura
            aplica(c, 'DECIMATE', ratio=min(1.0, q / max(1, len(c.data.polygons))), use_symmetry=False)
            if C.get('janela') and n != 'rima': apara(c, C, C.get('toco', {}).get(n, 0.0)); bpy.context.view_layer.objects.active = c; bpy.ops.object.select_all(action='DESELECT'); c.select_set(True)
            if n != 'casca': bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
        R.append(c)
    o = junta_(R, 'capacete'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.dissolve_degenerate(threshold=.0008); bpy.ops.mesh.quads_convert_to_tris(); bpy.ops.mesh.normals_make_consistent(inside=False) if C.get('vira') else None; _so_sem_uv(o); bpy.ops.uv.smart_project(angle_limit=math.radians(C.get('ang', 62)), island_margin=.004); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin_method='FRACTION', margin=.0035, rotate=True, shape_method='CONCAVE'); bpy.ops.object.mode_set(mode='OBJECT'); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(C.get('quina', 48))); return o
def assa(altas, b, nome, tipo, T, am, ext):
    s = bpy.context.scene; me = b.data; mat = me.materials[0] if me.materials else bpy.data.materials.new('assa'); mat.use_nodes = True
    if not me.materials: me.materials.append(mat)
    t = mat.node_tree; im = bpy.data.images.new(nome, T, T, alpha=False, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(np.full(T * T * 4, -9, F)); im.update(); no = t.nodes.new('ShaderNodeTexImage'); no.image = im; t.nodes.active = no; r = s.render; r.bake.use_selected_to_active = True; r.bake.max_ray_distance = 0.0; r.bake.cage_extrusion = ext; r.bake.margin = 0; r.bake.use_clear = False; s.cycles.samples = am
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in altas]; b.select_set(True); bpy.context.view_layer.objects.active = b; bpy.ops.object.bake(type=tipo); a = np.empty(T * T * 4, F); im.pixels.foreach_get(a); a = a.reshape(T, T, 4)[..., :3]; falta = a.min(2) < -5; i = ndimage.distance_transform_edt(falta, return_distances=False, return_indices=True); print('assado', nome, 'coberto %.0f%%' % (100 * (1 - falta.mean())), round(time.time() - T0), 's', flush=True); return a[i[0], i[1]].copy()
def troca(altas, f):
    V = []
    for m in {o.data.materials[0] for o in altas if o.data.materials}: q = m.node_tree; sai = next(x for x in q.nodes if x.type == 'OUTPUT_MATERIAL'); velho = sai.inputs['Surface'].links[0].from_socket if sai.inputs['Surface'].is_linked else None; e = q.nodes.new('ShaderNodeEmission'); f(q, e); q.links.new(e.outputs[0], sai.inputs['Surface']); V.append((q, sai, velho))
    return lambda: [q.links.new(v, s.inputs['Surface']) for q, s, v in V if v]
def principal(q): return next((x for x in q.nodes if x.type == 'BSDF_PRINCIPLED'), None)
TINTA = {}
def so_cor(q, e):
    e.inputs['Strength'].default_value = TINTA.get(q.as_pointer(), 1.0)      # peça que no ícone é clara por causa da luz da vitrine
    p = principal(q); bc = p.inputs['Base Color'] if p else None
    if bc is None: e.inputs['Color'].default_value = (0, 0, 0, 1)
    elif bc.is_linked: q.links.new(bc.links[0].from_socket, e.inputs['Color'])
    else: e.inputs['Color'].default_value = bc.default_value
def so_luz(q, e):
    p = principal(q); em = next((x for x in q.nodes if x.type == 'EMISSION' and x is not e), None); a, b = (p.inputs['Emission Color'], p.inputs['Emission Strength']) if p else (em.inputs['Color'], em.inputs['Strength'])
    for x, y in ((a, e.inputs['Color']), (b, e.inputs['Strength'])):
        if x.is_linked: q.links.new(x.links[0].from_socket, y)
        else: y.default_value = x.default_value
def sem_luz(altas):
    for m in {o.data.materials[0] for o in altas if o.data.materials}:
        p = principal(m.node_tree)
        if p: [m.node_tree.links.remove(l) for l in list(p.inputs['Emission Strength'].links)]; p.inputs['Emission Strength'].default_value = 0.0
def estudio():
    """luz igual de todos os lados e mais forte de cima: dá volume sem dizer de onde vem o sol do jogo"""
    s = bpy.context.scene; w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.80, .86, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .55
    for p, e, c, t in (((0, -1.5, 5), 260, (1, .95, .88), 3.5), ((-4.5, -3, 1.5), 120, (.92, .95, 1), 2.5), ((4.5, -3, 1.5), 120, (.92, .95, 1), 2.5), ((0, 5, 2), 130, (.85, .90, 1), 3)): l = bpy.data.lights.new('a', 'AREA'); l.energy, l.color, l.size = e, c, t; o = bpy.data.objects.new('a', l); s.collection.objects.link(o); o.location = p; o.rotation_euler = (-mathutils.Vector(p)).to_track_quat('-Z', 'Y').to_euler()
def reduz(a, k): h, w = a.shape[0] // k, a.shape[1] // k; return a[:h * k, :w * k].reshape(h, k, w, k, 3).mean((1, 3))
def imagem(nome, a, cor_=True):
    im = bpy.data.images.new(nome, a.shape[1], a.shape[0], alpha=False); x = np.ones((*a.shape[:2], 4), F); x[..., :3] = np.clip(a, 0, 1); im.colorspace_settings.name = 'sRGB' if cor_ else 'Non-Color'; im.pixels.foreach_set(x.ravel()); im.update(); im.pack(); return im
def faz(peca, sai):
    C = CFG[peca]; BAIXO.clear(); INTEIRO.clear()
    if C.get('baixo'):      # a mesma escultura, com as folhas e a trança em malha pobre: guarda os pontos e recria depois da limpeza
        sys.modules[PECAS[peca].__module__].LEVE = True; G_ = [(o.name.split('.')[0], malha(o), np.array([list(p.vertices) for p in o.data.polygons], object)) for o in esculpe(peca, C) if o.name.split('.')[0] in C['baixo']]; sys.modules[PECAS[peca].__module__].LEVE = False
    altas = esculpe(peca, C)
    if C.get('baixo'):
        [_recria(n, v, f, C) for n, v, f in G_]
    print([o.name for o in altas]); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.use_denoising = False; T = int(arg('tex', '512')); b = leve(altas, C); [bpy.data.objects.remove(o) for o in BAIXO + INTEIRO]; b.data.materials.clear(); ext = C.get('ext', .035); print('triângulos', len(b.data.polygons), round(time.time() - T0), 's', flush=True)
    volta = troca(altas, so_cor); cor_ = assa(altas, b, 'cor', 'EMIT', T * 2, 8, ext); volta(); volta = troca(altas, so_luz); luz_ = assa(altas, b, 'brilho', 'EMIT', T, 8, ext); volta(); sem_luz(altas); estudio(); com = assa(altas, b, 'luz', 'COMBINED', T * 2, int(arg('am', '12')), ext)
    # a cor de base com o volume da luz de estúdio pintado por cima (o jogo ainda ilumina depois, por isso só metade)
    k = C['metal']; cor_, com = reduz(cor_, 2), reduz(com, 2); y = com.mean(2, keepdims=True); base = cor_.mean(2, keepdims=True); som = np.clip(y / np.maximum(base, .012), 0, 3.0); som = som / max(1e-4, np.median(som[som > .02]) if (som > .02).any() else 1); x = cor_ * np.clip(.35 + .65 * som, .10, 1.9); x = x * (1 - k) + com * k * 1.1; x = x * C.get('claro', 1.25); cz = x.mean(2, keepdims=True); x = np.clip(cz + (x - cz) * C.get('sat', 1.0), 0, None); luz_ = reduz(luz_, 2) * C['brilho']; e = luz_ / np.maximum(1, luz_.max(2, keepdims=True)); x = x * (1 - .85 * np.clip(e.max(2, keepdims=True), 0, 1).repeat(2, 0).repeat(2, 1)); np.savez(f'/tmp/c3-{peca}.npz', cor=cor_, com=com, luz=luz_)
    m = bpy.data.materials.new('capacete'); m.use_nodes = True; t = m.node_tree; p = principal(t); p.inputs['Roughness'].default_value = C.get('rug', .62); p.inputs['Metallic'].default_value = 0.0; p.inputs['Emission Strength'].default_value = 1.0; m.use_backface_culling = not C.get('dois_lados', False); tem = e.max() > .02; p.inputs['Emission Strength'].default_value = 1.0 if tem else 0.0
    for im, q in ((imagem('cor', srgb(np.clip(x, 0, 1))), 'Base Color'),) + (((imagem('brilho', srgb(np.clip(e, 0, 1))), 'Emission Color'),) if tem else ()): n = t.nodes.new('ShaderNodeTexImage'); n.image = im; t.links.new(n.outputs[0], p.inputs[q])
    b.data.materials.clear(); b.data.materials.append(m); b.name = b.data.name = peca; os.makedirs(sai, exist_ok=True); fl = f'{sai}/{peca}.glb'; bpy.ops.object.select_all(action='DESELECT'); b.select_set(True); bpy.context.view_layer.objects.active = b
    bpy.ops.export_scene.gltf(filepath=fl, export_format='GLB', use_selection=True, export_yup=True, export_animations=False, export_image_format='JPEG', export_image_quality=int(arg('jpg', '76')), export_tangents=False); v = malha(b); print('PRONTO', peca, os.path.getsize(fl) // 1024, 'KB', len(b.data.polygons), 'triângulos, de', v.min(0).round(2), 'a', v.max(0).round(2), flush=True)
if __name__ == '__main__': [faz(p, arg('saida', '/tmp/c3')) for p in arg('peca').split(',')]
