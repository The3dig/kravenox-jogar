# Ferramentas só das relíquias: vidro, gelo, cera, mármore, madeira, membrana, fogo e peças feitas no torno.
# O resto (metal gasto, osso, pedra, couro, corrente, luz e foto) vem da forja dos equipamentos.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'equipamentos', 'fonte'))
from bases import *


# ---------------------------------------------------------------- materiais
_ouro = m_ouro
def m_ouro(c0='#5a3a12', c1='#b8863a', quina='#ffe2a0', zinabre=.5, c_zin='#2f6a58', rug=(.20, .42)): return _ouro(c0, c1, quina, zinabre=zinabre, c_zin=c_zin, rug=rug)
def facing(m, b=.35): return m.no('LayerWeight', {'Blend': b}).outputs['Facing']
def m_vidro(c='#b4c6ce', base=.10, forte=.95, sujo=.30, rug=.05):
    """vidro velho: some no meio, aparece na beirada e nas manchas"""
    m = Material('vidro'); f = facing(m, .35); n = m.barulho(5, 8, .72, .8); k = m.conta('ADD', base, m.conta('MULTIPLY', m.conta('POWER', f, 1.7), forte), prende=True); k = m.conta('ADD', k, m.conta('MULTIPLY', m.faixa(n, .56, .74), sujo), prende=True); g = m.no('BsdfPrincipled', {'Base Color': m.mistura(m.faixa(n, .5, .75), cor(c), cor('#2a2c26')), 'Roughness': rug, 'Specular IOR Level': 1.0, 'Coat Weight': 1.0, 'Coat Roughness': .02, 'Emission Color': cor(c), 'Emission Strength': .05}).outputs[0]; return m.liga(m.no('MixShader', {0: k, 1: m.no('BsdfTransparent', {'Color': cor('#e6eef0')}).outputs[0], 2: g}).outputs[0])
def m_gelo(c0='#071522', c1='#3f86b4', c2='#dff4ff', forca=.25, esc=1.0):
    """gelo fundo: escuro no miolo, branco nas quinas, com bolhas e trincas presas"""
    m = Material('gelo'); f = facing(m, .30); n = m.barulho(3 * esc, 8, .68, 1.6); q = m.quina(); v = m.no('TexVoronoi', {'Vector': m.no('VectorMath', {0: pos(m), 1: m.no('VectorMath', {0: m.no('TexNoise', {'Scale': 3.0 * esc, 'Detail': 5}).outputs[1], 1: (.3 / esc,) * 3}, operation='MULTIPLY').outputs[0]}, operation='ADD').outputs[0], 'Scale': 3.2 * esc}, feature='DISTANCE_TO_EDGE').outputs['Distance']; tr = m.faixa(v, .035, .0); x = m.mistura(m.faixa(n, .36, .70), cor(c0), cor(c1)); x = m.mistura(m.conta('MULTIPLY', tr, .75), x, cor(c2)); x = m.mistura(m.conta('MULTIPLY', m.conta('POWER', f, 1.5), .85), x, cor(c2)); x = m.mistura(m.conta('MULTIPLY', m.faixa(q, .51, .60), .8), x, cor(c2)); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(n, .3, .8, .04, .22), 'Coat Weight': .8, 'Coat Roughness': .04, 'Emission Color': x, 'Emission Strength': forca, 'Normal': m.relevo(m.barulho(9 * esc, 6, .6), .25, .02)}).outputs[0])
