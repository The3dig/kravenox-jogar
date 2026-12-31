# Erya, nível 20: "Broto Livre". Ela é uma criança (uns oito anos): madeira clara, folha de verdade, musgo e linho cru, tudo largo e comprido. Nada foi costurado: cresceu.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'reliquias', 'fonte'))
from rbase import *
from c_h20 import _fita, _desfiado
PI = np.pi; VERDES = (('#0e2a0a', '#2c6a1c', '#86b85a'), ('#1a3a0c', '#4a8a24', '#b4d878'), ('#12240e', '#3a5a26', '#90a868'))
def _madeira(e=2.2): return m_madeira('#3a2a18', '#8c6e48', '#d8bc8c', e, 0)
def _linho(t=130): return m_tecido('#4e4632', '#a89a78', '#ded2b4', trama=t)
def _musgo(): return m_rocha('#1c2a10', '#4a6424', '#a4b860', fundo='#0c1406', musgo=.9, c_musgo='#3c5a1c', esc=5)
def _petala(): return m_tecido('#8a8670', '#d8d4b8', '#fffbe8')
def _semente(k=.9): return m_cristal('#3a2a04', '#e8d060', k, .7, .20, .15)
def _luz(k=1.0, t=1.1): vitrine((0, 0, 0), t, k, c_chave='#fff6de', c_borda='#dcecd8', c_borda2='#9ad878')
def _folha(b, d, comp, larg, cai, vira=.15):
    b, d = np.array(b, F), np.array(d, F); d = d / np.linalg.norm(d); s = np.cross(d, (0, 1, vira)); s /= np.linalg.norm(s); n = np.cross(s, d); return placa(np.array([[b + d * comp * u + s * larg * (math.sin(PI * u ** .78) ** .9 + .02) * v * (1 + .10 * math.sin(u * 34) * abs(v)) - n * (.10 * v * v * larg / .07 * .10 + cai * .20 * u * u * comp / .25 * .5) for v in np.linspace(-1, 1, 9)] for u in np.linspace(0, 1, 16)]), .009)
class _Mato:
    """galhos, folhas de três verdes e flores, na ordem em que nascem"""
    def __init__(s, sem=1): s.rs = np.random.RandomState(sem); s.R, s.V, s.W, s.B = [], [[], [], []], [], []
    def galho(s, P, r, folhas=0, larg=(.055, .085), comp=(.20, .32), ini=.28, sem=None):
        k = int(s.rs.randint(999)) if sem is None else sem; P = [np.array(p, F) for p in P]; s.R.append(raiz([tuple(p) for p in P], r, k, 4, .16, 4, .16, 8, 14)); c = curva([tuple(p) for p in P], 14); tg = np.gradient(c, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True)
        for j in range(folhas): t = ini + (1 - ini) * j / max(1, folhas - 1); i = min(len(c) - 1, int(t * (len(c) - 1))); u = tg[i]; w = np.cross(u, (0, 1, 0)); w = w / max(1e-6, np.linalg.norm(w)) * (1 if j % 2 else -1) + u * .7 + s.rs.uniform(-.25, .25, 3) + np.array((0, -.25, .15)); s.V[(k + j) % 3].append(_folha(c[i], w, s.rs.uniform(*comp), s.rs.uniform(*larg), s.rs.uniform(.1, .5)))
        return c, tg
    def folha(s, b, d, comp=.24, larg=.066, cai=.3): s.V[int(s.rs.randint(3))].append(_folha(b, d, comp, larg, cai))
    def musgo(s, p, r): v, f, at = bolota_(1.0, 26, 18); v = np.asarray(v); q = s.rs.uniform(-1, 1, (len(v), 3)) * .22; s.W.append((v * np.array(r) * s.rs.uniform(.8, 1.1) * (1 + q.mean(1, keepdims=True)) + np.array(p), f, at))
    def flor(s, p, r=.070): s.B += [_folha(p, (math.cos(g), -.5, math.sin(g)), r, r * .37, .1) for g in np.linspace(.3, 2 * PI + .3, 5, endpoint=False)]
    def poe(s, madeira=None):
        if s.R: objeto('galhos', solta(s.R), madeira or _madeira())
        [objeto('folhas%d' % k, solta(s.V[k]), m_couro(*c, rug=(.38, .62))) for k, c in enumerate(VERDES) if s.V[k]]
        if s.W: objeto('musgo', solta(s.W), _musgo())
        if s.B: objeto('flor', solta(s.B), _petala())


