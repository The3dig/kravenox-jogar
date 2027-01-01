# O elmo INTEIRO na cabeça do herói: a mesma escultura do ícone, fechada como na foto, com a cor assada numa textura. 27/12/2026, pedido do Rone:
# "o chapéu que está na foto não fica tão parecido na cabeça deles tipo elmo do prisioneiro tinha que fechar a cabeça dele todo elmo do céu rubro também".
#   $PY inteiro_glb.py --peca=elmo_entre --saida=/tmp/c3        Medida: a da própria escultura (altura de -1 a 1, +Z para a frente depois de exportar). O jogo
#   (3d/chapeus.js, INTEIRO) põe na cabeça de cada herói e esconde a cabeça que está dentro. A cor do vértice diz onde é metal (o jogo faz o reflexo).
import capacete_glb as K; from capacete_glb import *; from forja import arg, limpa
METAL = dict(ferro=1, ouro=1, lamina=1, espelho=1, quitina=.45, porcelana=.30, pedra=.55, liso=.45, couro=.06, osso=.06, espinho=.15, brasa=.10)
# total = triângulos; cota = o peso de cada grupo; fora = o que não vai; corta = altura abaixo da qual some
IN = {k: {} for k in PECAS}
IN.update({
    'elmo_entre': dict(cota={'chapas': 1500, 'grade': 2100, 'breu': 120}),
    'elmo_abismo180': dict(cota={'casco': 1500, 'lascas': 1250, 'ferro': 380, 'beira': 320, 'breu': 120}), 'elmo_rei300': dict(avesso=('pontas', 'soltas', 'farrapos'), cota={'pontas': 1150, 'soltas': 420, 'faixa': 420, 'fios': 520, 'joia': 90, 'anel_da_joia': 90, 'sombra': 620, 'farrapos': 420, 'breu': 120}),
    'elmo_eclipse': dict(cota={'casca': 1500, 'chifres': 620, 'mandibulas': 420, 'dentes': 100, 'lua': 160, 'coroa': 200, 'chamas': 300, 'breu': 120}, gama=.72, claro=.62, sat=1.0),
    'elmo_sentinela': dict(cota={'chapas': 2900, 'fresta': 380}), 'elmo_valdora': dict(total=4300, cota={'penacho': 1050, 'gola': 220}, avesso=('penacho',)), 'elmo_memorias': dict(cota={'pedra': 24}), 'elmo_cidade': dict(total=4300, cota={'coral': 760, 'algas': 620, 'cracas': 360}),
    'elmo_campeao': dict(total=3900, cota={'rubis': 200, 'chifres': 620}), 'elmo_primordial': dict(sat=.62, claro=1.35, total=4300, cota={'dentes': 760, 'carne': 420, 'placas': 560}, avesso=('placas', 'dentes', 'osso', 'carne')), 'elmo_raiz': dict(total=4600, cota={'fundo': 900, 'seiva': 40, 'fresta': 160}, avesso=('raizes',)), 'elmo_rivas': dict(total=4100, cota={'azul': 170, 'rubi': 230, 'veu': 460}),
    'capuz_couro': dict(avesso=('capuz',), cota={'capuz': 2200, 'rasgos': 260}, claro=1.6), 'capuz_vale': dict(avesso=('capuz',), cota={'capuz': 3300}, claro=1.35), 'turbante': dict(avesso=('pano', 'lenco'), total=3900, cota={'pedra': 60, 'faixa': 420, 'pano': 1700}, claro=1.15), 'coroa_espinhos': dict(total=4000, cota={'brasa': 240}, avesso=('galhos',)), 'coroa_soberano': dict(total=3900, cota={'rubis': 240, 'brasa': 240}, avesso=('ferro',)), 'coroa_raiz': dict(total=3900, cota={'brotos': 460, 'brasa': 240}, avesso=('raizes', 'brotos')),
    **{f'oss_{h}_capacete': dict(total=4300, cota={'caveira': 1500 if h != 'kravenox' else 700, **({} if h == 'kravenox' else {'caveirinha': 330})}, avesso=('caveira', 'caveirinha'), **({'sat': 1.0, 'claro': 1.4} if h in ('thornox', 'mae') else {})) for h in ('kravenox', 'thornox', 'lyra', 'seraphyne', 'mae')},
    'oss_erya_capacete': dict(sat=.55, claro=1.35), 'elmo_rivas': dict(total=4100, sat=.88, claro=1.4, cota={'azul': 170, 'rubi': 230, 'veu': 460}),
    'capuz_leitor': dict(fundo=True, avesso=('capuz', 'beirada'), cota={'capuz': 2300}, claro=2.5, sat=.75, tom=(1.0, 1.22, 1.30)),
    'coroa_sepulcral': dict(sat=.85, claro=1.5, pescoco=(-.40, -1.45, .62), avesso=('coroa', 'caveira'), cota={'caveira': 1900, 'coroa': 1500}),
    'elmo_guardiao': dict(avesso=('ouro',)), 'elmo_escolha': dict(avesso=('asa',)), 'elmo_semrosto': dict(avesso=('aros',), tinta={'espelho': .10}, metal={'espelho': 1.0}), 'elmo_sem_boca': dict(avesso=('faixas',), tinta={'faixas': 3.4, 'linha': 6.0}, claro=2.0, metal={'elmo': .35}), 'thor20_capacete': dict(avesso=('raios',)),
})
def vira(o):
    bpy.context.view_layer.objects.active = o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.0004); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
