# GUARDA SEM NOME (nível 25, chefe tmSentinela; 2/1/2027): aço negro de ninguém, osso claro nos ombros e cristal roxo crescendo nas frestas.
from conjuntos import *
def _aco(f=.022): return m_ferro('#0b0b12', '#2c2c3a', '#c4c0dc', '#020204', fio='#7a7294', f_fio=f, rug=(.20, .44))
def _roxo(e=.75): return m_cristal('#14043c', '#8a44ff', e, .45, .10, .30)
def _osso(): return m_osso_velho('#5a5242', '#c0b69e', '#fbf4e2', esc=3)
def _pano(): return m_tecido('#140a26', '#3c2468', '#8468c0')
def _couro(): return m_couro('#08070c', '#22202c', '#6c6880')
def _luz_(k=1.0): vitrine((0, 0, 0), 1.1, k, c_chave='#f0eeff', c_borda='#d0ccee', c_borda2='#8a5cff', mundo='#181722', f_mundo=.55)
def _cacho(b, d, h, r, n=4, sem=1, abre=.5):
    rs = np.random.RandomState(sem); b, d = np.array(b, F), np.array(d, F); d /= np.linalg.norm(d); u = np.cross(d, (.1, 1, .2)); u /= np.linalg.norm(u); w = np.cross(d, u); L = [cristal(tuple(b - d * r), tuple(b + d * h), r, 6, sem, .62, .6)]
    for k in range(n): a = 2 * PI * k / n + rs.uniform(-.3, .3); e = d + (u * math.cos(a) + w * math.sin(a)) * abre * rs.uniform(.6, 1.3); e /= np.linalg.norm(e); o = (u * math.cos(a) + w * math.sin(a)) * r * .7; L.append(cristal(tuple(b + o - d * r), tuple(b + o + e * h * rs.uniform(.40, .78)), r * rs.uniform(.45, .75), 5, sem * 5 + k, .6, .62))
    return L


def gsn_arma():
    """Lança do Posto: ficou fincada no mesmo lugar até o cristal tomar o ferro"""
    fe = _aco(.016); lg = lambda t: .215 * np.interp(t, [0, .10, .26, .60, 1], [.34, .92, 1.0, .62, .0]) + .004; M = lamina_reta(1.30, lg, .11, 260, 26, .30, .5); v = np.asarray(M[0]).copy(); lado = v[:, 0] > .02; t = v[:, 2] / 1.30; v[:, 0] *= 1 - lado * (.55 * np.exp(-((t - .40) / .045) ** 2) + .25 * np.exp(-((t - .62) / .03) ** 2)); objeto('lamina', poe((v, M[1], M[2]), (0, 0, .62)), m_lamina('#101018', '#3a3a4a', '#e6e2ff')); objeto('soquete', solta([torno([(.055, .18), (.085, .22), (.075, .34), (.105, .50), (.085, .60), (.120, .68), (.03, .78)], 50, n=6)] + [aro((0, 0, z), .088, .022, 'z', 40, 10) for z in (.24, .46)]), fe)
    objeto('presas', solta([espinho((l * .07, 0, .50), (l * .46, 0, .92), .062, (l * .17, 0, -.05), 16, 14) for l in (-1, 1)] + [espinho((l * .06, 0, .40), (l * .30, -.02, .16), .040, (l * .09, 0, .05), 12, 10) for l in (-1, 1)]), _osso()); objeto('cristais', solta(_cacho((.02, -.06, .66), (.25, -.55, 1), .56, .085, 5, 3) + _cacho((-.05, -.05, .58), (-.8, -.5, .7), .36, .060, 3, 7) + _cacho((.05, .02, .44), (.9, -.2, .25), .26, .045, 3, 9)), _roxo(1.0)); objeto('haste', solta([raiz([(0, 0, .24), (.012, 0, -.5), (-.010, 0, -1.2), (0, 0, -1.90)], [.052, .050, .050, .046], 4, 4, .05, 3, .04, 24, 20)]), m_madeira('#08070a', '#2a2630', '#6c6478')); q = np.linspace(0, 1, 160); objeto('tiras', solta([tubo_malha_([(math.cos(x * 40) * .060, math.sin(x * 40) * .060, z0 - .42 * x) for x in q], [.014, .014], 7) for z0 in (-.35, -1.05)]), _couro()); objeto('pe', solta([ponta((0, 0, -1.84), (0, 0, -2.20), .058, .058, (0, 0, 0), (0, -1, 0), 16, 14), aro((0, 0, -1.84), .062, .022, 'z', 30, 8)]), fe)
    objeto('flamula', flamula((.045, -.02, .20), (.045, -.02, -.34), (1, 0, -.34), .98, 4), _pano()); objeto('letras', solta([m for k, (x, z) in enumerate(((.24, -.12), (.44, -.18))) for m in letra((x, -.115, z), (1, 0, -.3), (.2, 0, 1), .075, 5 + k, .010)]), m_luz('#a070ff', 1.6)); luz('POINT', (.1, -.5, .8), (0, 0, 0), .9, '#8a5cff', .1); gira_tudo(30); _luz_(); foto(arg('saida'), lado=-8, cima=5)