def erya20_arma():
    """Ramo que Escolhe: de um lado, folha; do outro, ainda não"""
    M = _Mato(5); T = [(.04, 0, -1.62), (-.05, .02, -1.10), (.06, -.02, -.50), (-.02, .0, .10), (.03, .0, .50)]; M.galho(T, [.062, .080, .072, .078, .092], 0, sem=3); M.galho([(.03, 0, .46), (-.20, -.02, .74), (-.44, .0, 1.08), (-.40, .03, 1.46), (-.16, .0, 1.72)], [.082, .066, .052, .036, .010], 11, (.070, .100), (.26, .38), .30, 4); M.galho([(.03, 0, .46), (.26, .02, .72), (.50, .0, 1.02), (.56, -.03, 1.40), (.40, .0, 1.74)], [.078, .062, .046, .030, .006], 0, sem=7)      # o lado de cá é só galho, com botões
    M.galho([(-.42, 0, 1.04), (-.66, -.06, 1.18), (-.86, -.04, 1.42)], [.036, .026, .006], 6, (.060, .085), (.20, .28), .35); M.galho([(-.36, .02, 1.50), (-.52, .0, 1.74), (-.50, .0, 1.96)], [.028, .020, .005], 5, (.060, .080), (.20, .28), .35); M.galho([(.54, 0, 1.12), (.76, .02, 1.26), (.88, .0, 1.50)], [.030, .020, .004], 0); M.galho([(.55, 0, 1.44), (.70, -.02, 1.62), (.70, 0, 1.82)], [.022, .014, .003], 0); G = [((.88, 0, 1.50), .034), ((.70, 0, 1.82), .030), ((.40, 0, 1.74), .036), ((.64, .0, 1.16), .024), ((.58, -.02, 1.28), .022)]; B = [poe(torno([(0, -.9), (.55, -.6), (1.0, -.1), (.85, .45), (.35, .95), (0, 1.25)], 24), p, (0, 0, 0), r) for p, r in G]; objeto('botoes', solta(B), m_couro('#2a3a10', '#6a8a30', '#d8e8a0', rug=(.35, .6)))
    for k in range(5): g = k * 1.26; M.galho([(.03 + math.cos(g) * .03, math.sin(g) * .03, -1.54), (.04 + math.cos(g) * .13, math.sin(g) * .10, -1.74), (.03 + math.cos(g) * .24, math.sin(g) * .16, -1.92 - .05 * (k % 2))], [.036, .024, .005], 0)
    q = np.linspace(0, 1, 90); M.galho([(.04 + math.cos(x * 15) * .100 - .05 * math.sin(x * 5), math.sin(x * 15) * .100, -1.00 + 1.30 * x) for x in np.linspace(0, 1, 18)], [.022, .024, .022, .020, .010], 8, (.036, .050), (.11, .16), .15, 9); objeto('semente', solta([poe(bolota_(.088, 30, 20), (.03, -.045, .60), (0, 0, 0), 1.0)]), _semente(1.0), False); M.galho([(-.04, -.06, .48), (-.09, -.10, .62), (.0, -.14, .72)], [.022, .016, .004], 0); M.galho([(.10, -.05, .48), (.15, -.10, .60), (.07, -.14, .70)], [.022, .016, .004], 0); M.musgo((-.02, -.05, .42), (.11, .07, .06)); M.musgo((.0, -.07, -.52), (.09, .05, .08)); M.flor((-.20, -.12, .78)); M.poe(); luz('POINT', (.03, -.45, .62), (0, 0, 0), .5, '#ffe89a', .1); gira_tudo(24); _luz(); foto(arg('saida'), lado=-10, cima=6)


