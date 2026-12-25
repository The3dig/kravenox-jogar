# Conjunto Sepulcral do Rei (Rei das Catacumbas): osso velho, ouro gasto, o verde da lanterna do coveiro
from bases import *

VERDE = '#3cff9a'
def coroa_sepulcral():
    caveira(mat=m_osso_velho('#382b16', '#a08d62', '#f0e4c2', aceso=(VERDE, 7.0), esc=1.25))
    def anel(g): x, y = math.sin(g) * .675, .13 - math.cos(g) * .845; z = .70 + .12 * (1 - math.cos(g)) / 2; o = np.array((math.sin(g) / .675, -math.cos(g) / .845, .25)); return (x, y, z), o / np.linalg.norm(o)
    objeto('coroa', solta(coroa_velha(anel, .66)), m_ouro()); b = anel(0); c = np.array(b[0]) + np.array(b[1]) * .075 + np.array((0, 0, .12)); objeto('pedra', poe(gema(.115, .5, 8), c, (80, 0, 0)), m_pedra('#010e08', '#07704a', .45), False); objeto('engaste', solta([poe(aro((0, 0, 0), .118, .024), c, (80, 0, 0))] + [poe(gema(.022, 1, 6), c + np.array((math.cos(a) * .15, -.01, math.sin(a) * .15))) for a in np.linspace(0, 2 * np.pi, 8, endpoint=False)]), m_ouro())
    for l in (-1, 1): luz('POINT', (.24 * l, -.56, .06), (0, 0, 0), .07, VERDE, .03)
    vitrine((0, 0, .1), 1.05, 1.0, c_borda2='#7fd8ac'); foto(arg('saida'), (0, 0, .17), 3.08, -27, 6)


def anel_sepulcral():
    """duas mãos de osso seguram a pedra do rei sem nome"""
    ouro, osso = m_ouro(zinabre=.35), m_osso_velho('#2a1f0f', '#8a7850', '#e2d2a4', esc=3.6); A, w = aro_do_anel(ouro); L = [A]
    for s in (-1, 1): L.append(tubo_([(math.cos(a) * .66, s * w(a) * .97, math.sin(a) * .66) for a in np.linspace(0, 2 * np.pi, 80)], [.026, .026], 8, 1))
    for k in range(30): a = 2 * np.pi * (k + .5) / 30; q = max(.35, w(a) / .24); L.append(tubo_([(math.cos(a + d) * .69, y * w(a), math.sin(a + d) * .69) for d, y in ((-.05, -.72), (.03, -.36), (-.01, 0), (.03, .36), (-.05, .72))], [.012 * q, .020 * q, .012 * q], 7, 4))      # vértebras em relevo, em volta
    objeto('aro', solta(L), ouro); H = []; topo = .98
    for l in (-1, 1):
        for k, y in enumerate((-.21, -.07, .07, .21)): b = (l * .53, y * .8, .52); H += dedo_de_osso([b, (l * .50, y * 1.10, .72), (l * .42, y * 1.22, .90 + .02 * (k in (1, 2))), (l * (.27 - .02 * (k in (1, 2))), y * 1.05, topo + .075)], .050)
        H += [poe(aro_osso(.34, .075), (l * (.60 + .03 * s), s * .055, .22), (4 * s, -14 * l, 0)) for s in (-1, 1)]; H += [poe(gema(.062, 1.1, 8, .6), (l * (.545 + .02 * q), y, .50 + .02 * q), (0, 40 * l, 0)) for q, y in enumerate((-.10, 0, .10))]
    objeto('maos', solta(H, .6), osso); objeto('pedra', poe(gema(.335, .52, 10, .50), (0, 0, topo - .03), (0, 0, 9), 1.0), m_pedra('#010a06', '#07704a', .55), False); objeto('engaste', solta([aro((0, 0, topo - .05), .325, .036), aro((0, 0, topo - .14), .28, .05)] + [ponta((math.cos(a) * .33, math.sin(a) * .33, topo - .06), (math.cos(a) * .30, math.sin(a) * .30, topo + .10), .035, .018, (0, 0, 0), (math.cos(a), math.sin(a), 0), 10, 12) for a in np.linspace(0, 2 * np.pi, 12, endpoint=False)]), ouro)
    luz('POINT', (0, -.05, topo + .02), (0, 0, 0), 1.2, VERDE, .1); vitrine((0, 0, .2), .85, 1.0, c_borda2='#7fd8ac'); foto(arg('saida'), (0, 0, .23), 2.15, -34, 30)


