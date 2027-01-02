# Oficina das montarias do MMO (1/1/2027). O Ludi, um jogador, sobre as de hoje: "tão feias em questão de imagem, os monstros dos mapas tão mais bonitos que elas".
# Aqui ficam as ferramentas que servem a qualquer bicho de montar; a escultura de cada um fica no arquivo dele (corcel.py ...).
# MEDIDA: a do jogo, em metros: x = lado, y = para cima, z = para a frente, pé em y = 0. Q() leva para o Blender, onde a frente é -y.
import os, sys, math; AQ = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(AQ, '..', '..', p, 'fonte') for p in ('reliquias', 'equipamentos', 'herois')]
from rbase import *; from scipy import ndimage
PI = math.pi
def Q(p): return float(p[0]), -float(p[2]), float(p[1])
def QA(P): P = np.asarray(P, float); return np.stack([P[..., 0], -P[..., 2], P[..., 1]], -1)
def par(f): return [f(l) for l in (1, -1)]


class Corpo(Volume):
    """volume em que se esculpe com as medidas do jogo. par=True faz os dois lados de uma vez"""
    def __init__(s, lo, hi, passo): x = math.ceil(hi[0] / passo) * passo; super().__init__((-x, -hi[2], lo[1]), (x, -lo[2], hi[1]), passo)      # a grade é igual dos dois lados
    def el(s, c, r, rumo=(0, 0, 1), k=.06, tira=False, par=False):
        """elipsoide: r = (meia largura, meia altura atravessada, meio comprimento); rumo = para onde vai o comprimento"""
        for l in ((1, -1) if par else (1,)): d = np.array(Q((rumo[0] * l, rumo[1], rumo[2]))); d /= np.linalg.norm(d); x = np.array((1.0, 0, 0)) - d * d[0]; x /= np.linalg.norm(x); s.bola(Q((c[0] * l, c[1], c[2])), tuple(r), k, tira, np.stack([x, np.cross(d, x), d], 1))
    def tu(s, P, R, k=.05, tira=False, par=False, n=8): [s.tubo([Q((p[0] * l, p[1], p[2])) for p in P], R, k, n, tira) for l in ((1, -1) if par else (1,))]
    def grade(s): X, Y, Z = np.meshgrid(*s.eixos, indexing='ij', sparse=True); return X, Z, -Y      # x, y e z do jogo em cada ponto
    def em(s, P): P = np.asarray(P, float); q = (P.reshape(-1, 3) - s.lo) / s.h; return ndimage.map_coordinates(s.D, q.T, order=1, mode='nearest').reshape(P.shape[:-1])
    def bate(s, o, d, alcance=.7, n=180):
        """de dentro para fora: onde cada raio sai da pele pela última vez (pontos do Blender)"""
        o, d = np.broadcast_arrays(np.asarray(o, float), np.asarray(d, float)); d = d / np.linalg.norm(d, axis=-1, keepdims=True); t = np.linspace(0, alcance, n); D = s.em(o[..., None, :] + d[..., None, :] * t[:, None]); den = D < 0; i = np.where(den.any(-1), n - 1 - np.argmax(den[..., ::-1], -1), 0); i = np.minimum(i, n - 2); a, b = np.take_along_axis(D, i[..., None], -1)[..., 0], np.take_along_axis(D, i[..., None] + 1, -1)[..., 0]; q = t[i] + np.clip(-a / np.maximum(b - a, 1e-9), 0, 1) * (t[1] - t[0]); return o + d * q[..., None], d
    def meia(s, z, ys):
        """meia largura do corpo em cada altura ys, no corte z"""
        xs = np.linspace(0, s.eixos[0][-1], 90); P = np.stack(np.broadcast_arrays(xs[None], -float(z), np.asarray(ys, float)[:, None]), -1); D = s.em(P); den = D < 0; i = np.where(den.any(1), 89 - np.argmax(den[:, ::-1], 1), -1); return np.where(i < 0, 0, xs[np.maximum(i, 0)] + (xs[1] - xs[0]) * .5)
    def topo(s, z, x=0.0): ys = np.linspace(s.eixos[2][0], s.eixos[2][-1], 400); D = s.em(np.stack(np.broadcast_arrays(float(x), -float(z), ys), -1)); return ys[np.nonzero(D < 0)[0][-1]]
def casco(x, z, r0, r1, alto=.105, frente=1.14, n=18, m=48, vira=0.0):
    """casco: mais largo embaixo, parede da frente deitada, talão alto"""
    G = []; h = np.linspace(0, 1, n); a = np.linspace(0, 2 * PI, m, endpoint=False)
    for t in h: r = r1 + (r0 - r1) * t ** .85; f = np.clip(np.cos(a), 0, 1); ry = r * (1 + (frente - 1) * f ** 1.5); tal = np.clip(-np.cos(a), 0, 1) ** 2; G.append(np.stack([x + np.sin(a) * r * (1 - .10 * tal), np.full(m, alto * t * 1.0), z + .030 * (1 - t) + np.cos(a) * ry - .012 * tal], 1))
    G = np.array([G[0] * (1, 0, 1) + (G[0].mean(0) * (1, 0, 1) - G[0] * (1, 0, 1)) * .999] + G + [G[-1] + (G[-1].mean(0) - G[-1]) * .999]); return pano(QA(G), fecha=True)
