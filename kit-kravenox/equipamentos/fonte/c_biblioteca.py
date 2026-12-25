# Conjunto da Biblioteca do Fim (Livro II, cap. 21: corredores para todo lado, livros com nome de gente; o dele era pesado, e a capa parecia feita de pele).
# Couro de encadernação, cantoneira de latão, folha escrita à mão, tinta que ainda escorre
from bases import *

HALO = '#e8c078'
def _latao(z=.30): return m_ouro('#4a3212', '#a87a34', '#ffe4a4', zinabre=z)
def _couro(): return m_couro('#1a0e08', '#54301e', '#8c5a38', (.36, .60))
def _papeis(): return m_papel('pagina-1.png'), m_papel('pagina-2.png')
def _luz(): vitrine((0, 0, 0), 1.1, 1.0, c_borda='#c8d2ea', c_borda2=HALO)
def _pinga(p, r=.045, h=.20): return [tubo_([tuple(p), (p[0], p[1], p[2] - h * .6), (p[0], p[1], p[2] - h)], [r * .75, r * .30, r * .22], 10, 6), poe(gema(r * .62, 1.0, 10, .5), (p[0], p[1], p[2] - h - r * .35))]


def pena_fim():
    """uma pena de corvo do tamanho de uma lança; o que ela escreve não se apaga"""
    eixo = [(0, 0, -.55), (.02, 0, .02), (.10, 0, .60), (.30, 0, 1.16), (.62, 0, 1.62)]; L = pluma(eixo, lambda t, l: (.52 if l > 0 else .38) * (np.clip(t * 5.5, 0, 1) ** .8) * (1 - t) ** .46 * (1 + .10 * math.sin(t * 9)) + .004, 5); objeto('barba', solta(L), m_pena('#0a0c14', '#2c344e', '#6a80c8')); objeto('calamo', tubo_([(-.02, 0, -1.15)] + eixo, [.050, .046, .040, .030, .018, .006], 14, 14), m_osso_velho('#1a1512', '#4a4038', '#a89a86', esc=2)); la, co = _latao(), _couro()
    V = Volume((-.18, -.18, -1.86), (.18, .18, -1.02), .0075); V.cone((-.02, 0, -1.10), (-.02, 0, -1.36), .085, .100, .02); V.cone((-.02, 0, -1.36), (-.02, 0, -1.82), .098, .006, .02); V.caixa((-.02, -.10, -1.62), (.006, .12, .17), .002, .004, None, True); V.bola((-.02, -.10, -1.44), (.022, .12, .022), .004, True); V.bola((-.02, .13, -1.62), (.16, .115, .30), .02, True); objeto('bico', V.malha(), la); M = [poe(aro((0, 0, 0), .072, .026), (-.018, 0, z)) for z in (-1.06, -.56)] + [ponta((-.01, 0, -.52), (.30 * l, 0, -.34), .055, .040, (0, 0, -.06), (0, -1, 0)) for l in (-1, 1)] + [poe(gema(.034, .9, 8), (.31 * l, 0, -.335), (90, 0, 0)) for l in (-1, 1)]; objeto('latao', solta(M), la); q = np.linspace(0, 1, 200); objeto('tira', tubo_malha_([(-.018 + math.cos(x * 52) * .062, math.sin(x * 52) * .062, -1.03 + .44 * x) for x in q], [.014, .014], 7), co)
    T = _pinga((-.02, -.01, -1.80), .060, .16); objeto('tinta', solta(T + [tubo_([(-.05, -.085, -1.40), (-.045, -.075, -1.56), (-.025, -.025, -1.78)], [.022, .026, .012], 9, 8), tubo_([(.02, -.088, -1.36), (.015, -.080, -1.50)], [.018, .008], 9, 6)]), m_tinta()); gira_tudo(28); _luz(); faixa_de_luz((3.0, 1.6, 1.4), (0, 0, 0), 520, '#a8c0ff', .8, 3.8); faixa_de_luz((-2.6, 2.4, 2.6), (0, 0, 0), 300, '#b8ccff', .8, 3.0); foto(arg('saida'), lado=-14, cima=5)


