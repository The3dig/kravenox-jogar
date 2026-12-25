# Conjunto do Primeiro Silêncio (Livro II: "sem olhos, sem boca, mas Kravenox sabia que estava olhando para ele").
# Ferro cinza sem brilho, faixa de pano preto, costura; de luz, só um branco frio e fino
from bases import *

HALO, GELO = '#b8bec8', '#e8eef8'
def _fosco(f=.030): return m_ferro('#26272a', '#5a5c60', '#a8abb0', fio='#1a1a1d', f_fio=f, rug=(.46, .74))
def _pano(): return m_tecido('#060608', '#1b1b20', '#50505a')
def _luz(k=1.25): vitrine((0, 0, 0), 1.1, k, c_chave='#f0f2f6', c_borda='#d4dae6', c_borda2=HALO)


def lamina_muda():
    """enfaixaram a lâmina para que ninguém ouvisse o golpe"""
    fe, pn = _fosco(), _pano(); L = lamina_reta(2.0, lambda t: .235 * (1 - .10 * t) * min(1, (1.0 - t) / .16) ** .7 + .004, .105, 320, 30, .34, .36, None, lambda t: 1 - .05 * lascas(t * 5, 2, 9)); objeto('lamina', poe(L, (0, 0, -.30)), m_lamina('#3a3d43', '#7c818a', '#c8ced8')); F_ = [tiras_enroladas(lambda q, a=a, b=b: (0, 0, a + (b - a) * q), lambda q: (.262, .075), v, .15, s, .012, 420, .12, i) for a, b, v, s, i in ((-.24, .16, 3.2, 3, 0), (.52, .84, 2.3, 5, 1.2), (1.16, 1.34, 1.5, 8, .4))]; F_ += [tiras_enroladas(lambda q: (0, 0, -.42 - .62 * q), lambda q: (.074, .074), 11, .085, 9, .006)]; F_ += [ponta_de_faixa((-.24, -.06, .80), (-1, 0, .30), .72, .14, 3, .55), ponta_de_faixa((.24, -.05, .14), (1, 0, -.35), .55, .13, 6, .4), ponta_de_faixa((.05, -.07, -1.02), (.7, 0, -.7), .46, .085, 8, .2)]; objeto('faixas', solta(F_), pn)
    V = Volume((-.56, -.2, -.48), (.56, .2, -.16), .0095); V.caixa((0, 0, -.32), (.40, .070, .050), .015, .01); V.caixa((0, 0, -.32), (.15, .105, .10), .03, .02); objeto('guarda', V.malha(), fe); objeto('punho', solta([poe(aro((0, 0, 0), .072, .028), (0, 0, z)) for z in (-.42, -1.06)] + [poe(aro((0, 0, 0), .10, .040, 'y'), (0, 0, -1.20))]), fe); gira_tudo(38); _luz(); foto(arg('saida'), lado=-10, cima=6)