def folha_de_vistas(saida, px=420, am=10, vistas=None, expo=.35, fora=()):
    """quatro ângulos da escultura numa folha só (a foto sai de foto(), que enquadra sozinha)"""
    from PIL import Image
    L = []; vistas = vistas or [tuple(float(q) for q in x.split(',')) for x in arg('vistas', '-38,8:-90,4:-142,10:0,4').split(':')]
    for i, (lado, cima) in enumerate(vistas): f = saida[:-4] + f'_{i}.png'; foto(f, lado=lado, cima=cima, px=px, am=am, expo=expo, folga=1.14, fora=fora); L.append(f)
    c = 2 if len(L) > 2 else len(L); s = Image.new('RGB', (px * c, px * ((len(L) + c - 1) // c)), (58, 62, 74))
    for i, f in enumerate(L): a = Image.open(f).convert('RGBA'); s.paste(a, (i % c * px, i // c * px), a)
    s.save(saida); print('folha', saida, s.size)


# ---------------------------------------------------------------- o que se veste: tudo assenta na pele lisa (V) por raio, e nada precisa de medida à mão
def unit(a): a = np.asarray(a, float); return a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-9)
def chapa(G, grossa=.012, volta=False, **at):
    """grade em medidas do jogo -> chapa com o lado de fora certo; at = atributos por ponto da grade (vão para o lado de fora)"""
    G = QA(G); v, f, a = placa(G, grossa, volta); n, m = G.shape[:2]; a = dict(a)
    for k, x in at.items(): x = np.asarray(x, F); full = np.zeros(len(v), F); c = m if volta else 2 * m; idx = np.arange(n * m).reshape(n, m) + c if volta else (np.arange(1, n + 1)[:, None] * c + np.arange(m)[None]); full[idx.ravel()] = x.ravel(); a[k] = full
    return v, f, a
def manto(V, z0, z1, baixo, n, m, fora):
    """pano no lombo: acompanha a pele até o ponto mais largo e dali cai reto. baixo(z) = altura da barra. Devolve a grade (n cortes, 2m-1 pontos) e o comprimento s a partir do lombo (negativo do lado esquerdo)"""
    L, S = [], []
    for z in np.linspace(z0, z1, n):
        ys = np.linspace(V.topo(z) + .002, baixo(z), 170); w = ndimage.gaussian_filter1d(np.maximum.accumulate(V.meia(z, ys)), 2.2, mode='nearest'); w[0] = 0; P = np.stack([w, ys], 1); d = np.gradient(P, axis=0); N = unit(np.stack([-d[:, 1], d[:, 0]], 1)); P = P + N * fora; P[0] = (0, ys[0] + fora); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; q = np.linspace(0, s[-1], m); l = np.stack([np.interp(q, s, P[:, 0]), np.interp(q, s, P[:, 1]), np.full(m, z)], 1); L.append(np.concatenate([(l * (-1, 1, 1))[:0:-1], l])); S.append(np.concatenate([-q[:0:-1], q]))
    return np.array(L), np.array(S)
def correia(P, N, larg=.022, grossa=.006, **k):
    """tira de couro por um caminho P com a pele virada para N"""
    P, N = np.asarray(P, float), unit(N); T = unit(np.gradient(P, axis=0)); W = unit(np.cross(T, N)); s = np.linspace(-1, 1, 5); return chapa(P[:, None] + W[:, None] * (s[None, :, None] * larg / 2), grossa, **k)


# ---------------------------------------------------------------- fogo: línguas de quatro quinas; a cor vem pintada numa faixa da textura
N_ILHAS, FAIXA = 24, .15      # a faixa de baixo da textura: 16 pinturas de chama e 8 de fio queimado
def lingua(b, rumo, comp, larg, face=(1, 0, 0), dobra=(0, 0, 0), onda=.07, sem=0, n=5, gros=.34, ilha=0, cheia=.30, sobra=0.0):
    """uma língua de fogo de b para 'rumo': duas beiradas e uma aresta na frente, costas chatas. face = para onde olha a aresta; dobra = desvio na ponta (em comprimentos); medidas do jogo"""
    rs = np.random.RandomState(sem * 7 + 11); t = np.linspace(0, 1, n + 1) ** .92; b, r, f = np.array(b, float), unit(rumo), unit(face); l = unit(np.cross(r, f)); fa = rs.uniform(0, 6.28); C = b + r * (comp * t)[:, None] + np.array(dobra, float) * (comp * t ** 2)[:, None] + l * (onda * comp * np.sin(t * rs.uniform(3.6, 5.4) + fa) * t)[:, None] + f * (onda * .6 * comp * np.sin(t * 4.1 + fa * 2) * t)[:, None]
    T = unit(np.gradient(C, axis=0)); W = unit(np.cross(T, f)); FF = unit(np.cross(W, T)); w = larg * np.interp(t, [0, cheia * .5, cheia, .62, .86, 1], [.55, .90, 1.0, .66, .25, .012]); g = w * gros * (1 - .35 * t); V_ = np.stack([C - W * w[:, None] / 2, C + FF * g[:, None], C + W * w[:, None] / 2], 1); m = 3; fs = [q for i in range(n) for j in range(m) for q in ((i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m), (i * m + j, (i + 1) * m + (j + 1) % m, (i + 1) * m + j))]
    v = QA(V_.reshape(-1, 3)); mg = .0016; u = np.tile(np.array((0, .5, 1)), n + 1) * (1 / N_ILHAS - 2 * mg) + mg + (ilha % N_ILHAS) / N_ILHAS; vv = np.repeat(t, m) * (FAIXA - 3 * mg) + mg; return v, fora(v, np.array(fs)), {'u': u.astype(F), 'v': vv.astype(F), 'comp': np.repeat(t, m).astype(F)}


# ---------------------------------------------------------------- da escultura ao jogo
LEVES = {}      # peças que já nascem em malha leve, feitas à mão: {nome: (pontos, faces)}
LISAS = {}      # a mesma peça sem trinca nem grão: {nome: [(pontos, faces)...]}. A malha leve nasce daqui (menos pontos, menos remendo), e a trinca fica só na pintura
def _veios(h, w, sem, nx, ny, oit=4):
    """ruído esticado no comprimento, para a chama escorrer"""
    rs = np.random.RandomState(sem); a = np.zeros((h, w)); p = 1.0
    for k in range(oit): g = rs.uniform(0, 1, (int(ny * 1.7 ** k) + 3, int(nx * 2 ** k) + 3)); y, x = np.meshgrid(np.linspace(1, g.shape[0] - 2, h), np.linspace(1, g.shape[1] - 2, w), indexing='ij'); a += p * ndimage.map_coordinates(g, [y, x], order=3, mode='nearest'); p *= .55
    return (a - a.min()) / np.ptp(a)
def rampa(x, L): x = np.clip(x, 0, 1); q = [p for p, _ in L]; c = np.array([cor(h)[:3] for _, h in L]); return np.stack([np.interp(x, q, c[:, k]) for k in range(3)], -1)
def pinta_fogo(T=1024, k=2):
    """a faixa do fogo, em cor linear: (cor, brilho), da raiz (linha 0) à ponta"""
    W, Hh = T * k, int(round(T * FAIXA)) * k; C, L = np.zeros((Hh, W, 3)), np.zeros((Hh, W, 3)); w = W // N_ILHAS; v = np.linspace(0, 1, Hh)[:, None]; u = np.linspace(-1, 1, w)[None]
    for i in range(N_ILHAS):
        q = np.abs(u)
        if i < 16:      # chama: miolo claro na raiz, veios escuros correndo para a ponta, que termina em fuligem
            n, n2 = _veios(Hh, w, 40 + i, 4, 3), _veios(Hh, w, 90 + i, 9, 4); calor = 1.02 - .66 * v ** .9 - .34 * q ** 1.7 + .62 * (n - .5) + .30 * (n2 - .5); calor = calor - .55 * np.clip((v - .80) / .2, 0, 1); veio = np.clip((.36 - n2) / .14, 0, 1); calor = calor * (1 - .62 * veio); luz_ = rampa(calor, [(0, '#000000'), (.14, '#1c0200'), (.32, '#7c0e02'), (.52, '#e0340a'), (.74, '#ff8a1e'), (.92, '#ffc860'), (1, '#ffe6a8')]); c = rampa(calor, [(0, '#0a0606'), (.25, '#2a0c08'), (.5, '#5a1a0a'), (1, '#7a3a12')])
        else:      # fio de crina queimado: preto, riscado ao comprido, com a beirada e a ponta ainda em brasa
            n, n2 = _veios(Hh, w, 140 + i, 12, 2), _veios(Hh, w, 190 + i, 4, 7); ris = np.clip((n - .35) / .4, 0, 1); c = rampa(ris, [(0, '#050405'), (.6, '#1a1617'), (1, '#4a423e')]); calor = .95 * np.clip((v - .52) / .42, 0, 1) * (.45 + .9 * n2) + .55 * np.clip((q - .72) / .28, 0, 1) * np.clip(n2 * 1.7 - .6, 0, 1) + .35 * np.clip((.16 - v) / .16, 0, 1) - .35 * ris; luz_ = rampa(calor, [(0, '#000000'), (.22, '#1a0200'), (.45, '#8a1202'), (.70, '#f04c0a'), (1, '#ffb040')]); c = c * (1 - .6 * np.clip(luz_.max(-1, keepdims=True), 0, 1))
        C[:, i * w:(i + 1) * w], L[:, i * w:(i + 1) * w] = c, luz_
    return C[:, :W], L[:, :W]
def m_fogo(T=1024, forca=1.0):
    """só para a foto da escultura: o mesmo desenho que vai na textura do jogo"""
    C, L = pinta_fogo(T, 1); h, w = C.shape[:2]; A = np.zeros((T, T, 4), F); B = np.zeros((T, T, 4), F); A[:h, :w, :3] = C; B[:h, :w, :3] = L; A[..., 3] = B[..., 3] = 1; im = []
    for nome, X in (('fogo_cor', A), ('fogo_luz', B)): i = bpy.data.images.new(nome, T, T, float_buffer=True); i.colorspace_settings.name = 'Non-Color'; i.pixels.foreach_set(X.ravel()); i.update(); im.append(i)
    m = Material('fogo'); uv = m.no('CombineXYZ', {'X': m.atributo('u'), 'Y': m.atributo('v')}).outputs[0]; c, l = (m.no('TexImage', {'Vector': uv}, image=i, extension='EXTEND').outputs[0] for i in im); return m.liga(m.no('BsdfPrincipled', {'Base Color': c, 'Roughness': .8, 'Emission Color': l, 'Emission Strength': forca}).outputs[0])


def _co(o): v = np.empty(len(o.data.vertices) * 3, F); o.data.vertices.foreach_get('co', v); M = np.array(o.matrix_world); return v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]


def _so(o): bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o


def _aplica(o, tipo, **k):
    _so(o); m = o.modifiers.new('m', tipo); [setattr(m, a, b) for a, b in k.items()]; bpy.ops.object.modifier_apply(modifier='m')


def _menos(o, n, foco=None):
    """reduz para n triângulos. foco(pontos) = 0 a 1: onde vale mais a pena gastar (o rosto). No Blender, peso menor = mais triângulos, e peso zero trava o ponto"""
    k = {}
    if foco is not None: v = np.asarray(_co(o)); w = np.clip(foco(v), 0, 1); g = o.vertex_groups.new(name='foco'); [g.add(np.nonzero((w * 8).round() == q)[0].tolist(), 1 - .62 * q / 8, 'REPLACE') for q in range(9)]; k = dict(vertex_group='foco', vertex_group_factor=1.0)
    _aplica(o, 'DECIMATE', ratio=n / len(o.data.polygons), **k)


def _normais(o): _so(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
def _avesso(o):
    """a correção do Blender às vezes deixa uma peça fechada do avesso (foi o miolo da Sentinela, que sumia inteiro na limpeza): confere pelo volume, pedaço por pedaço"""
    import bmesh; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components; bm = bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); bm.verts.ensure_lookup_table(); n = len(bm.verts); e = np.array([[v.index for v in x.verts] for x in bm.edges]); _, l = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (n, n)), directed=False); k = l.max() + 1; vol, bor, tot, c = np.zeros(k), np.zeros(k), np.zeros(k), np.array([v.co[:] for v in bm.verts]); cen = np.stack([np.bincount(l, c[:, j], k) / np.maximum(np.bincount(l, minlength=k), 1) for j in range(3)], 1)
    for x in bm.edges: i = l[x.verts[0].index]; tot[i] += 1; bor[i] += len(x.link_faces) == 1
    for x in bm.faces: q = [v.index for v in x.verts]; i = l[q[0]]; r = c[q] - cen[i]; vol[i] += sum(float(r[0] @ np.cross(r[j], r[j + 1])) for j in range(1, len(q) - 1))
    vira_ = (vol < 0) & (bor < .03 * np.maximum(tot, 1)); [x.normal_flip() for x in bm.faces if vira_[l[x.verts[0].index]]]; bm.to_mesh(o.data); bm.free(); o.data.update(); return int(vira_.sum())


def _junta(L, nome):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active = L[0]
    if len(L) > 1: bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active; o.name = o.data.name = nome; return o


def _pelada(v, f, nome): me = bpy.data.meshes.new(nome); me.from_pydata(np.asarray(v, float).tolist(), [], np.asarray(f).tolist()); me.update(); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); return o


