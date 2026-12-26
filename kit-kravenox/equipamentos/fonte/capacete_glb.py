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
CAB = np.load(AQ + '/cabecas.npz'); CENTRO = -.30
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
CFG = {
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
    mod = sys.modules[PECAS[peca].__module__]; [setattr(mod, n, lambda *a, **k: None) for n in ('vitrine', 'foto', 'luz') if hasattr(mod, n)]; mod.EM_3D = True; limpa(); G = miolo_do_elmo(C) if C.get('miolo') else None; PECAS[peca](); L = []
    for o in list(bpy.data.objects):
        if o.type != 'MESH' or any(o.name.lower().startswith(f) for f in C['fora']) or (o.data.materials and o.data.materials[0].name.split('.')[0] in C.get('fora_mat', ())): bpy.data.objects.remove(o); continue
        v = malha(o); v = (v - (0, 0, C['z0'])) * C['esc']; f = C.get('ajeita'); v = f(o.name.split('.')[0], v) if f else v; v = veste(v, C, G) if G is not None else v; o.matrix_world = mathutils.Matrix.Identity(4); o.data.vertices.foreach_set('co', v.astype(F).ravel()); o.data.update(); L.append(o)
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
def leve(L, C):
    G = {}
    for o in L: n = o.name.split('.')[0]; G.setdefault('casca' if n in C.get('casca', ()) else n, []).append(o)
    R = []
    for n, l in G.items():
        f = C.get('cartas', {}).get(n)
        if f: c = f(); 
        else:
            c = junta_([copia(o, 'l') for o in l], 'leve_' + n); c.data.materials.clear()
            if n == 'casca':
                c.data.remesh_voxel_size = C['vox']; bpy.context.view_layer.objects.active = c; aplica(c, 'REMESH', mode='VOXEL', voxel_size=C['vox']); f_ = C.get('fecha', 0)
                if f_: aplica(c, 'DISPLACE', strength=f_, mid_level=0); aplica(c, 'REMESH', mode='VOXEL', voxel_size=C['vox']); aplica(c, 'DISPLACE', strength=-f_ * .9, mid_level=0); aplica(c, 'REMESH', mode='VOXEL', voxel_size=C['vox'])      # incha e murcha: some a fresta entre as placas
                aplica(c, 'TRIANGULATE'); aplica(c, 'DECIMATE', ratio=min(1.0, 11000 / max(1, len(c.data.polygons)))); so_o_que_se_ve(c, C)
            elif n in C.get('esconde', ()): so_o_que_se_ve(c, C, 60)
            aplica(c, 'TRIANGULATE'); q = C['cota'].get(n, 100); aplica(c, 'DECIMATE', ratio=min(1.0, q / max(1, len(c.data.polygons))), use_symmetry=False)
        R.append(c)
    o = junta_(R, 'capacete'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.dissolve_degenerate(threshold=.0008); bpy.ops.mesh.quads_convert_to_tris(); bpy.ops.mesh.normals_make_consistent(inside=False) if C.get('vira') else None; bpy.ops.uv.smart_project(angle_limit=math.radians(C.get('ang', 62)), island_margin=.004); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin_method='FRACTION', margin=.0035, rotate=True, shape_method='CONCAVE'); bpy.ops.object.mode_set(mode='OBJECT'); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(C.get('quina', 48))); return o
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
def so_cor(q, e):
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
    C = CFG[peca]; s = bpy.context.scene; altas = esculpe(peca, C); print([o.name for o in altas]); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.use_denoising = False; T = int(arg('tex', '512')); b = leve(altas, C); b.data.materials.clear(); ext = C.get('ext', .035); print('triângulos', len(b.data.polygons), round(time.time() - T0), 's', flush=True)
    volta = troca(altas, so_cor); cor_ = assa(altas, b, 'cor', 'EMIT', T * 2, 8, ext); volta(); volta = troca(altas, so_luz); luz_ = assa(altas, b, 'brilho', 'EMIT', T, 8, ext); volta(); sem_luz(altas); estudio(); com = assa(altas, b, 'luz', 'COMBINED', T * 2, int(arg('am', '12')), ext)
    # a cor de base com o volume da luz de estúdio pintado por cima (o jogo ainda ilumina depois, por isso só metade)
    k = C['metal']; cor_, com = reduz(cor_, 2), reduz(com, 2); y = com.mean(2, keepdims=True); base = cor_.mean(2, keepdims=True); som = np.clip(y / np.maximum(base, .012), 0, 3.0); som = som / np.median(som); x = cor_ * np.clip(.35 + .65 * som, .10, 1.9); x = x * (1 - k) + com * k * 1.1; x = x * C.get('claro', 1.25); luz_ = reduz(luz_, 2) * C['brilho']; e = luz_ / np.maximum(1, luz_.max(2, keepdims=True)); x = x * (1 - .85 * np.clip(e.max(2, keepdims=True), 0, 1).repeat(2, 0).repeat(2, 1)); np.savez(f'/tmp/c3-{peca}.npz', cor=cor_, com=com, luz=luz_)
    m = bpy.data.materials.new('capacete'); m.use_nodes = True; t = m.node_tree; p = principal(t); p.inputs['Roughness'].default_value = C.get('rug', .62); p.inputs['Metallic'].default_value = 0.0; p.inputs['Emission Strength'].default_value = 1.0; m.use_backface_culling = not C.get('dois_lados', False); tem = e.max() > .02
    for im, q in ((imagem('cor', srgb(np.clip(x, 0, 1))), 'Base Color'),) + (((imagem('brilho', srgb(np.clip(e, 0, 1))), 'Emission Color'),) if tem else ()): n = t.nodes.new('ShaderNodeTexImage'); n.image = im; t.links.new(n.outputs[0], p.inputs[q])
    b.data.materials.clear(); b.data.materials.append(m); b.name = b.data.name = peca; os.makedirs(sai, exist_ok=True); fl = f'{sai}/{peca}.glb'; bpy.ops.object.select_all(action='DESELECT'); b.select_set(True); bpy.context.view_layer.objects.active = b
    bpy.ops.export_scene.gltf(filepath=fl, export_format='GLB', use_selection=True, export_yup=True, export_animations=False, export_image_format='JPEG', export_image_quality=int(arg('jpg', '76')), export_tangents=False); v = malha(b); print('PRONTO', peca, os.path.getsize(fl) // 1024, 'KB', len(b.data.polygons), 'triângulos, de', v.min(0).round(2), 'a', v.max(0).round(2), flush=True)
if __name__ == '__main__': [faz(p, arg('saida', '/tmp/c3')) for p in arg('peca').split(',')]