def m_marmore(c0='#a49e94', c1='#e2dcd0', veio='#5a544c', musgo=0.0, esc=1.0, quina='#fffaf0', veios=.75):
    """pedra branca de templo: veio cinza, quina gasta e sujeira no fundo"""
    m = Material('marmore'); n = m.barulho(2.0 * esc, 9, .68, 1.0); w = m.conta('ABSOLUTE', m.conta('SUBTRACT', m.barulho(1.5 * esc, 7, .62, 2.6), .5)); x = m.mistura(m.faixa(n, .3, .7), cor(c0), cor(c1)); x = m.mistura(m.faixa(w, .030, .0, 0, veios), x, cor(veio)); x = m.mistura(m.conta('MULTIPLY', m.faixa(m.quina(), .505, .57), .7), x, cor(quina)); x = m.mistura(m.faixa(ao(m), .2, .92, .92, 0), x, cor('#17130e'))
    if musgo: x = m.mistura(m.conta('MULTIPLY', m.faixa(m.barulho(4 * esc, 7, .7, .6), .52, .64), musgo), x, cor('#2c3418'))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(m.barulho(22 * esc, 7, .7), .3, .7, .35, .72), 'Normal': m.relevo(m.barulho(34 * esc, 8, .76), .40, .012)}).outputs[0])
def m_madeira(c0='#120a05', c1='#4a2c16', claro='#a0703e', esc=1.0, eixo=2, rug=(.50, .80)):
    """madeira velha, com o veio correndo no eixo"""
    m = Material('madeira'); s = [7.0 * esc] * 3; s[eixo] = .8 * esc; p = m.no('VectorMath', {0: pos(m), 1: tuple(s)}, operation='MULTIPLY').outputs[0]; v = m.barulho(1.6, 8, .66, .9, p); g = m.barulho(6.0, 7, .72, .4, p); x = m.mistura(m.faixa(v, .32, .68), cor(c0), cor(c1)); x = m.mistura(m.conta('MULTIPLY', m.faixa(m.quina(), .505, .57), .7), x, cor(claro)); x = m.mistura(m.faixa(g, .44, .34, 0, .85), x, cor('#060302')); x = m.mistura(m.faixa(ao(m), .2, .92, .92, 0), x, cor('#040201')); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(v, .3, .7, *rug), 'Normal': m.relevo(m.conta('ADD', g, m.conta('MULTIPLY', v, .6)), .8, .02)}).outputs[0])
def m_membrana(c0='#1a0406', c1='#5a1418', veio='#0a0102', luz_='#ff3a18', forca=.5, esc=1.0, rug=(.10, .30)):
    """pele fina e molhada, com veias, acesa por dentro (mais no meio do que na beirada)"""
    m = Material('membrana'); n = m.barulho(3 * esc, 8, .66, 1.0); f = facing(m, .45); p = m.no('VectorMath', {0: pos(m), 1: m.no('VectorMath', {0: m.no('TexNoise', {'Scale': 2.6 * esc, 'Detail': 5}).outputs[1], 1: (.55 / esc,) * 3}, operation='MULTIPLY').outputs[0]}, operation='ADD').outputs[0]; d = m.no('TexVoronoi', {'Vector': p, 'Scale': 2.4 * esc}, feature='DISTANCE_TO_EDGE').outputs['Distance']; d2 = m.no('TexVoronoi', {'Vector': p, 'Scale': 6.0 * esc}, feature='DISTANCE_TO_EDGE').outputs['Distance']; ve = m.conta('MAXIMUM', m.faixa(d, .060, .010), m.faixa(d2, .045, .0, 0, .6)); x = m.mistura(m.faixa(n, .32, .68), cor(c0), cor(c1)); x = m.mistura(m.conta('MULTIPLY', ve, .85), x, cor(veio)); x = m.mistura(m.faixa(ao(m), .2, .9, .9, 0), x, cor('#050102')); e = m.conta('MULTIPLY', m.conta('MULTIPLY', m.conta('POWER', m.conta('SUBTRACT', 1.0, f), 1.6), m.conta('SUBTRACT', 1.0, m.conta('MULTIPLY', ve, .85))), m.conta('MULTIPLY', m.faixa(n, .36, .68, .15, 1.0), forca)); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(m.barulho(18 * esc, 6, .7), .3, .7, *rug), 'Coat Weight': .9, 'Coat Roughness': .10, 'Subsurface Weight': .08, 'Emission Color': cor(luz_), 'Emission Strength': e, 'Normal': m.relevo(m.conta('ADD', m.conta('MULTIPLY', ve, 1.2), m.conta('MULTIPLY', m.barulho(24 * esc, 6, .7), .5)), .6, .018)}).outputs[0])