def capuz_leitor():
    """capuz feito com a capa de um livro; lá dentro, só os olhos brancos de quem leu demais"""
    co, la = _couro(), _latao(); (m, b) = capuz(); objeto('capuz', m, co); objeto('beirada', tubo_malha_(curva(b, 4), [.034, .040, .044, .040, .034], 9), m_couro('#120904', '#3a2012', '#8a6040')); objeto('costura', solta(pontos_de_costura([(x * 1.10, y + .035, .06 + (z - .06) * 1.07) for x, y, z in b], 40, .060, .010, (.6, 0, .6))), m_papel()); olhos_frios('#f0ead8', .17, .10, -.40, 3.0, .046, .013, 8); M = []
    for l in (-1, 1): c = np.array((.20 * l, -.70, -.62)); V = Volume(tuple(c - (.17, .10, .17)), tuple(c + (.17, .10, .17)), .0085); V.caixa(tuple(c), (.115, .030, .10), .02, .01); V.D += .003 * V.ruido(.05, 3, 1); M += [V.malha(), poe(simbolo_livro(), tuple(c + (0, -.045, 0)), (0, 0, 0), .13)] + [poe(gema(.018, .9, 7), tuple(c + (sx * .085, -.036, sz * .07)), (90, 0, 0)) for sx in (-1, 1) for sz in (-1, 1)]
    M += [corrente([(-.10, -.735, -.63), (0, -.76, -.68), (.10, -.735, -.63)], .085, .055, .012, 8, 2)]; objeto('fecho', solta(M), la); p1, p2 = _papeis(); objeto('marcador', folha_solta((.40, -.70, -1.02), (.24, .10, .02), (.02, .03, .52), .03, 5, .05), p1); _luz(); foto(arg('saida'), lado=-24, cima=6)
def simbolo_livro():
    """um livrinho aberto, de metal"""
    L = [];
    for l in (-1, 1): u = np.linspace(0, 1, 16); P = np.array([[(l * x * 1.0, -.10 - .28 * math.sin(math.pi * min(1, x * .9) ** .8), z) for x in u] for z in np.linspace(.62, -.62, 8)]); L.append(placa(P if l > 0 else P[:, ::-1], .07))
    return solta(L, 0)


def manto_paginas():
    """couro por baixo e páginas por cima, como penas; cada uma foi arrancada de um livro que ninguém terminou"""
    co, la = _couro(), _latao(.25); p1, p2 = _papeis(); S = lambda a, z, o=0.0: np.array(((.42 + .50 * np.clip((.80 - z) / 1.0, 0, 2.2) ** .72 + o) * math.sin(a), -(.40 + .40 * np.clip((.80 - z) / 1.0, 0, 2.2) ** .72 + o) * math.cos(a), z)); A = np.linspace(.13, 2 * np.pi - .13, 150); objeto('manto', pano(np.array([[S(a, z, .02 * math.sin(a * 15) * (1 - z) * .8) for a in A] for z in np.linspace(.82, -1.26, 60)])), co); objeto('dentro', pano(np.array([[S(a, z, -.05) for a in np.linspace(0, 2 * np.pi, 80)] for z in np.linspace(.78, -1.22, 30)])), m_breu()); rs = np.random.RandomState(12); L1, L2 = [], []
    for j, z in enumerate((-.92, -.62, -.32, -.03, .24)):
        n = 15 - j; larg = 1.0 - .06 * j
        for i in range(n): a = .30 + (i + (.5 if j % 2 else 0)) / n * (2 * np.pi - .60) + rs.uniform(-.05, .05); w, h = .30 * larg * rs.uniform(.9, 1.15), .46 * rs.uniform(.92, 1.12); o = .040 + .010 * rs.uniform(0, 1); c = S(a, z, o); c2 = S(a, z + h, o - .012); ev = c2 - c; t = np.array((math.cos(a), math.sin(a), 0)); g = rs.uniform(-.16, .16); eu = t * math.cos(g) * w + ev / np.linalg.norm(ev) * math.sin(g) * w; (L1 if rs.rand() < .5 else L2).append(folha_solta(c - eu / 2 + np.array((math.sin(a), -math.cos(a), 0)) * rs.uniform(.02, .07), eu, ev, .030, int(rs.randint(999)), .06, .018, 26, 20))
    objeto('folhas', solta(L1), p1); objeto('folhas', solta(L2), p2); gola = np.array([[(math.sin(a) * r, -math.cos(a) * r * .92 + .02, z + .10 * (1 - math.cos(a)) / 2) for a in np.linspace(.36, 2 * np.pi - .36, 90)] for r, z in ((.50, .98), (.44, .90), (.41, .80), (.50, .70), (.66, .60))]); objeto('gola', placa(gola, .040), co)
    M = [tubo_malha_([tuple(np.array((math.sin(a) * .505, -math.cos(a) * .505 * .92 + .02, .985 + .10 * (1 - math.cos(a)) / 2))) for a in np.linspace(.36, 2 * np.pi - .36, 60)], [.024, .024], 8)] + [poe(simbolo_livro(), (0, -.60, .60), (-14, 0, 0), .26)] + [corrente([(l * .06, -.60, .62), (l * .16, -.60, .66), (l * .27, -.52, .74)], .10, .066, .014, 8, 3) for l in (-1, 1)]; [M.append(poe(gema(.045, .9, 8), (math.sin(a) * .60, -math.cos(a) * .60 * .92, .64), (70, 0, math.degrees(a)))) for a in (.50, -.50, 1.1, -1.1)]; objeto('latao', solta(M), la); _luz(); foto(arg('saida'), lado=-18, cima=9)