def gsn_armadura():
    """Peitoral Vazio: está em pé, está em guarda, e não tem ninguém dentro"""
    fe = _aco(); ra = lambda t: .255 * (1 + .42 * lascas(t * .9, 4, 4)) ; c = (.20, .06); dentro = lambda x, y, z: (y < 0) & (np.hypot(x - c[0], (z - c[1]) * .92) < ra(np.arctan2(z - c[1], x - c[0]))); P_ = corta_faces(peito(), lambda x, y, z: ~dentro(x, y, z)); objeto('peito', solta([P_, costas()], 0), fe); th = np.linspace(0, 2 * PI, 90); pt = lambda t, k=1.0, o=.02: no_tronco(float(np.arcsin(np.clip((c[0] + math.cos(t) * ra(t) * k) / .86, -1, 1))), c[1] + math.sin(t) * ra(t) * k / .92, o); objeto('beira', solta([tubo_malha_([pt(t) for t in th], [.020, .020], 8)]), m_ferro('#16161e', '#4c4a5c', '#f0ecff')); B = []
    for k, t in enumerate(np.linspace(.2, 2 * PI + .2, 9, endpoint=False)): a, b = pt(t, 1.0, .02), pt(t + .10, 1.0, .02); d = (pt(t, 1.35, .30) - a); B.append(ponta(tuple(a), tuple(a + d * (.55 + .25 * (k % 2))), .060, .020, (0, -.03, 0), (0, -1, 0), 14, 12, 1.0, .9))
    objeto('petalas', solta(B), fe); objeto('rachas', solta([no_peito([(.25 + .42 * math.cos(a), .06 + .36 * math.sin(a)), (.25 + .60 * math.cos(a + .12), .06 + .52 * math.sin(a + .12)), (.25 + .80 * math.cos(a), .06 + .66 * math.sin(a))], [.012, .008, .002], .052) for a in (2.5, 3.4, 4.3, 5.6)]), m_breu()); G = placa(np.array([[(math.sin(a) * r, -math.cos(a) * r * .84 + .02, z - .07 * math.cos(a)) for a in np.linspace(0, 2 * PI, 90, endpoint=False)] for r, z in ((.57, .72), (.49, .80), (.45, .88), (.47, .95))][::-1]), .034, True); objeto('gola', G, fe); objeto('ombros', solta(ombreira(1, (.56, .60, .44), 5) + ombreira(-1, (.56, .60, .44), 5), 0), fe); S = []
    for l in (-1, 1): S += [espinho((l * x, y, z), (l * (x + dx), y - .02, z + h), r, (l * dx * .3, 0, -.02), 16, 12) for x, y, z, dx, h, r in ((.70, -.08, .80, .10, .56, .085), (.94, -.06, .72, .30, .62, .090), (1.14, -.02, .52, .46, .36, .075))]
    objeto('ossos', solta(S), _osso()); raio = lambda z: (.60 + .10 * (-.78 - z), .42 + .12 * (-.78 - z)); objeto('fraldas', solta([lamina(g, -.80, -1.40, raio, 21, .36, .14, .036) for g in (-52, -128, -12, -168)], 0), fe); cinto_(_couro()); objeto('tira', placa(np.array([[((u) * (.20 + .03 * v), -.49 - .10 * v - .03 * math.sin(u * 3 + v * 4), -.80 - 1.02 * v * (1 - .10 * lascas(np.array(u * 2.0), 3, 5))) for u in np.linspace(-1, 1, 40)] for v in np.linspace(0, 1, 40)]), .018), _pano()); objeto('letras', solta([m for k in range(3) for m in letra((0, -.585 - .035 * k, -1.02 - .22 * k), (1, 0, 0), (0, 0, 1), .070, 21 + k, .010)]), m_luz('#a070ff', 1.5)); objeto('cristais', solta(_cacho((-.62, -.30, .74), (-.25, -.45, 1), .42, .070, 4, 3) + _cacho((.52, -.46, -.34), (.5, -1, .25), .24, .045, 3, 6)), _roxo(1.0)); luz('POINT', (.05, .08, .02), (0, 0, 0), 5.0, '#8a50ff', .15); _luz_(); foto(arg('saida'), lado=-14, cima=8)


