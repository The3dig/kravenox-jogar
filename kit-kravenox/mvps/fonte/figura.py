# Base das figuras em pé (1/1/2027): tronco, armadura de chapa, manoplas, capa, cristal e runas inventadas. Cada personagem fica no arquivo dele.
# MEDIDA: metros, no Blender: x = direita de quem olha (a mão ESQUERDA da figura), y = costas, z = para cima, pés em z = 0.
import os, sys; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQ, '..', '..', 'montarias', 'fonte'))
from monta import *; import bases
p3 = lambda *a: np.array(a, float)
_malha = Volume.malha
def _para_fora(s, *a, **k): v, f, at = _malha(s, *a, **k); return v, f[:, ::-1], at
Volume.malha = _para_fora      # a malha do volume nasce com as faces para dentro; virada aqui, a sombra de contato e o realce de quina saem certos
def esfera(c, r, mat, nome='olhos', giro=(0, 0, 0), n=28, m=18): objeto(nome, poe((np.asarray((b := bolota_(1.0, n, m))[0], float) * np.array(r, float) * np.ones(3), b[1], b[2]), tuple(c), giro), mat)
def dois(f): return solta([f(l) for l in (1, -1)])
def vol(lo, hi, passo): x = math.ceil(hi[0] / passo) * passo if abs(lo[0] + hi[0]) < 1e-6 else None; return Volume((-x if x else lo[0], lo[1], lo[2]), (x if x else hi[0], hi[1], hi[2]), passo)


class Tronco:
    """tronco por cortes: z, meia largura e meia fundura. S() dá um ponto na pele; chapa() veste uma parte dele"""
    def __init__(s, z, rx, ry, frente=0.0): s.z, s.rx, s.ry, s.f = (np.array(q, float) for q in (z, rx, ry, [frente] * len(z)))
    def S(s, a, z, o=0.0): a, z = np.radians(np.asarray(a, float)), np.asarray(z, float); rx, ry = np.interp(z, s.z, s.rx), np.interp(z, s.z, s.ry); q, c = np.sin(a), np.cos(a); n = unit(np.stack([q / rx, -c / ry, 0 * a + 0 * z], -1)); return np.stack([rx * q, -ry * c, z + 0 * a], -1) + n * np.asarray(o, float)[..., None]
    def chapa(s, a0, a1, z0, z1, o=0.0, n=40, m=60, g=.020):
        """a = graus (0 é a frente, + é a direita de quem olha); z0, z1 e o podem ser funções do ângulo"""
        a = np.linspace(a0, a1, m); f = lambda z: np.array([z(q) for q in a]) if callable(z) else np.full(m, float(z)); t = np.linspace(0, 1, n)[:, None]; z = f(z0) + (f(z1) - f(z0)) * t; A = np.broadcast_to(a, (n, m)); return placa(s.S(A, z, o(A, z) if callable(o) else np.full((n, m), o)), g)
    def miolo(s, V, k=.9): X, Y, Z = np.meshgrid(*V.eixos, indexing='ij', sparse=True); rx, ry = np.interp(Z, s.z, s.rx), np.interp(Z, s.z, s.ry); d = (np.sqrt((X / rx) ** 2 + (Y / ry) ** 2) - 1) * np.minimum(rx, ry) * k; V.D = np.minimum(V.D, np.maximum(d, np.maximum(Z - s.z[-1], s.z[0] - Z))).astype(F)
def membro(a, b, ra, rb, frente=(0, -1, 0), topo=0.0, pe=0.0, meio=0.0, achata=1.0, n=26, m=54, g=.018): return cano(tuple(a), tuple(b), ra, rb, frente, topo, pe, meio, achata, n, m, g)
def ombreira(c, R, l=1, laminas=4, g=.020, abre=15, cai=0.0):
    """lâminas em concha, uma saindo debaixo da outra"""
    c = np.array(c, float); L = []
    for k in range(laminas): u0, u1 = k * abre * .95, 40 + k * abre * 1.25; L.append(casca((c[0] * l, c[1], c[2] - .012 * k - cai * k), tuple(np.array(R) * (1 - .030 * k)), u0 - (44 if k == 0 else 0), u1, -96 + 5 * k, 96 - 5 * k, 7, l, .05, 22, 56, g))
    return L