def luvas_tinta():
    """quem escreveu com elas não parou para lavar as mãos"""
    la, p1 = _latao(), _papeis()[0]; T = []; F_ = folha_punho(); M = []
    for p, r in ossos_da_mao(): e = p[3]; T += _pinga((e[0], e[1] - .01, e[2] - r * .55), r * .62, .10 + .22 * abs(math.sin(e[0] * 17)))
    for z in (.20, .60): R = .205 + .165 * max(0, (z - .14) / .60) ** 1.4 + .055; M += [tubo_([(math.sin(a) * R, .01 - math.cos(a) * R, z) for a in np.linspace(0, 2 * np.pi, 50)], [.017, .017], 8, 1)]
    for sx in (-1, 1):
        for z, s in ((.60, -1), (.20, 1)): a = .62 * sx; R = .205 + .165 * max(0, (z - .14) / .60) ** 1.4 + .058; q = np.linspace(0, 1, 10); G = np.array([[(math.sin(a - sx * u * .42) * R, .01 - math.cos(a - sx * u * .42) * R, z + s * w * .15 * (1 - u)) for u in q] for w in q[::-1]]); M.append(placa(G if sx * s > 0 else G[:, ::-1], .018))
    mt = m_manchado(-.62, .06); par_de_luvas([([luva_base(None), cano((0, .01, .12), (0, .01, .74), .205, .370, (0, -1, 0), .06, .02, 0, 1.0, 34, 70, .026)], mt, 0), ([F_], p1, 0), (M, la, 0), (T, m_tinta(), 0), ([poe(simbolo_livro(), (0, -.215, -.26), (8, 0, 0), .115)], la, 0)]); _luz(); foto(arg('saida'), lado=-10, cima=9)
def folha_punho():
    """uma página enrolada no antebraço"""
    U, V = np.meshgrid(np.linspace(0, 1, 70), np.linspace(0, 1, 40)); a = (U - .5) * 2.3; z = .235 + .33 * V; R = .205 + .165 * np.clip((z - .14) / .60, 0, 1) ** 1.4 + .048 + .010 * np.sin(U * 9 + V * 5); v, f, _ = pano(np.stack([np.sin(a) * R, .01 - np.cos(a) * R, z], 2)); return v, f, {'u': (U * 1.0).ravel().astype(F), 'v': (.30 + V * .45).ravel().astype(F)}


