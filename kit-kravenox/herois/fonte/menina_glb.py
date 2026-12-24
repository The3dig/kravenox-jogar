# Do molde à boneca que anda, para a Lyra, a Seraphyne, a Erya e a Mãe: malha leve, cor e relevo
# assados do molde em alta, os 18 ossos com os nomes do Kravenox (aqui "cauda1" a "cauda3" são o cabelo
# comprido e saem da cabeça) e três animações: parado, andando e atacando.
#   python menina_glb.py --heroi=lyra --forma=0,1,2 --saida=PASTA
# O módulo do herói (lyra_formas.py) diz o que muda: PARTES, material(), paleta(), pecas(), faixas(), golpe().
import sys, os, importlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from materiais import *
from esqueleto_kravenox import d_tubo, grava_pesos, aplica, pontos, K
import mathutils
from scipy import ndimage
QUEM = arg('heroi', 'lyra'); H = importlib.import_module(QUEM + '_formas'); OSSOS = H.OSSOS
hexa = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], F); lin = lambda c: np.where(c <= .04045, c / 12.92, ((np.maximum(c, 0) + .055) / 1.055) ** 2.4); srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-7) ** (1 / 2.4) - .055)
FONTES = ['oficina.py', 'materiais.py', 'menina_glb.py', QUEM + '.py', QUEM + '_formas.py']


def textura(nome, a, cor_=True):
    im = bpy.data.images.new(nome, a.shape[1], a.shape[0], alpha=False); x = np.ones((*a.shape[:2], 4), F); x[..., :3] = np.clip(a, 0, 1); im.colorspace_settings.name = 'sRGB' if cor_ else 'Non-Color'; im.pixels.foreach_set(x.ravel()); im.update(); im.pack(); return im


def pbr(nome, tex, brilho, rug, relevo=None):
    """só o que o glTF tem de fábrica: cor, brilho, relevo e aspereza (sem extensão nenhuma)"""
    m = bpy.data.materials.new(nome); m.use_nodes = True; t = m.node_tree; p = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); p.inputs['Roughness'].default_value = rug; p.inputs['Metallic'].default_value = 0.0; p.inputs['Emission Strength'].default_value = 1.0; m.use_backface_culling = nome == 'luz_'
    for im, e in ((tex, 'Base Color'), (brilho, 'Emission Color')): n = t.nodes.new('ShaderNodeTexImage'); n.image = im; t.links.new(n.outputs[0], p.inputs[e])
    if relevo: n = t.nodes.new('ShaderNodeTexImage'); n.image = relevo; q = t.nodes.new('ShaderNodeNormalMap'); t.links.new(n.outputs[0], q.inputs['Color']); t.links.new(q.outputs[0], p.inputs['Normal'])
    return m


def novo(f): return os.path.exists(f) and os.path.getmtime(f) > max(os.path.getmtime(x) for x in FONTES if os.path.exists(x) and x != 'menina_glb.py')


def cena(ps, N):
    """as peças em alta com os materiais da forma, prontas para assar"""
    limpa(); s = bpy.context.scene; r = s.render; r.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.use_denoising = False; s.world = bpy.data.worlds.new('m'); r.bake.use_selected_to_active = True; r.bake.max_ray_distance = 0.0; r.bake.margin = 0; r.bake.use_clear = False
    return [objeto('alta_' + n, (ps[n][0], H.fora(ps[n][0], ps[n][1]), ps[n][2]), H.material(n, N)) for n in H.PARTES]


def partes_leves(d):
    """a malha leve separada por peça, para assar cada uma só com a sua escultura"""
    mat = bpy.data.materials.new('assa'); mat.use_nodes = True; L = []
    for i, n in enumerate(H.PARTES):
        q = d['pc'] == i; f = d['f'][q]; v_, inv = np.unique(f, return_inverse=True); o = objeto('leve_' + n, (d['v'][v_], inv.reshape(-1, 3), {}), mat); o.data.uv_layers.new(name='UVMap').data.foreach_set('uv', d['uv'].reshape(-1, 3, 2)[q].astype(F).ravel()); o.hide_render = True; L.append(o)
    return mat, L