def m_cera(c0='#8a7650', c1='#d8c8a0', suja='#3a2c18', aceso=None, topo=0.0, forca=.6):
    m = Material('cera'); n = m.barulho(3.2, 7, .6, .6); x = m.mistura(m.faixa(n, .3, .7), cor(c0), cor(c1)); x = m.mistura(m.faixa(ao(m), .2, .9, .85, 0), x, cor(suja)); e = {'Base Color': x, 'Roughness': m.faixa(n, .3, .7, .28, .46), 'Coat Weight': .35, 'Coat Roughness': .2, 'Subsurface Weight': .15, 'Normal': m.relevo(m.barulho(14, 6, .6), .25, .015)}
    if aceso: e.update({'Emission Color': cor(aceso), 'Emission Strength': m.faixa(m.no('SeparateXYZ', {'Vector': pos(m)}).outputs[2], topo - .45, topo, 0, forca)})
    return m.liga(m.no('BsdfPrincipled', e).outputs[0])
def m_liquido(c0, c1, forca=.6, esc=2.0, rug=.04, borda_=None, mancha=(.38, .66)):
    """gota, tinta ou olho: brilho por cima e uma névoa que se mexe por dentro"""
    m = Material('liquido'); n = m.barulho(esc, 7, .62, 2.2); f = facing(m, .35); x = m.mistura(m.faixa(n, *mancha), cor(c0), cor(c1)); y = m.mistura(m.conta('POWER', f, 2.2), x, cor(borda_)) if borda_ else x; return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': rug, 'Coat Weight': 1.0, 'Coat Roughness': .02, 'Emission Color': y, 'Emission Strength': m.conta('ADD', m.conta('MULTIPLY', m.faixa(n, mancha[0], mancha[1] + .06, .06, 1.0), forca), m.conta('MULTIPLY', m.conta('POWER', f, 3.0), .5 if borda_ else 0.0))}).outputs[0])
def m_chama(base='#fff0b8', meio='#ff7a10', ponta_='#8a1402', forca=1.7, some=.9):
    """fogo: claro no pé, escuro na ponta, sumindo na beirada"""
    m = Material('chama'); t = m.atributo('comp'); f = facing(m, .5); x = m.mistura(m.faixa(t, .05, .48), cor(base), cor(meio)); x = m.mistura(m.faixa(t, .45, 1.0), x, cor(ponta_)); return m.liga(m.no('MixShader', {0: m.conta('MULTIPLY', m.conta('POWER', f, 2.0), some), 1: m.no('Emission', {'Color': x, 'Strength': m.faixa(t, 0, 1, forca, forca * .5)}).outputs[0], 2: m.no('BsdfTransparent').outputs[0]}).outputs[0])


# ---------------------------------------------------------------- formas
def v_(k=1.0, b='#c2d0ec', b2='#9aa4c0', **q): vitrine((0, 0, 0), 1.1, k, c_borda=b, c_borda2=b2, **q)
def torno(perfil, m=96, lugar=(0, 0, 0), n=10):
    """peça de torno em volta de z; perfil = [(raio, z), ...] de baixo para cima, com curva suave (n=1 deixa reto)"""
    c = curva([(r, 0, z) for r, z in perfil], n) if n > 1 else np.array([(r, 0, z) for r, z in perfil]); a = np.linspace(0, 2 * np.pi, m, endpoint=False); v, f, at = pano(np.array([[(math.cos(q) * max(r, .0006), math.sin(q) * max(r, .0006), z) for q in a] for r, _, z in c]), fecha=True); return poe((v, fora(v, f), at), lugar)