def erya20_armadura():
    """Túnica da Escolha: ninguém mandou ela vestir; ela experimentou e ficou"""
    li = _linho(); m, n = 260, 170; a = np.linspace(-PI, PI, m, endpoint=False); z = np.linspace(.62, -1.52, n)[:, None]; rx = np.interp(z, [-1.52, -1.0, -.45, -.16, .02, .25, .48, .62], [.86, .74, .60, .47, .48, .52, .46, .30]); ry = rx * np.interp(z, [-1.52, -.12, .3, .6], [.84, .82, .74, .78]); q = np.clip((-.12 - z) / 1.2, 0, 1) ** .8; pr = q * (.078 * np.sin(a * 7 + .9 * np.sin(z * 2)) + .034 * np.sin(a * 15 + 1 + z * 1.4)) + .014 * np.sin(a * 19 + z * 5) * np.exp(-((z + .14) / .15) ** 2) + .010 * np.sin(a * 5 + z * 9) * np.clip(z * 3, 0, 1); G = np.stack([np.sin(a) * (rx + pr), -np.cos(a) * (ry + pr), z * np.ones_like(a)], 2); rg = lascas(a, 4, 9); G[:, :, 2] += -(q ** 3) * (.10 * rg + .05 * np.sin(a * 3)); objeto('tunica', placa(G, .022, True), li); objeto('dentro', pano(np.array([[(math.sin(q_) * r, -math.cos(q_) * r * .8, h) for q_ in np.linspace(-PI, PI, 60)] for r, h in ((.30, .58), (.18, .42), (.001, .36))])), m_breu()); MA = []
    for l in (-1, 1):      # mangas largas, até depois da mão
        c = curva([(.38 * l, .0, .43), (.60 * l, -.02, .22), (.80 * l, -.08, -.16), (.90 * l, -.16, -.50)], 24); t = np.linspace(0, 1, len(c)); g = np.linspace(0, 2 * PI, 90, endpoint=False); tg = np.gradient(c, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); u = np.cross(tg, (0, 1, 0)); u /= np.linalg.norm(u, axis=1, keepdims=True); w = np.cross(tg, u); R = np.interp(t, [0, .3, .7, 1], [.190, .185, .230, .300])[:, None] * (1 + .09 * np.sin(g * 5 + t[:, None] * 3) * t[:, None] + .05 * np.sin(t[:, None] * 24 + g * 2) * np.sin(t[:, None] * PI)); P = c[:, None] + (u[:, None] * np.cos(g)[None, :, None] + w[:, None] * np.sin(g)[None, :, None]) * R[..., None]; P += tg[:, None] * (lascas(g, 6, 7)[None] * .07 * t[:, None] ** 6)[..., None]; MA.append(placa(P, .020, True)); objeto('boca', pano(np.array([c[-7] + (u[-7] * math.cos(q_) + w[-7] * math.sin(q_)) * R[-7].mean() * k for k in (.95, .001) for q_ in np.linspace(0, 2 * PI, 40)]).reshape(2, 40, 3)), m_breu())
    objeto('mangas', solta(MA), li); M = _Mato(8); f = lambda aa, zz, o: np.array((math.sin(aa) * (float(np.interp(zz, z[::-1, 0], rx[::-1, 0])) + o), -math.cos(aa) * (float(np.interp(zz, z[::-1, 0], ry[::-1, 0])) + o), zz))
    for k, (o, am) in enumerate(((0, .030), (2.1, .036))): M.galho([f(x, -.15 + am * math.sin(x * 4 + o), .040 + .5 * am * math.cos(x * 4 + o)) for x in np.linspace(-PI, PI, 34)], [.026, .030, .024, .030, .026], 0)
    for x in np.linspace(-1.9, 1.9, 15): M.folha(f(x, -.14, .055), (math.sin(x) + M.rs.uniform(-.4, .4), -math.cos(x) - .2, M.rs.uniform(-.9, .6)), M.rs.uniform(.14, .22), M.rs.uniform(.042, .060))
    M.galho([f(.10, -.17, .06), f(.16, -.42, .07), f(.05, -.72, .09), f(.18, -1.02, .10)], [.022, .018, .014, .004], 10, (.040, .062), (.14, .21), .10); M.galho([f(-.06, -.17, .06), f(-.14, -.36, .07), f(-.05, -.58, .08)], [.020, .015, .004], 6, (.038, .056), (.13, .19), .15)
    for l in (-1, 1):      # o musgo se deitou nos ombros, e dele saíram brotos
        for k in range(7): x = l * (.55 + .38 * k); M.musgo((math.sin(x) * (.45 + .02 * k), -math.cos(x) * .36, .46 + .05 * math.sin(k * 2) + .06 * (k in (1, 2))), (.13, .10, .075))
        for k, (x, h, dx) in enumerate(((1.15, .46 if l < 0 else .30, .40), (1.55, .34 if l < 0 else .44, .75), (.80, .26, .15))): b = np.array((math.sin(x) * .46 * l, -math.cos(x) * .36, .50)); M.galho([b, b + (l * dx * h * .5, -.04, h * .5), b + (l * dx * h, -.02, h)], [.024, .017, .004], 7, (.046, .066), (.15, .22), .25)
    for x in np.linspace(-2.2, 2.2, 13): M.folha((math.sin(x) * .36, -math.cos(x) * .29, .60), (math.sin(x), -math.cos(x), .35 + M.rs.uniform(-.2, .3)), M.rs.uniform(.14, .20), .048)
    M.flor((-.16, -.55, .50)); M.flor((.42, -.42, -.10), .060); M.flor((-.40, -.44, -.12), .055); M.poe(); objeto('semente', poe(bolota_(.050, 26, 18), (.02, -.505, -.145)), _semente(.8), False); _luz(); foto(arg('saida'), lado=-16, cima=8)


