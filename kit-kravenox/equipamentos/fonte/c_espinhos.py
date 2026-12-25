# Conjunto dos Espinhos Antigos (Livro II, cap. 16, a Cidade dos Espinhos e o templo no alto da montanha).
# Ferro avermelhado e bronze velho; o espinho cresce de dentro do metal; o símbolo dos Espinhos gravado em tudo
from bases import *

RUBRO, HALO = '#ff3a1c', '#e08a70'
def _ferro(f=.030, fer=.35): return m_ferro('#1c1311', '#4c332d', '#dcc0b0', fio='#9a6a34', f_fio=f, ferrugem=fer, c_fer='#5e2412')
def _bronze(): return m_ouro('#3c2511', '#94652f', '#f0cc94', zinabre=.55)
def _luz(): vitrine((0, 0, 0), 1.1, 1.05, c_borda='#e0c8c4', c_borda2=HALO)


def lamina_montanha():
    """um espinho só, do tamanho de uma espada, arrancado da montanha com a pedra da raiz"""
    V = Volume((-.62, -.40, -.62), (.95, .40, 2.05), .0125); eixo = [(-.10, 0, -.30), (-.10, 0, .22), (.02, 0, .82), (.28, 0, 1.38), (.78, 0, 1.92)]; V.tubo(eixo, [.265, .245, .185, .105, .004], .05, 18); y = V.eixos[1][None, :, None]
    for b, p, r in (((-.18, .02, .05), (-.52, -.05, .52), .10), ((.10, -.05, -.05), (.44, -.10, .30), .085), ((.05, .02, .62), (-.20, -.04, 1.02), .070), ((.28, -.02, .98), (.52, -.05, 1.12), .050)): V.tubo([b, tuple((np.array(b) + p) / 2 + np.array((0, 0, -.05))), p], [r, r * .62, .006], .05, 10)
    z = V.eixos[2][None, None, :]; k = np.clip(1.05 - (z + .30) / 1.15, 0, 1) ** 1.2 * np.ones(V.n, F); a = np.arctan2(y, V.eixos[0][:, None, None] - np.interp(z, [q[2] for q in eixo], [q[0] for q in eixo])); V.D += .010 * np.sin(a * 7 + z * 3) * np.clip((1.75 - z), 0, 1) * np.ones(V.n, F); V.rocha(.26, .034, .032, .024, 4, .30, .05, k); V.D += .005 * V.ruido(.08, 3, 2); v, f, at = V.malha(); c = curva(eixo, 20); from_tip = np.clip((v[:, 2] + .3) / 2.2, 0, 1); at['comp'] = from_tip.astype(F); objeto('espinho', (v, f, at), m_espinho('#120b0a', '#5c241a', '#e8b8a0', (.30, .55)))
    objeto('cabo', raiz([(-.10, 0, -.30), (-.16, .01, -.62), (-.10, -.01, -.94), (-.18, 0, -1.22)], [.085, .066, .062, .070], 7, 4, .18, 8, .12, 18, 24, .10), m_casca('#0c0705', '#33201a', '#7a5a48')); q = np.linspace(0, 1, 170); objeto('tira', tubo_malha_([(-.13 + math.cos(x * 40) * .082, math.sin(x * 40) * .082, -.52 - .50 * x) for x in q], [.018, .018], 7), m_couro('#1a0c08', '#4a2418'))
    M = [poe(aro((0, 0, 0), .10, .040), (-.12, 0, z), (0, 6, 0)) for z in (-.42, -1.12)] + [ponta((-.17, 0, -1.18), (-.20, 0, -1.44), .070, .070)] + [ponta((-.12, 0, -.40), (-.12 + .46 * l, 0, -.28 - .10 * l), .085, .060, (0, 0, -.06), (0, -1, 0)) for l in (-1, 1)]; objeto('guarda', solta(M), _bronze()); objeto('simbolo', solta(simbolo_espinhos(.24, .10, (-.06, -.262, .06), (4, 6, 0))), _bronze())
    gira_tudo(24); _luz(); foto(arg('saida'), lado=-10, cima=6)


