# Os bichos do céu do Reino Quebrado Online (25/12/2026): só enfeite, passam voando no alto, brigam entre si e rugem. Criados para o jogo.
# Asas abertas na horizontal e longe do corpo (o jogo bate as asas por região), pernas recolhidas, cauda reta para trás.
#   $PY ceu.py dragao|grifo|aguia|gargula --saida=/tmp/x.png [--lado=-30 --cima=20 --w=900 --h=600 --am=10]     a foto
#   $PY ceu.py dragao --glb=/tmp/dragao.glb --altura=2.2 --tri=6000 --textura=512 --relevo=0                    o modelo leve
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI, os.path.join(AQUI, '..', '..', 'equipamentos', 'fonte'), os.path.join(AQUI, '..', '..', 'reliquias', 'fonte')]
from rbase import *
fino = float(arg('passo', '0.016')); PI = math.pi; QUEM = sys.argv[1]; LEVE = str(arg('glb', '')).endswith('.glb')
limpa()


# ---------------------------------------------------------------- materiais
def m_escama(c0, c1, claro, ventre, veio='#ff6a18', forca=3.0, esc=9.0, estica=(1.0, .55, 1.0)):
    """couro de escamas: escuro no fundo, claro na quina, ventre de outra cor ('ventre'), brasa entre as escamas onde há 'brasa'"""
    m = Material('escama'); v = m.no('Mapping', {'Vector': pos(m), 'Scale': estica}).outputs[0]; vo = m.no('TexVoronoi', {'Vector': v, 'Scale': esc, 'Randomness': .62}, feature='DISTANCE_TO_EDGE').outputs['Distance']; vc = m.no('TexVoronoi', {'Vector': v, 'Scale': esc, 'Randomness': .62}, feature='F1'); n1, n2 = m.barulho(3.0, 8, .66, .5), m.barulho(26, 7, .7); q = m.quina()
    x = m.mistura(m.faixa(n1, .30, .70), cor(c0), cor(c1)); x = m.mistura(m.faixa(m.conta('ADD', vc.outputs['Distance'], m.conta('MULTIPLY', n2, .3)), .30, .75, .55, 0), x, cor(claro)); vt = m.atributo('ventre'); x = m.mistura(m.faixa(vt, .25, .75), x, m.mistura(m.faixa(n1, .3, .7), cor(ventre), cor(claro))); x = m.mistura(m.conta('MULTIPLY', m.faixa(q, .508, .575), .7), x, cor(claro)); fu = m.faixa(vo, .0, .10, .88, 0); x = m.mistura(m.conta('MULTIPLY', fu, m.faixa(vt, .2, .8, 1.0, .35)), x, cor('#050304')); x = m.mistura(m.faixa(ao(m), .2, .92, .92, 0), x, cor('#040203'))
    b = m.atributo('brasa'); p = m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(n2, .3, .7, .34, .58), 'Normal': m.relevo(m.conta('ADD', m.faixa(vo, 0, .16), m.conta('MULTIPLY', n2, .15)), .7, .022)}); e = m.no('Emission', {'Color': m.mistura(m.faixa(b, .2, 1.0), cor(veio), cor('#ffc060')), 'Strength': m.conta('MULTIPLY', m.conta('MULTIPLY', m.conta('POWER', b, 1.4), m.faixa(vo, .0, .20, 1.0, .10)), forca)}); return m.liga(m.no('AddShader', {0: p.outputs[0], 1: e.outputs[0]}).outputs[0])