def joelheira(c, r, frente=-90, g=.018): return poe(casca((0, 0, 0), (r, r, r * 1.05), -8, 96, -88, 88, 12, 1, .05, 24, 48, g), tuple(c), (0, 0, frente))
def sabato(V, t, rumo=(0, -1), c=.40, k=1.0):
    """pé armado: t = tornozelo; as lâminas são ondas na casca"""
    d = np.array((rumo[0], rumo[1], 0), float); d /= np.linalg.norm(d); t = np.array(t, float); q = lambda f, z: tuple(p3(t[0], t[1], 0) + d * f * c + (0, 0, z * k)); V.tubo([q(-.22, .070), q(.05, .110), q(.42, .078), q(.80, .046), q(1.12, .026)], [.078 * k, .096 * k, .084 * k, .052 * k, .010 * k], .025); V.cone(q(.0, .10), q(.0, .24), .088 * k, .090 * k, .04)
def punho(V, c, cabo, para, k=1.0):
    """mão fechada num cabo: c = meio do cabo, cabo = para onde ele aponta, para = de onde vem o braço"""
    c, e, p = np.array(c, float), unit(cabo), np.array(para, float); p = unit(p - e * (p @ e)); s = np.cross(e, p); R = np.stack([s, p, e], 1); V.caixa(c + p * .050 * k, (.040 * k, .034 * k, .078 * k), .018, .012, R); [(V.tubo([c + p * .045 * k + s * .034 * k + e * z * k, c + s * .060 * k + p * .005 * k + e * z * k, c + s * .040 * k - p * .040 * k + e * z * k, c - s * .012 * k - p * .048 * k + e * z * k], [.022 * k, .024 * k, .023 * k, .019 * k], .006, 6)) for z in (-.060, -.020, .020, .060)]; V.tubo([c + p * .05 * k - s * .034 * k + e * .050 * k, c - s * .058 * k + e * .075 * k, c - s * .035 * k - p * .035 * k + e * .060 * k], [.024 * k, .024 * k, .018 * k], .006, 6)
def para_fora(m, eixo=(0, 0)):
    """pano aberto: a face certa é a que olha para longe do eixo do corpo"""
    v, f = np.asarray(m[0], float), np.asarray(m[1]); n = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); c = v[f].mean(1)[:, :2] - np.array(eixo, float); return m if (n[:, :2] * c).sum() > 0 else (m[0], f[:, ::-1], *m[2:])
def capa(larg, z0, z1, y0, y1, n=90, m=130, dobras=15, rasga=.16, sem=1, ombro=.10):
    """pano rasgado nas costas; a barra termina em farrapos"""
    u, t = np.meshgrid(np.linspace(-1, 1, m), np.linspace(0, 1, n)); w = u * np.interp(t, np.linspace(0, 1, len(larg)), larg); y = y0 + (y1 - y0) * t ** .8 + .06 * np.cos(u * PI / 2) + (.014 + .050 * t) * (np.sin(u * dobras + 1 + t * 1.2) + .5 * np.sin(u * dobras * 1.9 - t * 2)) - ombro * np.abs(u) ** 5 * (1 - t) * 1.2; fr = lascas(u[0], sem, 6); z = z0 + .05 * np.cos(u * PI / 2) * (1 - t) - t * (z0 - z1) * (1 - rasga * 2.2 * fr * t ** 2); return para_fora(pano(np.stack([w, y, z], 2)))