def coroa_templo():
    """elmo de ferro vermelho que o espinheiro tomou: a coroa nasceu nele"""
    fe, br = _ferro(.034), _bronze(); testa = lambda a: .26 + .10 * math.exp(-(a / .55) ** 2); q = lambda z: float(np.interp(z, [-1, -.70, -.30, -.16, -.10, .10, .26, .32], [.30, .24, .13, .16, .56, .62, .50, .30])); L = [cupula(testa), *[lado_do_elmo(l, q, testa, lambda a: -.92 + .30 * max(0, abs(a) - .5) / 2.6 - .02) for l in (-1, 1)]]; objeto('chapas', solta(L, 0), fe); objeto('breu', forro_elmo(), m_breu())
    M = [no_elmo_fio([(0, .33), (0, .10), (0, -.12)], [.050, .042, .020], .045)] + [no_elmo_fio([(l * .62, .25), (l * .40, .325), (l * .05, .30)], [.022, .034, .030], .045) for l in (-1, 1)] + [no_elmo_fio([(0, .40), (0, .70), (0, .93)], [.034, .030, .016], .040)]; M += simbolo_espinhos(.34, .10, tuple(no_elmo(0, .52, .10)), (-14, 0, 0)); M += bolinhas([no_elmo(l * a, z, .045) for l in (-1, 1) for a, z in ((1.0, -.30), (1.0, -.60), (1.5, .16), (2.0, .16), (2.5, .16))], .030); objeto('bronze', solta(M), br)
    rs = np.random.RandomState(5); S = []
    for k, (z0, fase, o) in enumerate(((.40, 0, .09), (.47, 2.0, .13), (.36, 4.0, .12))): S += sarca([tuple(no_elmo((g + np.pi) % (2 * np.pi) - np.pi, z0 + .07 * math.sin(3 * g + fase), o + .035 * math.cos(3 * g + fase))) for g in np.linspace(0, 2 * np.pi, 15)], .046, 20, 11 + k, (.10, .22), 8, (1, 1, 1, 1), .8)
    for k, (g, h) in enumerate(((0, 1.0), (.62, .80), (-.62, .84), (1.25, .92), (-1.25, .88), (2.0, .66), (-2.0, .70))): b = no_elmo(g, .44, .08); o = np.array((math.sin(g), -math.cos(g) * 1.05, 0)); S.append(espinho(tuple(b), tuple(b + o * .30 * h + np.array((0, 0, .78 * h))), .088 * h ** .5, tuple(o * .16 * h), 16, 16))
    objeto('espinhos', solta(S), m_espinho()); olhos_frios(RUBRO, .27, .03, -.50, 2.2, .070, .016, 12); _luz(); foto(arg('saida'), lado=-26, cima=5)


def couraca_estatua():
    """o peito é de pedra talhada, e no meio dele há um olho que ninguém viu abrir"""
    pe, fe, br = m_rocha('#2c2422', '#75665c', '#cdbcaa'), _ferro(.034), _bronze(); objeto('forro', forro(), m_breu()); objeto('pedra', solta([peito(.56, .28, .10, grossa=.085), costas(grossa=.07)], 0), pe); raio = lambda z: (.60 + .10 * (-.78 - z), .42 + .12 * (-.78 - z)); objeto('gola', solta([placa(np.array([[(math.sin(a) * r, -math.cos(a) * r * .84 + .02, z - .07 * math.cos(a)) for a in np.linspace(0, 2 * np.pi, 90, endpoint=False)] for r, z in ((.56, .74), (.47, .83), (.42, .93), (.44, 1.01))][::-1]), .055, True)], 0), pe); objeto('fraldas', solta([lamina(g, -.80, -1.34 if abs(g + 90) > 20 else -1.46, raio, 21, .30, .12, .045) for g in (-90, -50, -130, -12, -168)], 0), fe); objeto('ombros', solta(ombreira(1, (.54, .58, .43), 3, 28, abre=.12) + ombreira(-1, (.54, .58, .43), 3, 28, abre=.12), 0), fe)
    c = no_tronco(0, .12, .115); E = 1.28; V = Volume(tuple(c - (.60, .30, .40)), tuple(c + (.60, .34, .40)), .0105); V.bola(tuple(c + (0, .13, 0)), (.40 * E, .22, .22 * E), .02); V.bola(tuple(c + (0, -.10, .010)), (.255 * E, .15, .066 * E), .02, True); V.bola(tuple(c + (0, .03, .17 * E)), (.34 * E, .11, .09 * E), .05); V.bola(tuple(c + (0, .04, -.16 * E)), (.31 * E, .10, .07 * E), .05); V.D += .005 * V.ruido(.07, 5, 2); objeto('palpebra', V.malha(), pe); bola_de_luz(tuple(c + (0, .035, .010)), (.26, .11, .115), m_liso('#1a0503', .12)); bola_de_luz(tuple(c + (0, -.066, .010)), (.088, .02, .082), m_luz('#ff1a06', 1.1)); bola_de_luz(tuple(c + (0, -.084, .010)), (.017, .012, .078), m_breu())
    M = [tubo_malha_([tuple(c + np.array((math.cos(a) * .43 * E, -.005 + .10 * abs(math.cos(a)) ** 2, math.sin(a) * .245 * E))) for a in np.linspace(0, 2 * np.pi, 70)], [.026, .026], 9)] + [ponta(tuple(c + (math.cos(a) * .44 * E, .0 + .10 * abs(math.cos(a)) ** 2, math.sin(a) * .26 * E)), tuple(c + (math.cos(a) * .60 * E, .0 + .15 * abs(math.cos(a)) ** 2, math.sin(a) * .40 * E)), .050, .030, (0, 0, 0), (0, -1, 0), 12, 12) for a in np.linspace(0, 2 * np.pi, 16, endpoint=False)]; M += [no_peito([(-1.75, -.755), (0, -.90), (1.75, -.755)], [.020, .020], .10)] + [no_peito([(a, z) for a, z in ((-.62, .84), (-.42, .66), (0, .585), (.42, .66), (.62, .84))], [.028, .028], .095)]; objeto('bronze', solta(M), br)
    rs = np.random.RandomState(9); S = []
    for l in (-1, 1): S += sarca([(l * .34, -.30, .80), (l * .62, -.38, .90), (l * .96, -.20, .92), (l * 1.18, .10, .74), (l * 1.22, .22, .42)], .046, 13, 21 + l, (.12, .30), 14, (.7, 1, 1, .5), 1.2); S += [espinho((l * x, y, z), (l * (x + dx), y - .05, z + h), .070, (l * .05, 0, 0), 14, 14) for x, y, z, dx, h in ((.78, -.16, .86, .10, .52), (.98, .04, .84, .24, .46), (.60, .06, .88, .02, .40))]
    objeto('espinhos', solta(S), m_espinho()); luz('POINT', tuple(c + (0, -.12, 0)), (0, 0, 0), .7, RUBRO, .05); _luz(); foto(arg('saida'), lado=-24, cima=8)