def elmo_sem_boca():
    """o rosto é liso; embaixo, onde devia haver boca, três pontos de linha grossa"""
    fe, pn = _fosco(.034), _pano(); a, z = np.meshgrid(np.linspace(-np.pi, np.pi, 170, endpoint=False), np.linspace(.985, -.80, 110)); furo = np.zeros(a.shape); P = no_elmo(a, z, 0, .02); f = np.cos(a) > 0; rosto = .07 * np.exp(-((np.abs(a) - .42) / .20) ** 2 - ((z - .02) / .10) ** 2) * f; nariz = .085 * np.exp(-(a / .10) ** 2) * np.clip((.16 - z) / .1, 0, 1) * np.clip((z + .32) / .12, 0, 1) * f; testa = .035 * np.exp(-((z - .20) / .07) ** 2) * np.exp(-(a / .8) ** 4) * f; P = no_elmo(a, z, nariz + testa - rosto, .02); objeto('elmo', placa(P, .040, True), fe)
    [objeto('fenda', tubo_malha_(no_elmo(np.linspace(l * .20, l * .64, 20), .035 + .045 * np.linspace(0, 1, 20) ** 2, -.012, .02), [.004, .020, .024, .012, .004], 9), m_breu()) for l in (-1, 1)]; objeto('fenda', no_elmo_fio([(-.46, -.47), (-.2, -.495), (0, -.50), (.2, -.495), (.46, -.47)], [.004, .018, .020, .018, .004], .030, quina=.02), m_breu()); C = []
    for q in (-.30, 0, .30): C += [no_elmo_fio([(q - .05, -.36), (q - .01, -.50), (q + .045, -.635)], [.020, .020], .055, 8, quina=.02), no_elmo_fio([(q + .055, -.37), (q + .01, -.50), (q - .045, -.625)], [.018, .018], .066, 8, quina=.02)]
    objeto('linha', solta(C), m_couro('#050404', '#1a1514', '#4a4240')); F_ = [tiras_enroladas(lambda q: (0, .0, .58 - .28 * q), lambda q: (.655 + .07 * q, .80 + .07 * q), 2.2, .19, 3, .030, 420, .10, .5), tiras_enroladas(lambda q: (0, .02, -.72 - .26 * q), lambda q: (.60 - .02 * q, .66 - .02 * q), 3.2, .17, 7, .030, 420, .12, 2)]; F_ += [ponta_de_faixa((.58, .25, .42), (.8, .1, .2), .70, .15, 4, .6), ponta_de_faixa((.44, -.30, -.90), (.4, -.1, -.9), .42, .14, 9, .1), ponta_de_faixa((.55, .30, .32), (.8, .1, -.2), .50, .13, 5, .4)]; objeto('faixas', solta(F_), pn); _luz(); foto(arg('saida'), lado=-24, cima=5)


def couraca_primeira_noite():
    """no peito, a noite de antes da primeira luz: um disco que não devolve nada, com um fio branco em volta"""
    fe, pn = _fosco(.034), _pano(); couraca(fe, m_couro('#070606', '#1c1918', '#4a4542'), None, 2, 4, (.56, .60, .45), trapos=pn); c = no_tronco(0, .16, .10); objeto('noite', poe(bolota_(1.0, 70, 40), (0, 0, 0), (0, 0, 0), 1.0), m_breu()); [setattr(o, 'scale', (.27, .10, .27)) or setattr(o, 'location', tuple(c)) for o in bpy.data.objects if o.name.startswith('noite')]; objeto('fio', poe(aro((0, 0, 0), .276, .0085, 'y', 110, 8), tuple(c + (0, -.030, 0))), m_luz(GELO, 2.6)); objeto('aro', solta([poe(aro((0, 0, 0), .345, .045, 'y', 110, 12), tuple(c + (0, .012, 0)))] + [poe(gema(.022, .9, 7), tuple(c + (math.cos(a) * .345, -.036, math.sin(a) * .345)), (90, 0, 0)) for a in np.linspace(0, 2 * np.pi, 16, endpoint=False)]), fe)
    S = lambda a, z, o: tuple(no_tronco(a, z, o)); U, V = np.meshgrid(np.linspace(0, 1, 90), np.linspace(-1, 1, 14)); F_ = []
    for (a0, z0, a1, z1, w, s) in ((-1.75, .30, 1.75, -.62, .15, 3), (-1.75, -.20, 1.75, -.74, .13, 5), (1.75, .10, -1.75, -.50, .12, 8)): rs = np.random.RandomState(s); f = rs.uniform(0, 6, 3); A = a0 + (a1 - a0) * U; Z = z0 + (z1 - z0) * U + V * w / 2 * (1 + .15 * np.sin(U * 30 + f[0])) + .04 * np.sin(U * 5 + f[1]); F_.append(pano(no_tronco(A, Z, .068 + .012 * np.sin(U * 17 + V * 2 + f[2]) + .004 * s)))
    F_ += [ponta_de_faixa(S(1.55, -.50, .10), (.8, 0, -.4), .55, .13, 4, .5), ponta_de_faixa(S(-1.6, -.14, .10), (-.8, 0, -.3), .45, .12, 6, .6)]; objeto('faixas', solta(F_), pn); _luz(); foto(arg('saida'), lado=-22, cima=8)