def assa(mat, altas, leves, nome, tipo, am, cor_=True):
    """assa peça por peça na mesma folha. Onde nada foi pintado (borda das ilhas, raio que não achou a
    escultura) vale o vizinho mais próximo: assim não sobra mancha preta nem emenda"""
    s = bpy.context.scene; t = mat.node_tree; T = 1024; im = bpy.data.images.new(nome, T, T, alpha=False, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(np.full(T * T * 4, -9, F)); im.update(); no = t.nodes.new('ShaderNodeTexImage'); no.image = im; t.nodes.active = no; s.cycles.samples = am
    for o, d, n in zip(altas, leves, H.PARTES): s.render.bake.cage_extrusion = H.PARTES[n]['ext']; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); d.hide_render = False; d.select_set(True); bpy.context.view_layer.objects.active = d; bpy.ops.object.bake(type=tipo); d.hide_render = True
    a = np.empty(T * T * 4, F); im.pixels.foreach_get(a); a = a.reshape(T, T, 4)[..., :3]; falta = a.min(2) < -5; i = ndimage.distance_transform_edt(falta, return_distances=False, return_indices=True); a = a[i[0], i[1]]; print('assado', nome, 'coberto %.0f%%' % (100 * (1 - falta.mean())), flush=True); return srgb(np.clip(a, 0, None)) if cor_ else a.copy()


def troca(altas, f):
    """cada peça passa a mostrar só o que f devolve, como luz"""
    for o in altas: q = o.data.materials[0].node_tree; sai = next(x for x in q.nodes if x.type == 'OUTPUT_MATERIAL'); e = q.nodes.new('ShaderNodeEmission'); f(o, q, e); q.links.new(e.outputs[0], sai.inputs['Surface'])


def so_cor(o, q, e):
    ao = q.nodes.new('ShaderNodeAmbientOcclusion'); sm = H.PARTES[o.name[5:]]['sombra']; ao.inputs['Distance'].default_value = sm[1]; ao.samples = 8; bc = next(x for x in q.nodes if x.type == 'BSDF_PRINCIPLED').inputs['Base Color']; mx = q.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[0].default_value = sm[0]; ea, eb = [i for i in mx.inputs if i.type == 'RGBA'][:2]
    if bc.is_linked: so = bc.links[0].from_socket; q.links.new(so, ao.inputs['Color']); q.links.new(so, ea)
    else: ao.inputs['Color'].default_value = bc.default_value; ea.default_value = bc.default_value
    q.links.new(ao.outputs['Color'], eb); q.links.new(next(x for x in mx.outputs if x.type == 'RGBA'), e.inputs['Color'])


def base_leve(ps):
    """malha leve, mapa de textura, relevo e a máscara de luz (íris e pontas do cabelo): uma vez para as dez"""
    f = '/tmp/heroi-%s-base.npz' % QUEM
    if novo(f): return dict(np.load(f))
    altas = cena(ps, 0); L = []
    for i, n in enumerate(H.PARTES):
        c = objeto('leve_' + n, (ps[n][0], H.fora(ps[n][0], ps[n][1]), {}), altas[i].data.materials[0]); c.data.materials.clear(); aplica(c, 'DECIMATE', ratio=min(1.0, H.PARTES[n]['cota'] / len(ps[n][1]))); a = c.data.attributes.new('peca', 'INT', 'FACE'); a.data.foreach_set('value', np.full(len(c.data.polygons), i, np.int32)); L.append(c)
    bpy.ops.object.select_all(action='DESELECT'); [c.select_set(True) for c in L]; bpy.context.view_layer.objects.active = L[0]; bpy.ops.object.join(); b = bpy.context.view_layer.objects.active; me = b.data
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.quads_convert_to_tris(); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=.002); bpy.ops.object.mode_set(mode='OBJECT'); pc = np.empty(len(me.polygons), np.int32); me.attributes['peca'].data.foreach_get('value', pc); uv = np.empty(len(me.loops) * 2, F); me.uv_layers.active.data.foreach_get('uv', uv); uv = uv.reshape(-1, 2); cantos = np.repeat(pc, 3)
    li = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li); co = pontos(b)
    for i, n in enumerate(H.PARTES): uv[cantos == i] *= H.PARTES[n]['uv']
    # o rosto vira uma ilha só, projetada de frente: sem emenda passando pelos olhos
    ro = H.no_rosto(co[li].reshape(-1, 3, 3).mean(1)) & (pc == list(H.PARTES).index('pele')); r3 = np.repeat(ro, 3); esc = np.sqrt(uv.shape[0]) * 0 + H.ESCALA_ROSTO; uv[r3] = (co[li][r3][:, [0, 2]] - np.array((0, H.CAB[2]))) * esc + np.array((3.0, .5)); me.uv_layers.active.data.foreach_set('uv', uv.astype(F).ravel()); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin_method='FRACTION', margin=.0015, rotate=True, shape_method='CONCAVE'); bpy.ops.object.mode_set(mode='OBJECT'); me.uv_layers.active.data.foreach_get('uv', uv_ := np.empty(len(me.loops) * 2, F))
    d = {'v': co, 'f': li.reshape(-1, 3), 'uv': uv_, 'pc': pc}; bpy.data.objects.remove(b); mat, leves = partes_leves(d); d['relevo'] = assa(mat, altas, leves, 'relevo', 'NORMAL', 5, False)
    def masc(o, q, e):
        n = o.name[5:]; c = q.nodes.new('ShaderNodeCombineColor')
        if n == 'cabelo': a = q.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'comp'; q.links.new(a.outputs['Fac'], c.inputs[1]); c.inputs[2].default_value = 1.0
        if n == 'pele': p = next(x for x in q.nodes if x.type == 'BSDF_PRINCIPLED').inputs['Emission Strength']; q.links.new(p.links[0].from_socket, c.inputs[0]) if p.is_linked else None
        q.links.new(c.outputs[0], e.inputs['Color'])
    troca(altas, masc); d['luz'] = assa(mat, altas, leves, 'luz', 'EMIT', 5, False)
    def quem(o, q, e): e.inputs['Color'].default_value = (list(H.PARTES).index(o.name[5:]) / 8,) * 3 + (1,)
    troca(altas, quem); d['qual'] = np.round(assa(mat, altas, leves, 'qual', 'EMIT', 1, False)[..., :1] * 8); np.savez(f + '.tmp.npz', **d); os.replace(f + '.tmp.npz', f); return d


