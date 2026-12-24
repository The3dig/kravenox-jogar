# Do molde ao boneco que anda: malha leve, cor e relevo assados do molde em alta, o mesmo esqueleto
# de 18 ossos do Kravenox (nomes iguais) e três animações: parado, andando e atacando.
#   python heroi_glb.py --forma=0..9 --saida=PASTA [--passo=0.026]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from thornox_formas import *
from esqueleto_kravenox import OSSOS, pesos_corpo, grava_pesos, aplica, pontos, K      # o corpo tem as medidas do Kravenox: mesmos ossos, mesmos pesos
import mathutils

FAIXAS = ['luz', 'luz_cheia', 'marfim', 'marfim_ouro', 'ouro', 'ouro_vivo', 'madeira']      # uma linha de cor para cada material dos adornos
QUOTA = {'corpo': 10600, 'presas': 220, 'olhos': 520}; ESC_UV = {'presas': 1.2, 'olhos': 1.7}


def pesos(p):
    """quanto cada osso manda em cada ponto. Espinho segue inteiro o lugar de onde nasce"""
    p = np.array(p, F); q = p.copy()
    for a, b, r in espinhos():
        ab = b - a; t = np.clip((p - a) @ ab / (ab @ ab), 0, 1); d = np.linalg.norm(p - a - ab * t[:, None], axis=1); m = (d < r * (1 - t) + .08) & (t > .16); q[m] = a + ab * .1
    return pesos_corpo(q)