def garras_devoto():
    """unhas de espinho e um terço de contas de bronze enrolado no pulso"""
    fe, br, couro = _ferro(.026), _bronze(), m_couro('#120807', '#381c14'); L = mao_de_chapas(); S = garras(.40, .80, .13); R = lambda z: .205 + .165 * max(0, (z - .14) / .60) ** 1.4 + .045
    for k, (g, z, h) in enumerate(((-.9, .30, .26), (-.3, .46, .34), (.35, .30, .28), (.9, .50, .32), (-1.3, .58, .26), (0, .66, .22), (1.4, .28, .24))): b = np.array((math.sin(g) * R(z), .01 - math.cos(g) * R(z), z)); o = np.array((math.sin(g), -math.cos(g), 0)); S.append(espinho(tuple(b - o * .05), tuple(b + o * h * .75 + np.array((0, 0, h * .8))), .055, tuple(o * h * .2), 14, 12))
    S += sarca([(math.sin(g) * R(z), .01 - math.cos(g) * R(z), z) for g, z in ((-1.7, .20), (-.9, .30), (0, .42), (.9, .54), (1.8, .66))], .034, 10, 6, (.07, .15), 14); C = []
    for z0 in (.02, .10): C += colar_de_contas([(math.sin(a) * .262, .01 - math.cos(a) * .262, z0 + .025 * math.sin(a * 2)) for a in np.linspace(0, 2 * np.pi, 24)], .036, 3)
    C += colar_de_contas([(.10, -.27, .02), (.14, -.32, -.14), (.12, -.33, -.32)], .036, 5) + [poe(aro((0, 0, 0), .115, .022, 'y', 40, 10), (.12, -.345, -.47))] + simbolo_espinhos(.17, .10, (.12, -.345, -.47)); par_de_luvas([([luva_base(None)], couro, 0), (L, fe, 0), (S, m_espinho(), 0), (C, br, 0)]); _luz(); foto(arg('saida'), lado=-10, cima=9)