def _faces(o): o.data.calc_loop_triangles(); t = o.data.loop_triangles; f = np.empty(len(t) * 3, np.int32); t.foreach_get('vertices', f); return f.reshape(-1, 3)


def _metade(o):
    """fica só com o lado direito (x >= 0), cortado rente no meio"""
    import bmesh
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm, geom=list(bm.verts) + list(bm.edges) + list(bm.faces), plane_co=(0, 0, 0), plane_no=(1, 0, 0), clear_inner=True, dist=1e-5); bmesh.ops.triangulate(bm, faces=list(bm.faces)); bm.to_mesh(o.data); bm.free(); o.data.update()


def _encosta(o, e=.0035): v = np.empty(len(o.data.vertices) * 3, F); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); v[np.abs(v[:, 0]) < e, 0] = 0; o.data.vertices.foreach_set('co', v.ravel()); o.data.update()


def _escondidas(o, bvh, n=64, folga=2, minimo=1):
    """apaga o que ninguém vê de fora (debaixo da manta, o avesso das chapas), com uma beirada de folga. minimo = de quantas direções tem de aparecer"""
    import bmesh
    me = o.data; c = np.array([p.center for p in me.polygons]); no = np.array([p.normal for p in me.polygons]); ve = np.zeros(len(c), bool); ct = np.zeros(len(c), int); g = (1 + 5 ** .5) / 2
    for i in range(n):
        z = 1 - 1.72 * (i + .5) / n; t = 2 * PI * i / g; r = math.sqrt(max(0, 1 - z * z)); d = np.array((r * math.cos(t), r * math.sin(t), z)); dv = mathutils.Vector(d)
        for k in np.nonzero(~ve & (no @ d > .03))[0]:
            if bvh.ray_cast(mathutils.Vector(c[k] + no[k] * .005), dv)[0] is None: ct[k] += 1; ve[k] = ct[k] >= minimo
    bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); viz = ve
    for _ in range(folga): q = viz.copy(); [q.__setitem__(h.index, True) for f in bm.faces if viz[f.index] for e in f.verts for h in e.link_faces]; viz = q
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if not viz[f.index]], context='FACES'); bm.to_mesh(me); bm.free(); me.update()