# ---------------------------------------------------------------- runas que não são de alfabeto nenhum: linha, espinho, laço e degrau
RUNAS = [[[(0, -.070), (0, .070)], [(0, .026), (.040, .062)], [(0, -.012), (-.040, .024)]], [[(-.044, .056), (0, -.004), (.044, .056)], [(-.044, .000), (0, -.060), (.044, .000)]], [[(-.040, .060), (-.040, -.010), (.000, -.050), (.040, -.010), (.040, .060)], [(0, -.010), (0, .040)]], [[(.050 * math.cos(a), .050 * math.sin(a)) for a in np.linspace(.5, 5.6, 12)], [(0, -.010), (0, .012)]], [[(-.048, -.050), (-.016, .060)], [(-.010, -.060), (.018, .050)], [(.026, -.056), (.050, .034)]], [[(0, .066), (.044, 0), (0, -.066), (-.044, 0), (0, .066)], [(-.016, 0), (.016, 0)]], [[(-.046, -.060), (-.046, .020), (0, .020), (0, .062), (.046, .062)], [(.020, -.020), (.020, -.060)]]]
def runa(k, em, t=1.0, r=.0052): return [tubo_malha_(np.array([em(x * t, z * t) for x, z in (np.array(P) if len(P) > 6 else np.concatenate([np.linspace(a, b, 5, endpoint=i == len(P) - 2) for i, (a, b) in enumerate(zip(np.array(P[:-1]), np.array(P[1:])))]))]), [r, r], 6) for P in RUNAS[k % len(RUNAS)]]


# ---------------------------------------------------------------- materiais que se assam bem (nada depende de onde se olha)
def m_aco_negro(c0='#0b0b11', c1='#2c2c39', claro='#aaa8c0', fio='#665e78', f_fio=.014, ferrugem=.14, rug=(.28, .50)): return m_ferro(c0, c1, claro, '#030305', fio=fio, f_fio=f_fio, rug=rug, ferrugem=ferrugem)
def m_pele_escura(c0='#07060a', c1='#1b1822', claro='#48425a'): return m_couro(c0, c1, claro)
def m_caco(c0='#040208', c1='#1a1130', veio='#6a1cff', forca=1.5, raiz=.34, fio='#6c5cae', f_fio=.55, veias=0.0, esc=11.0, claro='#a468ff'):
    """cristal negro: cada faceta com um tom, um fio claro só na aresta (pelo Bevel: o Pointiness clareia a faceta inteira em peça de poucas faces) e a luz subindo da raiz (atributo comp: 0 = raiz, 1 = ponta)"""
    m = Material('caco'); g = m.no('NewGeometry').outputs['True Normal']; fc = m.conta('FRACT', m.conta('ADD', m.no('VectorMath', {0: g, 1: (3.1, 5.7, 2.3)}, operation='DOT_PRODUCT').outputs['Value'], 7.0)); n = m.barulho(9, 6, .66, 1.2); x = m.mistura(m.conta('ADD', m.conta('MULTIPLY', fc, .6), m.conta('MULTIPLY', n, .4)), cor(c0), cor(c1))
    a = m.conta('SUBTRACT', 1.0, m.no('VectorMath', {0: m.no('Bevel', {'Radius': .008}, samples=5).outputs[0], 1: g}, operation='DOT_PRODUCT').outputs['Value']); x = m.mistura(m.conta('MULTIPLY', m.faixa(a, .012, .10), m.faixa(n, .30, .62, .25, f_fio)), x, cor(fio)); k = m.conta('MULTIPLY', m.faixa(m.atributo('comp'), raiz, .02), m.faixa(n, .28, .66, .30, 1.0))
    if veias: k = m.conta('MAXIMUM', k, m.conta('MULTIPLY', m.conta('MULTIPLY', m.faixa(m.no('TexVoronoi', {'Vector': pos(m), 'Scale': esc}, feature='DISTANCE_TO_EDGE').outputs['Distance'], .040, .004), m.faixa(m.barulho(3.4, 3, .5), .46, .60)), veias))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(n, .3, .7, .26, .46), 'Specular IOR Level': .55, 'Emission Color': m.mistura(m.faixa(k, .35, 1.0), cor(veio), cor(claro)), 'Emission Strength': m.conta('MULTIPLY', m.conta('POWER', k, 1.4), forca)}).outputs[0])