def relicario_sepulcral():
    ouro = m_ouro('#6a4616', '#cb9a48', '#fff0c0', zinabre=.40); perfil = [(0, .66), (.20, .66), (.40, .34), (.25, -.72), (0, -.72)]; poly = np.array(perfil + [(-x, z) for x, z in perfil[::-1][1:-1]], F)
    def dist(X, Z, P=poly):
        d = np.full(X.shape, 1e9, F); den = np.ones(X.shape, F); n = len(P)
        for i in range(n): a, b = P[i], P[(i + 1) % n]; e = b - a; w = (X - a[0], Z - a[1]); t = np.clip((w[0] * e[0] + w[1] * e[1]) / (e @ e), 0, 1); q = (w[0] - e[0] * t, w[1] - e[1] * t); d = np.minimum(d, q[0] ** 2 + q[1] ** 2); c1, c2, c3 = Z >= a[1], Z < b[1], e[0] * w[1] > e[1] * w[0]; den = np.where((c1 & c2 & c3) | (~c1 & ~c2 & ~c3), -den, den)
        return np.sqrt(d) * den
    V = Volume((-.62, -.36, -.96), (.62, .36, .92), .0072); X, Y, Z = np.meshgrid(*V.eixos, indexing='ij'); D = dist(X, Z); cx = lambda d, y0, y1, r=.02: np.maximum(np.maximum(d, y0 - Y), Y - y1); V.D = cx(D, -.15, .16); V.D = np.minimum(V.D, cx(np.abs(D + .035) - .032, -.215, 0)); V.D = np.minimum(V.D, cx(np.abs(D + .100) - .010, -.185, 0)); V.D = np.minimum(V.D, cx(D - .045, .06, .17))      # corpo, moldura alta, friso e o fundo largo
    arc = np.maximum(np.abs(X) - .165, np.where(Z > .22, np.sqrt((np.abs(X) + .165) ** 2 + (Z - .22) ** 2) - .33, np.maximum(-.50 - Z, Z - .23))); V.D = np.maximum(V.D, -np.maximum(arc, Y - .10)); V.D = np.minimum(V.D, np.maximum(np.abs(arc) - .026, np.maximum(-.235 - Y, Y)))      # a janela de arco e a borda dela
    V.D = ndimage.gaussian_filter(V.D, .8); objeto('caixao', V.malha(), ouro); R = []
    for z in (-.22,): R.append(tubo_([(-.17, -.20, z), (.17, -.20, z)], [.014, .014], 8, 4))
    R.append(tubo_([(0, -.205, -.49), (0, -.205, -.22)], [.014, .014], 8, 4))
    for x, z in perfil[1:4]: R += [poe(gema(.045, .9, 8), (x * l * .985, -.225, z * .97), (90, 0, 0)) for l in (-1, 1)]
    R += [q for l in (-1, 1) for q in (ponta((.40 * l, -.02, .33), (.455 * l, -.02, .74), .060, .060), poe(gema(.040, 1, 8), (.455 * l, -.02, .73)), ponta((.215 * l, -.02, .64), (.235 * l, -.02, .92), .050, .050), poe(gema(.033, 1, 8), (.235 * l, -.02, .915)))]; R += [poe(gema(.05, .9, 8), (0, -.225, .625), (90, 0, 0)), aro((0, 0, .76), .085, .026, 'y'), ponta((0, 0, -.74), (0, 0, -.93), .05, .05)]; objeto('grades', solta(R), ouro)
    caveira((0, .02, .10), (4, 0, -9), .185, m_osso_velho('#4a3a20', '#b8a67a', '#fff4d8', aceso=(VERDE, 6.0), esc=4.0), .014); objeto('ossos', solta([poe(aro_osso(.36, .034), (-.10, .0, -.50), (10, 22, 0)), poe(aro_osso(.34, .030), (.11, -.02, -.50), (8, -24, 0))]), m_osso_velho()); objeto('fundo', poe(placa(np.array([[(x, .11, z) for x in np.linspace(-.2, .2, 8)] for z in np.linspace(-.6, .6, 12)]), .01), (0, 0, 0)), m_breu())
    corr = m_ouro('#3a2810', '#8a6430', zinabre=.3); objeto('corrente', solta([corrente([(.06 * l, 0, .84), (.24 * l, .03, 1.02), (.44 * l, .02, 1.20), (.62 * l, 0, 1.42)], .17, .115, .021, 10, 3 + l) for l in (-1, 1)]), corr); objeto('gota', poe(gema(.10, 1.0, 8, .3), (0, 0, -1.02), (0, 0, 0)), m_pedra('#010e08', '#07704a', .6), False); objeto('elinho', aro((0, 0, -.95), .035, .012, 'y'), ouro)
    luz('POINT', (0, -.05, .32), (0, 0, 0), 1.6, VERDE, .04); luz('POINT', (0, -.06, -.36), (0, 0, 0), 1.2, VERDE, .04); vitrine((0, 0, .1), .95, 1.0, c_borda2='#7fd8ac'); foto(arg('saida'), (0, 0, .16), 2.60, -22, 6)