def _ilhas(me):
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    nl, nf = len(me.loops), len(me.polygons); uv = np.empty(nl * 2, F); me.uv_layers.active.data.foreach_get('uv', uv); uv = uv.reshape(-1, 2); lv = np.empty(nl, np.int32); me.loops.foreach_get('vertex_index', lv); lf = np.repeat(np.arange(nf), 3); k = np.unique(np.stack([lv, np.round(uv[:, 0] * 1e5).astype(np.int64), np.round(uv[:, 1] * 1e5).astype(np.int64)], 1), axis=0, return_inverse=True)[1].ravel(); m = k.max() + 1; i = connected_components(coo_matrix((np.ones(nl), (lf, nf + k)), (nf + m, nf + m)), directed=False)[1][:nf]; return uv, lf, np.unique(i, return_inverse=True)[1]


def _troca_material(altas, modo):
    """põe cada material para emitir só a cor de base, ou só o que acende; devolve quem desfaz"""
    V = []
    for m in {s.material for o in altas for s in o.material_slots if s.material}:
        q = m.node_tree; sai = next(x for x in q.nodes if x.type == 'OUTPUT_MATERIAL'); velho = sai.inputs['Surface'].links[0].from_socket if sai.inputs['Surface'].is_linked else None; e = q.nodes.new('ShaderNodeEmission'); p = next((x for x in q.nodes if x.type == 'BSDF_PRINCIPLED'), None); em = next((x for x in q.nodes if x.type == 'EMISSION' and x is not e), None)
        def liga(a, b): q.links.new(a.links[0].from_socket, b) if a.is_linked else setattr(b, 'default_value', a.default_value)
        if modo == 'cor': e.inputs['Strength'].default_value = 1.0; liga(p.inputs['Base Color'], e.inputs['Color']) if p else setattr(e.inputs['Color'], 'default_value', (0, 0, 0, 1))
        else: a, b = (p.inputs['Emission Color'], p.inputs['Emission Strength']) if p else (em.inputs['Color'], em.inputs['Strength']); liga(a, e.inputs['Color']); liga(b, e.inputs['Strength'])
        q.links.new(e.outputs[0], sai.inputs['Surface']); V.append((q, sai, velho, e))
    def desfaz():
        for q, s, v, e in V: (q.links.new(v, s.inputs['Surface']) if v else None); q.nodes.remove(e)
    return desfaz