def maos_calam():
    """enfaixadas dedo por dedo; o que elas seguram para de fazer barulho"""
    fe, pn = _fosco(.024), _pano(); L = mao_de_chapas(); F_ = [tiras_enroladas(lambda q: (0, .01, .10 + .40 * q), lambda q: (.290 + .062 * q, .290 + .062 * q), 3.4, .13, 3, .014), tiras_enroladas(lambda q: (0, -.01, -.42 + .34 * q), lambda q: (.350, .222), 2.6, .12, 5, .012)]
    for j, (p, r) in enumerate(ossos_da_mao()): c = curva([tuple(q) for q in p], 12); F_.append(tiras_enroladas(lambda q, c=c: tuple(c[min(len(c) - 1, int(q * (len(c) - 1)))] * (1 - (q * (len(c) - 1)) % 1) + c[min(len(c) - 1, int(q * (len(c) - 1)) + 1)] * ((q * (len(c) - 1)) % 1)), lambda q, r=r: (r * 1.62 * (1 - .20 * q),) * 2, 5.5, .064, 11 + j, .004, 260))
    F_ += [ponta_de_faixa((.27, -.10, .32), (.8, -.1, -.5), .46, .12, 4, .3), ponta_de_faixa((.24, -.12, -.36), (.6, -.1, -.7), .36, .11, 7, .1)]; C = [tubo_([(q - .03, -.225, -.20), (q, -.235, -.27), (q + .03, -.232, -.34)], [.014, .014], 8, 6) for q in (-.10, 0, .10)]; par_de_luvas([([luva_base(None)], m_couro('#070606', '#1c1918', '#4a4542'), 0), (L, fe, 0), (F_, pn, 0), (C, m_liso('#8a8c92', .5, .6, 0), 0), (garras(.15, .74), fe, 0)]); _luz(); foto(arg('saida'), lado=-10, cima=9)


def passos_sem_eco():
    """pano grosso amarrado na sola, para a pedra não contar por onde ele passou"""
    fe, pn = _fosco(.028), _pano(); L = bota_de_placas(None, lames=6); L[-1] = joelheira(); em = lambda q: tuple(np.array([np.interp(q, [0, .25, .6, 1], [0, 0, 0, 0]), np.interp(q, [0, .25, .6, 1], [.10, -.10, -.36, -.66]), np.interp(q, [0, .25, .6, 1], [-.05, -.08, -.14, -.19])])); F_ = [tiras_enroladas(em, lambda q: (.268 - .075 * q, .250 - .090 * q), 6, .14, 3, .016, 420, .12), tiras_enroladas(lambda q: (0, .05, .06 + .44 * q), lambda q: (.285 + .020 * q, .300 + .020 * q), 4.0, .12, 6, .016), tiras_enroladas(lambda q: (0, .06, .78 + .20 * q), lambda q: (.372, .392), 2.2, .13, 8, .012)]; F_ += [ponta_de_faixa((.20, -.10, .34), (.6, -.5, -.5), .42, .12, 4, .2), ponta_de_faixa((-.24, .18, .92), (-.8, .2, -.3), .50, .12, 7, .5)]; par_de_botas([([bota_base(), sola()], m_couro('#070606', '#1c1918', '#4a4542'), 0), (L, fe, 0), (F_, pn, 0)]); _luz(); foto(arg('saida'), lado=-38, cima=14)


