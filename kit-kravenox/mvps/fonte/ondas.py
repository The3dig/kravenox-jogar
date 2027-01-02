# A serpente gigante saindo da água: cabeça coberta de cristais, escama verde-escura, olho dourado (as cores do elenco das conversas). A base é cortada reta em z = 0.
#   $PY ondas.py --ver=/tmp/o.png [--px=420 --am=8 --passo=.028]        $PY ondas.py --glb=PASTA
# Esculpida reta, igual dos dois lados (assa só a metade direita); torce() dá a curva de lado no fim.
from figura import *; from monta import _co
h = float(arg('passo', '.018')); limpa(); rs = np.random.RandomState(4); ALT = 6.0; X1 = p3(1, 0, 0)

# ---------------------------------------------------------------- o corpo: um tubo com escama em fileiras, ventre em placas
def m_escama():
    m = Material('escama'); n, n2 = m.barulho(1.6, 6, .62), m.barulho(38, 6, .7); t, v = m.atributo('tom'), m.faixa(m.atributo('ventre'), .35, .65); x = m.mistura(m.faixa(m.conta('ADD', m.conta('MULTIPLY', n, .6), m.conta('MULTIPLY', t, .4)), .28, .72), cor('#020b0e'), cor('#0a2b2e')); x = m.mistura(m.conta('MULTIPLY', m.faixa(m.quina(), .510, .60), .42), x, cor('#3f8074')); y = m.mistura(m.faixa(n, .3, .7), cor('#061715'), cor('#1e382f')); y = m.mistura(m.conta('MULTIPLY', m.faixa(m.quina(), .505, .58), .7), y, cor('#4c6a5c')); x = m.mistura(v, x, y); x = m.mistura(m.faixa(m.atributo('fenda'), .35, .95, 0, .92), x, cor('#01080b')); x = m.mistura(m.faixa(ao(m, .12, 6), .2, .9, .7, 0), x, cor('#010508'))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(n2, .3, .7, .26, .44), 'Specular IOR Level': .55, 'Coat Weight': .35, 'Coat Roughness': .16, 'Normal': m.relevo(n2, .18, .006)}).outputs[0])
def eixo_s(P, R, passo):
    c = curva([(0, *p) for p in P], 30).astype(float); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]); n = int(d[-1] / passo) + 1; s = np.linspace(0, d[-1], n); C = np.stack([np.interp(s, d, c[:, k]) for k in range(3)], 1); T = unit(np.gradient(C, axis=0)); return s, C, np.stack([0 * s, T[:, 2], -T[:, 1]], 1), np.interp(s / d[-1], np.linspace(0, 1, len(R)), R)
def cobra(P, R, lam=.165, N=20, ventre=46, fundo=.030, sem=1, m=300):
    """escamas sobrepostas (a ponta vira para a cauda) e ventre em placas largas; dorso = o lado de fora da curva"""
    s, C, D, r = eixo_s(P, R, lam / 11); g = np.linspace(0, 2 * PI, m, endpoint=False); S, G = np.meshgrid(s, g, indexing='ij'); u, v = S / lam, G * N / (2 * PI); pega, au, kk, be = np.zeros(S.shape, bool), np.zeros(S.shape), np.zeros(S.shape), np.zeros(S.shape)
    for dk in (1, 0, -1):      # a de cima é a que nasce mais perto da cabeça; a ponta dela cobre a de trás
        k = np.floor(u) + dk; o = .5 * (k % 2); a = u - (k + .5)
        for dj in (0, -1, 1): j = np.round(v - o) + dj; b = np.abs(v - o - j); w = np.where(a > -.15, .60, .60 * np.sqrt(np.maximum(0, 1 - ((a + .15) / .95) ** 2)) * (1 - .22 * np.clip(-(a + .15), 0, 1))); dentro = (b < w) & (a > -1.10) & (a < .62) & ~pega; be = np.where(dentro, np.minimum(w - b, a + 1.10), be); au = np.where(dentro, a, au); kk = np.where(dentro, k * 53 + (j % N) * 7, kk); pega |= dentro
    e = np.clip(be / .10, 0, 1); al = fundo * (.18 + .92 * np.clip((.62 - au) / 1.72, 0, 1)) * (.35 + .65 * e) * pega + fundo * .10 * np.clip(1 - be / .5, 0, 1); fe = np.maximum(1 - np.clip(be / .045, 0, 1), np.clip((au - .05) / .45, 0, 1) * .55); an = np.abs(np.degrees(G) - 180); mv = 1 - liso((an - ventre) / 7); lb = lam * 1.55; ab = (S / lb) % 1; eb = np.clip(np.minimum(ab, 1 - ab) / .09, 0, 1); hb = fundo * (1.15 - .95 * ab) * (eb ** .5) * (.85 + .15 * np.cos(np.radians(an) * 1.2)); eq = np.clip(np.abs(an - ventre) / 4.0, 0, 1); al = (al * (1 - mv) + hb * mv) * (.35 + .65 * eq); fe = np.maximum(fe * (1 - mv) + (1 - eb) * mv, 1 - eq); tom = np.random.RandomState(sem).uniform(0, 1, 4096)[(kk.astype(int)) % 4096] * (1 - mv) + .5 * mv
    Q = C[:, None] + (r[:, None] + al)[..., None] * (np.cos(G)[..., None] * D[:, None] + np.sin(G)[..., None] * X1); M = pano(Q, fecha=True); return M[0], M[1], {'fenda': fe.ravel(), 'ventre': mv.ravel(), 'tom': tom.ravel()}