def couraca_sepulcral():
    """ferro negro com a caixa torácica do rei por cima, a caveira no esterno e pontas de coroa nos ombros"""
    fe, ouro, osso = m_ferro('#25272b', '#54575d', '#dfe2e6', fio='#c08a3c', f_fio=.040), m_ouro(zinabre=.40), m_osso_velho('#21180b', '#6f6040', '#cdbb8c', aceso=(VERDE, 6.0), esc=3.4); objeto('forro', forro(), m_breu()); objeto('chapa', solta([peito(), costas()], 0), fe); O = []
    for l in (-1, 1):
        for k in range(4): z0, fim = .17 - k * .185, 1.36 - .12 * max(0, k - 1); O.append(no_peito([(l * .085, z0), (l * .26, z0 + .070), (l * .60, z0 + .045), (l * .95, z0 - .070), (l * fim, z0 - .215)], [.066, .060, .056, .046, .016], .040, 12))
        O.append(no_peito([(l * .10, .50), (l * .32, .605), (l * .62, .70), (l * .86, .72)], [.058, .046, .048, .062], .045))      # a clavícula
    for k in range(6): z = .20 - k * .150; O.append(poe(aro_osso(.150, .092 - .006 * k), no_tronco(0, z - .075, .035), (4, 0, 0)))      # o esterno, em gomos
    objeto('ossos', solta(O, .6), osso); caveira(tuple(no_tronco(0, .42, .04)), (12, 0, 0), .315, osso, .013, mandibula=False); D = []
    for l in (-1, 1): D += rebites([no_tronco(l * a, z, .052) for a, z in ((1.05, .40), (1.32, .22), (1.55, .10), (1.62, -.20), (1.62, -.50))], .020)
    q = [no_tronco(a, -.755, .055) for a in np.linspace(0, 2 * np.pi, 90)]; q2 = [no_tronco(a, -.845, .062) for a in np.linspace(0, 2 * np.pi, 90)]; D += [tubo_malha_(q, [.018, .018], 8), tubo_malha_(q2, [.018, .018], 8)]
    for l in (-1, 1):
        for k, (v, h) in enumerate(((-52, .30), (-26, .40), (0, .46), (26, .40), (52, .30))): u = math.radians(4); w = math.radians(v); b = np.array((.80 * l + math.sin(u) * math.cos(w) * .56 * l, math.sin(w) * .60, .47 + math.cos(u) * math.cos(w) * .455)); D.append(ponta(b, b + np.array((.16 * l + .06 * l * (k == 2), math.sin(w) * .10, h)), .062, .034, (.05 * l, 0, 0), (l, 0, 0)))
    objeto('fios', solta(D), ouro); objeto('ombros', solta(ombreira(1) + ombreira(-1), 0), fe); objeto('gola', solta([placa(np.array([[(math.sin(a) * r, -math.cos(a) * r * .84 + .02, z - .07 * math.cos(a) + b) for a in np.linspace(0, 2 * np.pi, 90, endpoint=False)] for r, z in ((q + .13, .76), (q + .05, .83), (q, .90), (q + .02, .965))][::-1]), .034, True) for q, b in ((.44, -.05), (.385, .035))], 0), fe)
    raio = lambda z: (.60 + .10 * (-.78 - z), .42 + .12 * (-.78 - z)); objeto('fraldas', solta([lamina(g, -.80, -1.36 if abs(g + 90) > 20 else -1.48, raio, 21, .36, .14, .036) for g in (-90, -50, -130, -12, -168)], 0), fe); objeto('cinto', placa(np.array([[no_tronco(a, z, .045) for a in np.linspace(0, 2 * np.pi, 90, endpoint=False)] for z in (-.74, -.80, -.86)]), .03, True), m_couro())
    pn = m_tecido('#07110d', '#12281e', '#3a5a48'); [objeto('trapo', trapo((math.sin(a) * .62, -math.cos(a) * .44, -.84), (math.sin(b) * .62, -math.cos(b) * .44, -.84), 1.02, s, dobra=.04), pn) for a, b, s in ((-.95, -.05, 3), (.0, .95, 5), (-1.9, -.9, 8), (.9, 1.9, 9))]
    vitrine((0, 0, -.05), 1.15, 1.05, c_borda2='#7fd8ac'); foto(arg('saida'), (0, 0, -.17), 3.02, -24, 8)