def geodo(c, r, abre, sem=3, grossa=.022, sub=3, torto=.10):
    """casca de pedra facetada com um rasgo na frente: abre(direção) > 0 = aberto. comp: 0 na beira do rasgo, 1 longe dele"""
    import bmesh; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.0); bm.verts.ensure_lookup_table(); d = np.array([v.co[:] for v in bm.verts]); f = np.array([[v.index for v in q.verts] for q in bm.faces]); bm.free(); rs = np.random.RandomState(sem); q = d + rs.normal(0, .055, d.shape); q = unit(q); k = 1 + torto * (np.sin(q @ (3.1, 1.7, 2.6) * 2.1 + sem) * .6 + rs.uniform(-.6, .6, len(q))); v = np.array(c) + q * k[:, None] * np.array(r); a = np.array([abre(x) for x in q]); f = f[(a[f] > 0).sum(1) < 2]; u = np.unique(f); mp = np.full(len(v), -1); mp[u] = np.arange(len(u)); f = mp[f]; v, a = v[u], a[u]; nn = np.array(c) + (v - np.array(c)) * (1 - grossa / np.array(r).mean()); e = np.sort(np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), 1); o = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]); _, ix, ct = np.unique(e, axis=0, return_index=True, return_counts=True); b = o[ix[ct == 1]]; n = len(v); F_ = [f, f[:, ::-1] + n, np.stack([b[:, 1], b[:, 0], b[:, 0] + n], 1), np.stack([b[:, 1], b[:, 0] + n, b[:, 1] + n], 1)]; cp = np.clip(-a / .30, 0, 1); return np.concatenate([v, nn]), np.concatenate(F_), {'comp': np.concatenate([cp, cp * .4])}
def m_coracao(c='#8a34ff', claro='#e6c4ff', forca=3.0):
    """o que pulsa lá dentro: claro no fundo, escuro nas veias"""
    m = Material('coracao'); n = m.barulho(5.5, 6, .62, 1.6); v = m.no('TexVoronoi', {'Vector': m.no('VectorMath', {0: pos(m), 1: m.no('VectorMath', {0: m.no('TexNoise', {'Scale': 5.0, 'Detail': 4}).outputs[1], 1: (.16,) * 3}, operation='MULTIPLY').outputs[0]}, operation='ADD').outputs[0], 'Scale': 9.0}, feature='DISTANCE_TO_EDGE').outputs['Distance']; k = m.conta('MULTIPLY', m.faixa(v, .015, .16), m.faixa(n, .25, .70, .35, 1.0)); return m.liga(m.no('BsdfPrincipled', {'Base Color': cor('#0c0414'), 'Roughness': .3, 'Emission Color': m.mistura(k, cor(c), cor(claro)), 'Emission Strength': m.conta('MULTIPLY', m.conta('ADD', .08, k), forca)}).outputs[0])


def m_rocha(c0='#0b0b10', c1='#2c2c36', claro='#a4a4b8', fundo='#020203', esc=1.0, rug=(.62, .92), quebra=.55, po=None, musgo=None, trinca=.016, gasto=(.515, .63, .80)):
    """pedra negra talhada: manchas largas, grão fino, trinca escura, e a quina gasta mais clara. po = cor da poeira que assenta em cima"""
    m = Material('rocha'); n1, n2, n3 = m.barulho(2.4 * esc, 9, .70, .6), m.barulho(34 * esc, 8, .74), m.barulho(8.5 * esc, 8, .72, 1.2); q, o = m.quina(), ao(m, .16, 8); x = m.mistura(m.faixa(n1, .32, .68), cor(c0), cor(c1)); x = m.mistura(m.conta('MULTIPLY', m.faixa(n3, .5, .7), .55), x, cor(c0)); x = m.mistura(m.conta('MULTIPLY', m.faixa(q, gasto[0], gasto[1]), m.faixa(n2, .3, .62, .30, gasto[2])), x, cor(claro)); x = m.mistura(m.faixa(o, .16, .94, .97, 0), x, cor(fundo))
    if po: x = m.mistura(m.conta('MULTIPLY', m.faixa(m.no('SeparateXYZ', {0: m.no('NewGeometry').outputs['Normal']}).outputs[2], .35, .95), m.faixa(n1, .35, .62, 0, .55)), x, cor(po))
    if musgo: x = m.mistura(m.conta('MULTIPLY', m.faixa(m.conta('ADD', m.conta('MULTIPLY', m.no('SeparateXYZ', {0: m.no('NewGeometry').outputs['Normal']}).outputs[2], .30), m.conta('ADD', m.barulho(3.4 * esc, 7, .68, .8), m.conta('MULTIPLY', o, -.18))), .46, .60), m.faixa(n2, .25, .6, .45, .95)), x, cor(musgo))
    v = m.no('TexVoronoi', {'Vector': m.no('VectorMath', {0: pos(m), 1: m.no('VectorMath', {0: m.no('TexNoise', {'Scale': 3.0 * esc, 'Detail': 5}).outputs[1], 1: (.34 / esc,) * 3}, operation='MULTIPLY').outputs[0]}, operation='ADD').outputs[0], 'Scale': 3.1 * esc}, feature='DISTANCE_TO_EDGE').outputs['Distance']; tr = m.conta('MULTIPLY', m.faixa(v, trinca, .0), m.faixa(m.barulho(1.9 * esc, 2, .5), .44, .54)); x = m.mistura(m.conta('MULTIPLY', tr, .92), x, cor(fundo))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(n2, .3, .7, *rug), 'Specular IOR Level': .35, 'Normal': m.relevo(m.conta('SUBTRACT', m.conta('ADD', m.conta('MULTIPLY', n2, .7), n3), m.conta('MULTIPLY', tr, 1.5)), .8, .012)}).outputs[0])
