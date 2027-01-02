# O que as duas metades da batalha têm em comum (2/1/2027): o espinho com quinas, a pedra clara colada com ouro aceso e a casca negra que só arde na rachadura.
# Os dois conjuntos são espelho um do outro: a mesma ideia em luz (c_vth.py) e em sombra (c_vkr.py). O corte das duas joias é o mesmo.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'reliquias', 'fonte'))
from rbase import *
import bases as B_
PI = np.pi
def linha(P, n):
    """a curva em n pontos iguais, com o rumo e dois lados que não se torcem"""
    C = curva([tuple(q) for q in P], 40); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]); C = np.stack([np.interp(np.linspace(0, d[-1], n), d, C[:, k]) for k in range(3)], 1); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.zeros_like(C); N[0] = np.array((1, 0, 0)) - T[0] * T[0][0]; N[0] /= np.linalg.norm(N[0])
    for i in range(1, n): N[i] = N[i - 1] - T[i] * (N[i - 1] @ T[i]); N[i] /= np.linalg.norm(N[i])
    return C, T, N, np.cross(T, N)
def espinhao(P, raio, quinas=4, n=170, m=12, achata=.64, mole=.16, giro=0.0, lasca=.06, sem=1, torce=0.0):
    """espinho grande talhado em quinas: P = linha do meio; raio(t) = grossura; achata = fundura; mole = quanto a quina é arredondada; lasca = talhos desiguais"""
    C, T, N, B = linha(P, n); t = np.linspace(0, 1, n); a = np.linspace(0, 2 * PI, quinas * m, endpoint=False); s = 2 * PI / quinas; f = math.cos(s / 2) / np.cos((a + s / 2) % s - s / 2); f = f * (1 - mole) + mole * f.mean(); k = np.floor(a / s); R = np.array([raio(x) for x in t])[:, None] * f[None] * (1 - lasca * np.array([[lascas(x * 5.0 + q * 1.37, sem, 3) for q in k] for x in t])); g = a[None] + math.radians(giro) + torce * t[:, None]; V = C[:, None] + N[:, None] * (np.cos(g) * R)[..., None] + B[:, None] * (np.sin(g) * R * achata)[..., None]; v, fa, _ = pano(V, fecha=True); return v, fa, {'comp': np.repeat(t, len(a)).astype(F)}
def sai_da_frente(P, raio, achata, t, n=170):
    """pontos na quina da frente (-y) de um espinhao"""
    C, T, N, B = linha(P, n); i = (np.asarray(t) * (n - 1)).astype(int); s = np.sign(B[i][:, 1:2]); return C[i] - B[i] * s * (np.array([raio(x) for x in np.asarray(t)]) * achata)[:, None]
def raios_de_sol(c, r0, L, graus, larg, grossa, frente=(0, -1, 0), curva_=.0):
    """raios chatos saindo de c, de r0 até r0 + L[k]; graus: 0 = direita, 90 = alto"""
    c = np.array(c, F); return [ponta(tuple(c + np.array((math.cos(a), 0, math.sin(a))) * r0), tuple(c + np.array((math.cos(a), 0, math.sin(a))) * (r0 + l)), w, grossa, (-math.sin(a) * curva_, 0, math.cos(a) * curva_), frente, 18, 16, 1.05, .80) for a, l, w in zip(np.radians(graus), L, larg if np.ndim(larg) else [larg] * len(L))]
CORTE = CubicSpline([-.80, -.62, -.47, -.30, -.16, .02, .17, .33, .50, .66, .82], [.00, .045, -.050, .060, -.035, .055, -.060, .040, -.045, .050, .00])      # o corte que o sol e a lua dividem
def risco_vivo(a, b, sem=1, n=9, treme=.05, ramos=4, r=(.014, .004), leva=lambda p: p):
    """uma trinca em forma de raio, com ramos; leva = como cada ponto é posto na superfície"""
    rs = np.random.RandomState(sem); a, b = np.array(a, F), np.array(b, F); t = np.linspace(0, 1, n); P = a + (b - a) * t[:, None]; d = (b - a) / np.linalg.norm(b - a); l = np.array((-d[1], d[0])) if len(d) == 2 else np.cross(d, (0, 1, 0)); P[1:-1] += l * rs.uniform(-treme, treme, (n - 2, 1)) * np.where(np.arange(n - 2) % 2, 1, -1)[:, None] * np.sign(rs.uniform(-.2, 1, (n - 2, 1))); L = [tubo_([tuple(leva(p)) for p in P], list(np.linspace(r[0], r[1], n)), 7, 2)]
    for k in range(ramos): i = rs.randint(1, n - 2); s = rs.choice((-1, 1)); h = rs.uniform(.10, .24) * np.linalg.norm(b - a) * .55; q = P[i] + d * h * .5 + l * s * h * .55; e = P[i] + d * h + l * s * h * rs.uniform(.6, 1.2); L.append(tubo_([tuple(leva(p)) for p in (P[i], q, e)], [r[0] * .7, r[0] * .5, r[1] * .5], 6, 3))
    return L