def simples(o, n):
    if len(o.data.polygons) > n: aplica(o, 'DECIMATE', ratio=n / len(o.data.polygons))
def visiveis(o, outros, n=70):
    """tira o que ninguém vê de fora (o avesso das chapas): raios para todos os lados, menos de muito baixo"""
    me = o.data; dg = bpy.context.evaluated_depsgraph_get(); dg.update(); B = [mathutils.bvhtree.BVHTree.FromObject(q, dg) for q in outros]; c = np.array([p.center for p in me.polygons]); no = np.array([p.normal for p in me.polygons]); ve = np.zeros(len(c), bool); g = (1 + 5 ** .5) / 2
    for i in range(n):
        z = 1 - 1.55 * (i + .5) / n; t = 2 * math.pi * i / g; r = math.sqrt(max(0, 1 - z * z)); d = np.array((r * math.cos(t), r * math.sin(t), z)); dv = mathutils.Vector(d)
        for k in np.nonzero(~ve & (no @ d > .02))[0]:
            p = mathutils.Vector(c[k] + no[k] * .004)
            if all(b.ray_cast(p, dv)[0] is None for b in B): ve[k] = True
    bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); viz = ve.copy()
    for f in bm.faces:
        if ve[f.index]:
            for e in f.edges:
                for h in e.link_faces: viz[h.index] = True
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if not viz[f.index]], context='FACES'); bm.to_mesh(me); bm.free(); me.update()
def faz(peca, sai):
    C = IN[peca]; mod = sys.modules[PECAS[peca].__module__]; [setattr(mod, n, lambda *a, **k: None) for n in ('vitrine', 'foto', 'luz') if hasattr(mod, n)]; mod.EM_3D = True; limpa(); PECAS[peca](); fora = ('sphere',) + tuple(C.get('fora', ())); altas = []
    for o in list(bpy.data.objects):
        if o.type != 'MESH' or o.name.lower().startswith(fora): bpy.data.objects.remove(o); continue
        if o.name.split('.')[0] in C.get('avesso', ()): vira(o)
        if o.name.split('.')[0] in C.get('tinta', {}) and o.data.materials: TINTA[o.data.materials[0].node_tree.as_pointer()] = C['tinta'][o.name.split('.')[0]]
        v = malha(o); v = C['ajeita'](o.name.split('.')[0], v) if C.get('ajeita') else v; o.matrix_world = mathutils.Matrix.Identity(4); o.data.vertices.foreach_set('co', v.astype(F).ravel()); o.data.update(); altas.append(o)
    if C.get('fundo'): from c_antigos import _fundo_; _fundo_(); altas.append(bpy.data.objects['breu'])
    if C.get('pescoco'): a_, b_, r_ = C['pescoco']; t_ = np.linspace(0, 2 * np.pi, 26); from oficina import objeto as ob; from bases import pano, m_breu; ob('breu', pano(np.array([[(math.cos(q) * r_ * k, -.02 + math.sin(q) * r_ * k, z) for q in t_] for z, k in ((b_, 1.05), ((a_ + b_) / 2, .9), (a_, 1))])), m_breu()); altas.append(bpy.data.objects['breu'])
    G = {}; [G.setdefault(o.name.split('.')[0], []).append(o) for o in altas]; print({k: sum(len(o.data.polygons) for o in l) for k, l in G.items()}, round(time.time() - T0), 's', flush=True); cota = {}; R = {}; area = lambda o: (lambda a: (o.data.polygons.foreach_get('area', a), float(a.sum()))[1])(np.empty(len(o.data.polygons), F)); w_ = {n: max(.05, sum(area(o) for o in l)) ** .55 for n, l in G.items() if n not in ('breu', 'gravura') and n not in C.get('cota', {})}; sobra = C.get('total', 3500) - sum(C.get('cota', {}).values()); cota.update({n: int(sobra * x / sum(w_.values())) for n, x in w_.items()}); cota.update({'breu': 120, **C.get('cota', {})}); print('cota', cota, flush=True)
    for n, l in G.items():
        q = 0 if n == 'gravura' else cota.get(n, 300)
        if not q: continue
        c = junta_([copia(o, 'l') for o in l], 'leve_' + n); me_ = float(C.get('metal', {}).get(n, METAL.get(l[0].data.materials[0].name.split('.')[0], 0) if l[0].data.materials else 0)); c.data.materials.clear(); [c.data.uv_layers.remove(u) for u in list(c.data.uv_layers)]
        for a in [a.name for a in c.data.attributes if a.name not in ('position',) and not a.name.startswith('.') and a.name not in ('sharp_face', 'material_index')]: c.data.attributes.remove(c.data.attributes[a])
        aplica(c, 'WELD', merge_threshold=.0006); aplica(c, 'TRIANGULATE'); simples(c, q * 4); m = c.data.color_attributes.new('metal', 'FLOAT_COLOR', 'POINT'); m.data.foreach_set('color', np.tile(np.array((me_, me_, me_, 1), F), len(c.data.vertices))); R[n] = c
    for n, c in R.items():
        if n != 'breu': visiveis(c, list(R.values()))
        simples(c, cota.get(n, 300))
        if n != 'breu': bpy.context.view_layer.objects.active = c
    o = junta_(list(R.values()), 'capacete'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.dissolve_degenerate(threshold=.0008); bpy.ops.mesh.quads_convert_to_tris(); bpy.ops.uv.smart_project(angle_limit=math.radians(C.get('ang', 62)), island_margin=.004); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin_method='FRACTION', margin=.003, rotate=True, shape_method='CONCAVE'); bpy.ops.object.mode_set(mode='OBJECT'); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(C.get('quina', 46))); b = o; print('triângulos', len(b.data.polygons), round(time.time() - T0), 's', flush=True)
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.use_denoising = False; T = int(arg('tex', '512')); ext = C.get('ext', .03); volta = troca(altas, so_cor); cor_ = reduz(assa(altas, b, 'cor', 'EMIT', T * 2, 6, ext), 2); volta(); volta = troca(altas, so_luz); luz_ = assa(altas, b, 'brilho', 'EMIT', T, 6, ext); volta(); w = bpy.data.worlds.new('w'); s.world = w; w.light_settings.distance = .5; ao = assa(altas, b, 'ao', 'AO', T, 24, ext)
    np.savez(f'/tmp/c3-{peca}.npz', cor=cor_, luz=luz_, ao=ao); x = cor_ * (.30 + .70 * ao) * C.get('claro', 1.25); x = x * np.array(C.get('tom', (1, 1, 1)), F); cz = x.mean(2, keepdims=True); x = np.clip(cz + (x - cz) * C.get('sat', .82), 0, None); g_ = C.get('gama', 1.0); x = x ** g_ if g_ != 1 else x; luz_ = luz_ * C.get('brilho', 1.0); e = luz_ / np.maximum(1, luz_.max(2, keepdims=True)); x = x * (1 - .85 * np.clip(e.max(2, keepdims=True), 0, 1))
    m = bpy.data.materials.new('capacete'); m.use_nodes = True; t = m.node_tree; p = principal(t); p.inputs['Roughness'].default_value = .5; p.inputs['Metallic'].default_value = 0.0; tem = e.max() > .02; p.inputs['Emission Strength'].default_value = 1.0 if tem else 0.0; m.use_backface_culling = not C.get('dois_lados', False)
    for im, q in ((imagem('cor', srgb(np.clip(x, 0, 1))), 'Base Color'),) + (((imagem('brilho', srgb(np.clip(e, 0, 1))), 'Emission Color'),) if tem else ()): n = t.nodes.new('ShaderNodeTexImage'); n.image = im; t.links.new(n.outputs[0], p.inputs[q])
    b.data.materials.clear(); b.data.materials.append(m); b.name = b.data.name = peca; os.makedirs(sai, exist_ok=True); fl = f'{sai}/{peca}.glb'; bpy.ops.object.select_all(action='DESELECT'); b.select_set(True); bpy.context.view_layer.objects.active = b; b.data.color_attributes.active_color = b.data.color_attributes['metal']; b.data.color_attributes.render_color_index = 0
    bpy.ops.export_scene.gltf(filepath=fl, export_format='GLB', use_selection=True, export_yup=True, export_animations=False, export_image_format='JPEG', export_image_quality=int(arg('jpg', '80')), export_tangents=False, export_vertex_color='ACTIVE', export_all_vertex_colors=False); v = malha(b); print('PRONTO', peca, os.path.getsize(fl) // 1024, 'KB', len(b.data.polygons), 'triângulos, de', v.min(0).round(2), 'a', v.max(0).round(2), round(time.time() - T0), 's', flush=True)
if __name__ == '__main__': [faz(p, arg('saida', '/tmp/c3')) for p in arg('peca').split(',')]