def erya20_luvas():
    """Luvas de Musgo: o que ela toca fica quieto para brotar"""
    V = luva_base(None, .0125); W = Volume((-.62, -.40, -.80), (.52, .44, .98), .0125); W.tubo([(0, .01, .82), (0, .01, .40), (0, .005, .02)], [.265, .235, .205], .05); W.caixa((0, .0, -.30), (.268, .125, .190), .11, .08); W.D += (.014 * W.ruido(.06, 4, 3) + .012 * W.ruido(.022, 7, 2)).astype(F); T = [tiras_enroladas(lambda q, p=p: p[0] + (p[2] - p[0]) * q, lambda q, r=r: (r * 1.07, r * 1.07), 5, .055, 4 + k, .006) for k, (p, r) in enumerate(ossos_da_mao())]; T += [tiras_enroladas(lambda q: np.array((0, .01, .90 - .26 * q)), lambda q: (.290 - .02 * q, .290 - .02 * q), 4, .080, 5, .012), ponta_de_faixa((.20, -.20, .74), (.35, -.10, -.75), .40, .070, 4, .45)]; M = _Mato(6)
    for o in (0, 2.1): M.galho([(math.cos(x) * (.250 + .012 * math.cos(x * 4 + o)), .01 + math.sin(x) * (.250 + .012 * math.cos(x * 4 + o)), .30 + .035 * math.sin(x * 4 + o)) for x in np.linspace(0, 2 * PI, 26)], [.019, .021, .019, .021, .019], 0)
    M.galho([(.16, -.17, .30), (.30, -.14, .52), (.40, -.06, .80)], [.022, .016, .004], 9, (.042, .062), (.14, .21), .12); M.galho([(-.12, -.21, .28), (-.10, -.24, .06), (.02, -.20, -.16)], [.018, .014, .004], 6, (.036, .052), (.12, .17), .12)
    for x, zz in ((-.16, -.18), (.12, -.10), (.02, -.36), (-.10, -.42), (.18, -.32)): M.folha((x, -.135, zz), (x * 2 + M.rs.uniform(-.4, .4), -.9, M.rs.uniform(.1, .8)), .13, .040)
    M.flor((.03, -.165, -.24), .062); par_de_luvas([([V], _linho(200), 0), ([W.malha()], _musgo(), 0), (T, _linho(160), 0), (M.R, _madeira(), 0)] + [(M.V[k], m_couro(*c, rug=(.38, .62)), 0) for k, c in enumerate(VERDES)] + [(M.B, _petala(), 0)], (.45, .02, .02), (4, 6, 14), boca=(.255, .86)); _luz(); foto(arg('saida'), lado=-10, cima=9)