def _assa(partes, tipo, T, am, ext):
    """assa cada grupo com as suas esculturas, tudo na mesma imagem; o que ficou de fora pega a cor do vizinho"""
    s = bpy.context.scene; im = bpy.data.images.new('a_' + tipo, T, T, alpha=False, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(np.full(T * T * 4, -9, F)); im.update(); r = s.render; r.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.use_denoising = False; s.cycles.samples = am; r.bake.use_selected_to_active = True; r.bake.max_ray_distance = 0.0; r.bake.margin = 0; r.bake.use_clear = False
    for altas, b, e in partes:
        m = b.data.materials[0]; t = m.node_tree; no = t.nodes.get('alvo') or t.nodes.new('ShaderNodeTexImage'); no.name = 'alvo'; no.image = im; t.nodes.active = no; r.bake.cage_extrusion = e * ext; bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in altas]; b.hide_render = False; b.select_set(True); bpy.context.view_layer.objects.active = b; bpy.ops.object.bake(type=tipo); b.hide_render = True
    a = np.empty(T * T * 4, F); im.pixels.foreach_get(a); bpy.data.images.remove(im); a = a.reshape(T, T, 4)[..., :3]; falta = a.min(2) < -5; i = ndimage.distance_transform_edt(falta, return_distances=False, return_indices=True); return a[i[0], i[1]].copy(), ~falta


def _reduz(a, k): h, w = a.shape[0] // k, a.shape[1] // k; return a.reshape(h, k, w, k, -1).mean((1, 3))


def _srgb(x): x = np.clip(x, 0, 1); return np.where(x <= .0031308, x * 12.92, 1.055 * x ** (1 / 2.4) - .055)


def _grava(f, x, q=90): from PIL import Image; Image.fromarray((_srgb(x)[::-1] * 255 + .5).astype(np.uint8), 'RGB').save(f, quality=q, method=6)


def _estudio():
    """luz de oficina para pintar o volume e o reflexo do metal: janela grande em cima, fio frio atrás, chão morno"""
    s = bpy.context.scene; w = bpy.data.worlds.new('oficina'); s.world = w; w.use_nodes = True; t = w.node_tree; fu = next(x for x in t.nodes if x.type == 'BACKGROUND'); co, se, ra = (t.nodes.new('ShaderNode' + x) for x in ('TexCoord', 'SeparateXYZ', 'ValToRGB')); mp = t.nodes.new('ShaderNodeMapRange'); mp.inputs[1].default_value = -1; t.links.new(co.outputs['Generated'], se.inputs[0]); t.links.new(se.outputs[2], mp.inputs[0]); t.links.new(mp.outputs[0], ra.inputs[0]); t.links.new(ra.outputs[0], fu.inputs[0]); e = ra.color_ramp.elements; e[0].position, e[0].color = .0, (.10, .07, .05, 1); e[1].position, e[1].color = 1.0, (1.5, 1.5, 1.5, 1)
    for p, c in ((.42, (.05, .05, .07, 1)), (.52, (.30, .33, .40, 1)), (.66, (.22, .24, .30, 1)), (.80, (1.1, 1.08, 1.02, 1))): q = e.new(p); q.color = c
    fu.inputs[1].default_value = .9


def _abre_pele(b, corpo, costura):
    """abre a textura: o corpo em poucos pedaços grandes, cortado onde 'costura' manda (por dentro das pernas, atrás das orelhas); o resto por ângulo"""
    me = b.data; nf = len(me.polygons); pc = np.empty(nf, np.int32); me.attributes['peca'].data.foreach_get('value', pc); me.uv_layers.new(name='UVMap') if not me.uv_layers else None; bpy.context.tool_settings.mesh_select_mode = (False, False, True); sel = lambda q: (bpy.ops.object.mode_set(mode='OBJECT'), me.vertices.foreach_set('select', np.zeros(len(me.vertices), bool)), me.edges.foreach_set('select', np.zeros(len(me.edges), bool)), me.polygons.foreach_set('select', q), bpy.ops.object.mode_set(mode='EDIT'))
    if costura:
        c = np.array([p.center for p in me.polygons]); rot, ang = costura(np.stack([c[:, 0], c[:, 2], -c[:, 1]], 1)); le = np.empty(len(me.loops), np.int32); me.loops.foreach_get('edge_index', le); dono = np.full((len(me.edges), 2), -1); lf = np.repeat(np.arange(nf), 3)
        for e, f in zip(le, lf): dono[e, 0 if dono[e, 0] < 0 else 1] = f
        a, g = dono.T; ok = (a >= 0) & (g >= 0); corte = ok & ((rot[a] != rot[g]) | (np.abs(ang[a] - ang[g]) > PI)); me.edges.foreach_set('use_seam', corte); sel(pc == corpo); bpy.ops.uv.unwrap(method='MINIMUM_STRETCH', fill_holes=True, margin=.002, iterations=60)
    sel(pc != corpo if costura else np.ones(nf, bool)); bpy.ops.uv.smart_project(angle_limit=math.radians(86), island_margin=.003); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode='OBJECT')
def _duas(partes, altas, armadura_, tipo, T, am):
    """assa duas vezes: o corpo sem a armadura por cima (ela só entra com o nível, não pode deixar sombra pintada) e a armadura com tudo no lugar"""
    arm = [o for n in armadura_ for o in altas.get(n, [])]; dela = [p for p in partes if p[0] and p[0][0] in arm]; dele = [p for p in partes if p not in dela]; [setattr(o, 'hide_render', True) for o in arm]; a, ca = _assa(dele, tipo, T, am, 1.0); [setattr(o, 'hide_render', False) for o in arm]
    if not dela: return a
    b, cb = _assa(dela, tipo, T, am, 1.0); k = ndimage.distance_transform_edt(~ca) <= ndimage.distance_transform_edt(~cb); return np.where(k[..., None], a, b)