def cor_da(ps, d, N):
    """a cor assada da paleta desta forma (várias formas dividem a mesma)"""
    f = '/tmp/heroi-%s-cor-%s.npz' % (QUEM, H.paleta(N))
    if novo(f) and os.path.getmtime(f) >= os.path.getmtime('/tmp/heroi-%s-base.npz' % QUEM): return np.load(f)['c']
    altas = cena(ps, N); mat, leves = partes_leves(d); troca(altas, so_cor); c = assa(mat, altas, leves, 'cor', 'EMIT', 18); np.savez(f + '.tmp.npz', c=c); os.replace(f + '.tmp.npz', f); return c


def exporta(N, SAI, ps, d):
    c_ = cor_da(ps, d, N); H.DET[0] = .5; limpa(); s = bpy.context.scene; s.render.fps = 30; objs = []; esc = lambda v: np.asarray(v, F) * K; pc = d['pc']; f = d['f']
    ir, po, cab = (d['luz'][..., i:i + 1] for i in range(3)); a, b, cor_i, cor_c = H.brilhos(N); e = np.clip(ir, 0, 1) * a * lin(hexa(cor_i)) + np.clip((po - .55) / .45, 0, 1) * (cab > .5) * b * lin(hexa(cor_c)); qual = d['qual']; claro = sum((np.abs(qual - i) < .5) * H.CLARO[n] for i, n in enumerate(H.PARTES)); tc = srgb(np.clip(lin(c_) * claro, 0, 1)) ** 1.04; mc = pbr('corpo', textura('corpo_cor', tc), textura('corpo_brilho', srgb(np.clip(e, 0, 1))), .62, textura('corpo_relevo', d['relevo'], False))
    c = objeto('corpo', (esc(d['v']), f, {}), mc); c.data.uv_layers.new(name='UVMap').data.foreach_set('uv', d['uv'].astype(F)); dono = np.zeros(len(d['v']), int); dono[f.ravel()] = np.repeat(pc, 3); W = {k: np.zeros(len(d['v']), F) for k in OSSOS}
    for i, n in enumerate(H.PARTES):
        q = np.nonzero(dono == i)[0]
        for k, w in H.pesos(n, d['v'][q]).items(): W[k][q] = w
    grava_pesos(c, {k: w for k, w in W.items() if w.max() > 0}); objs.append(c)
    # ---- adornos, asas e a peça da mão: um material só para tudo
    PC = H.pecas(N); usa = {q[1] for q in PC}; tab = {k: x for k, x in H.faixas(N).items() if k in usa}; nomes = list(tab); A = 64 if len(nomes) <= 8 else 128; h = A // len(nomes); reg = lambda x: np.repeat(srgb(np.clip(x + np.zeros((256, 3)), 0, 1))[None], h, 0); z = np.zeros((A - h * len(nomes), 256, 3), F); ma = pbr('luz', textura('luz_cor', np.concatenate([reg(tab[n][0]) for n in nomes] + [z])), textura('luz_brilho', np.concatenate([reg(tab[n][1]) for n in nomes] + [z])), .45); G = {}
    for m, mat, osso, grupo in PC: G.setdefault((grupo, mat in H.PANOS), []).append((m, mat, osso))
    for (grupo, pano_), L in G.items():
        L = [((np.asarray(m[0], F), H.fora(m[0], m[1]), m[2]), mat, o) for m, mat, o in L]; J = junta([(m[0], m[1], {'comp': np.asarray(m[2]['comp'], F)}) for m, _, _ in L]); n = [len(m[0]) for m, _, _ in L]; o = objeto(grupo + ('_pano' if pano_ else ''), (esc(J[0]), J[1], {}), ma); me = o.data; li = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li); fx = np.repeat([nomes.index(mt) for _, mt, _ in L], n); u = np.clip(J[2]['comp'], .01, .99); me.uv_layers.new(name='UVMap').data.foreach_set('uv', np.stack([u[li], (fx[li] * h + h / 2) / A], 1).astype(F).ravel()); os_ = np.repeat(np.array([x for _, _, x in L], object), n); W = {k: (os_ == k).astype(F) for k in dict.fromkeys(os_) if k != 'pano'}; q = np.nonzero(os_ == 'pano')[0]
        if len(q):      # raízes e manto seguem o vestido
            for k, w in H.pesos('tecido', J[0][q]).items(): W.setdefault(k, np.zeros(len(os_), F))[q] = w
        grava_pesos(o, {k: w for k, w in W.items() if w.max() > 0}); face = np.repeat([mt in H.FACETAS for _, mt, _ in L], [len(m[1]) for m, _, _ in L]); me.polygons.foreach_set('use_smooth', ~face); me.update()
        if pano_: aplica(o, 'DECIMATE', ratio=min(1, H.COTA_PANO / len(me.polygons)))
        objs.append(o)
    por_nome = {}
    for o in objs: por_nome.setdefault(o.name.replace('_pano', ''), []).append(o)
    objs = []
    for n, l in por_nome.items():
        if len(l) > 1: bpy.ops.object.select_all(action='DESELECT'); [x.select_set(True) for x in l]; bpy.context.view_layer.objects.active = l[0]; bpy.ops.object.join(); l = [bpy.context.view_layer.objects.active]
        l[0].name = l[0].data.name = n; objs.append(l[0])
    # ---- esqueleto
    ar = bpy.data.objects.new(QUEM.capitalize(), bpy.data.armatures.new('Esqueleto')); s.collection.objects.link(ar); bpy.context.view_layer.objects.active = ar; bpy.ops.object.select_all(action='DESELECT'); ar.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
    for k, (i, g, pai) in OSSOS.items():
        x = ar.data.edit_bones.new(k); x.head, x.tail = Vector(i) * K, Vector(g) * K; x.roll = 0
        if pai: x.parent = ar.data.edit_bones[pai]
    bpy.ops.object.mode_set(mode='OBJECT')
    for x in objs: x.parent = ar; x.modifiers.new('esqueleto', 'ARMATURE').object = ar
    # ---- animações. giro em graus nos eixos do mundo (x: para a frente e para trás, y: de lado, z: torcer)
    for b_ in ar.pose.bones: b_.rotation_mode = 'QUATERNION'
    def quadro(fr, giros, sobe=0.0, solta=0.0):
        for k in OSSOS: pb = ar.pose.bones[k]; R = pb.bone.matrix_local.to_3x3(); g = giros.get(k, (0, 0, 0)); m = mathutils.Euler([math.radians(x) for x in g], 'XYZ').to_matrix(); pb.rotation_quaternion = (R.inverted() @ m @ R).to_quaternion(); pb.keyframe_insert('rotation_quaternion', frame=fr)
        for k, z in (('quadril', sobe), ('saia', solta)): pb = ar.pose.bones[k]; pb.location = pb.bone.matrix_local.to_3x3().inverted() @ Vector((0, 0, z)) * K; pb.keyframe_insert('location', frame=fr)
    for nome, fim, passo, g in H.animacoes():
        ar.animation_data_create(); ar.animation_data.action = bpy.data.actions.new(nome); ar.animation_data.action.use_fake_user = True
        for fr in range(0, fim + 1, passo): quadro(fr + 1, *g(fr / fim))
    ar.animation_data.action = bpy.data.actions['parado']; s.frame_set(1); bpy.ops.object.select_all(action='DESELECT'); [x.select_set(True) for x in objs + [ar]]; os.makedirs(SAI, exist_ok=True); fl = os.path.join(SAI, 'modelo.glb')
    bpy.ops.export_scene.gltf(filepath=fl, export_format='GLB', use_selection=True, export_yup=True, export_animations=True, export_animation_mode='ACTIONS', export_force_sampling=True, export_image_format='JPEG', export_image_quality=88, export_skins=True, export_def_bones=False, export_optimize_animation_size=True)
    print('glb', N, os.path.getsize(fl) // 1024, 'KB', {x.name: len(x.data.polygons) for x in objs}, flush=True)


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__))); ps = H.guarda(arg('passo', '0.024')); d = base_leve(ps); so = arg('so', '')
    for n in arg('forma', '9').split(',') if so != 'base' else ():
        if so == 'cor': cor_da(ps, d, int(n))
        else: exporta(int(n), os.path.join(arg('saida', '/tmp/' + QUEM), n), ps, d)