def m_couraca(c0='#121117', c1='#302d37', claro='#6e6977', fundo='#040306', corte=None, esc=1.0, rug=(.44, .70), gasto=(.525, .66, .70)):
    """pele velha e grossa de bicho: poro, ruga e quina gasta; corte = cor da cicatriz (atributo 'fenda')"""
    m = Material('couraca'); n1, n2, n3 = m.barulho(4.5 * esc, 7, .62, .4), m.barulho(46 * esc, 8, .70), m.barulho(150 * esc, 4, .6); x = m.mistura(m.faixa(n1, .30, .72), cor(c0), cor(c1)); q = m.quina(); x = m.mistura(m.faixa(q, gasto[0], gasto[1], 0, gasto[2]), x, cor(claro)); x = m.mistura(m.faixa(q, .36, .478, .85, 0), x, cor(fundo)); x = m.mistura(m.faixa(ao(m, .10, 6), .2, .9, .75, 0), x, cor(fundo)); f = m.faixa(m.atributo('fenda'), .25, .75); x = m.mistura(m.conta('MULTIPLY', f, .9), x, cor(corte)) if corte else x
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(n2, .3, .7, *rug), 'Specular IOR Level': .40, 'Normal': m.relevo(m.conta('ADD', n2, m.conta('MULTIPLY', n3, .5)), .45, .008)}).outputs[0])
def m_chifre(c0='#1a1820', c1='#5c5866', ponta='#d8d4de', risco=.5):
    """espinho velho: escuro na raiz, claro e riscado na ponta (atributo comp 0..1)"""
    m = Material('chifre'); k = m.atributo('comp'); n, n2 = m.barulho(7, 7, .66, 1.0), m.barulho(60, 6, .7); x = m.mistura(m.faixa(m.conta('ADD', k, m.conta('MULTIPLY', m.conta('SUBTRACT', n, .5), .35)), .05, .55), cor(c0), cor(c1)); x = m.mistura(m.faixa(m.conta('ADD', k, m.conta('MULTIPLY', m.conta('SUBTRACT', n, .5), .30)), .50, 1.0), x, cor(ponta)); x = m.mistura(m.conta('MULTIPLY', m.faixa(m.quina(), .505, .57), risco), x, cor(ponta)); x = m.mistura(m.faixa(m.quina(), .42, .49, .7, 0), x, cor('#070609'))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(n2, .3, .7, .38, .62), 'Specular IOR Level': .45, 'Normal': m.relevo(m.conta('ADD', n2, n), .35, .006)}).outputs[0])