def manoplas_sepulcrais():
    """as mãos do carrasco: ferro negro, os ossos de outra mão por cima e a caveira coroada no punho"""
    fe, ouro, osso, couro = m_ferro('#25272b', '#54575d', '#dfe2e6', fio='#c08a3c', f_fio=.026), m_ouro(zinabre=.40), m_osso_velho('#21180b', '#6f6040', '#cdbb8c', aceso=(VERDE, 6.0), esc=3.4), m_couro(); L, C, O, D = [], [luva_base(None)], [], []
    L += [cano((0, .01, .14), (0, .01, .74), .205, .370, (0, -1, 0), .20, .10, .0, 1.0, 40, 70, .032), cano((0, .01, .02), (0, .01, .27), .196, .262, (0, -1, 0), .07, .07, 0, 1.0, 20, 60, .028), cano((0, .01, -.06), (0, .01, .12), .190, .222, (0, -1, 0), .05, .05, 0, 1.0, 18, 60, .026)]
    for k, (z0, z1) in enumerate(((.02, -.21), (-.15, -.37), (-.31, -.56))): u = np.linspace(-1, 1, 40); q = np.linspace(0, 1, 18)[:, None]; w = .245 + .038 * k; P = np.stack([w * u * (1 + .06 * q), -(.132 + .012 * q + .038 * (1 - u ** 2)) + .16 * np.abs(u) ** 5, z0 + (z1 - z0) * q - .05 * (1 - u ** 2) * q], 2); L.append(placa(P, .028))
    for j, (p, r) in enumerate(ossos_da_mao()):
        for i in range(3): a, b = p[i], p[i + 1]; e = (b - a) / np.linalg.norm(b - a); L.append(cano(a - e * .005, b + e * .022, r * 1.30 * (1 - .09 * i), r * 1.16 * (1 - .09 * i), (0, -1, 0), .01, .040, .006, 1.0, 14, 34, .016))
        e = (p[3] - p[2]) / np.linalg.norm(p[3] - p[2]); D.append(ponta(p[3] - e * .03, p[3] + e * .24 + np.array((0, .05, 0)), r * .86, r * .60, (0, -.045, 0), (0, -1, 0), 16, 18))
        if j < 4:
            w = np.array((p[0][0] * .45, -.190, -.045)); k = p[0] + np.array((0, -r * 1.75, .01)); m1 = p[1] + np.array((0, -r * 1.55, 0)); m2 = p[2] + np.array((0, -r * 1.45, 0)); O += [poe(aro_osso(np.linalg.norm(b - a), q), *entre_(a, b)) for a, b, q in ((w, k, .056),)]
            D.append(ponta(p[0] + np.array((0, -r * 1.5, .02)), p[0] + np.array((0, -r * 1.5 - .17, .075)), .040, .034, (0, 0, .03), (0, 0, 1), 12, 14))
    for k in range(5): g = math.radians(-50 + 25 * k); R = .372; b = np.array((math.sin(g) * R, .01 - math.cos(g) * R, .74 + .20 * math.cos(g) ** 3)); D.append(ponta(b - (0, 0, .03), b + np.array((math.sin(g) * .10, -math.cos(g) * .06, .17 + .07 * math.cos(g * 2))), .052, .024, (0, 0, 0), (math.sin(g), -math.cos(g), 0), 14, 16))
    for z in (.30, .37): R = .205 + .165 * ((z - .14) / .60) ** 1.4 + .036; D.append(tubo_([(math.sin(a) * R, .01 - math.cos(a) * R, z - .02 * math.cos(a) ** 3) for a in np.linspace(-1.9, 1.9, 40)], [.004, .014, .004], 7, 1))
    O.append(poe(cranio(.0145, False), (0, -.345, .535), (10, 0, 0), .215))
    for l in (-1, 1):
        lugar, g = (.44 * l, .02 * l, .02), (4, 7 * l, 15 * l)
        for nome, M, mat, k in (('couro', C, couro, 0), ('chapas', L, fe, 0), ('ossos', O, osso, .6), ('garras', D, ouro, 0)): m = solta(M, k); objeto(nome, poe(m if l > 0 else espelho(m), lugar, g), mat)
        objeto('boca', poe(pano(np.array([[(math.cos(a) * r, .01 + math.sin(a) * r, z) for a in np.linspace(0, 2 * np.pi, 40)] for r, z in ((.350, .70), (.001, .58))])), lugar, g), m_breu())
    vitrine((0, 0, -.1), 1.0, 1.05, c_borda2='#7fd8ac'); foto(arg('saida'), (0, 0, -.19), 2.42, -10, 9)