def botas_corredor():
    """cano com os nervos de uma lombada, bico de latão e a sola gasta de quem nunca achou a saída"""
    la, co = _latao(), _couro(); p1, p2 = _papeis(); C, M = [bota_base(), sola()], []; R0 = lambda z: float(canela(z)) + .030; L = [placa(np.array([[(math.sin(a) * R0(z), .06 - math.cos(a) * R0(z) * 1.02, z) for a in np.linspace(-np.pi, np.pi, 90, endpoint=False)] for z in np.linspace(1.16, .10, 40)]), .026, True)]
    for z in (.30, .50, .70, .90): L.append(tubo_([(math.sin(a) * (R0(z) + .020), .06 - math.cos(a) * (R0(z) + .020), z) for a in np.linspace(0, 2 * np.pi, 60)], [.034, .034], 10, 1))
    L.append(placa(np.array([[(math.sin(a) * r, .05 - math.cos(a) * r * 1.02, z + .05 * math.sin(a * 3)) for a in np.linspace(-np.pi, np.pi, 90, endpoint=False)] for r, z in ((.270, 1.20), (.345, 1.22), (.372, 1.10), (.355, .98))]), .030, True))
    s = np.linspace(.62, 1.0, 20)[:, None]; a = np.linspace(-1.95, 1.95, 50); c, rx, rz = pe_(s[:, 0]); M.append(placa(np.stack([np.sin(a) * (rx[:, None] + .030), c[:, 1:2] - .05 * np.exp(-(a / .5) ** 2) * (s < .7), c[:, 2:3] + np.cos(a) * (rz[:, None] + .030)], 2), .022)); s = np.linspace(-1.2, 1.2, 40); M.append(placa(np.array([[(math.sin(np.pi + q) * .205, .06 - math.cos(np.pi + q) * .225, z) for q in s] for z in (.10, -.04, -.18)]), .022)); M += [placa(np.array([[(u * .15, .06 - R0(z) * 1.02 - .050 + .10 * u * u * .5, z) for u in np.linspace(-1, 1, 14)] for z in np.linspace(.67, .53, 8)]), .018), poe(simbolo_livro(), (0, .06 - R0(.8) - .062, .80), (0, 0, 0), .075)]
    for z in (.40, .60, .80): q = 1.25; M.append(poe(aro((0, 0, 0), .050, .013, 'x', 20, 7), (math.sin(q) * (R0(z) + .055), .06 - math.cos(q) * (R0(z) + .055), z), (0, 0, 20))); L.append(tubo_([(math.sin(g) * (R0(z) + .040), .06 - math.cos(g) * (R0(z) + .040), z) for g in np.linspace(.5, 2.6, 20)], [.012, .022, .012], 6, 1))
    P1 = [folha_solta((-.16, -.12, 1.08), (.30, -.03, .05), (-.03, .01, .40), .03, 3, .05), folha_solta((-.05, .16, 1.10), (.26, .05, -.03), (.06, .02, .34), .03, 6, .05)]; par_de_botas([(C, co, 0), (L, co, 0), (M, la, 0), (P1, p1, 0)]); _luz(); foto(arg('saida'), lado=-38, cima=14)


def anel_marcador():
    """o livrinho está aberto na página onde alguém parou; a fita ainda marca o lugar"""
    la = _latao(.25); A, w = aro_do_anel(None, .60, .21, .12, .055); L = [A] + [tubo_([(math.cos(a) * .635, s * w(a) * .97, math.sin(a) * .635) for a in np.linspace(0, 2 * np.pi, 80)], [.022, .022], 8, 1) for s in (-1, 1)] + [poe(gema(.026, .9, 7), (math.cos(a) * .665, 0, math.sin(a) * .665), (0, 90 - math.degrees(a), 0)) for a in np.linspace(0, 2 * np.pi, 30, endpoint=False)]; topo = .80; L += [placa(np.array([[(u * .30, v * .24, topo - .10 - .05 * u * u) for u in np.linspace(-1, 1, 14)] for v in np.linspace(1, -1, 10)]), .05)]; objeto('aro', solta(L), la); p1, p2 = _papeis()
    for l, mat in ((-1, p1), (1, p2)): U, V = np.meshgrid(np.linspace(0, 1, 30), np.linspace(0, 1, 30)); h = topo + .16 * np.sin(np.pi * np.clip(U * .92, 0, 1) ** .72) - .05 * U; v, f, _ = pano(np.stack([l * U * .50, (V - .5) * .70, h], 2)); objeto('folha', (v, f if l > 0 else np.asarray(f)[:, ::-1], {'u': (U if l > 0 else 1 - U).ravel().astype(F), 'v': (.25 + V * .6).ravel().astype(F)}), mat)
    capa = [placa(np.array([[(l * u * .545, y, topo - .045 + .10 * u ** 2 * .6 - .02) for u in np.linspace(0, 1, 16)] for y in ((.40, .2, 0, -.2, -.40) if l > 0 else (-.40, -.2, 0, .2, .40))]), .035) for l in (-1, 1)] + [tubo_([(0, -.41, topo - .06), (0, .41, topo - .06)], [.055, .055], 12, 4)]; objeto('capa', solta(capa), _couro()); blocos = [poe(pano(np.array([[(l * (.015 + u * .47), s * .345, topo - .03 + q * (.155 * math.sin(math.pi * min(1, u * .92) ** .72)) - .0 * u) for u in np.linspace(0, 1, 20)] for q in (0, .5, 1)])), (0, 0, 0)) for l in (-1, 1) for s in (-1, 1)]; objeto('miolo', solta(blocos), m_papel())
    t = np.linspace(0, 1, 60); cx = curva([(.03, .30, topo + .13), (.04, -.10, topo + .135), (.05, -.40, topo + .02), (.13, -.50, topo - .34), (.02, -.53, topo - .74), (.12, -.50, topo - 1.06)], 10); objeto('fita', pano(np.array([[tuple(q + np.array((s * .062, .03 * s * math.sin(i * .25), 0)))for s in (-1, -.3, .3, 1)] for i, q in enumerate(cx)])), m_tecido('#2a0506', '#7a1214', '#c04a40', .6, 26)); _luz(); foto(arg('saida'), lado=-28, cima=36)