def gsn_luvas():
    """Manoplas de Seiva Negra: escorreram por dentro e nunca secaram"""
    fe = _aco(.018); L = mao_de_chapas(1.02); D = ossos_da_mao(); S, C = [], []; rs = np.random.RandomState(5)
    for k in range(9): a = -1.6 + 3.2 * k / 8; o = np.array((math.sin(a), -math.cos(a), 0)); h = rs.uniform(.30, .74); R = .385; b = o * R + (0, .01, .74); S += [tubo_([tuple(b + (0, 0, .02)), tuple(o * (R - .01) + (0, .01, .74 - h * .4)), tuple(o * (R - .10 * h) + (0, .01, .74 - h))], [.070, .050, .034], 12, 8), (lambda v, f, at, p=tuple(o * (R - .10 * h) + (0, .01, .74 - h)): (v * (1, .8, 1.5) + p, f, {}))(*bolota_(.050, 18, 14))]
    S += [poe(aro((0, 0, 0), .372, .050, 'z', 80, 12), (0, .01, .735))]
    for p, r in D: S += goteja(p[3] + (0, -.01, -.02), rs.uniform(.16, .34), r * .55, int(r * 1e4)); S.append((lambda v, f, at: (v * np.array((r * 1.25, r * 1.25, r * 1.6)) + p[3], f, {}))(*bolota_(1.0, 20, 14)))
    for k, (x, z) in enumerate(((-.13, -.18), (.03, -.24), (.16, -.14))): C += _cacho((x, -.19, z), (x * 1.5, -1, .8), .20 + .05 * (k % 2), .045, 3, 11 + k)
    C += _cacho((.22, -.24, .46), (.6, -.9, .7), .34, .060, 4, 5); par_de_luvas([([luva_base(None)], _couro(), 0), (L, fe, 0), (S, m_liso('#040108', .05), 0), (C, _roxo(1.0), 0)], boca=(.335, .72)); _luz_(1.05); foto(arg('saida'), lado=-10, cima=9)


def gsn_botas():
    """Botas da Última Ronda: a volta era sempre para o mesmo lado, e gastou só esse"""
    fe = _aco(.018); L = bota_de_placas(None, lames=7); L[-1] = joelheira(); gasto = lambda x, y, z: x < .075 + .075 * lascas(z * 2.1 + y * 1.3, 3, 5) - .05 * (z > .9); N_ = [corta_faces(m, gasto) for m in L]; b = bota_base(); bei = []
    for m in L[:2]: v = np.asarray(m[0]); s = (v[:, 0] > .10) & (v[:, 0] < .155) & (v[:, 1] < .06); bei.append(v[s])
    R = [raiz([(.262 - .03 * h, -.06 + .10 * math.sin(k * 2.0), .30 + .24 * k), (.275, -.02, .38 + .24 * k), (.262, .05, .47 + .24 * k)], [.004, .010, .003], k, 4, .1, 2, .05, 8, 8) for k, h in enumerate((0, 1, 0))]; C = _cacho((-.10, -.30, .96), (-.3, -1, .9), .30, .055, 4, 4) + _cacho((-.12, -.50, .02), (-.4, -.8, 1), .22, .040, 3, 8)
    par_de_botas([([b, sola()], m_couro('#1a1210', '#4c382c', '#c09a78', (.30, .55)), 0), (N_, fe, 0), ([cano((0, .05, 1.02), (0, .05, 1.14), .262, .268, (0, -1, 0), 0, 0, 0, 1, 10, 60, .03)], _couro(), 0), (R, m_ferro('#3a3840', '#b4b0c0', '#ffffff', rug=(.10, .22)), 0), (C, _roxo(1.0), 0), ([espinho((-.05, -.36, 1.20), (-.10, -.62, 1.58), .070, (0, -.04, -.05), 14, 12)], _osso(), 0)]); _luz_(); foto(arg('saida'), lado=18, cima=8)