def grevas_sepulcrais():
    """ferro negro, a tíbia do rei presa na frente e a caveira no joelho"""
    fe, ouro, osso, couro = m_ferro('#25272b', '#54575d', '#dfe2e6', fio='#c08a3c', f_fio=.034), m_ouro(zinabre=.40), m_osso_velho('#21180b', '#6f6040', '#cdbb8c', aceso=(VERDE, 6.0), esc=3.4), m_couro(); L = bota_de_placas(None); J = L.pop(); J = (lambda m: poe((m[0] - np.array((0, -.09, 1.24), F), m[1], m[2]), (0, -.13, 1.27), (0, 0, -90)))(J); L.append(J); C = [bota_base(), sola()]; O = [poe(aro_osso(.70, .085), *entre_(np.array((0, -.330, .98)), np.array((0, -.270, .28))))]; D = []
    for z in (.36, .84): R = canela(z) + .062; D.append(tubo_([(math.sin(a) * R, .06 - math.cos(a) * (R * 1.04 + .075 * math.exp(-(a / .22) ** 2)), z) for a in np.linspace(-1.5, 1.5, 50)], [.010, .024, .010], 8, 1))
    for z in (.45, .72): R = canela(z) + .050; C.append(placa(np.array([[(math.sin(a) * R, .06 - math.cos(a) * R, z + h) for a in np.linspace(1.7, 2 * np.pi - 1.7, 40)] for h in (.035, 0, -.035)]), .018)); D += [poe(aro((0, 0, 0), .045, .010, 'x', 20, 7), (math.sin(q) * (R + .03), .06 - math.cos(q) * (R + .03), z), (0, 0, math.degrees(-q) * 0)) for q in (1.95, -1.95)]
    for l in (-1, 1):
        for k, (g, h) in enumerate(((52, .30), (74, .24), (96, .17))): q = math.radians(g) * l; b = np.array((math.sin(q) * .30, -.10 - math.cos(q) * .28, 1.24)); D.append(ponta(b, b + np.array((math.sin(q) * .20, -math.cos(q) * .10, h)), .052, .026, (0, 0, 0), (math.sin(q), -math.cos(q), 0)))
    crista = cranio(.0135, False); O2 = poe(crista, (0, -.40, 1.26), (8, 0, 0), .245); D.append(ponta((0, -.70, -.165), (0, -.98, -.235), .075, .050, (0, 0, .03), (0, 0, 1)))
    for lugar, g in (((-.30, -.10, 0), (0, 0, 5)), ((.38, -.06, 0), (0, 0, -9))):
        for nome, M, mat, k in (('couro', C, couro, 0), ('chapas', L, fe, 0), ('ossos', O, osso, .6), ('fios', D, ouro, 0)): objeto(nome, poe(solta(M, k), lugar, g), mat)
        objeto('caveira', poe(O2, lugar, g), osso); objeto('boca', poe(pano(np.array([[(math.cos(a) * r, .05 + math.sin(a) * r, z) for a in np.linspace(0, 2 * np.pi, 40)] for r, z in ((.285, 1.29), (.001, 1.12))])), lugar, g), m_breu())
    vitrine((.15, 0, .5), 1.05, 1.05, c_borda2='#7fd8ac'); foto(arg('saida'), (.10, -.12, .57), 2.30, -38, 14)