def arruma(f):
    """passa todos os pontos da cena (e das malhas feitas à mão) por f(pontos, nome): serve para pôr na medida certa antes de pintar"""
    for o in bpy.data.objects:
        if o.type == 'MESH': v = np.asarray(f(_co(o).astype(float), o.name.split('.')[0]), F); o.matrix_world = mathutils.Matrix.Identity(4); o.data.vertices.foreach_set('co', v.ravel()); o.data.update()
    for n in list(LEVES): LEVES[n] = (np.asarray(f(np.asarray(LEVES[n][0], float), n)), LEVES[n][1])
    for n in LISAS: LISAS[n] = [(np.asarray(f(np.asarray(v, float), n)), k) for v, k in LISAS[n]]
def lisa(nome, W, h2=2): LISAS.setdefault(nome, []).append(W.malha()[:2])      # guarda a peça antes da trinca
def veste(V, mascara, o0, o1, sem=1, tam=.9, racha=(.025, .045, .04), lasca=.022, grao=.007, aro=(.10, .045), lascado=0.0, nome=None, cheio=0.0):
    """placa de pedra por cima de um corpo: pega a casca entre o0 e o1 de distância da pele, só onde a máscara é negativa. aro = (largura, altura) do friso que corre na beirada, como armadura de verdade; lascado = pedaços que faltam"""
    W = Volume.__new__(Volume); W.lo, W.h, W.n, W.eixos = V.lo, V.h, V.n, V.eixos; m = (mascara + lasca * V.ruido(.40, sem, 2)).astype(F)
    if lascado: m = m + lascado * np.clip(V.ruido(.55, sem + 9, 2) - .42, 0, 1).astype(F) * 3
    o = o1 + aro[1] * np.clip((m + aro[0]) / (.22 * aro[0]) + .5, 0, 1) if aro[1] else o1; W.D = np.minimum(np.maximum(np.maximum(V.D - o, o0 - V.D), m), 9).astype(F)
    if nome:      # cheio > 0: a malha leve nasce do bloco maciço, enterrado no corpo; casca fina se perde na redução e sai preta
        D_ = W.D; W.D = np.minimum(np.maximum(np.maximum(V.D - o, o0 - cheio - V.D), m), 9).astype(F) if cheio else D_; lisa(nome, W); W.D = D_
    rx = W.rocha(tam, racha[0], racha[1], racha[2], sem + 3); W.D += (grao * W.ruido(.10, sem + 5, 3)).astype(F); return W, rx


def m_sombra_viva(veia='#c00810', claro='#ff4a2a', forca=1.5, esc=9.0, fino=.055, c0='#020103', c1='#120a14'):
    """sombra que pulsa: preta, e a luz só nas veias"""
    m = Material('sombra_viva'); n = m.barulho(5.0, 6, .62, 1.6); v = m.no('TexVoronoi', {'Vector': m.no('VectorMath', {0: pos(m), 1: m.no('VectorMath', {0: m.no('TexNoise', {'Scale': 6.0, 'Detail': 4}).outputs[1], 1: (.12,) * 3}, operation='MULTIPLY').outputs[0]}, operation='ADD').outputs[0], 'Scale': esc}, feature='DISTANCE_TO_EDGE').outputs['Distance']; k = m.conta('MULTIPLY', m.faixa(v, fino, .004), m.faixa(n, .30, .66, .25, 1.0)); return m.liga(m.no('BsdfPrincipled', {'Base Color': m.mistura(n, cor(c0), cor(c1)), 'Roughness': .42, 'Emission Color': m.mistura(m.faixa(k, .35, 1.0), cor(veia), cor(claro)), 'Emission Strength': m.conta('MULTIPLY', m.conta('POWER', k, 1.3), forca)}).outputs[0])