def grevas_escadaria():
    """as chapas da canela são degraus gastos, como os da montanha"""
    fe, br, pe, couro = _ferro(.028), _bronze(), m_rocha('#2c2422', '#75665c', '#cdbcaa', esc=2.2), m_couro('#120807', '#381c14'); L = bota_de_placas(None); L[-1] = joelheira(); D = []
    for k in range(6): z = .26 + k * .145; R = float(canela(z + .05)) + .055; prof = .150 - .013 * k; V = Volume((-.30, -.66, z - .10), (.30, .12, z + .12), .0095); V.caixa((0, .06 - R - prof / 2 + .02, z), (.205 - .008 * k, prof / 2 + .045, .055), .018, .01); V.D += .006 * V.ruido(.06, 20 + k, 2); V.bola((.03 * (-1) ** k, .06 - R - prof - .02, z + .075), (.12, .07, .035), .03, True); D.append(V.malha())
    S = [espinho((.24 * l, -.10, 1.16), (.52 * l, -.16, 1.52), .060, (.05 * l, 0, -.04), 14, 12) for l in (-1, 1)] + [espinho((.18 * l, .02, 1.24), (.30 * l, .04, 1.62), .050, (.03 * l, 0, 0), 14, 12) for l in (-1, 1)] + [espinho((0, -.70, -.16), (0, -1.02, -.10), .070, (0, 0, -.05), 14, 12)]; S += sarca([(-.20, -.02, .10), (-.30, .06, .40), (-.27, .24, .72), (-.10, .34, .98)], .034, 8, 31, (.08, .17), 14); M = simbolo_espinhos(.24, .10, (0, -.395, 1.20), (6, 0, 0)); par_de_botas([([bota_base(), sola()], couro, 0), (L, fe, 0), (D, pe, 0), (S, m_espinho(), 0), (M, br, 0)]); _luz(); foto(arg('saida'), lado=-38, cima=14)


def anel_simbolo():
    """sinete do templo: o símbolo em bronze sobre esmalte de sangue, e o aro que virou galho"""
    br = _bronze(); C = [(math.cos(a) * .60, .03 * math.sin(a * 3), math.sin(a) * .60) for a in np.linspace(math.radians(60), math.radians(480), 26)]; S = sarca(C, .072, 15, 4, (.07, .15), 10, (1, 1, 1, 1)); C2 = [(math.cos(a) * .60, .055 * math.cos(a * 4), math.sin(a) * .60) for a in np.linspace(math.radians(95), math.radians(445), 26)]; S += sarca(C2, .050, 8, 8, (.05, .10), 10, (1, 1, 1, 1)); objeto('aro', solta(S), m_espinho('#100908', '#54241a', '#dca890')); topo = 0.80; T = [poe(aro((0, 0, 0), .37, .055, 'z', 80, 12), (0, 0, topo)), poe(aro((0, 0, 0), .30, .030, 'z', 80, 10), (0, 0, topo - .12))] + [ponta((math.cos(a) * .37, math.sin(a) * .37, topo - .01), (math.cos(a) * .52, math.sin(a) * .52, topo + .04), .050, .030, (0, 0, 0), (0, 0, 1), 12, 12) for a in np.linspace(0, 2 * np.pi, 12, endpoint=False)] + simbolo_espinhos(.50, .11, (0, 0, topo + .045), (-90, 0, 0)); objeto('sinete', solta(T), br)
    d = np.linspace(0, 2 * np.pi, 60); objeto('esmalte', pano(np.array([[(math.cos(a) * r, math.sin(a) * r, topo + h) for a in d] for r, h in ((.001, .015), (.20, .015), (.36, .0), (.33, -.14), (.001, -.14))])), m_liso('#4a0604', .10)); _luz(); foto(arg('saida'), lado=-30, cima=38)


def colar_livro_vazio():
    """o livro do altar, que se abre sozinho; aqui ele está fechado, por enquanto"""
    br = _bronze(); capa, folhas = livro(.78, 1.06, .28); objeto('capa', capa, m_couro('#1a0806', '#5a2016', '#b06a50', (.38, .62))); objeto('folhas', folhas, m_papel()); M = cantoneiras(.78, 1.06, .28, .20) + simbolo_espinhos(.50, .10, (.02, -.165, .02)) + [tubo_malha_([(.02 + math.cos(a) * .275, -.150, .02 + math.sin(a) * .36) for a in np.linspace(0, 2 * np.pi, 70)], [.016, .016], 8)] + [placa(np.array([[(.30 + .16 * u, -.155 + .10 * max(0, u - .5), z) for u in np.linspace(0, 1, 12)] for z in (.075, 0, -.075)]), .022), poe(gema(.05, .9, 8), (.40, -.19, 0), (90, 0, 0)), aro((0, 0, .62), .075, .026, 'y')]; objeto('bronze', solta(M), br)
    objeto('corrente', solta([corrente([(.06 * l, 0, .70), (.24 * l, .03, .88), (.44 * l, .02, 1.06), (.62 * l, 0, 1.28)], .17, .115, .021, 10, 3 + l) for l in (-1, 1)]), br); objeto('espinhos', solta(sarca([(-.42, -.02, -.50), (-.46, -.17, -.20), (-.22, -.215, .06), (.10, -.215, .34), (.40, -.17, .52)], .030, 13, 17, (.07, .15), 16)), m_espinho()); _luz(); foto(arg('saida'), lado=24, cima=8)
