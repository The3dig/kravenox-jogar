# A cabeça de cada herói, vista de dentro do chapéu: para cada direção, a que distância está a pele (ou o cabelo). Grava cabecas.npz (medidas do MMO).
#   $PY cabecas.py            as medidas [altura da barra, frente/trás, raio, tombo] vieram da conversa do MMO em 26/12/2026
import bpy, glob, os, math, numpy as np, mathutils; from scipy import ndimage
AQ = os.path.dirname(os.path.abspath(__file__)); KIT = AQ + '/../../'; NT, NP = 96, 60; CENTRO = -.30      # o meio da cabeça fica um pouco abaixo da barra
M = {'kravenox': (1.505, -.05, .400, -.17), 'thornox': (1.53, -.06, .425, -.15), 'lyra': (1.585, -.02, .325, -.10), 'seraphyne': (1.645, -.01, .285, -.10), 'erya': (1.42, -.03, .325, -.10), 'mae': (1.655, -.03, .300, -.10)}
def dirs(): t = (np.arange(NT) + .5) / NT * 2 * math.pi - math.pi; p = np.radians(np.linspace(-60, 90, NP)); T, P = np.meshgrid(t, p); return np.stack([np.sin(T) * np.cos(P), -np.cos(T) * np.cos(P), np.sin(P)], -1)      # t = 0 é a frente (-y)
def pega(h, forma='01'):
    f = glob.glob(KIT + (f'evolucoes/{forma}*/modelo.glb' if h == 'kravenox' else f'herois/{h}/{forma}*/modelo.glb'))[0]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f); o = bpy.data.objects['corpo']; me = o.data; v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); W = np.array(o.matrix_world); v = v.reshape(-1, 3) @ W[:3, :3].T + W[:3, 3]; me.calc_loop_triangles(); fa = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', fa)
    alt, fz, r, t = M[h]; p = np.stack([v[:, 0], v[:, 2] - alt, -v[:, 1] - fz], 1); c, s = math.cos(-t), math.sin(-t); q = np.stack([p[:, 0], p[:, 1] * c - p[:, 2] * s, p[:, 1] * s + p[:, 2] * c], 1) / r; return np.stack([q[:, 0], -q[:, 2], q[:, 1]], 1), fa.reshape(-1, 3)
if __name__ == '__main__':
    D = dirs(); R = {}
    for h in M:
        v, f = pega(h); bv = mathutils.bvhtree.BVHTree.FromPolygons(v.tolist(), f.tolist()); g = np.full((NP, NT), np.nan)
        for i in range(NP):
            for j in range(NT):
                d = mathutils.Vector(D[i, j]); p = mathutils.Vector((0, 0, CENTRO)); u = 0.0
                for _ in range(24):      # a última pele antes de 1,75
                    q = bv.ray_cast(p, d)
                    if q[0] is None or u + q[3] > 1.75: break
                    u += q[3] + 1e-4; g[i, j] = u; p = q[0] + d * 1e-4
        i = ndimage.distance_transform_edt(np.isnan(g), return_distances=False, return_indices=True); g = g[i[0], i[1]]; k = np.concatenate([g[:, -20:], g, g[:, :20]], 1); m = ndimage.median_filter(k, (11, 13)) if h in ('kravenox', 'thornox') else ndimage.median_filter(k, (5, 5)); m = ndimage.gaussian_filter(m, 1.2)[:, 20:-20]; R[h] = m; e = lambda gr: m[int(round((gr + 60) / 150 * (NP - 1)))]
        print(h, 'na barra %.2f a %.2f' % (e(18).min(), e(18).max()), '· no meio %.2f a %.2f' % (e(0).min(), e(0).max()), '· 30 abaixo %.2f a %.2f' % (e(-30).min(), e(-30).max()), '· topo %.2f' % e(88).mean())
    R['todos'] = np.max([R[h] for h in M], 0); np.savez(AQ + '/cabecas.npz', **R)