def letra(c, x, y, k, sem, r=.010):
    """uma letra que não existe: dois ou três traços. x e y = para onde ela deita"""
    rs = np.random.RandomState(sem); c, x, y = (np.array(q, F) for q in (c, x, y)); G = [((-.5, -1), (-.5, 1)), ((.5, -1), (.5, 1)), ((-.5, 1), (.5, .2)), ((-.5, 0), (.5, 0)), ((-.5, -1), (.5, .1)), ((0, -1), (0, 1)), ((-.6, .6), (.6, .6)), ((.5, -1), (-.3, -.2)), ((-.5, -.5), (.1, -1))]; return [tubo_([tuple(c + (x * a[0] + y * a[1]) * k), tuple(c + (x * (a[0] + b[0]) * .5 + y * (a[1] + b[1]) * .5) * k + (x * .1 * k)), tuple(c + (x * b[0] + y * b[1]) * k)], [r, r], 6, 3) for a, b in (G[i] for i in rs.choice(len(G), 3, replace=False))]


# ---------------------------------------------------------------- a pedra clara e a casca negra
def _trinca(m, esc, larg, onde=(.42, .56), estica=(1, 1, 1), torto=.45):
    """(rachadura, miolo da rachadura): voronoi torto, só em parte da peça"""
    p = m.no('VectorMath', {0: pos(m), 1: estica}, operation='MULTIPLY').outputs[0]; v = m.no('VectorMath', {0: p, 1: m.no('VectorMath', {0: m.no('TexNoise', {'Scale': 2.2 * esc, 'Detail': 6, 'Roughness': .62}).outputs[1], 1: (torto / esc,) * 3}, operation='MULTIPLY').outputs[0]}, operation='ADD').outputs[0]; d = m.no('TexVoronoi', {'Vector': v, 'Scale': esc}, feature='DISTANCE_TO_EDGE').outputs['Distance']; k = m.faixa(m.barulho(.85 * esc, 3, .5), *onde); return m.conta('MULTIPLY', m.faixa(d, larg, larg * .55), k), m.conta('MULTIPLY', m.faixa(d, larg * .48, .0), k)