def chama(alto=.5, larg=.16, sem=1, lugar=(0, 0, 0), linguas=5):
    rs = np.random.RandomState(sem); L = []
    for k in range(linguas): h = alto * (1 if k == 0 else rs.uniform(.45, .8)); d = 0 if k == 0 else (-1) ** k * rs.uniform(.3, .8); s = rs.choice((-1, 1)) * larg; y = rs.uniform(-.3, .3) * larg; w = larg * (1 if k == 0 else rs.uniform(.45, .65)); L.append(tubo_([(d * larg * .3, y, 0), (d * larg * .9 + s * .10, y, h * .26), (d * larg * .8 - s * .22, y, h * .60), (d * larg + s * .30, y, h)], [w * .45, w * .80, w * .42, .002], 16, 9))
    return poe(solta([(v, f, {'comp': a['comp']}) for v, f, a in L]), lugar)
def disco(V, c, R, h, k=.02, tira=False, quebra=.012):
    """um disco grosso de frente para a câmera"""
    x, y, z = V.eixos[0][:, None, None] - c[0], V.eixos[1][None, :, None] - c[1], V.eixos[2][None, None, :] - c[2]; q1, q2 = np.sqrt(x * x + z * z) - (R - quebra), np.abs(y) - (h - quebra); d = np.sqrt(np.maximum(q1, 0) ** 2 + np.maximum(q2, 0) ** 2) + np.minimum(np.maximum(q1, q2), 0) - quebra; s = (slice(None),) * 3; (V.tira if tira else V.une)(np.broadcast_to(d, V.n).astype(F), s, k)
def corta(V, n, d, treme=.03, esc=.16, sem=2):
    """quebra um pedaço da peça por um plano irregular: some o lado para onde n aponta"""
    n = np.array(n, F); n /= np.linalg.norm(n); X, Y, Z = V.eixos[0][:, None, None], V.eixos[1][None, :, None], V.eixos[2][None, None, :]; V.D = np.maximum(V.D, X * n[0] + Y * n[1] + Z * n[2] - d + treme * V.ruido(esc, sem, 3)).astype(F)
def eixos_(V): return np.meshgrid(*V.eixos, indexing='ij')
def fio_(pts, r=.012, m=7, n=8): return tubo_(pts, [r, r], m, n)
def tacha(p, r=.03, giro=(90, 0, 0)): return poe(gema(r, .8, 8, .5), p, giro)
def pendura(z=1.0, comp=.6, sem=3, larg=.62, g=.020): return [aro((0, 0, z), .075, .025, 'y')] + [corrente([(.05 * l, 0, z + .08), (.24 * l, .03, z + comp * .42), (.44 * l, .02, z + comp * .70), (larg * l, 0, z + comp)], .16, .108, g, 10, sem + l) for l in (-1, 1)]
def cordao(z=1.0, comp=.6, r=.024, larg=.60): return [tubo_([(0, 0, z), (l * larg * .30, .03, z + comp * .30), (l * larg * .72, .02, z + comp * .66), (l * larg, 0, z + comp)], [r, r], 9, 10) for l in (-1, 1)]


# ---------------------------------------------------------------- trombeta, olho, arcos, fogo escuro
def tubo_oco(pts, raios, grossa=.03, m=64, n=10):
    """tubo aberto nas pontas, com espessura (trombeta, casco, presa oca)"""
    c = curva(pts, n); r = np.interp(np.linspace(0, 1, len(c)), np.linspace(0, 1, len(raios)), raios); tg = np.gradient(c, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); u = np.cross(tg, (0, 1, 0)); u /= np.linalg.norm(u, axis=1, keepdims=True); w = np.cross(tg, u); a = np.linspace(0, 2 * np.pi, m, endpoint=False); return placa(c[:, None] + r[:, None, None] * (np.cos(a)[None, :, None] * u[:, None] + np.sin(a)[None, :, None] * w[:, None]), grossa, volta=True)