def relogio_estante():
    """parou cinco minutos antes do fim, e ninguém teve coragem de dar corda"""
    la, esc = _latao(.25), m_liso('#0a0808', .30, .8, .2); U, V = np.meshgrid(np.linspace(0, 2 * np.pi, 120, endpoint=False), np.linspace(0, 1, 2)); disco = np.array([[(math.cos(a) * r, -.075, math.sin(a) * r) for a in np.linspace(0, 2 * np.pi, 100)] for r in np.linspace(.205, .575, 14)]); v, f, _ = pano(disco); objeto('mostrador', (v, f, {'u': (.5 + v[:, 0] / 1.16).astype(F), 'v': (.5 + v[:, 2] / 1.16).astype(F)}), m_mostrador()); L = [poe(aro((0, 0, 0), .60, .058, 'y', 110, 14), (0, -.055, 0)), poe(aro((0, 0, 0), .575, .024, 'y', 110, 10), (0, -.118, 0)), poe(aro((0, 0, 0), .205, .022, 'y', 60, 10), (0, -.088, 0)), poe(aro((0, 0, 0), .61, .035, 'y', 110, 10), (0, .07, 0))]
    L += [placa(np.array([[(math.cos(a) * r, y, math.sin(a) * r) for a in np.linspace(0, 2 * np.pi, 100, endpoint=False)] for r, y in ((.605, -.05), (.635, .01), (.605, .09), (.40, .15), (.02, .165))][::-1]), .02, True)] + [poe(gema(.024, .9, 7), (math.cos(a) * .645, .01, math.sin(a) * .645), (0, 90 - math.degrees(a), 0)) for a in np.linspace(0, 2 * np.pi, 40, endpoint=False)]; L += [poe(aro((0, 0, 0), .070, .035), (0, .01, .68)), poe(aro_osso(.17, .062), (0, .01, .70)), poe(aro((0, 0, 0), .125, .026, 'y', 40, 10), (0, .01, .96)), corrente([(0, .01, 1.05), (.05, .02, 1.22), (.22, .03, 1.36), (.46, 0, 1.44)], .15, .10, .019, 10, 5)]
    for x, z, r, d, k in ((.045, .03, .13, 14, 0), (-.085, -.06, .095, 11, .2), (.02, -.115, .062, 9, .4)): L += [poe(solta(engrenagem(r, d, .03)), (x, -.02 - .02 * k, z), (90, k * 40, 0))]
    objeto('latao', solta(L), la); objeto('fundo', pano(np.array([[(math.cos(a) * r, .02, math.sin(a) * r) for a in np.linspace(0, 2 * np.pi, 40)] for r in (.001, .22)])), m_breu()); H = []
    for g, c, w in ((-30 + 27.5 - 0, .30, .046), (-30, .45, .032)): g = math.radians(90 - g) if False else math.radians(90 + (2.5 if c < .4 else 30)); u = np.array((math.cos(g), 0, math.sin(g))); H += [ponta(tuple(u * .02 + (0, -.112 - .012 * (c > .4), 0)), tuple(u * c + (0, -.112 - .012 * (c > .4), 0)), w, .010, (0, 0, 0), (0, -1, 0), 20, 16, 1.6, .5), poe(aro((0, 0, 0), .040, .010, 'y', 24, 8), tuple(u * c * .62 + (0, -.112 - .012 * (c > .4), 0)))]
    objeto('ponteiros', solta(H + [poe(aro((0, 0, 0), .022, .022, 'y', 20, 8), (0, -.125, 0))]), esc); T = [tubo_([(.10, -.150, .30), (.02, -.152, .12), (-.12, -.152, .02), (-.20, -.150, -.22), (-.40, -.142, -.36)], [.0035, .006, .006, .0035], 5, 6), tubo_([(.02, -.152, .12), (.22, -.152, -.02), (.42, -.144, -.10)], [.005, .005, .003], 5, 6), tubo_([(-.12, -.152, .02), (-.34, -.148, .16), (-.50, -.138, .20)], [.005, .004, .003], 5, 6)]; objeto('trinca', solta(T), m_liso('#e8f0f8', .05)); [setattr(o, 'location', (0, 0, 0)) for o in bpy.data.objects if 0]; _luz(); foto(arg('saida'), lado=-22, cima=8)