def foice_sepulcral():
    """a coluna do rei sobe pelo cabo, e a lâmina sai da boca da caveira"""
    ouro, osso = m_ouro(zinabre=.40), m_osso_velho(aceso=(VERDE, 3.0)); aço = m_lamina('#23292e', '#69747c', '#f2f8f5', aceso=(VERDE, .75)); traco = lambda x, c, l: np.clip(1 - np.abs(x - c) / l, 0, 1) > 0
    def grava(t, s): k = np.floor(t * 34); u = t * 34 - k; on = (t > .10) & (t < .80); a = traco(s, .36 + .10 * np.sin(k * 2.4), .012) & (u > .2) & (u < .8); b = traco(u, .5 + .12 * np.sin(k * 1.7), .10) & (s > .24) & (s < .50); c = traco(s, .58, .008) | traco(s, .15, .010); return ((a & on) | (b & on) | (c & (t > .05) & (t < .9))).astype(F)
    eixo = [(.14, 0, 1.30), (-.22, 0, 1.60), (-.80, 0, 1.66), (-1.38, 0, 1.36), (-1.80, 0, .78), (-1.96, 0, .12)]; rs = np.random.RandomState(4); N = [(q, rs.uniform(.03, .09), rs.uniform(.006, .013)) for q in rs.uniform(.12, .9, 7)]; falhas = lambda t: 1 - sum(p * np.clip(1 - np.abs(t - q) / (l * 1.6), 0, 1) for q, p, l in N); objeto('lamina', folha(eixo, lambda t: .62 * (1 - t) ** .60 * (.72 + .28 * min(1, t * 8)) + .004, .060, 420, 34, grava, falhas), aço)
    cabo = [(.02, 0, 1.30), (.06, .01, .75), (-.03, 0, .20), (.05, -.01, -.45), (-.02, 0, -1.10)]; objeto('cabo', raiz(cabo, [.066, .062, .064, .060, .050], 5, 4, .16, 7, .10, 22, 26, .10), m_casca('#0a0706', '#2a1c16', '#6a5040')); c = curva(cabo, 40); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]); em = lambda q: np.array([np.interp(q * d[-1], d, c[:, k]) for k in range(3)]); O = []
    for k in range(9): p = em(.035 + k * .042); e = 1 - k * .055; O += [poe(aro_osso(.115 * e, .098 * e), p + np.array((0, 0, -.055)), (0, 0, 0)), ponta(p + np.array((.05, 0, 0)), p + np.array((.22 * e, 0, -.07)), .040 * e, .028, (0, 0, .02), (0, -1, 0), 10, 12)] + [ponta(p + np.array((-.02, .05 * s, 0)), p + np.array((-.05, .16 * e * s, -.02)), .030 * e, .022, (0, 0, 0), (0, 0, 1), 8, 10) for s in (-1, 1)]
    objeto('coluna', solta(O, .6), osso); D = []
    for q0, q1 in ((.44, .47), (.66, .69), (.955, .985)): D.append(placa(np.array([[em(q) + np.array((math.cos(a), math.sin(a), 0)) * .088 for a in np.linspace(0, 2 * np.pi, 36, endpoint=False)] for q in np.linspace(q1, q0, 6)][::-1]), .020, True))
    D += [ponta(em(.99), em(1.0) + np.array((0, 0, -.30)), .062, .062), ponta((.10, 0, 1.36), (.52, 0, 1.58), .085, .050, (0, 0, .05), (0, -1, 0)), ponta((.12, 0, 1.24), (.40, 0, 1.22), .055, .040, (0, 0, .02), (0, -1, 0))]; objeto('fios', solta(D), ouro)
    q = np.linspace(.475, .655, 200); objeto('tiras', solta([tubo_malha_([em(x) + np.array((math.cos(x * 420), math.sin(x * 420), 0)) * .074 for x in q], [.017, .017], 7)]), m_couro('#17100b', '#3d2a1e')); caveira((.05, -.03, 1.42), (0, -12, -74), .36, osso, .013); pn = m_tecido('#07110d', '#12281e', '#3a5a48')
    objeto('trapo', trapo((.12, -.05, 1.12), (-.06, -.09, 1.10), .95, 6, 60, 26, .05, (.62, 0, -.78)), pn); objeto('trapo', trapo((.10, .02, 1.02), (-.04, .04, 1.00), .70, 11, 60, 22, .05, (.72, 0, -.69)), pn)
    for o in [x for x in bpy.data.objects if x.type == 'MESH']: o.rotation_euler = (0, math.radians(38), 0)
    vitrine((0, 0, .1), 1.25, 1.05, c_borda2='#7fd8ac'); foto(arg('saida'), (-.12, 0, .52), 3.40, -8, 6)