def olho(r, olhar=(0, -1, 0), lugar=(0, 0, 0), bojo=.07):
    """globo do olho com o polo na pupila; comp = distância da pupila (0 a 1), u = volta"""
    d = np.array(olhar, F); d /= np.linalg.norm(d); x = np.cross(d, (0, 0, 1)); x /= np.linalg.norm(x); z = np.cross(x, d); t, p = np.meshgrid(np.linspace(.001, np.pi - .001, 110), np.linspace(0, 2 * np.pi, 150), indexing='ij'); k = r * (1 + bojo * np.exp(-(t / .50) ** 2)); P = np.array(lugar, F) + (np.cos(t) * k)[..., None] * d + (np.sin(t) * np.cos(p) * k)[..., None] * x + (np.sin(t) * np.sin(p) * k)[..., None] * z; v, f, _ = pano(P); return v, f, {'comp': (t / np.pi).ravel().astype(F), 'u': (np.sin(t) * np.cos(p)).ravel().astype(F), 'v': (np.sin(t) * np.sin(p)).ravel().astype(F)}
def m_olho(i0='#1c1404', i1='#d8a020', branco='#c8b898', veia='#7a1008', iris=.17, pupila=.055, fenda=1.0, forca=.35, veias=.8, esc=1.0):
    """iris e pupila medidas em comp (0 a 1). fenda < 1 aperta a pupila na horizontal, como a de um gato"""
    m = Material('olho'); t, u, v = m.atributo('comp'), m.atributo('u'), m.atributo('v'); R = m.conta('SQRT', m.conta('ADD', m.conta('POWER', u, 2), m.conta('POWER', v, 2))); ang = m.no('CombineXYZ', {'X': m.conta('DIVIDE', u, m.conta('ADD', R, .001)), 'Y': m.conta('DIVIDE', v, m.conta('ADD', R, .001)), 'Z': m.conta('MULTIPLY', t, 1.2)}).outputs[0]; fi = m.barulho(9, 7, .72, .3, ang); n = m.barulho(2.6 * esc, 7, .62, 1.0); w = m.conta('ABSOLUTE', m.conta('SUBTRACT', m.barulho(3.4 * esc, 9, .66, 2.4), .5)); b = m.mistura(m.faixa(n, .3, .7), cor(branco), cor('#8a6a50')); b = m.mistura(m.conta('MULTIPLY', m.faixa(w, .028, .0), m.conta('MULTIPLY', m.faixa(t, iris, iris + .30), veias)), b, cor(veia)); b = m.mistura(m.faixa(t, .42, .85, 0, .85), b, cor(veia))
    x = m.mistura(m.faixa(fi, .34, .66), cor(i0), cor(i1)); x = m.mistura(m.faixa(t, iris * .55, iris, 0, .75), x, cor('#080402')); pu = m.conta('SQRT', m.conta('ADD', m.conta('POWER', m.conta('DIVIDE', u, fenda), 2), m.conta('POWER', v, 2))); P_ = math.sin(pupila * math.pi) if fenda == 1 else math.sin(iris * math.pi) * .86; preto = m.faixa(pu, P_ * .86, P_, 1, 0); dentro = m.faixa(t, iris - .006, iris + .006, 1, 0); c = m.mistura(dentro, b, m.mistura(preto, x, cor('#010101'))); return m.liga(m.no('BsdfPrincipled', {'Base Color': c, 'Roughness': .10, 'Coat Weight': 1.0, 'Coat Roughness': .02, 'Subsurface Weight': .05, 'Emission Color': cor(i1), 'Emission Strength': m.conta('MULTIPLY', m.conta('MULTIPLY', dentro, m.conta('SUBTRACT', 1.0, preto)), m.conta('MULTIPLY', m.faixa(fi, .3, .7, .2, 1.0), forca)), 'Normal': m.relevo(m.conta('MULTIPLY', w, 1.0), .15, .01)}).outputs[0])