def erya20_botas():
    """Sandálias de Raiz Nova: elas acham o caminho; quem escolhe é ela"""
    V = bota_base(.0125); T = [tiras_enroladas(lambda q: np.array((0, .07 + .01 * math.sin(q * 3), 1.16 - .98 * q)), lambda q: (float(canela(1.16 - .98 * q)) * 1.02, float(canela(1.16 - .98 * q)) * 1.02), 9, .120, 6, .010)]; M = _Mato(9); R = lambda h: float(canela(h)) + .030
    for k, (g0, s) in enumerate(((.4, 1), (2.3, 1), (4.2, 1), (1.3, -1), (3.4, -1))): M.galho([(math.cos(g0 + s * x * 4.4) * R(.06 + 1.08 * x), .07 + math.sin(g0 + s * x * 4.4) * R(.06 + 1.08 * x), .06 + 1.08 * x) for x in np.linspace(0, 1, 16)], [.036, .030, .026, .022, .008], 4 if k % 2 == 0 else 0, (.040, .058), (.13, .19), .55)
    for l in (-1, 1): M.galho([(l * .19, .10, .04), (l * .205, -.16, -.06), (l * .150, -.44, -.14), (l * .02, -.66, -.10), (-l * .12, -.70, -.17)], [.036, .034, .030, .028, .010], 0); M.galho([(l * .175, .06, .02), (l * .06, -.17, .115), (-l * .13, -.34, .0), (-l * .185, -.44, -.14)], [.030, .028, .028, .016], 0)
    for l in (-1, 1): M.galho([(l * .02, .26, -.24), (l * .185, .10, -.255), (l * .195, -.20, -.260), (l * .190, -.48, -.265), (l * .06, -.80, -.270)], [.048, .050, .048, .046, .040], 0)
    for k in range(7): y = .16 - .145 * k; M.galho([(-.185, y, -.255), (0, y - .02, -.275), (.185, y, -.255)], [.036, .040, .036], 0)
    for l, y, h in ((-1, .30, .34), (1, .30, .26)): M.galho([(l * .10, y - .02, .02), (l * .22, y + .12, .16), (l * .30, y + .14, .06 + h)], [.026, .018, .004], 7, (.042, .062), (.14, .21), .20)
    for x in np.linspace(-2.6, 2.6, 13): M.folha((math.sin(x) * .275, .07 - math.cos(x) * .275, 1.13), (math.sin(x), -math.cos(x), .75 + M.rs.uniform(-.2, .4)), M.rs.uniform(.15, .23), .054)
    for p in ((.10, -.20, .10), (-.12, -.12, .12), (.0, -.60, -.08)): M.musgo(p, (.085, .065, .045))
    M.flor((.02, -.24, .16), .060); par_de_botas([([V], _linho(200), 0), (T, _linho(160), 0), (M.R, _madeira(), 0), (M.W, _musgo(), 0)] + [(M.V[k], m_couro(*c, rug=(.38, .62)), 0) for k, c in enumerate(VERDES)] + [(M.B, _petala(), 0)], (((-.33, -.10, 0), (0, 0, 7)), ((.38, -.04, 0), (0, 0, -11)))); _luz(); foto(arg('saida'), lado=-24, cima=9)


def erya20_anel():
    """Anel do Broto: era só um graveto; aí ela disse que sim"""
    M = _Mato(4)
    for o, r, am in ((0, .062, .050), (2.1, .046, .066), (4.2, .034, .074)): M.galho([(math.cos(x) * (.60 + am * math.cos(x * 3 + o)), am * math.sin(x * 3 + o) * 1.1, math.sin(x) * (.60 + am * math.cos(x * 3 + o))) for x in np.linspace(PI / 2 + .1 * o, PI / 2 + 2 * PI + .1 * o, 44)], [r * .8, r, r * .9, r, r * .7], 0)
    M.galho([(.02, 0, .60), (-.03, -.02, .82), (.03, -.02, 1.04)], [.060, .046, .034], 0, sem=5)
    for d, c, w, ca in (((-.85, -.15, .85), .62, .160, .55), ((.90, -.10, .62), .54, .145, .60)): M.V[1].append(_folha((.02, -.02, 1.00), d, c, w, ca, .35))
    M.V[1].append(_folha((.03, -.03, 1.02), (.10, -.35, 1), .26, .060, .2, .4)); M.galho([(.50, .02, .36), (.72, -.02, .52), (.80, .0, .74)], [.026, .018, .004], 5, (.045, .062), (.15, .21), .3); M.galho([(-.56, .02, .20), (-.78, -.04, .24), (-.92, .0, .40)], [.024, .016, .004], 4, (.042, .058), (.14, .19), .3); M.galho([(-.30, -.03, -.54), (-.44, -.08, -.70), (-.40, -.04, -.84)], [.020, .014, .004], 3, (.036, .050), (.12, .16), .3); M.musgo((.0, -.05, .64), (.17, .09, .070)); M.musgo((.42, -.05, -.42), (.09, .06, .06)); M.flor((.20, -.12, .66), .062); M.poe(); objeto('semente', solta([poe(bolota_(.075, 28, 20), (-.04, -.115, .70), (0, 20, 0), 1.0)]), _semente(1.0), False); luz('POINT', (-.04, -.5, .75), (0, 0, 0), .35, '#ffe89a', .1); _luz(); foto(arg('saida'), lado=-22, cima=13)