def anel_intervalo():
    """o aro não fecha: entre uma ponta e outra cabe uma pausa"""
    fe = _fosco(.018); a0 = math.radians(116); A = np.linspace(a0, math.radians(64 + 360), 130); w = lambda a: .12 + .085 * (.5 + .5 * math.sin(a)) ** 1.6; P = np.array([[(math.cos(a) * .60, s * w(a), math.sin(a) * .60) for a in A] for s in np.linspace(1, -1, 16)]); L = [placa(P, .070)] + [tubo_([(math.cos(a) * .650, s * w(a) * .97, math.sin(a) * .650) for a in A], [.022, .022], 8, 1) for s in (-1, 1)]
    for l, a in ((-1, a0), (1, math.radians(64))): c = np.array((math.cos(a) * .62, 0, math.sin(a) * .62)); V = Volume(tuple(c - (.17, .30, .17)), tuple(c + (.17, .30, .30)), .0085); V.caixa(tuple(c + (l * .01, 0, .05)), (.060, .215, .105), .02, .01, np.array(mathutils.Euler((0, -l * .45, 0)).to_matrix(), F)); L += [V.malha(), ponta(tuple(c + (l * -.0, 0, .12)), tuple(c + (l * .06, 0, .36)), .070, .050, (l * .05, 0, 0), (0, -1, 0), 14, 14)]
    objeto('aro', solta(L), fe); objeto('pausa', poe(bolota_(.078, 40, 26), (0, 0, .70)), m_breu()); objeto('fio', solta([poe(aro((0, 0, 0), .088, .0075, 'y', 60, 8), (0, -.02, .70))]), m_luz(GELO, 2.6)); F_ = [tiras_enroladas(lambda q: (math.cos(math.radians(205 + 70 * q)) * .60, 0, math.sin(math.radians(205 + 70 * q)) * .60), lambda q: (.085, .185), 4, .13, 3, .012, 300)]; objeto('faixa', solta(F_), _pano()); luz('POINT', (0, -.3, .75), (0, 0, 0), .35, GELO, .05); _luz(); foto(arg('saida'), lado=-32, cima=20)


def sino_sem_badalo():
    """tocaram uma vez só; desde então ele guarda o som por dentro"""
    fe, pn = _fosco(.026), _pano(); L = [poe(sino(.44, .84), (0, 0, -.52))]
    for z, r, g in ((-.505, .455, .040), (-.40, .395, .016), (-.02, .300, .018), (.10, .282, .014)): L.append(poe(aro((0, 0, 0), r, g, 'z', 110, 10), (0, 0, z)))
    L += [aro((0, 0, .44), .105, .036, 'y'), poe(aro((0, 0, 0), .060, .030), (0, 0, .335))]; objeto('sino', solta(L, 0), fe); objeto('dentro', pano(np.array([[(math.cos(a) * r, math.sin(a) * r, z) for a in np.linspace(0, 2 * np.pi, 60)] for r, z in ((.38, -.50), (.27, -.10), (.20, .16), (.001, .24))])), m_breu()); objeto('trinca', tubo_([(.10, -.432, -.52), (.14, -.375, -.40), (.07, -.345, -.26), (.12, -.318, -.12), (.06, -.300, .0)], [.016, .013, .010, .008, .003], 7, 7), m_breu())
    F_ = [tiras_enroladas(lambda q: (0, 0, -.30 + .20 * q), lambda q: (.378 - .038 * q,) * 2, 2.6, .12, 4, .014), ponta_de_faixa((.33, -.06, -.16), (.8, -.2, -.5), .44, .11, 5, .2)]; objeto('faixa', solta(F_), pn); objeto('corrente', solta([corrente([(.05 * l, 0, .54), (.24 * l, .03, .72), (.44 * l, .02, .88), (.62 * l, 0, 1.10)], .16, .108, .020, 10, 3 + l) for l in (-1, 1)]), fe); _luz(); foto(arg('saida'), lado=-20, cima=-14)