def arco(R, a0, a1, larg=.10, fundo=.05, y=0.0, sem=1, quebra=.05, m=90, volta=(0, 0, 0)):
    """um pedaço de aro chato, de frente para a câmera, com as pontas quebradas (graus)"""
    q = np.linspace(-1, 1, 12); A0, A1 = math.radians(a0), math.radians(a1); e0, e1 = quebra * lascas(q * 1.3, sem, 5), quebra * lascas(q * 1.3, sem + 4, 5); t = np.linspace(0, 1, m)[None]; a = (A0 + e0)[:, None] * (1 - t) + (A1 - e1)[:, None] * t; r = R + q[:, None] * larg / 2; return poe(placa(np.stack([np.cos(a) * r, y + 0 * a, np.sin(a) * r], 2), fundo, avesso=1.0), (0, 0, 0), volta)
def m_raio(c0, c1, forca=1.0, corpo=.80, fim=.0):
    """luz que se vê através: cheia no meio, sumindo na beirada e na ponta"""
    m = Material('raio'); t = m.atributo('comp'); f = facing(m, .5); op = m.conta('MULTIPLY', m.conta('MULTIPLY', m.conta('POWER', m.conta('SUBTRACT', 1.0, f), 1.5), corpo), m.faixa(t, .25, 1.0, 1.0, fim)); return m.liga(m.no('MixShader', {0: op, 1: m.no('BsdfTransparent').outputs[0], 2: m.no('Emission', {'Color': m.mistura(m.faixa(t, .0, .6), cor(c0), cor(c1)), 'Strength': forca}).outputs[0]}).outputs[0])
def m_pintado(c0, c1, claro, tinta, rug=.9, trama=70):
    """tecido com desenho pintado (atributo 'tinta', de 0 a 1), gasto como o resto do pano"""
    m = Material('pintado'); p = m.no('SeparateXYZ', {'Vector': pos(m)}).outputs; t = m.conta('MULTIPLY', m.conta('SINE', m.conta('MULTIPLY', p[2], trama * 2)), m.conta('SINE', m.conta('MULTIPLY', m.conta('ADD', p[0], m.conta('MULTIPLY', p[1], .7)), trama * 2))); n = m.barulho(5, 8, .66, .5); x = m.mistura(m.faixa(n, .3, .7), cor(c0), cor(c1)); x = m.mistura(m.conta('MULTIPLY', m.faixa(m.atributo('tinta'), .35, .65), m.faixa(m.barulho(9, 8, .75), .30, .44, .35, 1.0)), x, cor(tinta)); x = m.mistura(m.faixa(m.quina(), .505, .56, 0, .6), x, cor(claro)); x = m.mistura(m.faixa(ao(m), .2, .9, .92, 0), x, cor('#020203')); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': rug, 'Sheen Weight': .25, 'Normal': m.relevo(m.conta('ADD', m.conta('MULTIPLY', t, .25), m.barulho(30, 6, .7)), .4, .010)}).outputs[0])
def ate_linha(x, z, P):
    """distância de cada ponto (x, z) a uma linha de pontos (x, z, grossura)"""
    d = np.full(np.shape(x), 9.0)
    for (a, b, g0), (c, e, g1) in zip(P[:-1], P[1:]): k = np.clip(((x - a) * (c - a) + (z - b) * (e - b)) / ((c - a) ** 2 + (e - b) ** 2), 0, 1); d = np.minimum(d, np.hypot(x - a - k * (c - a), z - b - k * (e - b)) - (g0 + (g1 - g0) * k))
    return d