def compoe(C, L, A, O, M, cob, tinta=(.85, .30), aco=None, claro=1.0, fundo=.22, Li=None):
    """junta os mapas assados na cor final. C = cor de base, L = o que acende, A = sombra de contato, O = luz da oficina, M = quanto é metal.
    aco = (reflexo, cor de base, contraste, tom): metal escuro de verdade. No metal a cor de base é tinta de reflexo, não cor de superfície: sem isto a armadura negra sai cinza no jogo"""
    y = O.mean(2, keepdims=True); bs = C.mean(2, keepdims=True); som = np.clip(y / np.maximum(bs, .010), 0, 4); som = som / np.median(som[cob]); X = C * (fundo + (1 - fundo) * A) * np.clip(.50 + .50 * som, .35 + .5 * (fundo - .22), 1.55)
    if aco and isinstance(aco[0], (tuple, list)): q = np.clip(Li.astype(int), 0, len(aco) - 1); km, kc, g = (np.array([a[i] for a in aco], F)[q][..., None] for i in range(3)); tom = np.array([a[3] for a in aco], F)[q]; R = (np.maximum(y, 1e-5) / .10) ** g * .10 * tom * (.6 + .4 * O / np.maximum(y, 1e-5)) * km + C * kc * (.3 + .7 * A)      # mais de um metal: cada ponto com o seu
    elif aco: km, kc, g, tom = aco; R = (np.maximum(y, 1e-5) / .10) ** g * .10 * np.array(tom, F) * (.6 + .4 * O / np.maximum(y, 1e-5)) * km + C * kc * (.3 + .7 * A)
    else: R = O * tinta[0] + C * tinta[1] * A
    X = X * (1 - M) + R * M; L2 = np.maximum(0, L); L2 = L2 / np.maximum(1, L2.max(2, keepdims=True)); return X * (1 - .80 * np.clip(L2.max(2, keepdims=True) * 1.5, 0, 1)) * claro, L2
def recompoe(nome, pasta, **k):
    """refaz só a pintura a partir dos mapas guardados da última assada"""
    d = np.load('/tmp/kxd/%s_tex.npz' % nome); X, L2 = compoe(*(d[q] for q in ('C', 'L', 'A', 'O', 'M', 'cob')), Li=d['Li'] if 'Li' in d else None, **k); _grava(f'{pasta}/{nome}_cor.webp', X); _grava(f'{pasta}/{nome}_brilho.webp', _reduz(L2, 2))