def erya20_colar():
    """Semente Guardada: ela ainda não resolveu o que vai ser"""
    M = _Mato(7); objeto('semente', poe(torno([(0, -1.05), (.42, -.80), (.80, -.30), (.88, .08), (.66, .52), (.28, .84), (0, .98)], 60), (0, 0, -.30), (0, 0, 0), .27), _semente(.95), False); objeto('risco', solta([fio_([(math.sin(g) * .245 * math.sin(PI * (u * .9 + .05)) ** .8, -math.cos(g) * .245 * math.sin(PI * (u * .9 + .05)) ** .8, -.30 - .27 + .54 * u) for u in np.linspace(0, 1, 12)], .007) for g in np.linspace(-1.4, 1.4, 6)]), m_couro('#3a2408', '#7a5418', '#c89a40'))
    for k, g in enumerate(np.linspace(0, 2 * PI, 7, endpoint=False)): s = 1 if k % 2 else -1; M.galho([(math.cos(g) * .05, math.sin(g) * .05, .20), (math.cos(g + s * .3) * .24, math.sin(g + s * .3) * .22, .02), (math.cos(g + s * .7) * .355, math.sin(g + s * .7) * .32, -.30), (math.cos(g + s * 1.1) * .24, math.sin(g + s * 1.1) * .22, -.62), (math.cos(g + s * 1.4) * .04, math.sin(g + s * 1.4) * .04, -.80), (math.cos(g) * .06, math.sin(g) * .05, -.98 - .06 * (k % 3))], [.032, .030, .028, .026, .022, .005], 0)      # a gaiola de raízes
    M.galho([(0, 0, .16), (.02, .0, .34), (0, 0, .46)], [.046, .040, .036], 0); M.galho([(math.cos(x) * .085, .0, .52 + math.sin(x) * .085) for x in np.linspace(-1.2, 5.2, 14)], [.024, .026, .024, .024], 0)
    for l in (-1, 1):
        for o in (0, PI): P = curva([(.05 * l, 0, .60), (.26 * l, .03, .82), (.46 * l, .03, 1.08), (.60 * l, 0, 1.42)], 12); M.galho([tuple(p + np.array((.022 * math.cos(i * .8 + o), .022 * math.sin(i * .8 + o), 0))) for i, p in enumerate(P[::2])], [.022, .022, .020, .018], 0)
        for q, h in ((.20, .20), (.42, .18), (.62, .16), (.82, .15)): p = P[int(q * (len(P) - 1))]; M.folha(p, (l * .9 + M.rs.uniform(-.3, .3), -.4, -.5 + M.rs.uniform(-.3, .6)), h, h * .29); M.folha(p, (-l * .5, -.5, -.9), h * .9, h * .27)
    for d, c in (((-.95, -.15, .25), .34), ((.95, -.15, .15), .32), ((-.6, -.4, .8), .22), ((.55, -.4, .85), .22)): M.V[1].append(_folha((0, -.04, .22), d, c, c * .28, .5, .3))
    M.musgo((0, -.05, .20), (.10, .07, .05)); M.flor((.03, -.12, .20), .060); M.poe(); luz('POINT', (0, -.6, -.3), (0, 0, 0), .4, '#ffe89a', .1); luz('POINT', (0, 0, -.30), (0, 0, 0), .25, '#ffe070', .02); _luz(); foto(arg('saida'), lado=-14, cima=5)