def base_leve(ps, passo):
    """malha leve com as texturas do molde: cor, relevo e as máscaras de luz. Uma vez para as dez"""
    f = '/tmp/thx-leve-%s.npz' % passo
    if os.path.exists(f) and os.path.getmtime(f) > max(os.path.getmtime(os.path.abspath(x)) for x in ('thornox.py', '/tmp/thx-corpo-%s.npz' % passo) if os.path.exists(x)): return np.load(f)
    limpa(); s = bpy.context.scene; nomes = list(QUOTA); mats = {'corpo': m_corpo(), 'presas': m_presas(), 'olhos': m_liso('#4a2604')}; altas = [objeto('alta_' + n, ps[n], mats[n]) for n in nomes]; leves = []
    for i, n in enumerate(nomes):
        c = objeto('leve_' + n, (ps[n][0], ps[n][1], {}), mats[n]); c.data.materials.clear(); aplica(c, 'DECIMATE', ratio=min(1.0, QUOTA[n] / len(ps[n][1]))); a = c.data.attributes.new('peca', 'INT', 'FACE'); a.data.foreach_set('value', np.full(len(c.data.polygons), i, np.int32)); leves.append(c)
    bpy.ops.object.select_all(action='DESELECT'); [c.select_set(True) for c in leves]; bpy.context.view_layer.objects.active = leves[0]; bpy.ops.object.join(); b = bpy.context.view_layer.objects.active
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.quads_convert_to_tris(); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.uv.smart_project(angle_limit=math.radians(64), island_margin=.003); bpy.ops.object.mode_set(mode='OBJECT'); bpy.ops.object.shade_smooth()
    me = b.data; pc = np.empty(len(me.polygons), np.int32); me.attributes['peca'].data.foreach_get('value', pc); uv = np.empty(len(me.loops) * 2, F); me.uv_layers.active.data.foreach_get('uv', uv); uv = uv.reshape(-1, 2); cantos = np.repeat(pc, 3)
    for i, n in enumerate(nomes):      # rosto e olhos ganham mais pontos de textura que o resto
        if n in ESC_UV: uv[cantos == i] *= ESC_UV[n]
    me.uv_layers.active.data.foreach_set('uv', uv.ravel()); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=.004, rotate=True); bpy.ops.object.mode_set(mode='OBJECT')
    # ---- assa peça por peça
    import bmesh
    mat = bpy.data.materials.new('assa'); mat.use_nodes = True; t = mat.node_tree; me.materials.append(mat); r = s.render; r.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.use_denoising = False; s.world = bpy.data.worlds.new('m'); r.bake.use_selected_to_active = True; r.bake.max_ray_distance = 0.0; r.bake.margin = 8; r.bake.use_clear = False; partes = []; b.hide_render = True
    for i in range(len(nomes)):
        d = b.copy(); d.data = me.copy(); s.collection.objects.link(d); bm = bmesh.new(); bm.from_mesh(d.data); bmesh.ops.delete(bm, geom=[x for x, y in zip(bm.faces, pc != i) if y], context='FACES'); bm.to_mesh(d.data); bm.free(); d.hide_render = True; partes.append(d)
    ext = [.05, .010, .012]
    def assa(nome, tipo, am, cor_=True):
        im = bpy.data.images.new(nome, 1024, 1024, alpha=False); im.colorspace_settings.name = 'sRGB' if cor_ else 'Non-Color'; no = t.nodes.new('ShaderNodeTexImage'); no.image = im; t.nodes.active = no; s.cycles.samples = am
        for o, d, e in zip(altas, partes, ext): r.bake.cage_extrusion = e; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); d.hide_render = False; d.select_set(True); bpy.context.view_layer.objects.active = d; bpy.ops.object.bake(type=tipo); d.hide_render = True
        a = np.empty(1024 * 1024 * 4, F); im.pixels.foreach_get(a); return a.reshape(1024, 1024, 4)[..., :3].copy()
    rel = assa('relevo', 'NORMAL', 6, False)
    def troca(f):      # cada peça passa a mostrar só o que f devolve, como luz
        for o in altas: q = o.data.materials[0].node_tree; sai = next(x for x in q.nodes if x.type == 'OUTPUT_MATERIAL'); e = q.nodes.new('ShaderNodeEmission'); f(o, q, e); q.links.new(e.outputs[0], sai.inputs['Surface'])
    def so_cor(o, q, e):
        ao = q.nodes.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value = .5; ao.samples = 8; bc = next(x for x in q.nodes if x.type == 'BSDF_PRINCIPLED').inputs['Base Color']
        if bc.is_linked: q.links.new(bc.links[0].from_socket, ao.inputs['Color'])
        else: ao.inputs['Color'].default_value = bc.default_value
        mx = q.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[0].default_value = .8; ea, eb = [i for i in mx.inputs if i.type == 'RGBA'][:2]
        if bc.is_linked: q.links.new(bc.links[0].from_socket, ea)
        else: ea.default_value = bc.default_value
        q.links.new(ao.outputs['Color'], eb); q.links.new(next(x for x in mx.outputs if x.type == 'RGBA'), e.inputs['Color'])
    troca(so_cor); cor_ = assa('cor', 'EMIT', 20)
    def mascara(ks):
        def f(o, q, e):
            c = q.nodes.new('ShaderNodeCombineColor')
            for k, i in zip(ks, range(3)):
                if k in ('#corpo', '#olhos'): c.inputs[i].default_value = float(o.name == 'alta_' + k[1:])
                elif k and k in o.data.attributes: a = q.nodes.new('ShaderNodeAttribute'); a.attribute_name = k; q.links.new(a.outputs['Fac'], c.inputs[i])
                else: c.inputs[i].default_value = 0.0
            q.links.new(c.outputs[0], e.inputs['Color'])
        return f
    troca(mascara(('clarao', 'longe', 'ponta'))); m1 = assa('m1', 'EMIT', 6, False); troca(mascara(('barriga', '#corpo', '#olhos'))); m2 = assa('m2', 'EMIT', 4, False); troca(mascara(('iris', '', ''))); m3 = assa('m3', 'EMIT', 6, False)
    v = pontos(b); fa = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', fa); uv = np.empty(len(me.loops) * 2, F); me.uv_layers.active.data.foreach_get('uv', uv); np.savez(f + '.tmp.npz', v=v, f=fa.reshape(-1, 3), uv=uv, pc=pc, cor=cor_, relevo=rel, m1=m1, m2=m2, m3=m3); os.replace(f + '.tmp.npz', f); return np.load(f)


