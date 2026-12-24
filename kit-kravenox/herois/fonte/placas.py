# Chapas de armadura: cada uma nasce de uma grade de pontos e vira uma casca com beirada marcada. O atributo
# "borda" guarda a distância até a beirada: é por ele que o material pinta o fio de prata ou de ouro.
from materiais import *
from lyra import fora


def placa(P, grossa=.045, volta=False, avesso=.35):
    """P = grade (linhas, colunas, 3). volta = as colunas dão a volta (cano). O lado de fora é o curvado para fora"""
    P = np.asarray(P, F); a, b = P.shape[:2]; ext = np.concatenate([P[:, -2:-1], P, P[:, 1:2]], 1) if volta else P; du, dv = np.gradient(P, axis=0), (np.gradient(ext, axis=1)[:, 1:-1] if volta else np.gradient(P, axis=1)); n = np.cross(du, dv); n /= np.linalg.norm(n, axis=2, keepdims=True) + 1e-9; meio = P.mean(1, keepdims=True) if volta else P.reshape(-1, 3).mean(0); n *= np.sign(np.einsum('ijk,ijk->', n, P - meio))
    su = np.concatenate([np.zeros((1, b), F), np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=2), 0)]); d = np.minimum(su, su[-1:] - su)
    if not volta: sv = np.concatenate([np.zeros((a, 1), F), np.cumsum(np.linalg.norm(np.diff(P, axis=1), axis=2), 1)], 1); d = np.minimum(d, np.minimum(sv, sv[:, -1:] - sv))
    q = grossa * (.45 + .55 * (1 - np.exp(-d / (grossa * .8)))); cima, baixo = P + n * q[..., None], P - n * (grossa * avesso)
    if volta: G = np.concatenate([(cima[:1] + baixo[:1]) / 2, cima, baixo[::-1], (cima[:1] + baixo[:1]) / 2]); bd = np.concatenate([d[:1] * 0, d, d * 0 + 9, d[:1] * 0]); v, f, at = pano(G, fecha=True)
    else: G = np.concatenate([cima, baixo[:, ::-1]], 1); m = (cima + baixo) / 2; pt = lambda i: np.concatenate([m[i], m[i][::-1]])[None]; G = np.concatenate([pt(0), G, pt(-1)]); bd = np.concatenate([d, d * 0 + 9], 1); bd = np.concatenate([bd[:1] * 0, bd, bd[-1:] * 0]); v, f, at = pano(G, fecha=True)
    return v, fora(v, f), {'borda': bd.ravel().astype(F)}


def casca(c, R, u0, u1, v0=-75, v1=75, bico=0.0, lado=1, abre=0.0, n=34, m=54, grossa=.045, gira_=0.0):
    """concha de ombro, cotovelo ou joelho: u = do alto (0) para fora (90), v = da frente (-) para trás (+). bico = graus a mais no meio"""
    v = np.radians(np.linspace(v0, v1, m)); t = np.linspace(0, 1, n)[:, None]; meio = np.clip(1 - np.abs(np.linspace(-1, 1, m)), 0, 1) ** .9; u = np.radians(u0 + (u1 + bico * meio - u0) * t) + math.radians(gira_); k = 1 + abre * t ** 2; P = np.stack([np.sin(u) * np.cos(v) * R[0] * k * lado, np.sin(v) * R[1] * k * np.ones_like(u), np.cos(u) * np.cos(v) * R[2] * k], 2) + np.array(c, F); return placa(P, grossa)


def cano(a, b, ra, rb, frente=(0, -1, 0), topo=0.0, pe=0.0, meio=0.0, achata=1.0, n=40, m=64, grossa=.04):
    """chapa em volta de um braço ou de uma perna, de a até b. topo e pe = quanto a beirada avança em bico na frente"""
    a, b, fr = np.array(a, F), np.array(b, F), np.array(frente, F); e = b - a; L = np.linalg.norm(e); e /= L; w1 = fr - e * (fr @ e); w1 /= np.linalg.norm(w1); w2 = np.cross(e, w1); g = np.linspace(0, 2 * np.pi, m, endpoint=False); lob = np.clip(np.cos(g), 0, 1) ** 3; t = np.linspace(0, 1, n)[:, None]; z = -pe * lob * (1 - t) + (L + topo * lob) * t; r = ra + (rb - ra) * t ** 1.4 + meio * np.sin(np.pi * t); P = a + e * z[..., None] + (np.cos(g)[None, :, None] * w1 + np.sin(g)[None, :, None] * w2 * achata) * r[..., None]; return placa(P, grossa, volta=True)


def lamina(g, z0, z1, raio, larg=22, bico=.40, abre=.16, grossa=.04, n=44, m=30, centro=(0, .03)):
    """placa que pende do cinto. g = direção em graus (-90 é a frente), raio(z) = (rx, ry)"""
    q = np.linspace(-1, 1, m); t = np.linspace(0, 1, n)[:, None]; z = z0 - (z0 - z1) * t * (1 - bico * np.abs(q) ** 1.25); a = np.radians(g + larg * q * (1 - .22 * t)); rx, ry = raio(z); k = abre * t ** 1.3 + .02 * (1 - q ** 2); P = np.stack([centro[0] + np.cos(a) * (rx + k), centro[1] + np.sin(a) * (ry + k), z * np.ones_like(a)], 2); return placa(P, grossa)


def m_metal(c0, c1, claro, fio, f_fio=.034, polido=.30, metal=.85, sulco='#05040a', acende=None):
    """metal escuro com beirada de outro metal e um filete gravado logo depois. acende = (cor, força) na gravação"""
    m = Material('metal'); d = m.atributo('borda'); n = m.barulho(5, 7, .62, .4); x = m.mistura(m.faixa(n, .3, .72), cor(c0), cor(c1)); x = m.mistura(m.faixa(m.quina(), .50, .56, 0, .55), x, cor(claro)); fil = m.conta('MULTIPLY', m.faixa(d, f_fio + .026, f_fio + .034), m.faixa(d, f_fio + .050, f_fio + .042)); x = m.mistura(m.conta('MULTIPLY', fil, .85), x, cor(sulco) if not acende else cor(acende[0])); fi = m.faixa(d, f_fio + .004, f_fio - .004); x = m.mistura(fi, x, m.mistura(m.faixa(m.barulho(14, 5, .6), .3, .7), cor(fio), cor('#ffffff'))) if False else m.mistura(fi, x, cor(fio))
    ent = {'Base Color': x, 'Metallic': metal, 'Roughness': m.faixa(m.barulho(22, 6, .6), .3, .7, polido, polido + .16), 'Coat Weight': .35, 'Coat Roughness': .12, 'Normal': m.relevo(m.conta('SUBTRACT', m.conta('MULTIPLY', m.barulho(30, 6, .6), .12), m.conta('MULTIPLY', fil, .8)), .35, .015)}
    if acende: ent.update({'Emission Color': cor(acende[0]), 'Emission Strength': m.conta('MULTIPLY', fil, acende[1])})
    return m.liga(m.no('BsdfPrincipled', ent).outputs[0])