def tubo_leve(P, R, n, m, o=.012): s, C, D, r = eixo_s(P, R, .02); i = np.linspace(0, len(s) - 1, n).astype(int); g = np.linspace(0, 2 * PI, m, endpoint=False); Q = C[i][:, None] + (r[i] + o)[:, None, None] * (np.cos(g)[None, :, None] * D[i][:, None] + np.sin(g)[None, :, None] * X1); v, k = pano(Q, fecha=True)[:2]; v, k = np.asarray(v, float), np.asarray(k); nn = np.cross(v[k[:, 1]] - v[k[:, 0]], v[k[:, 2]] - v[k[:, 0]]); fora_ = v[k].mean(1) - C[i][np.clip((k.min(1) // m).astype(int), 0, n - 1)]; return v, (k if (nn * fora_).sum() > 0 else k[:, ::-1])      # do avesso, a limpeza apaga o pescoço inteiro
PESC, RP = [(1.02, -.30), (1.28, .80), (1.12, 2.00), (.52, 3.00), (.06, 3.86), (-.12, 4.56), (-.52, 5.02)], [.66, .66, .62, .55, .48, .44, .42]; ARCO, RA = [(3.30, -.30), (3.24, .62), (2.66, 1.22), (2.02, .62), (1.96, -.30)], [.40, .44, .47, .46, .42]
ESC = m_escama(); objeto('pescoco', cobra(PESC, RP), ESC); objeto('arco', cobra(ARCO, RA, .155, 16, 46, .027, 5, 240), ESC); LEVES['pescoco'] = tubo_leve(PESC, RP, 34, 20); LEVES['arco'] = tubo_leve(ARCO, RA, 34, 18, .022)

# ---------------------------------------------------------------- a cabeça, na medida dela (nuca na origem, focinho para -y), depois posta no lugar
V = vol((-.85, -1.80, -1.05), (.85, .55, .75), h * .62); ABRE = math.radians(25); g_ = lambda q: p3(q[0], -.10 + (q[1] + .10) * math.cos(ABRE) - (q[2] + .16) * math.sin(-ABRE) * -1, -.16 + (q[1] + .10) * math.sin(ABRE) + (q[2] + .16) * math.cos(ABRE))      # a queixada gira em volta da dobradiça
V.bola((0, .05, .02), (.45, .42, .40), 0); V.bola((0, -.34, .14), (.47, .52, .33), .12); V.bola((0, -.95, .08), (.33, .56, .20), .16); V.bola((0, -1.38, .05), (.235, .20, .165), .10); V.tubo([(0, -.40, .44), (0, -.90, .29), (0, -1.36, .20)], [.08, .07, .05], .10)
for l in (1, -1):
    V.tubo([(.41 * l, -.15, -.04), (.375 * l, -.72, -.05), (.265 * l, -1.22, -.03), (.06 * l, -1.53, -.01)], [.085, .078, .070, .060], .06); V.tubo([(.40 * l, -.12, .36), (.415 * l, -.52, .385), (.325 * l, -.84, .30), (.17 * l, -1.10, .22)], [.07, .115, .085, .03], .06); V.bola((.37 * l, -.02, -.10), (.21, .32, .28), .12)
    V.tubo([g_((.36 * l, -.05, -.22)), g_((.325 * l, -.70, -.22)), g_((.215 * l, -1.18, -.20)), g_((.04 * l, -1.42, -.18))], [.115, .095, .085, .075], .05); V.bola((.125 * l, -1.49, .135), (.036, .060, .030), .02, True); V.bola((.415 * l, -.625, .225), (.135, .165, .098), .03, True)
q = curva([g_((0, -.05, -.24)), g_((0, -.60, -.27)), g_((0, -1.28, -.24))], 8); [V.caixa(tuple(x), (w, .11, .040), .03, .05) for x, w in zip(q[::2], np.linspace(.32, .15, len(q[::2])))]
BOCA = [(0, -.12, -.15), (0, -.60, -.13), (0, -1.10, -.08)]; V.tubo([(0, -.02, -.20), (0, -.45, -.20), (0, -.95, -.21), (0, -1.30, -.22)], [.16, .22, .20, .13], .04, 8, True)
LISA_CAB = V.malha()[:2]; es = V.rocha(.150, .012, .024, .026, 6, .25, .02); V.D += (.0035 * V.ruido(.05, 3, 2)).astype(F); CAB = V.malha({'fenda': np.clip(es, 0, 1), 'tom': np.clip(.5 + .8 * V.ruido(.14, 4, 1), 0, 1), 'ventre': np.zeros(V.n, F)}); GIRO = np.array(mathutils.Matrix.Rotation(math.radians(17), 3, 'X')); PN = p3(0, -.50, 5.06); KH = 1.12; por = lambda m: ((np.asarray(m[0], float) * KH) @ GIRO.T + PN, *m[1:]); objeto('cabeca', por(CAB), ESC); LISAS['cabeca'] = [por(LISA_CAB)]
# dentes, presas, língua e o fundo da boca
D = []; cu = lambda P, k=14: curva([tuple(q) for q in P], k)
for l in (1, -1):
    c = cu([(.37 * l, -.30, -.10), (.33 * l, -.80, -.11), (.22 * l, -1.24, -.09), (.05 * l, -1.47, -.07)]); [D.append(espinho(tuple(c[i]), tuple(c[i] + p3(-.02 * l, -.01, -(.10 + .05 * math.sin(i * 2.1)))), .026, (0, 0, 0), 9, 5)) for i in range(3, len(c), 4)]; D.append(espinho((.215 * l, -1.18, -.08), (.195 * l, -1.17, -.50), .050, (0, -.05, 0), 12, 8)); D.append(espinho((.325 * l, -.84, -.09), (.305 * l, -.83, -.30), .036, (0, -.03, 0), 10, 6))
    c = cu([g_((.315 * l, -.40, -.15)), g_((.28 * l, -.85, -.13)), g_((.17 * l, -1.25, -.12)), g_((.04 * l, -1.40, -.11))]); [D.append(espinho(tuple(c[i]), tuple(c[i] + p3(-.02 * l, 0, .09 + .05 * math.sin(i * 1.7))), .024, (0, 0, 0), 9, 5)) for i in range(4, len(c), 4)]; D.append(espinho(tuple(g_((.155 * l, -1.27, -.13))), tuple(g_((.165 * l, -1.30, .17))), .038, (0, -.03, 0), 10, 7))
objeto('dentes', por(solta(D)), m_osso('#8c8a72', '#f2f0dc')); objeto('boca', por(solta([poe(bolota_(1.0, 30, 20), (0, -.55, -.20), (-4, 0, 0))])), m_couro('#10060c', '#3a1220', '#6c3040')); o = bpy.data.objects['boca']; v = _co(o); c = np.array([v.mean(0)]); M_ = np.diag([.27, .66, .165]); v = ((v - c) / KH @ GIRO) @ M_ * KH @ GIRO.T + c; o.data.vertices.foreach_set('co', v.astype(F).ravel()); o.data.update()
lg = cu([g_((0, -.30, -.17)), g_((0, -.90, -.16)), g_((0, -1.30, -.10)), g_((0, -1.62, -.20))], 8); objeto('lingua', por(solta([tubo_malha_(lg, [.075, .070, .050, .026], 10)] + [tubo_malha_(cu([tuple(lg[-1]), tuple(lg[-1] + p3(.05 * l, -.10, -.03)), tuple(lg[-1] + p3(.10 * l, -.20, .02))], 5), [.022, .016, .004], 7) for l in (1, -1)])), m_couro('#2a0a14', '#6c2036', '#a84a5c'))
for l in (1, -1):
    for nome, c, r, mat in (('olho', (.400 * l, -.625, .222), (.108, .118, .082), m_luz('#ffb020', 1.7)), ('pupila', (.452 * l, -.668, .224), (.060, .030, .070), m_liso('#050302', .2))): b = poe(bolota_(1.0, 24, 16), (0, 0, 0)); v = np.asarray(b[0], float) * np.array(r); objeto(nome, por((v + np.array(c), b[1], b[2])), mat)

# ---------------------------------------------------------------- os cristais: a coroa da cabeça, as guelras em leque, e a crista que desce pelo dorso
CRI = m_caco('#041c2a', '#155c7c', veio='#1298dc', forca=.85, raiz=.40, fio='#9ce4f8', f_fio=.55, claro='#84dcf4'); L = []
def cr(p, d, k, r): d = unit(d); L.append(cristal(tuple(p3(*p) - d * .07), tuple(p3(*p) + d * k), r, 6, len(L) + 3, .60, .80))
for i in range(64):
    a, b = rs.uniform(0, 1.0), rs.uniform(0, 1); y = -.72 + .95 * b; s_ = math.sin(a * 1.25); top = .46 - .10 * (1 - b) - .10 * a; k = rs.uniform(.26, .48) * (1.50 - .65 * a) * (.55 + .95 * b)
    for l in (1, -1): cr((s_ * .42 * l, y, top - .03), (s_ * .80 * l, .30 + .75 * b, 1.0 - .30 * a), k, .040 + .085 * k)
for l in (1, -1):
    for a, k, r in ((-.55, .62, .060), (-.20, .78, .070), (.15, .88, .074), (.50, .80, .066), (.85, .58, .056)): cr((.46 * l, .05 + .04 * a, .05 + .22 * a), (.95 * l, .85, a), k, r)
    for y, k in ((-.20, .30), (-.55, .24), (-.88, .18)): cr(tuple(g_((.33 * l, y, -.27))), (.55 * l, .35, -.9), k, .040)
    for y, k in ((-.86, .17), (-1.06, .14), (-1.24, .11)): cr((.10 * l, y, .25 + .12 * (y + 1.1)), (.30 * l, .45, 1), k, .030)
L = [por(x) for x in L]
for P, R, a, b, n, k0, k1 in ((PESC, RP, .30, .97, 17, .34, .62), (ARCO, RA, .16, .86, 12, .24, .44)):
    s, C, Dn, r = eixo_s(P, R, .02)
    for i, t in enumerate(np.linspace(a, b, n)):
        j = int(t * (len(s) - 1)); T_ = unit(C[min(j + 1, len(C) - 1)] - C[j - 1]); k = (k0 + (k1 - k0) * math.sin(PI * (i + .5) / n)) * (1.0 if i % 2 else .78)
        for x, q in ((0, 1), (.16, .58), (-.16, .58)): p = C[j] + Dn[j] * (r[j] * math.sqrt(1 - (x / r[j]) ** 2)) + X1 * x; d = unit(Dn[j] - T_ * .42 + X1 * x * 2.2); L.append(cristal(tuple(p - d * .06), tuple(p + d * k * q), .030 + .070 * k * q, 6, 300 + i * 3 + int(x * 10), .60, .80))
objeto('cristais', solta(L), CRI, False)

for o in bpy.data.objects:      # a base reta: tudo o que passa de z = 0 para baixo sai
    if o.name.split('.')[0] in ('pescoco', 'arco', 'cristais'): import bmesh; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.bisect_plane(b, geom=list(b.verts) + list(b.edges) + list(b.faces), plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_inner=True); b.to_mesh(o.data); b.free(); o.data.update()
for n in ('pescoco', 'arco'):
    v, f = LEVES[n]; v = np.asarray(v, float).copy(); v[:, 2] = np.maximum(v[:, 2], 0); LEVES[n] = (v, f)
P = np.concatenate([_co(o) for o in bpy.data.objects if o.type == 'MESH']); K = ALT / P[:, 2].max(); arruma(lambda v, n: v * K)
def torce(v): v = v.copy(); z, y = v[:, 2] / ALT, v[:, 1]; atras = liso((y - 1.55) / .5) * (v[:, 2] < 2.2); v[:, 0] += (.34 * np.sin(z * 5.2 + .2) * liso(z / .25) * (1 - atras)) + atras * .42 * np.sin((y - 1.6) * 1.5); return v
if __name__ == '__main__':
    print('peças', len(bpy.data.objects), 'cristais', len(L), 'escala', round(K, 4), 'caixa', (P.min(0) * K).round(2), (P.max(0) * K).round(2))
    if arg('glb'):
        exporta('mvp_ondas', arg('glb'), None, dict(cabeca=1250, cristais=1900, dentes=520, olho=40, lingua=90, boca=60), [(('pescoco', 'arco'), .075), (('cabeca', 'boca'), .030), (('olho', 'pupila'), .012), (('dentes', 'lingua', 'cristais'), .010)], (), dict(cabeca=1.35, olho=1.6, cristais=.9, dentes=.8, pescoco=.9, arco=.8), ('pupila',), int(arg('tex', '1024')), {}, None, 1.0, fundo=.34, torce=torce, foco=dict(cabeca=lambda v: v[:, 1] < -.9 * K))
    if arg('ver'): arruma(lambda v, n: torce(v)); confere_e_mostra(arg('ver'), int(arg('px', '420')), int(arg('am', '8')))