def prisma(V, a, b, r, giro=0.0, q=.02, topo=0.0, k=0.0):
    """coluna de basalto: seis lados, de a até b; topo = quanto a ponta é cortada torta"""
    a, b = np.array(a, float), np.array(b, float); e = unit(b - a); u = unit(np.cross(e, (.31, .77, .21))); w = np.cross(e, u); g = math.radians(giro); u, w = u * math.cos(g) + w * math.sin(g), w * math.cos(g) - u * math.sin(g); L = float(np.linalg.norm(b - a)); m = r * 1.3 + L / 2 + .08; c = (a + b) / 2; s, x, y, z = V._bloco(c - m, c + m); X, Y, Z = x - c[0], y - c[1], z - c[2]; pu, pw, pe = (X * d[0] + Y * d[1] + Z * d[2] for d in (u, w, e)); d = np.maximum(np.maximum(np.abs(pu), np.abs(pu * .5 + pw * .866)), np.abs(pu * .5 - pw * .866)) - r + q; h_ = np.maximum(pe + topo * pu - L / 2, -pe - L / 2) + q; V.une((np.sqrt(np.maximum(d, 0) ** 2 + np.maximum(h_, 0) ** 2) + np.minimum(np.maximum(d, h_), 0) - q).astype(F), s, k)


def m_pano_velho(c0='#050507', c1='#121217', claro='#30303c', po='#3a3a44', esc=1.0):
    """pano grosso e velho, sem trama aparente: dobra funda escura, crista gasta, pó assentado e fio puxado"""
    m = Material('pano_velho'); n1, n2, n3 = m.barulho(1.8 * esc, 8, .68, .6), m.barulho(26 * esc, 7, .72), m.barulho(90 * esc, 4, .6); q = m.quina(); x = m.mistura(m.faixa(n1, .30, .70), cor(c0), cor(c1)); x = m.mistura(m.conta('MULTIPLY', m.faixa(q, .505, .60), .75), x, cor(claro)); x = m.mistura(m.faixa(q, .38, .49, .8, 0), x, cor('#010102')); x = m.mistura(m.conta('MULTIPLY', m.faixa(m.no('SeparateXYZ', {0: m.no('NewGeometry').outputs['Normal']}).outputs[2], .15, .9), m.faixa(n1, .36, .66, 0, .40)), x, cor(po)); x = m.mistura(m.faixa(ao(m, .12, 6), .15, .9, .85, 0), x, cor('#010102'))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': .92, 'Specular IOR Level': .15, 'Normal': m.relevo(m.conta('ADD', n2, n3), .25, .004)}).outputs[0])


class Pele:
    """a superfície lisa de um corpo, para pregar coisas nela: sai() anda de um ponto de dentro até a pele; n() diz para onde é fora"""
    def __init__(s, V): s.D, s.lo, s.h = V.D.copy(), np.array(V.lo, float), float(V.h)
    def d(s, P): return ndimage.map_coordinates(s.D, ((np.atleast_2d(P) - s.lo) / s.h).T, order=1, mode='nearest')
    def sai(s, c, rumo, longe=1.5, o=0.0): c, r = np.array(c, float), unit(rumo); q = np.arange(0, longe, s.h * .6); v = s.d(c + r * q[:, None]) - o; j = np.nonzero(v > 0)[0]; j = int(j[0]) if len(j) else len(q) - 1; i = max(j - 1, 0); return c + r * (q[i] + (q[j] - q[i]) * (v[i] / (v[i] - v[j]) if v[i] < 0 < v[j] else 0))
    def n(s, p): e = s.h * 1.6; E = np.eye(3) * e; return unit(np.array([float((s.d(p + E[i]) - s.d(p - E[i]))[0]) for i in range(3)]))
    def em_volta(s, a, b, t, ang, frente=(0, -1, 0)):
        """ponto da pele em volta de um osso a-b: t = onde no osso, ang = graus (0 = frente, + = para o x positivo)"""
        a, b = np.array(a, float), np.array(b, float); e = unit(b - a); f = np.array(frente, float); f = unit(f - e * (f @ e)); g = np.cross(e, f); g = g if g[0] >= 0 else -g; q = math.radians(ang); return s.sai(a + (b - a) * t, f * math.cos(q) + g * math.sin(q))