def m_clara(esc=1.5, larg=.040, forca=1.0, onde=(.42, .56), fio=0.0, c0='#4e4028', c1='#c2ab7c', claro='#ffeec4'):
    """pedra clara talhada, colada com ouro: a luz quente sai das juntas"""
    m = Material('pedra_clara'); j, mi = _trinca(m, esc, larg, onde); n1, n2, n3 = m.barulho(2.0, 9, .70, 1.0), m.barulho(17, 8, .76), m.barulho(6.5, 7, .70, .5); cz = m.no('TexVoronoi', {'Vector': m.no('VectorMath', {0: pos(m), 1: (11, 11, 5)}, operation='MULTIPLY').outputs[0], 'Scale': 1.0}).outputs['Distance']; x = m.mistura(m.faixa(n1, .30, .70), cor(c0), cor(c1)); x = m.mistura(m.conta('MULTIPLY', m.faixa(n3, .52, .72), .45), x, cor('#3c2e18')); x = m.mistura(m.conta('MULTIPLY', m.faixa(m.quina(), .505, .565), .80), x, cor(claro)); x = m.mistura(m.faixa(ao(m, .30), .30, .96, .96, 0), x, cor('#140c04')); ou = m.mistura(m.faixa(n2, .3, .7), cor('#8c5a16'), cor('#ffce6a')); x = m.mistura(j, x, ou)
    if fio: b = m.conta('MULTIPLY', m.faixa(m.atributo('borda'), fio, fio * .86), m.conta('GREATER_THAN', m.atributo('borda'), .0001)); x = m.mistura(b, x, m.mistura(m.faixa(n2, .3, .7), cor('#c07a14'), cor('#ffc658'))); j = m.conta('MAXIMUM', j, b)      # cada placa com a beirada de ouro
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Metallic': j, 'Roughness': m.mistura(j, m.faixa(n2, .3, .7, .50, .86), (.26, .26, .26, 1)), 'Specular IOR Level': .45, 'Emission Color': m.mistura(mi, cor('#ff6a04'), cor('#ffb030')), 'Emission Strength': m.conta('MULTIPLY', mi, forca), 'Normal': m.relevo(m.conta('ADD', m.conta('ADD', m.conta('MULTIPLY', n2, .45), m.conta('MULTIPLY', cz, .55)), m.conta('MULTIPLY', j, .55)), .55, .020)}).outputs[0])
def m_ouro_sol(): return m_ouro('#7a460c', '#f0a82c', '#ffe08a', zinabre=.06, rug=(.16, .34))
def m_fio_ouro(): return m_ouro('#9c5c10', '#f4ae34', '#ffc44c', zinabre=.0, rug=(.18, .32))      # para friso fino, que é todo quina
def m_ambar(f=1.0, c0='#7c2c02', c1='#ff8a0c', c2='#ffc040'):
    """pedra de sol: fundo cor de mel, aceso no meio e mais escuro na beirada"""
    m = Material('ambar'); k = facing(m, .42); n = m.barulho(5.0, 7, .62, 1.6); x = m.mistura(m.faixa(k, .0, .42), cor(c2), m.mistura(m.faixa(n, .35, .65), cor(c1), cor('#d85400'))); return m.liga(m.no('BsdfPrincipled', {'Base Color': cor(c0), 'Roughness': .08, 'Coat Weight': 1.0, 'Coat Roughness': .03, 'Emission Color': x, 'Emission Strength': m.conta('MULTIPLY', m.faixa(k, .0, .80, 1.0, .30), f)}).outputs[0])
def m_lasca_negra(esc=1.5, larg=.036, forca=1.7, onde=(.44, .58), eixo=2, c0='#010101', c1='#110d12', claro='#a79aa6', rug=(.26, .62)):
    """casca negra em lascas: fibra ao comprido, quina cinza, e o vermelho só dentro da rachadura"""
    s = [9.0, 9.0, 9.0]; s[eixo] = 1.1; e = [1.0, 1.0, 1.0]; e[eixo] = .52; m = Material('casca_negra'); j, mi = _trinca(m, esc, larg, onde, tuple(e), .55); p = m.no('VectorMath', {0: pos(m), 1: tuple(s)}, operation='MULTIPLY').outputs[0]; f1, f2 = m.barulho(1.2, 9, .74, .9, p), m.barulho(3.4, 7, .72, .6, p); n = m.barulho(1.6, 8, .66, .9); x = m.mistura(m.faixa(f1, .34, .68), cor(c0), cor(c1)); x = m.mistura(m.conta('MULTIPLY', m.faixa(f2, .60, .76), .40), x, cor('#2c242c')); x = m.mistura(m.conta('MULTIPLY', m.faixa(m.quina(), .525, .590), m.faixa(n, .32, .62, .30, .95)), x, cor(claro)); x = m.mistura(m.faixa(ao(m, .20), .22, .90, .92, 0), x, cor('#000000')); x = m.mistura(j, x, cor('#0a0101'))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(f2, .3, .7, *rug), 'Specular IOR Level': .55, 'Emission Color': m.mistura(mi, cor('#c00c04'), cor('#ff5a20')), 'Emission Strength': m.conta('MULTIPLY', m.conta('ADD', m.conta('MULTIPLY', j, .20), mi), forca), 'Normal': m.relevo(m.conta('SUBTRACT', m.conta('ADD', f1, m.conta('MULTIPLY', f2, .5)), m.conta('MULTIPLY', j, 1.1)), .85, .030)}).outputs[0])
def m_ponta_negra(claro='#c4b4b2'): return m_espinho('#010101', '#0c090c', claro, (.18, .42))
def luz_do_dia(k=.84): vitrine((0, 0, 0), 1.1, k, c_chave='#ffe6bc', c_borda='#d4def4', c_borda2='#ffb030', mundo='#1e1a16', f_mundo=.42)
def luz_da_noite(k=1.10): vitrine((0, 0, 0), 1.1, k, c_chave='#eef0ff', c_borda='#cdd4ec', c_borda2='#ff4a2c', mundo='#16151c', f_mundo=.55)