hexa = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], F); lin = lambda c: np.where(c <= .04045, c / 12.92, ((np.maximum(c, 0) + .055) / 1.055) ** 2.4); srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-7) ** (1 / 2.4) - .055)


def textura(nome, a, cor_=True):
    im = bpy.data.images.new(nome, a.shape[1], a.shape[0], alpha=False); x = np.ones((*a.shape[:2], 4), F); x[..., :3] = np.clip(a, 0, 1); im.colorspace_settings.name = 'sRGB' if cor_ else 'Non-Color'; im.pixels.foreach_set(x.ravel()); im.update(); im.pack(); return im


def texturas(N, d):
    """cor e brilho do corpo nesta forma, a partir das texturas assadas uma vez"""
    pl, pt, ol = MARCA[N]; c = lin(d['cor']); k = max(q for q in CORPO3 if q <= N); (az, ba), (az0, ba0) = CORPO3[k], (AZUL0, BARRIGA0); md = lambda p: (lin(hexa(p[0])) + lin(hexa(p[1]))) / 2; b, cp, oh = (d['m2'][..., i:i + 1] for i in range(3)); fator = (md(az) / md(az0)) * (1 - b) + (md(ba) / md(ba0)) * b; c = c * (1 + cp * (fator - 1)); e = np.zeros_like(c)
    cl, lo, po = (d['m1'][..., i:i + 1] for i in range(3)); passo_ = lambda x, a, b_: np.clip((x - a) / (b_ - a), 0, 1); fim = lin(hexa('#ffb21c' if N < 9 else '#ffc640')); ini = lin(hexa('#ff7404'))
    if pl: s = cl * (1 - passo_(lo, max(.02, pl - .12), pl + .04)) * cp; g = np.clip(s * 1.35, 0, 1); c = c * (1 - .97 * g); e = np.maximum(e, (ini * (1 - g) + fim * g) * g)
    if pt: p = passo_(po, 1 - pt, min(1.0, 1.42 - pt)) * cp; c = c * (1 - .93 * p); e = np.maximum(e, (ini * (1 - p) + fim * p) * p * .80)
    r = np.clip((d['m3'][..., 0:1] - .15) / .70, 0, 1); meio, borda = (lin(hexa(q)) for q in (('#ffdf70' if N < 9 else '#fff6d0'), ('#ff8a04' if N < 6 else '#ffa40c' if N < 9 else '#ffc030'))); e = np.where(oh > .5, (meio * (1 - r) + borda * r) * ol, e)
    return srgb(np.clip(c * (.86 if N < 9 else .72), 0, 1)) ** 1.10, srgb(np.clip(e * .82, 0, 1))      # calibrado com a luz do MMO (hemisfério 0,6 + sol 1,7, ACES, exposição 1)