def mao(V, p, rumo, palma, t=1.0, dedos=4, abre=.55, dobra=(.15, .45, .45), lado=1, larg=.055, r=.030, garra=.11, comp=(.105, .080, .060), polegar=True):
    """mão aberta com garras: p = pulso, rumo = para onde os dedos apontam, palma = para onde ela olha, lado = de que lado fica o polegar. Devolve as garras [(raiz, ponta, raio, curva)]"""
    p, e = np.array(p, float), unit(rumo); n = np.array(palma, float); n = unit(n - e * (n @ e)); s = np.cross(e, n) * lado; G = []; V.caixa(p + e * .095 * t, (.086 * t, .036 * t, .105 * t), .032 * t, .03 * t, np.stack([np.cross(n, e), n, e], 1)); V.tubo([p - e * .05 * t, p + e * .04 * t, p + e * .12 * t], [r * 1.9 * t, r * 1.7 * t, r * 1.5 * t], .03 * t, 3)
    def dedo(b, d0, L, rr, dob):
        P, c, q = [b - d0 * .07 * t, b], 0.0, b
        for l, a in zip(L, dob): c += a; d = d0 * math.cos(c) + n * math.sin(c); q = q + d * l * t; P.append(q)
        V.tubo([tuple(x) for x in P], [rr * t, rr * 1.02 * t, rr * .92 * t, rr * .80 * t, rr * .60 * t][:len(P)], .014 * t, 5); G.append((P[-1] - d * .020 * t, P[-1] + d * garra * t + n * garra * .18 * t, rr * .66 * t, tuple(-n * garra * .16 * t)))
    for i in range(dedos): u = i - (dedos - 1) / 2; a = abre * u / max(1, dedos - 1); k = 1 - .10 * abs(u) - (.10 if u < -1 else 0); dedo(p + e * .190 * t * (1 - .02 * u * u) + s * u * larg * t, e * math.cos(a) + s * math.sin(a), [q * k for q in comp], r, dobra)
    if polegar: dedo(p + e * .070 * t - s * .085 * t, unit(-s * .80 + e * .62 + n * .28), [.095, .070], r * 1.12, (.10, .40))
    return G
def garras_(G, k=1.0, m=10): return junta([espinho(tuple(a), tuple(a + (b - a) * k), r, c, m, 7) for a, b, r, c in G])
def placa_cr(c, n, cima, larg, alto, gros=.035, sem=0, levanta=.35):
    """placa de cristal facetada, como ponta de lança achatada: c = raiz na pele, n = para fora, cima = para onde a ponta vai, levanta = quanto ela desgruda"""
    rs = np.random.RandomState(sem); n, c, u = unit(n), np.array(c, float), np.array(cima, float); u = unit(unit(u - n * (u @ n)) + n * levanta); n2 = unit(n - u * (n @ u)); s = np.cross(u, n2); j = lambda a: 1 + rs.uniform(-a, a); P = np.array([(-.30 * j(.2), -.10, 0), (.30 * j(.2), -.10, 0), (.50 * j(.15), .28 * j(.2), 0), (.31 * j(.2), .66 * j(.1), 0), (.05 * rs.uniform(-1, 1), 1, 0), (-.31 * j(.2), .68 * j(.1), 0), (-.50 * j(.15), .31 * j(.2), 0), (.10 * rs.uniform(-1, 1), .24 * j(.3), 1), (.08 * rs.uniform(-1, 1), .62 * j(.08), .72), (0, .35, -.55)]) * (larg, alto, gros); f = np.array([(0, 1, 7), (1, 2, 7), (2, 8, 7), (2, 3, 8), (3, 4, 8), (4, 5, 8), (5, 6, 8), (6, 7, 8), (6, 0, 7)] + [((i + 1) % 7, i, 9) for i in range(7)]); return c + P[:, :1] * s + P[:, 1:2] * u + P[:, 2:] * n2, f, {'comp': np.clip(P[:, 1] / alto, 0, 1)}


def confere_e_mostra(mostrar, px=420, am=8):
    """a foto da escultura em quatro ângulos, com a luz da vitrine"""
    L = [o for o in bpy.data.objects if o.type == 'MESH']; P = np.concatenate([_co(o) for o in L]); c = (P.min(0) + P.max(0)) / 2; vitrine(tuple(c), np.ptp(P[:, 2]) / 2.1, 1.0, c_borda='#b8c4f4', c_borda2='#9a7cf0'); so = arg('so'); folha_de_vistas(mostrar, px, am, fora=tuple({o.name.split('.')[0] for o in L} - set(so.split(','))) if so else ())
from monta import _co