def exporta(nome, saida, lisa, cota, grupos, armadura_, detalhe={}, so_textura=(), T=1024, metal={}, juntas=None, claro=1.0, costura=None, chapas=(), parte={}, parte_pele={}, sim=None, tam=1.0, tinta=(.85, .30), aco=None, foco={}, fundo=.22, torce=None, liga={}):
    """da cena esculpida ao modelo do jogo. lisa = (pontos, faces) do corpo sem rachadura; cota = triângulos por peça na metade direita; grupos = [(peças, folga do raio)] assados juntos; armadura_ = peças da segunda malha; metal = quanto do reflexo da oficina entra na cor; tinta = (reflexo, cor de base) no metal"""
    import time, json; t0 = time.time(); meio_ = lambda n: sim is None or n in sim      # sim = peças iguais dos dois lados (None = todas): só a metade direita é assada, e o outro lado usa a mesma pintura
    if tam != 1: [o.data.vertices.foreach_set('co', (_co(o) * tam).astype(F).ravel()) or setattr(o, 'matrix_world', mathutils.Matrix.Identity(4)) for o in bpy.context.scene.objects if o.type == 'MESH']; [LEVES.__setitem__(n, (np.asarray(v) * tam, f_)) for n, (v, f_) in list(LEVES.items())]
    faixa_ = FAIXA if any(o.name.split('.')[0] == 'fogo' for o in bpy.context.scene.objects) else 0.0; diz = lambda *a: print('%5.1fs' % (time.time() - t0), *a, flush=True); s = bpy.context.scene; [bpy.data.objects.remove(o) for o in list(s.objects) if o.type in ('LIGHT', 'CAMERA')]; base = lambda o: o.name.split('.')[0]; fogo_ = [o for o in s.objects if base(o) == 'fogo']; altas = {}; [altas.setdefault(base(o), []).append(o) for o in s.objects if o.type == 'MESH' and base(o) != 'fogo']; baixo = {}
    for o in fogo_: o.hide_render = True
    for n, L in altas.items():
        if n in so_textura: continue
        if n == 'corpo' and lisa is not None: c = _pelada(*lisa[:2], 'l_corpo')
        elif n in LEVES: c = _pelada(*LEVES[n], 'l_' + n)
        elif n in LISAS: P = LISAS[n]; c = _pelada(np.concatenate([np.asarray(v) for v, _ in P]), np.concatenate([np.asarray(k) + z for (_, k), z in zip(P, np.cumsum([0] + [len(v) for v, _ in P[:-1]]))]), 'l_' + n)
        else: c = _pelada(*(lambda P: (np.concatenate([_co(o) for o in P]), np.concatenate([_faces(o) + k for o, k in zip(P, np.cumsum([0] + [len(o.data.vertices) for o in P[:-1]]))])))(L), 'l_' + n)
        _aplica(c, 'WELD', merge_threshold=.0004)
        if n not in LEVES: _normais(c); _avesso(c)
        if meio_(n): _metade(c)
        q = cota.get(n, 60)
        if len(c.data.polygons) > q * 5 and n not in LEVES: _menos(c, q * 5, foco.get(n))
        baixo[n] = c
    diz('metades', {n: len(c.data.polygons) for n, c in baixo.items()}); from mathutils.bvhtree import BVHTree
    def caixa(nomes): V, K, k = [], [], 0; [(lambda v, f: (V.extend([v, v * (-1, 1, 1)]), K.extend([f + k_[0], (f if meio_(n) else f[:0]) + k_[0] + len(v)]), k_.__setitem__(0, k_[0] + 2 * len(v))))(_co(baixo[n]), _faces(baixo[n])) for n in nomes] if (k_ := [0]) else None; return BVHTree.FromPolygons(np.concatenate(V).tolist(), np.concatenate(K).tolist())
    b0, b1 = caixa([n for n in baixo if n not in armadura_]), caixa(list(baixo))
    for n, c in baixo.items():
        if n not in ('franja',): _escondidas(c, b1 if n in armadura_ else b0, folga=1 if n in chapas else 2, minimo=6 if n in chapas else 1)
        q = cota.get(n, 60)
        if len(c.data.polygons) > q and n not in LEVES: _menos(c, q, foco.get(n))
        if meio_(n): _encosta(c)
        a = c.data.attributes.new('peca', 'INT', 'FACE'); a.data.foreach_set('value', np.full(len(c.data.polygons), list(baixo).index(n), np.int32))
    diz('leves', {n: len(c.data.polygons) for n, c in baixo.items()}); nomes = list(baixo); b = _junta(list(baixo.values()), 'metade'); m = bpy.data.materials.new('leve'); m.use_nodes = True; b.data.materials.clear(); b.data.materials.append(m); _so(b); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.dissolve_degenerate(threshold=.0006); bpy.ops.mesh.quads_convert_to_tris(); bpy.ops.object.mode_set(mode='OBJECT'); _abre_pele(b, nomes.index('corpo') if 'corpo' in nomes else -1, costura)
    uv, lf, il = _ilhas(b.data); n_ = il.max() + 1; pc = np.empty(len(b.data.polygons), np.int32); b.data.attributes['peca'].data.foreach_get('value', pc); ar = np.empty(len(pc), F); b.data.polygons.foreach_get('area', ar); ce = np.array([p.center for p in b.data.polygons]); fat = np.array([detalhe.get(n, 1.0) for n in nomes])[pc]
    if 'cabeca' in detalhe and 'corpo' in nomes and 'cabeca' not in nomes: fat = np.where((pc == nomes.index('corpo')) & (ce[:, 1] < -1.02) & (ce[:, 2] > 1.70), detalhe['cabeca'], fat)
    e = np.bincount(il, ar * fat, n_) / np.maximum(np.bincount(il, ar, n_), 1e-9); i = il[lf]; ct = np.stack([np.bincount(i, uv[:, j], n_) / np.maximum(np.bincount(i, minlength=n_), 1) for j in (0, 1)], 1); b.data.uv_layers.active.data.foreach_set('uv', (ct[i] + (uv - ct[i]) * e[i][:, None]).astype(F).ravel()); _so(b); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin_method='FRACTION', margin=.0022, rotate=True, scale=True, shape_method='CONCAVE'); bpy.ops.object.mode_set(mode='OBJECT'); uv, _, _ = _ilhas(b.data); uv[:, 1] = faixa_ + .002 + uv[:, 1] * (1 - faixa_ - .002); b.data.uv_layers.active.data.foreach_set('uv', uv.astype(F).ravel()); diz('ilhas', n_); partes = []; import bmesh
    _so(b); bpy.ops.object.shade_smooth()
    for L, ext in grupos:
        k = [nomes.index(n) for n in L if n in nomes]; hi = [o for n in L for o in altas.get(n, [])]; d = b.copy(); d.data = b.data.copy(); s.collection.objects.link(d); bm = bmesh.new(); bm.from_mesh(d.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[f for f in bm.faces if pc[f.index] not in k], context='FACES'); bm.to_mesh(d.data); bm.free(); d.hide_render = True; partes.append((hi, d, ext)) if len(d.data.polygons) else None
    vp = np.zeros(len(b.data.vertices), F); fv = _faces(b); [vp.__setitem__(fv[pc == i].ravel(), parte.get(n, 0)) for i, n in enumerate(nomes)]; cp = nomes.index('corpo') if 'corpo' in nomes else -1; ce = np.array([p.center for p in b.data.polygons]); rot = costura(np.stack([ce[:, 0], ce[:, 2], -ce[:, 1]], 1))[0] if costura else np.zeros(len(pc), int); [vp.__setitem__(fv[(pc == cp) & (rot == r)].ravel(), q) for r, q in parte_pele.items()]; b.data.attributes.new('_PARTE', 'FLOAT', 'POINT').data.foreach_set('value', vp); b.hide_render = True; todas = [o for L in altas.values() for o in L]; falta_ = [n for n in altas if not any(n in L for L, _ in grupos)]; assert not falta_, falta_
    desf = _troca_material(todas, 'cor'); C, cob = _assa(partes, 'EMIT', 2 * T, int(arg('cores', '5')), 1.0); desf(); diz('cor'); desf = _troca_material(todas, 'luz'); L_, _ = _assa(partes, 'EMIT', T, 5, 1.0); desf(); diz('luz')
    for o in todas: _normais(o); _avesso(o)
    for m_ in {s_.material for o in todas for s_ in o.material_slots}:
        for x in m_.node_tree.nodes:
            if x.type == 'BSDF_PRINCIPLED': [m_.node_tree.links.remove(l) for l in list(x.inputs['Emission Strength'].links)]; x.inputs['Emission Strength'].default_value = 0
            if x.type == 'EMISSION': [m_.node_tree.links.remove(l) for l in list(x.inputs['Strength'].links)]; x.inputs['Strength'].default_value = 0
    _estudio(); s.world.light_settings.distance = .45; A, O = _duas(partes, altas, armadura_, 'AO', T, int(arg('sombras', '20'))), _duas(partes, altas, armadura_, 'COMBINED', T, int(arg('luzes', '24'))); diz('sombra e oficina')
    # quanto de metal em cada ponto da textura: pinta cada face com o valor da peça dela
    from PIL import Image, ImageDraw; im = Image.new('F', (T, T), 0.0); dr = ImageDraw.Draw(im); U = uv.reshape(-1, 3, 2) * T; [dr.polygon([tuple(p) for p in U[j]], fill=float(metal.get(nomes[pc[j]], 0))) for j in range(len(pc)) if metal.get(nomes[pc[j]], 0)]; Mt = np.asarray(im)[..., None]; Mt = ndimage.maximum_filter(Mt, (5, 5, 1)); C = _reduz(C, 2); i2 = Image.new('F', (T, T), 0.0); d2 = ImageDraw.Draw(i2); [d2.polygon([tuple(p) for p in U[j]], fill=float(liga.get(nomes[pc[j]], 0)), outline=float(liga.get(nomes[pc[j]], 0))) for j in range(len(pc)) if liga.get(nomes[pc[j]], 0)]; Li = ndimage.maximum_filter(np.asarray(i2), 5); np.savez('/tmp/kxd/%s_tex.npz' % nome, C=C, L=L_, A=A, O=O, M=Mt, cob=cob[::2, ::2], Li=Li); X, L2 = compoe(C, L_, A, O, Mt, cob[::2, ::2], tinta, aco, claro, fundo, Li)
    if faixa_: Cf, Lf = pinta_fogo(T, 2); h = Cf.shape[0] // 2; X[:h], L2[:h] = _reduz(Cf, 2), _reduz(Lf, 2)
    diz('texturas')
    # espelha, solda no meio, junta o fogo e separa a armadura
    [bpy.data.objects.remove(d) for _, d, _ in partes]; [bpy.data.objects.remove(o) for o in todas]; c = b.copy(); c.data = b.data.copy(); s.collection.objects.link(c)
    if sim is not None: ks = {nomes.index(n) for n in sim if n in nomes}; bm = bmesh.new(); bm.from_mesh(c.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[f for f in bm.faces if pc[f.index] not in ks], context='FACES'); bm.to_mesh(c.data); bm.free()
    v = _co(c); c.data.vertices.foreach_set('co', (v * (-1, 1, 1)).astype(F).ravel()); _so(c); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.flip_normals(); bpy.ops.object.mode_set(mode='OBJECT'); b.hide_render = False; b = _junta([b, c], nome); bm = bmesh.new(); bm.from_mesh(b.data); bmesh.ops.remove_doubles(bm, verts=[q for q in bm.verts if abs(q.co.x) < 1e-5], dist=.0004); bm.to_mesh(b.data); bm.free(); pc = np.empty(len(b.data.polygons), np.int32); b.data.attributes['peca'].data.foreach_get('value', pc); partes_ = []
    for nm, quais in (('corpo', [i for i, n in enumerate(nomes) if n not in armadura_]), ('armadura', [i for i, n in enumerate(nomes) if n in armadura_])): d = b.copy(); d.data = b.data.copy(); s.collection.objects.link(d); bm = bmesh.new(); bm.from_mesh(d.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[f for f in bm.faces if pc[f.index] not in quais], context='FACES'); bm.to_mesh(d.data); bm.free(); partes_.append((nm, d))
    bpy.data.objects.remove(b); partes_ = [(nm, d) for nm, d in partes_ if len(d.data.polygons) or bpy.data.objects.remove(d)]
    if not fogo_: m.name = nome; t = m.node_tree; [t.nodes.remove(x) for x in list(t.nodes) if x.type == 'TEX_IMAGE']
    else:
        f = fogo_[0]; w = f.data.uv_layers.new(name=partes_[0][1].data.uv_layers.active.name); li = np.empty(len(f.data.loops), np.int32); f.data.loops.foreach_get('vertex_index', li); at = []
        for k in ('u', 'v'): x = np.empty(len(f.data.vertices), F); f.data.attributes[k].data.foreach_get('value', x); at.append(x[li])
        w.data.foreach_set('uv', np.stack(at, 1).ravel()); f.data.materials.clear(); f.data.materials.append(m); f.hide_render = False; d = _junta([partes_[0][1], f], 'corpo'); partes_[0] = ('corpo', d); m.name = nome; t = m.node_tree; [t.nodes.remove(x) for x in list(t.nodes) if x.type == 'TEX_IMAGE']
    os.makedirs(saida, exist_ok=True); inf = {}
    if torce: [d.data.vertices.foreach_set('co', np.asarray(torce(_co(d).astype(float)), F).ravel()) for _, d in partes_]      # entorta só no fim: a pintura foi feita com a figura reta, igual dos dois lados
    for nm, d in partes_:
        for a in [a.name for a in d.data.attributes if a.name in ('peca', 'u', 'v', 'comp', 'sharp_edge')]: d.data.attributes.remove(d.data.attributes[a])
        d.name = d.data.name = nm; _so(d); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(74)); v = _co(d); inf[nm] = (len(d.data.polygons), v.min(0).round(2).tolist(), v.max(0).round(2).tolist())
    _grava(f'{saida}/{nome}_cor.webp', X); _grava(f'{saida}/{nome}_brilho.webp', _reduz(L2, 2)); bpy.ops.object.select_all(action='DESELECT'); [d.select_set(True) for _, d in partes_]; bpy.ops.export_scene.gltf(filepath=f'{saida}/{nome}.glb', export_format='GLB', use_selection=True, export_yup=True, export_animations=False, export_image_format='NONE', export_tangents=False, export_attributes=True)
    if juntas: json.dump(juntas, open(f'{saida}/{nome}.json', 'w'), ensure_ascii=False, indent=1)
    diz('PRONTO', inf, {e: os.path.getsize(f'{saida}/{nome}{e}') // 1024 for e in ('.glb', '_cor.webp', '_brilho.webp')})