def m_couro_asa(c0, c1, c2, veia, esc=1.0):
    """membrana de asa: escura perto dos ossos ('perto' = 1), clara no meio do vão, com veias"""
    m = Material('membrana'); n1, n2 = m.barulho(2.2 * esc, 8, .66, .8), m.barulho(20 * esc, 6, .7); d = m.atributo('perto'); x = m.mistura(m.faixa(m.conta('ADD', n1, m.conta('MULTIPLY', d, -.30)), .10, .62), cor(c0), cor(c1)); x = m.mistura(m.faixa(m.atributo('comp'), .62, 1.0, 0, .75), x, cor(c2)); v = m.no('TexVoronoi', {'Vector': m.no('VectorMath', {0: pos(m), 1: m.no('VectorMath', {0: m.no('TexNoise', {'Scale': 2.2 * esc, 'Detail': 4}).outputs[1], 1: (.5 / esc,) * 3}, operation='MULTIPLY').outputs[0]}, operation='ADD').outputs[0], 'Scale': 3.4 * esc}, feature='DISTANCE_TO_EDGE').outputs['Distance']; x = m.mistura(m.faixa(v, .0, .035, .70, 0), x, cor(veia)); x = m.mistura(m.conta('MULTIPLY', n2, .25), x, cor(c0)); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': .62, 'Sheen Weight': .1, 'Normal': m.relevo(m.conta('ADD', m.faixa(v, 0, .06), m.conta('MULTIPLY', n2, .3)), .5, .015)}).outputs[0])


# ---------------------------------------------------------------- peças
def dois(f): return [f(l) for l in (-1, 1)]
def lado_(m, l): return m if l > 0 else espelho(m)
def perto_dos_raios(T): return (np.abs(2 * T - 1) ** 3).astype(F)
def vela(P0, A, B, funda=.22, cai=.10, n=14, m=16):
    """vão da asa entre dois dedos que saem de P0: A e B = pontas dos dedos; a beirada de trás é recortada para dentro"""
    P0, A, B = (np.array(q, F) for q in (P0, A, B)); t = np.linspace(0, 1, m); s = np.linspace(0, 1, n)[:, None]; fim = 1 - funda * np.sin(PI * t) ** .85; R = A + (B - A) * t[:, None]; P = P0 + (R - P0) * (s * fim)[..., None]; P[..., 2] -= cai * np.sin(PI * t)[None] * s ** 1.3; T = np.broadcast_to(t, (n, m)); v, f, at = pano(P, np.broadcast_to(s, (n, m))); at['perto'] = np.maximum(perto_dos_raios(T), 1 - s * np.ones(m)).ravel().astype(F); return v, f, at
def vela_de_dentro(braco, A, raiz_, funda=.24, cai=.12, n=14, m=18):
    """vão entre o braço da asa (linha de pontos do punho ao ombro) e a beirada de trás, do dedo A até o corpo"""
    c = curva(braco, 10); c = np.stack([np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(c)), c[:, k]) for k in range(3)], 1); t = np.linspace(0, 1, m); b = np.array(A, F) + (np.array(raiz_, F) - np.array(A, F)) * t[:, None]; s = np.linspace(0, 1, n)[:, None]; fim = 1 - funda * np.sin(PI * t) ** .85; P = c + (b - c) * (s * fim)[..., None]; P[..., 2] -= cai * np.sin(PI * t)[None] * np.sin(PI * .5 * s) ** 1.2; v, f, at = pano(P, np.broadcast_to(s, (n, m))); T = np.broadcast_to(t, (n, m)); at['perto'] = np.maximum(perto_dos_raios(T), 1 - s * np.ones(m)).ravel().astype(F); return v, f, at
def couro(L): return junta([(v, f, {k: at[k] for k in ('comp', 'perto')}) for v, f, at in L])