def faixas(N):
    """uma régua de 256 pontos para cada material dos adornos: cor e brilho"""
    x = np.linspace(0, 1, 256)[:, None]; H = 8; cor_, bri = [], []; a, b, c = (lin(hexa(q)) for q in (('#9a3e02', '#ff8c08', '#ffce58') if N < 9 else ('#b85c04', '#ffa814', '#ffec9c'))); g = lambda ps_: np.stack([np.interp(x[:, 0], [p for p, _ in ps_], [q[i] for _, q in ps_]) for i in range(3)], 1); L = lambda h: lin(hexa(h))
    luz_ = g([(0, a), (.45, b), (.62, b), (1, c)]); tab = {'luz': (luz_ * .10, luz_ * np.interp(x, [0, .9], [.40, .86])), 'luz_cheia': (b * .08, (b * (1 - x) + c * x) * .80), 'marfim': (g([(0, L('#8d8472')), (.35, L('#b3a78f')), (1, L('#d6ccb6'))]), x * 0 + L('#0a0805')), 'marfim_ouro': (g([(0, L('#c8821e')), (.4, L('#d9b060')), (1, L('#e2d8c0'))]), g([(0, L('#8a4a08')), (.5, L('#6a5228')), (1, L('#4a4434'))])),
        'ouro': (g([(0, L('#8a5410')), (.6, L('#c9821a')), (1, L('#f2b640'))]), g([(0, L('#2a1604')), (1, L('#6a3c06'))])), 'ouro_vivo': (x * 0 + L('#c8841c'), x * 0 + L('#f0a62c')), 'madeira': (g([(0, L('#24150d')), (.5, L('#5b3a22')), (1, L('#7d5636'))]), x * 0)}
    for n in FAIXAS: cor_.append(np.repeat(srgb(np.clip(tab[n][0] + np.zeros((256, 3)), 0, 1))[None], H, 0)); bri.append(np.repeat(srgb(np.clip(tab[n][1] + np.zeros((256, 3)), 0, 1))[None], H, 0))
    z = np.zeros((64 - H * len(FAIXAS), 256, 3), F); return np.concatenate(cor_ + [z]), np.concatenate(bri + [z])


def pbr(nome, tex, brilho, rug, relevo=None):
    """só o que o glTF tem de fábrica: cor, brilho, relevo e aspereza (sem extensão nenhuma)"""
    m = bpy.data.materials.new(nome); m.use_nodes = True; t = m.node_tree; p = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); p.inputs['Roughness'].default_value = rug; p.inputs['Metallic'].default_value = 0.0; p.inputs['Emission Strength'].default_value = 1.0; m.use_backface_culling = True
    for im, e in ((tex, 'Base Color'), (brilho, 'Emission Color')): n = t.nodes.new('ShaderNodeTexImage'); n.image = im; t.links.new(n.outputs[0], p.inputs[e])
    if relevo: n = t.nodes.new('ShaderNodeTexImage'); n.image = relevo; q = t.nodes.new('ShaderNodeNormalMap'); t.links.new(n.outputs[0], q.inputs['Color']); t.links.new(q.outputs[0], p.inputs['Normal'])
    return m