def m_fogo_escuro(c='#8a3cff', forca=1.6): m = Material('fogo_escuro'); f = facing(m, .5); return m.liga(m.no('MixShader', {0: m.conta('POWER', f, 1.6), 1: m.no('BsdfPrincipled', {'Base Color': cor('#010002'), 'Roughness': 1.0, 'Specular IOR Level': 0.0}).outputs[0], 2: m.no('Emission', {'Color': cor(c), 'Strength': forca}).outputs[0]}).outputs[0])
def xis(p, h=.07, r=.014, fora_=.02): p = np.array(p, float); return [tubo_([tuple(p + (-h * l, 0, h)), tuple(p + (0, -fora_ - .006 * l, 0)), tuple(p + (h * l, 0, -h))], [r, r], 7, 6) for l in (-1, 1)]


# ---------------------------------------------------------------- desenho na superfície, prisma com arestas
def m_desenho(imagem, c0, c1, tinta, acende=0.0, luz_='#ffd070', rug=.6, borda=.0, verniz=0.0):
    """superfície com um desenho por cima (a imagem é branca onde há tinta), pelos atributos u e v"""
    m = Material('desenho'); u, v = m.atributo('u'), m.atributo('v'); im = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'desenhos', imagem), check_existing=True); im.colorspace_settings.name = 'Non-Color'; g = m.faixa(m.no('TexImage', {'Vector': m.no('CombineXYZ', {'X': u, 'Y': v}).outputs[0]}, image=im, extension='CLIP', interpolation='Cubic').outputs[0], .15, .6); n = m.barulho(4, 8, .68, .8); x = m.mistura(m.faixa(n, .3, .7), cor(c0), cor(c1)); x = m.mistura(m.faixa(ao(m, .12), .2, .9, .8, 0), x, cor('#0a0604'))
    if borda: b = m.conta('MINIMUM', m.conta('MINIMUM', u, m.conta('SUBTRACT', 1.0, u)), m.conta('MULTIPLY', m.conta('MINIMUM', v, m.conta('SUBTRACT', 1.0, v)), .25)); x = m.mistura(m.faixa(m.conta('ADD', b, m.conta('MULTIPLY', m.conta('SUBTRACT', m.barulho(12, 7, .7), .5), borda)), borda * .9, 0.0), x, cor('#3a2208'))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': m.mistura(g, x, cor(tinta)), 'Roughness': rug, 'Coat Weight': verniz, 'Coat Roughness': .1, 'Emission Color': cor(luz_), 'Emission Strength': m.conta('MULTIPLY', g, acende), 'Normal': m.relevo(m.barulho(26, 7, .7), .35, .010)}).outputs[0])
def prisma(n, r0, r1, z0, z1, z2, torto=(0, 0), gira=0.0, achata=1.0):
    """prisma de n lados: base, ombro e ponta. Devolve (malha, arestas), para acender só os fios"""
    a = np.linspace(0, 2 * np.pi, n, endpoint=False) + gira; A = np.stack([np.cos(a) * r0, np.sin(a) * r0 * achata, 0 * a + z0], 1); B = np.stack([np.cos(a) * r1 + torto[0] * .5, np.sin(a) * r1 * achata + torto[1] * .5, 0 * a + z1], 1); t = np.array([[torto[0], torto[1], z2]]); v = np.concatenate([A, B, t, [[0, 0, z0]]]); f = []
    for i in range(n): k = (i + 1) % n; f += [(i, k, n + k), (i, n + k, n + i), (n + i, n + k, 2 * n), (i, 2 * n + 1, k)]
    E = [(A[i], A[(i + 1) % n]) for i in range(n)] + [(A[i], B[i]) for i in range(n)] + [(B[i], B[(i + 1) % n]) for i in range(n)] + ([(B[i], t[0]) for i in range(n)] if z2 > z1 + .01 else []); return (v.astype(F), np.array(f), {'comp': np.clip((v[:, 2] - z0) / (z2 - z0 + 1e-6), 0, 1).astype(F)}), E
def fios(E, r=.008, m=6): return solta([tubo_([tuple(a), tuple((a + b) / 2), tuple(b)], [r, r], m, 2) for a, b in E])