def dragao():
    V = Volume((-.52, -2.30, -.66), (.52, 1.36, .92), fino); V.tubo([(0, -.62, .10), (0, -.25, .05), (0, .20, .04), (0, .66, .09)], [.26, .35, .29, .20], .06); V.bola((0, -.34, -.10), (.27, .44, .27), .12); V.bola((0, .52, .06), (.23, .30, .21), .10); V.tubo([(0, -.60, .12), (0, -.98, .30), (0, -1.30, .46), (0, -1.58, .46)], [.235, .175, .140, .125], .06)
    V.bola((0, -1.66, .47), (.160, .22, .130), .06); V.cone((0, -1.72, .455), (0, -2.12, .380), .112, .060, .05); V.bola((0, -2.10, .400), (.072, .075, .050), .04); V.cone((0, -1.64, .335), (0, -1.98, .165), .078, .040, .03); V.bola((0, -1.99, .165), (.046, .060, .032), .03); V.cone((0, -1.70, .372), (0, -2.24, .262), .050, .075, .02, True)
    for l in (-1, 1): V.tubo([(.060 * l, -1.95, .475), (.115 * l, -1.80, .555), (.135 * l, -1.60, .600), (.130 * l, -1.46, .590)], [.016, .036, .040, .024], .03, 10); V.bola((.124 * l, -1.785, .497), (.052, .062, .034), .02, True); V.bola((.040 * l, -2.115, .440), (.024, .034, .018), .02); V.bola((.115 * l, -1.60, .350), (.070, .13, .075), .05); V.bola((.27 * l, -.28, .20), (.15, .24, .15), .08)      # sobrancelha, olho, narina, mandíbula, ombro da asa
    for l in (-1, 1):      # pernas: as da frente dobradas debaixo do peito, as de trás estendidas para trás
        V.tubo([(.24 * l, -.40, -.10), (.33 * l, -.22, -.30), (.27 * l, -.48, -.42)], [.115, .080, .055], .05, 8); V.bola((.27 * l, -.54, -.44), (.062, .085, .045), .03); V.bola((.21 * l, .50, -.06), (.13, .27, .18), .06); V.tubo([(.23 * l, .62, -.16), (.25 * l, .92, -.27), (.22 * l, 1.16, -.20)], [.110, .066, .046], .05, 8); V.bola((.22 * l, 1.22, -.20), (.055, .085, .040), .03)
    X, Y, Z = eixos_(V); V.D += .008 * V.ruido(.14, 4, 3); eixo_z = np.interp(Y, [-1.6, -1.3, -.98, -.60, -.25, .2, .66], [.44, .46, .30, .12, .05, .04, .09]); ve = np.clip((eixo_z - .06 - Z) / .12, 0, 1) * np.clip((.26 - np.abs(X)) / .10, 0, 1) * np.clip((Y + 1.62) / .10, 0, 1); br = np.clip((eixo_z - .02 - Z) / .08, 0, 1) * np.clip(1 - np.abs(X) / .13, 0, 1) * np.clip(1 - np.abs(Y + 1.18) / .42, 0, 1); V.D += (.010 * np.cos(Y * 44) * np.clip(ve, 0, 1)).astype(F); pele = m_escama('#0b0809', '#30141a', '#7a3a32', '#5a2e1e', esc=14.0); objeto('corpo_', V.malha({'ventre': ve.astype(F), 'brasa': br.astype(F)}), pele)
    v, f, at = tubo_([(0, .52, .09), (0, 1.10, .04), (0, 1.75, .06), (0, 2.45, .03), (0, 3.10, .05)], [.205, .150, .098, .056, .022], 22, 14); at = {'ventre': np.clip((-(v[:, 2] - .05) / .05), 0, 1).astype(F), 'brasa': np.zeros(len(v), F)}; objeto('cauda_', (v, f, at), pele)
    osso = m_osso('#120b0a', '#b89a74'); L = []
    for l in (-1, 1): L += [espinho((.095 * l, -1.52, .565), (.30 * l, -.98, .90), .062, (.07 * l, .05, .10), 12, 10), espinho((.140 * l, -1.50, .470), (.36 * l, -1.14, .56), .040, (.05 * l, 0, .06), 10, 8), espinho((.125 * l, -1.52, .340), (.29 * l, -1.24, .30), .032, (.05 * l, 0, 0), 9, 7)] + [espinho((.050 * l * (1 - .4 * q), -1.86 - .24 * q, .372 - .022 * q), (.052 * l * (1 - .4 * q), -1.88 - .24 * q, .300 - .020 * q), .016 - .004 * (k % 2), (0, 0, 0), 7, 4) for k, q in enumerate((0, .3, .6, .95))] + [espinho((.052 * l * (1 - .3 * q), -1.78 - .20 * q, .305 - .095 * q), (.050 * l * (1 - .3 * q), -1.80 - .20 * q, .370 - .090 * q), .014, (0, 0, 0), 7, 4) for q in (0, .5, 1.0)]
    for l in (-1, 1): L += [espinho((.27 * l + dx * l, -.60, -.45), (.27 * l + dx * 2.1 * l, -.74, -.50), .020, (0, 0, .03), 8, 6) for dx in (-.040, 0, .040)] + [espinho((.22 * l + dx * l, 1.28, -.20), (.22 * l + dx * 2.1 * l, 1.44, -.25), .022, (0, 0, .03), 8, 6) for dx in (-.040, 0, .040)]
    cy = [-1.42, -1.24, -1.06, -.88, -.70, -.50, -.28, -.05, .18, .42, .68, .95, 1.24, 1.54, 1.86, 2.18, 2.50]; topo = lambda y: np.interp(y, [-1.58, -1.30, -.98, -.62, -.25, .20, .66, 1.10, 1.75, 2.45, 3.1], [.585, .60, .475, .37, .40, .33, .29, .19, .158, .086, .07]); L += [ponta((0, y, topo(y) - .03), (0, y + h * 1.1, topo(y) + h), h * .62, .024, (0, 0, .02), (1, 0, 0), 7, 8, 1.1, .8) for y in cy for h in (.075 + .085 * math.exp(-((y - .0) / .9) ** 2),)]; objeto('ossos_', solta([(a[0], a[1], a[2]) for a in L]), osso)
    objeto('leme', solta([ponta((0, 2.92, .05), (0, 3.62, .05), .17, .030, (0, 0, 0), (0, 0, 1), 12, 8, 1.1, .75)] + [ponta((0, 3.00, .05), (.26 * l, 3.20, .05), .085, .024, (0, .04, 0), (0, 0, 1), 8, 8, 1.1, .8) for l in (-1, 1)]), osso)
    S0, EL, PU = (.24, -.26, .24), (.98, .02, .50), (1.70, -.60, .46); D_ = [(3.45, -.18, .36), (3.15, .86, .20), (2.35, 1.46, .12), (1.42, 1.40, .10)]; RZ = (.17, .74, .16); BR, VE = [], []
    BR += [tubo_([S0, (.60, -.18, .40), EL], [.120, .088, .078], 11, 8), tubo_([EL, (1.34, -.33, .50), PU], [.078, .066, .062], 11, 8)] + [tubo_([PU, tuple((np.array(PU) * .5 + np.array(d) * .5) + (0, -.05, .05)), d], [.050, .030, .008], 8, 7) for d in D_]; GA = [espinho(PU, (PU[0] + .14, PU[1] - .28, PU[2] + .02), .044, (.06, 0, .03), 9, 7), espinho(PU, (PU[0] - .06, PU[1] - .22, PU[2] + .10), .030, (0, 0, .03), 8, 6), espinho(EL, (EL[0] + .02, EL[1] + .22, EL[2] + .10), .036, (0, 0, .03), 8, 6)]
    VE += [vela(PU, D_[k], D_[k + 1]) for k in range(3)] + [vela_de_dentro([PU, (1.34, -.33, .50), EL, (.60, -.18, .40), S0], D_[3], RZ)]; asa = m_couro_asa('#0e0406', '#4e0e12', '#a03818', '#160305')
    for l in (-1, 1): objeto('braco_', solta([lado_(b, l) for b in BR]), pele); objeto('garra_', solta([lado_(b, l) for b in GA]), osso); objeto('membrana_', lado_(couro(VE), l), asa)
    olho_ = m_luz('#ffb020', 5.0); [bola_de_luz((.112 * l, -1.795, .497), (.030, .046, .020), olho_, (0, -12 * l, 0)) for l in (-1, 1)]; bola_de_luz((0, -1.70, .335), (.050, .13, .036), m_luz('#ff7018', 4.0), (18, 0, 0))


{'dragao': dragao}[QUEM]()
if not LEVE: vitrine((0, .4, .1), 3.0, 1.05, c_borda='#c8d8ff', c_borda2='#ff9a70', mundo='#3a4258', f_mundo=.9)
fotografa(arg('saida', '/tmp/ceu.png'), int(arg('w', '900')), int(arg('h', '620')), (0, .6, .15), float(arg('vista', '4.6')), int(arg('am', '10')), float(arg('lado', '-32')), float(arg('cima', '26')), .35, 'AgX')