def exporta(N, SAI, d):
    DET[0] = .5; limpa(); s = bpy.context.scene; s.render.fps = 30; objs = []; esc = lambda v: np.asarray(v, F) * K; tc, tb = texturas(N, d); mc = pbr('corpo', textura('corpo_cor', tc), textura('corpo_brilho', tb), .52, textura('corpo_relevo', d['relevo'], False)); f = d['f']
    c = objeto('corpo', (esc(d['v']), f, {}), mc); l = c.data.uv_layers.new(name='UVMap'); l.data.foreach_set('uv', d['uv'].astype(F)); W = pesos(d['v']); dono = np.zeros(len(d['v']), bool); dono[f[d['pc'] > 0].ravel()] = True      # presas e olhos são só da cabeça
    for k_ in W: W[k_] = np.where(dono, 1.0 if k_ == 'cabeca' else 0.0, W[k_])
    grava_pesos(c, W); objs.append(c)
    # ---- adornos: asas (com a auréola), adornos e cajado, cada grupo numa malha; um material só para os três
    ca, ba = faixas(N); ma = pbr('luz', textura('luz_cor', ca), textura('luz_brilho', ba), .40); G = {}
    for m, mat, osso, grupo in pecas(N) + cajado(N): G.setdefault(grupo, []).append((m, mat, osso))
    for grupo, L in G.items():
        J = junta([(np.asarray(m[0], F), m[1], {'comp': np.asarray(m[2]['comp'], F)}) for m, _, _ in L]); n = [len(m[0]) for m, _, _ in L]; o = objeto(grupo, (esc(J[0]), J[1], {}), ma); me = o.data; li = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li); fx = np.repeat([FAIXAS.index(mt) for _, mt, _ in L], n); u = np.clip(J[2]['comp'], .01, .99); l = me.uv_layers.new(name='UVMap'); l.data.foreach_set('uv', np.stack([u[li], (fx[li] * 8 + 4) / 64], 1).astype(F).ravel()); os_ = np.repeat(np.array([x for _, _, x in L], object), n)
        for k_ in dict.fromkeys(os_): o.vertex_groups.new(name=k_).add(np.nonzero(os_ == k_)[0].tolist(), 1.0, 'REPLACE')
        face = np.repeat([mt in ('luz', 'marfim_ouro', 'marfim') and len(m[0]) < 80 for m, mt, _ in L], [len(m[1]) for m, _, _ in L]); me.polygons.foreach_set('use_smooth', ~face); me.update(); objs.append(o)
    # ---- esqueleto
    ar = bpy.data.objects.new('Thornox', bpy.data.armatures.new('Esqueleto')); s.collection.objects.link(ar); bpy.context.view_layer.objects.active = ar; ar.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
    for k, (i, f_, pai) in OSSOS.items():
        x = ar.data.edit_bones.new(k); x.head, x.tail = Vector(i) * K, Vector(f_) * K; x.roll = 0
        if pai: x.parent = ar.data.edit_bones[pai]
    bpy.ops.object.mode_set(mode='OBJECT')
    for x in objs: x.parent = ar; x.modifiers.new('esqueleto', 'ARMATURE').object = ar
    # ---- animações. giro em graus nos eixos do mundo (x: para a frente e para trás, y: de lado, z: torcer)
    for b_ in ar.pose.bones: b_.rotation_mode = 'QUATERNION'
    def quadro(fr, giros, sobe=0.0, pedras=0.0):
        for k in OSSOS:
            pb = ar.pose.bones[k]; R = pb.bone.matrix_local.to_3x3(); g = giros.get(k, (0, 0, 0)); m = mathutils.Euler([math.radians(x) for x in g], 'XYZ').to_matrix(); pb.rotation_quaternion = (R.inverted() @ m @ R).to_quaternion(); pb.keyframe_insert('rotation_quaternion', frame=fr)
        for k, z in (('quadril', sobe), ('saia', pedras)): pb = ar.pose.bones[k]; pb.location = pb.bone.matrix_local.to_3x3().inverted() @ Vector((0, 0, z)) * K; pb.keyframe_insert('location', frame=fr)
    def acao(nome, fim, passo, f_):
        ar.animation_data_create(); ar.animation_data.action = bpy.data.actions.new(nome); ar.animation_data.action.use_fake_user = True
        for fr in range(0, fim + 1, passo): quadro(fr + 1, *f_(fr / fim))
    S = lambda t, k=1, fase=0.0: math.sin(2 * math.pi * (t * k + fase)); cauda = lambda t, a, k=1: {'cauda1': (0, 0, a * S(t, k)), 'cauda2': (0, 0, a * 1.2 * S(t, k, -.12)), 'cauda3': (0, 0, a * 1.5 * S(t, k, -.24))}
    acao('parado', 72, 6, lambda t: ({'tronco': (1.2 * S(t), 0, 0), 'cabeca': (-1.6 * S(t, 1, -.08), 0, 1.5 * S(t, 1, .1)), 'braco_e': (2 * S(t), 3.0 * S(t, 1, -.1), 0), 'braco_d': (1.2 * S(t), -1.5 * S(t, 1, -.1), 0), 'mao_e': (-3 * S(t, 1, -.15), 0, 0), 'mao_d': (-2.4 * S(t, 1, -.02), 1.5 * S(t, 1, -.1), 0),
        'asa_e': (0, 5 * S(t, 1, -.05), 6 * S(t)), 'asa_d': (0, -5 * S(t, 1, -.05), -6 * S(t)), 'saia': (0, 0, 14 * S(t)), **cauda(t, 6)}, .022 * S(t), .12 * S(t, 1, .25)))
    acao('andando', 30, 3, lambda t: ({'perna_e': (-27 * S(t), 0, 0), 'perna_d': (27 * S(t), 0, 0), 'pe_e': (14 * S(t, 1, .18) + 4, 0, 0), 'pe_d': (-14 * S(t, 1, .18) + 4, 0, 0), 'braco_e': (22 * S(t), 4, 0), 'braco_d': (-9 * S(t) - 6, -3, 0), 'mao_e': (-10 + 8 * S(t, 1, -.1), 0, 0), 'mao_d': (6 + 7 * S(t), 3, 0),
        'quadril': (3, 3.5 * S(t), 5 * S(t)), 'tronco': (2, -4.5 * S(t), -8 * S(t)), 'cabeca': (-3, 2 * S(t), 4 * S(t)), 'asa_e': (0, 4 * S(t, 2), 7 * S(t, 2)), 'asa_d': (0, -4 * S(t, 2), -7 * S(t, 2)), 'saia': (3 * S(t, 2), 0, 6 * S(t)), **cauda(t, 11)}, .07 * abs(S(t)) - .03, .06 * S(t, 2)))
    # lança de luz: ergue o cajado, aponta para a frente, volta
    def golpe(t):
        k = [(0, 0), (.30, 1), (.38, 1), (.52, 2), (.66, 2), (1, 0)]
        def v(a, b, c_): q = (a, b, c_); i = next(i for i in range(len(k) - 1) if t <= k[i + 1][0] + 1e-6); u = (t - k[i][0]) / (k[i + 1][0] - k[i][0]); u = u * u * (3 - 2 * u); return q[k[i][1]] * (1 - u) + q[k[i + 1][1]] * u
        return ({'braco_d': (v(0, -62, -74), v(0, -10, -4), v(0, 10, -10)), 'mao_d': (v(0, 44, 100), v(0, 8, 4), 0), 'braco_e': (v(0, 14, -30), v(0, 16, 8), 0), 'mao_e': (v(0, -14, -34), 0, 0), 'quadril': (v(0, -4, 7), 0, v(0, 12, -14)), 'tronco': (v(0, -7, 11), 0, v(0, 14, -18)), 'cabeca': (v(0, 5, -9), 0, v(0, -20, 24)),
            'perna_e': (v(0, 4, 8), 0, 0), 'perna_d': (v(0, 4, -14), 0, 0), 'asa_e': (0, v(0, 14, -10), v(0, 14, -16)), 'asa_d': (0, v(0, -14, 10), v(0, -14, 16)), 'saia': (0, 0, v(0, 30, -40)), 'cauda1': (0, 0, v(0, -12, 16)), 'cauda2': (0, 0, v(0, -14, 20)), 'cauda3': (0, 0, v(0, -16, 24))}, v(0, .05, -.06), v(0, .5, .1))
    acao('atacando', 27, 1, golpe); ar.animation_data.action = bpy.data.actions['parado']; s.frame_set(1); bpy.ops.object.select_all(action='DESELECT'); [x.select_set(True) for x in objs + [ar]]; os.makedirs(SAI, exist_ok=True); fl = os.path.join(SAI, 'modelo.glb')
    bpy.ops.export_scene.gltf(filepath=fl, export_format='GLB', use_selection=True, export_yup=True, export_animations=True, export_animation_mode='ACTIONS', export_force_sampling=True, export_image_format='JPEG', export_image_quality=88, export_skins=True, export_def_bones=False, export_optimize_animation_size=True)
    print('glb', N, os.path.getsize(fl) // 1024, 'KB', {x.name: len(x.data.polygons) for x in objs}, flush=True)


import thornox
AZUL0, BARRIGA0 = thornox.AZUL, thornox.BARRIGA
if __name__ == '__main__':
    P = arg('passo', '0.026'); d = base_leve(guarda(P), P)
    for n in arg('forma', '9').split(','): exporta(int(n), os.path.join(arg('saida', '/tmp/thx'), n), d)
