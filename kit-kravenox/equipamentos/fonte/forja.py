# A forja dos equipamentos do MMO (25/12/2026): materiais gastos, luz de vitrine escura e peças que se repetem (caveira, corrente, pedra,
# coroa). O Rone, sobre os desenhos anteriores: "não tá muito infantil isso". A régua são os ícones antigos do jogo: metal gravado, couro, osso velho.
#   $PY conjuntos.py --peca=coroa_sepulcral --saida=/tmp/e/coroa_sepulcral.png [--px=512 --am=48]
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'herois', 'fonte'))
from placas import *
import mathutils


# ---------------------------------------------------------------- materiais: todo metal tem risco, sujeira no fundo e quina gasta
def ao(m, dist=.22, am=6): return m.no('AmbientOcclusion', {'Distance': dist}, samples=am).outputs['AO']
def pos(m): return m.no('NewGeometry').outputs['Position']
def riscos(m, esc=9.0, fino=.012, quanto=.5):
    """riscos finos e curtos, cada mancha numa direção: 1 no risco"""
    L = []
    for k, (g, s) in enumerate((((.4, .2, 1.1), 1.0), ((-.9, .7, .5), 1.6), ((1.3, -.6, 2.2), 2.3))):
        v = m.no('Mapping', {'Vector': pos(m), 'Rotation': g, 'Scale': (esc * s, esc * s, esc * .16 * s)}).outputs[0]; n = m.no('TexNoise', {'Vector': v, 'Scale': 3.2, 'Detail': 1}).outputs[0]; L.append(m.conta('MULTIPLY', m.faixa(m.conta('ABSOLUTE', m.conta('SUBTRACT', n, .5)), fino, .0), m.faixa(m.barulho(4.5 + k, 4, .6, .6 * k), .52, .64)))
    return m.conta('MAXIMUM', m.conta('MAXIMUM', L[0], L[1]), L[2])


def m_ferro(c0='#16181c', c1='#33373e', quina='#b9c0ca', sujo='#050506', fio=None, rug=(.26, .50), f_fio=.030, ferrugem=0.0, c_fer='#5a2a12', ouro_velho=False, brilho=None, metal=1.0):
    """ferro ou aço usado. fio = cor da beirada (onde a peça tem o atributo 'borda'); brilho = (cor, força) no filete gravado"""
    m = Material('ferro'); n1, n2 = m.barulho(3.2, 8, .64, .5), m.barulho(26, 7, .68); q, o, r = m.quina(), ao(m), riscos(m); d = m.atributo('borda'); x = m.mistura(m.faixa(n1, .30, .70), cor(c0), cor(c1)); x = m.mistura(m.conta('MULTIPLY', m.faixa(m.barulho(1.3, 5, .6, .8), .42, .66), .45), x, cor(quina)); fil = None
    if fio: e = m.faixa(d, f_fio, f_fio - .006); fil = m.conta('MULTIPLY', m.faixa(d, f_fio + .018, f_fio + .024), m.faixa(d, f_fio + .040, f_fio + .034)); x = m.mistura(e, x, m.mistura(m.faixa(n1, .3, .7), cor(fio), m.mistura(.45, cor(fio), cor('#1a0f06')))); x = m.mistura(m.conta('MULTIPLY', fil, .85), x, cor(sujo))
    cq = m.mistura(e, cor(quina), cor('#' + ''.join('%02x' % int(int(fio[k:k + 2], 16) * .42 + 255 * .58) for k in (1, 3, 5)))) if fio else cor(quina); x = m.mistura(m.conta('MULTIPLY', m.faixa(q, .508, .580), m.faixa(n2, .34, .64, .25, .95)), x, cq); x = m.mistura(m.conta('MULTIPLY', r, .16), x, cq); su = m.faixa(o, .25, .92, .96, 0); x = m.mistura(su, x, cor(sujo))
    if ferrugem: fe = m.conta('MULTIPLY', m.faixa(m.conta('ADD', m.barulho(2.0, 8, .7, .8), m.conta('MULTIPLY', o, -.22)), .36, .50), ferrugem); x = m.mistura(fe, x, m.mistura(m.barulho(18, 6, .7), cor(c_fer), cor('#120804')))
    else: fe = 0.0
    alt = m.conta('ADD', m.conta('MULTIPLY', n2, .30), m.conta('MULTIPLY', r, -.35)); alt = m.conta('SUBTRACT', alt, m.conta('MULTIPLY', fil, 1.1)) if fil else alt
    ent = {'Base Color': x, 'Metallic': m.conta('SUBTRACT', metal, m.conta('MULTIPLY', fe, .75)) if ferrugem else metal, 'Roughness': m.conta('ADD', m.faixa(m.barulho(7, 7, .66), .3, .7, *rug), m.conta('MULTIPLY', su, .3)), 'Normal': m.relevo(alt, .42, .012), 'Specular IOR Level': .5}
    if brilho and fil: ent.update({'Emission Color': cor(brilho[0]), 'Emission Strength': m.conta('MULTIPLY', fil, brilho[1])})
    return m.liga(m.no('BsdfPrincipled', ent).outputs[0])


def m_lamina(c0='#1a1d22', c1='#4a5058', gume='#dfe6ee', sujo='#060608', aceso=None, sangue=0.0):
    """aço de arma: escuro no corpo, polido no gume ('comp' = 1 no fio), com riscos e a gravação ('sulco' = 1) mais funda"""
    m = Material('lamina'); s, g = m.atributo('comp'), m.atributo('sulco'); n1, r = m.barulho(3.4, 8, .66, .6), riscos(m, 12.0, .010, .7); x = m.mistura(m.faixa(n1, .3, .7), cor(c0), cor(c1)); f = m.faixa(m.conta('ADD', s, m.conta('MULTIPLY', m.barulho(14, 6, .7), .10)), .70, .80); x = m.mistura(f, x, m.mistura(m.faixa(m.barulho(20, 5, .6), .3, .7), cor(gume), cor(c1))); x = m.mistura(m.conta('MULTIPLY', r, .5), x, cor(gume)); x = m.mistura(m.faixa(ao(m), .2, .9, .9, 0), x, cor(sujo)); x = m.mistura(m.conta('MULTIPLY', g, .92), x, cor(sujo))
    if sangue: x = m.mistura(m.conta('MULTIPLY', m.faixa(m.conta('ADD', m.barulho(3, 8, .7, 1.0), m.conta('MULTIPLY', s, .16)), .58, .66), sangue), x, cor('#3a0406'))
    ent = {'Base Color': x, 'Metallic': 1.0, 'Roughness': m.conta('SUBTRACT', m.faixa(m.barulho(9, 7, .66), .3, .7, .26, .46), m.conta('MULTIPLY', f, .10)), 'Normal': m.relevo(m.conta('SUBTRACT', m.conta('MULTIPLY', m.barulho(30, 6, .7), .25), m.conta('ADD', m.conta('MULTIPLY', g, 1.3), m.conta('MULTIPLY', r, .3))), .5, .012)}
    if aceso: ent.update({'Emission Color': cor(aceso[0]), 'Emission Strength': m.conta('MULTIPLY', m.conta('MULTIPLY', g, m.faixa(m.barulho(2.2, 3, .5), .40, .62)), aceso[1])})
    return m.liga(m.no('BsdfPrincipled', ent).outputs[0])


def m_ouro(c0='#5a3a12', c1='#b8863a', quina='#ffe2a0', sujo='#140c05', zinabre=.5, c_zin='#2f6a58', rug=(.20, .42)):
    """ouro ou bronze velho: fosco no fundo, polido na quina, com zinabre onde a mão não alcança"""
    m = Material('ouro'); n1, n2 = m.barulho(4.0, 8, .66, .6), m.barulho(24, 7, .7); q, o, r = m.quina(), ao(m), riscos(m, 11.0); x = m.mistura(m.faixa(n1, .28, .70), cor(c0), cor(c1)); x = m.mistura(m.faixa(q, .505, .57), x, cor(quina)); x = m.mistura(m.conta('MULTIPLY', r, .4), x, cor(quina)); su = m.faixa(o, .20, .88, .95, 0); x = m.mistura(su, x, cor(sujo))
    z = m.conta('MULTIPLY', m.faixa(m.conta('ADD', m.barulho(3.0, 8, .72, .9), m.conta('MULTIPLY', o, -.30)), .24, .40), zinabre); x = m.mistura(z, x, m.mistura(m.barulho(30, 6, .7), cor(c_zin), cor('#0c1f1a')))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Metallic': m.conta('SUBTRACT', 1.0, m.conta('MULTIPLY', z, .85)), 'Roughness': m.conta('ADD', m.faixa(m.barulho(8, 7, .66), .3, .7, *rug), m.conta('MULTIPLY', m.conta('MAXIMUM', su, z), .35)), 'Normal': m.relevo(m.conta('ADD', m.conta('MULTIPLY', n2, .35), m.conta('MULTIPLY', z, .5)), .45, .012)}).outputs[0])


def m_osso_velho(c0='#4a3a20', c1='#a8966a', claro='#f6ecd0', fundo='#0c0703', musgo=.0, c_musgo='#39401c', aceso=None, esc=1.0):
    """osso de séculos: marfim sujo, preto nas cavidades, trincas finas. esc = quanto a textura encolhe (3 ou 4 para ossinho)"""
    m = Material('osso'); n1, n2, n3 = m.barulho(2.6 * esc, 9, .70, .8), m.barulho(34 * esc, 7, .72), m.barulho(9 * esc, 8, .74, 1.6); q, o = m.quina(), ao(m, .34 / esc, 8); x = m.mistura(m.faixa(n1, .34, .64), cor(c0), cor(c1)); x = m.mistura(m.conta('MULTIPLY', m.faixa(n3, .48, .66), .75), x, m.mistura(.5, cor(c0), cor(fundo))); x = m.mistura(m.conta('MULTIPLY', m.faixa(q, .505, .56), m.faixa(n2, .3, .6, .3, .95)), x, cor(claro))
    v = m.no('TexVoronoi', {'Vector': m.no('VectorMath', {0: pos(m), 1: m.no('VectorMath', {0: m.no('TexNoise', {'Scale': 2.4 * esc, 'Detail': 5}).outputs[1], 1: (.55 / esc,) * 3}, operation='MULTIPLY').outputs[0]}, operation='ADD').outputs[0], 'Scale': 1.7 * esc}, feature='DISTANCE_TO_EDGE').outputs['Distance']; tr = m.conta('MULTIPLY', m.faixa(v, .014, .0), m.faixa(m.barulho(1.3 * esc, 2, .5), .46, .54)); x = m.mistura(m.conta('MULTIPLY', tr, .9), x, cor(fundo)); su = m.faixa(o, .16, .94, .98, 0); x = m.mistura(su, x, cor(fundo))
    if musgo: x = m.mistura(m.conta('MULTIPLY', m.faixa(m.conta('ADD', m.barulho(2.2 * esc, 8, .7, .8), m.conta('MULTIPLY', o, -.2)), .34, .46), musgo), x, cor(c_musgo))
    ent = {'Base Color': x, 'Roughness': m.faixa(n2, .3, .7, .40, .70), 'Subsurface Weight': .04, 'Normal': m.relevo(m.conta('SUBTRACT', m.conta('ADD', m.conta('MULTIPLY', n2, .45), m.conta('MULTIPLY', n3, .8)), m.conta('MULTIPLY', tr, 1.2)), .55, .016 / esc)}
    if aceso: ent.update({'Emission Color': cor(aceso[0]), 'Emission Strength': m.conta('MULTIPLY', m.conta('POWER', m.atributo('aceso'), 1.7), m.conta('MULTIPLY', m.faixa(m.barulho(7 * esc, 4, .6), .3, .7, .4, 1.2), aceso[1]))})
    return m.liga(m.no('BsdfPrincipled', ent).outputs[0])


def m_pedra(c0, c1, luz_=.25, rug=.03):
    """pedra lapidada: quase preta de frente, com fogo da cor nas facetas viradas e uma névoa por dentro"""
    m = Material('pedra'); f = m.no('LayerWeight', {'Blend': .30}).outputs['Facing']; g = m.conta('FRACT', m.conta('ADD', m.no('VectorMath', {0: m.no('NewGeometry').outputs['True Normal'], 1: (3.1, 5.7, 2.3)}, operation='DOT_PRODUCT').outputs['Value'], 7.0)); x = m.mistura(m.conta('MULTIPLY', m.faixa(m.barulho(5, 6, .62, 1.4), .34, .70), m.faixa(g, 0, 1, .25, 1.0)), cor(c0), cor(c1)); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': rug, 'IOR': 1.9, 'Coat Weight': 1.0, 'Coat Roughness': .01, 'Transmission Weight': .15, 'Emission Color': cor(c1), 'Emission Strength': m.conta('MULTIPLY', m.conta('POWER', g, 2.0), luz_)}).outputs[0])


def m_couro(c0='#120c08', c1='#33231a', quina='#7a5a40', rug=(.45, .72)):
    m = Material('couro'); n1, n2 = m.barulho(4, 7, .62, .5), m.barulho(46, 6, .66); x = m.mistura(m.faixa(n1, .3, .7), cor(c0), cor(c1)); x = m.mistura(m.faixa(m.quina(), .51, .58, 0, .8), x, cor(quina)); x = m.mistura(m.faixa(ao(m), .2, .9, .9, 0), x, cor('#030202')); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(n2, .3, .7, *rug), 'Normal': m.relevo(n2, .55, .012)}).outputs[0])


def m_tecido(c0, c1, claro, rug=.9, trama=70):
    m = Material('tecido'); p = m.no('SeparateXYZ', {'Vector': pos(m)}).outputs; t = m.conta('MULTIPLY', m.conta('SINE', m.conta('MULTIPLY', p[2], trama * 2)), m.conta('SINE', m.conta('MULTIPLY', m.conta('ADD', p[0], m.conta('MULTIPLY', p[1], .7)), trama * 2))); n = m.barulho(5, 8, .66, .5); x = m.mistura(m.faixa(n, .3, .7), cor(c0), cor(c1)); x = m.mistura(m.faixa(m.quina(), .505, .56, 0, .7), x, cor(claro)); x = m.mistura(m.faixa(ao(m), .2, .9, .92, 0), x, cor('#020203')); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': rug, 'Sheen Weight': .25, 'Normal': m.relevo(m.conta('ADD', m.conta('MULTIPLY', t, .25), m.barulho(30, 6, .7)), .4, .010)}).outputs[0])


def m_espinho(c0='#0f0807', c1='#4a1c16', c2='#d8a088', rug=(.34, .60)):
    """espinho vivo: preto na raiz, vermelho no meio, claro na ponta ('comp' vai de 0 a 1), com fibras ao comprido"""
    m = Material('espinho'); t = m.atributo('comp'); n = m.barulho(16, 7, .7, .6); k = m.conta('ADD', t, m.conta('MULTIPLY', m.conta('SUBTRACT', n, .5), .35)); x = m.mistura(m.faixa(k, .05, .60), cor(c0), cor(c1)); x = m.mistura(m.faixa(k, .70, 1.05), x, cor(c2)); x = m.mistura(m.faixa(ao(m, .16), .2, .9, .92, 0), x, cor('#040202')); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(n, .3, .7, *rug), 'Coat Weight': .25, 'Coat Roughness': .25, 'Normal': m.relevo(m.conta('ADD', n, m.conta('MULTIPLY', m.atributo('sulco'), .5)), .6, .014)}).outputs[0])


def m_rocha(c0='#2a2624', c1='#6e6660', claro='#bdb2a6', fundo='#090706', musgo=.0, c_musgo='#3c4420', esc=1.0):
    """pedra talhada: grão, marca de cinzel e lasca clara na quina"""
    m = Material('rocha'); n1, n2, n3 = m.barulho(2.2 * esc, 9, .70, .6), m.barulho(38 * esc, 8, .76), m.barulho(9 * esc, 8, .72, 1.2); q, o = m.quina(), ao(m, .28 / esc, 8); x = m.mistura(m.faixa(n1, .32, .68), cor(c0), cor(c1)); x = m.mistura(m.conta('MULTIPLY', m.faixa(n3, .5, .7), .5), x, cor(c0)); x = m.mistura(m.conta('MULTIPLY', m.faixa(q, .505, .57), m.faixa(n2, .3, .62, .3, 1)), x, cor(claro)); x = m.mistura(m.faixa(o, .16, .94, .98, 0), x, cor(fundo))
    if musgo: x = m.mistura(m.conta('MULTIPLY', m.faixa(m.conta('ADD', m.barulho(2.6 * esc, 8, .7, .8), m.conta('MULTIPLY', o, -.2)), .32, .44), musgo), x, cor(c_musgo))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(n2, .3, .7, .70, .95), 'Normal': m.relevo(m.conta('ADD', m.conta('MULTIPLY', n2, .8), n3), .8, .022 / esc)}).outputs[0])


def m_papel(imagem=None, c0='#8a6a38', c1='#d9c08c', borda_='#4a2c10', f_tinta=.92):
    """folha velha; com imagem, o texto vem dela pelos atributos u e v (0 a 1)"""
    m = Material('papel'); n = m.barulho(3.0, 9, .68, .7); u, v = m.atributo('u'), m.atributo('v'); x = m.mistura(m.faixa(n, .3, .7), cor(c0), cor(c1)); b = m.conta('MINIMUM', m.conta('MINIMUM', u, m.conta('SUBTRACT', 1.0, u)), m.conta('MINIMUM', v, m.conta('SUBTRACT', 1.0, v))); x = m.mistura(m.faixa(m.conta('ADD', b, m.conta('MULTIPLY', m.conta('SUBTRACT', m.barulho(9, 7, .7), .5), .12)), .09, .0), x, cor(borda_))
    if imagem: im = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'desenhos', imagem), check_existing=True); im.colorspace_settings.name = 'Non-Color'; g = m.no('TexImage', {'Vector': m.no('CombineXYZ', {'X': u, 'Y': v}).outputs[0]}, image=im, extension='EXTEND', interpolation='Cubic').outputs[0]; x = m.mistura(m.conta('MULTIPLY', m.faixa(g, .1, .6), f_tinta), x, cor('#120a05'))
    x = m.mistura(m.faixa(ao(m, .12), .2, .9, .85, 0), x, cor('#1a0e05')); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': .85, 'Normal': m.relevo(m.conta('ADD', m.barulho(28, 7, .7), m.conta('MULTIPLY', m.barulho(4, 5, .6, 1), 1.6)), .5, .014)}).outputs[0])


def m_pena(c0='#07080c', c1='#1c2030', brilho='#3a4a86', raiz_='#2a2622'):
    """pena de corvo: barba riscada ('sulco'), reflexo azulado de lado"""
    m = Material('pena'); f = m.no('LayerWeight', {'Blend': .55}).outputs['Facing']; s = m.atributo('sulco'); x = m.mistura(m.faixa(s, -1, 1), cor(c0), cor(c1)); x = m.mistura(m.conta('MULTIPLY', m.faixa(f, .25, .85), .75), x, cor(brilho)); x = m.mistura(m.faixa(m.barulho(6, 6, .6), .55, .75, 0, .5), x, cor(c0)); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': .38, 'Sheen Weight': .3, 'Normal': m.relevo(s, .55, .010)}).outputs[0])


def m_manchado(z0, z1, c0='#23140b', c1='#5e3a22', quina='#a87a50', eixo=2, direcao=1):
    """couro de encadernação que a tinta subiu: seco de um lado, preto e molhado do outro (entre z0 e z1)"""
    m = Material('manchado'); p = m.no('SeparateXYZ', {'Vector': pos(m)}).outputs[eixo]; n1, n2 = m.barulho(4, 7, .62, .5), m.barulho(46, 6, .66); x = m.mistura(m.faixa(n1, .3, .7), cor(c0), cor(c1)); x = m.mistura(m.faixa(m.quina(), .51, .58, 0, .8), x, cor(quina)); k = m.faixa(m.conta('ADD', p, m.conta('MULTIPLY', m.conta('SUBTRACT', m.barulho(5, 7, .7, .8), .5), .55 * direcao)), z1, z0); x = m.mistura(k, x, cor('#030306')); x = m.mistura(m.faixa(ao(m), .2, .9, .9, 0), x, cor('#030202')); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.conta('SUBTRACT', m.faixa(n2, .3, .7, .45, .72), m.conta('MULTIPLY', k, .40)), 'Coat Weight': m.conta('MULTIPLY', k, .9), 'Coat Roughness': .05, 'Normal': m.relevo(n2, .5, .012)}).outputs[0])


def m_tinta(): return m_liso('#020205', .06)
def m_mostrador():
    """a face do relógio: esmalte amarelado, algarismos e trincas; usa u e v"""
    m = Material('mostrador'); im = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'desenhos', 'relogio.png'), check_existing=True); im.colorspace_settings.name = 'Non-Color'; u, v = m.atributo('u'), m.atributo('v'); g = m.no('TexImage', {'Vector': m.no('CombineXYZ', {'X': u, 'Y': v}).outputs[0]}, image=im, extension='EXTEND', interpolation='Cubic').outputs[0]; x = m.mistura(m.faixa(m.barulho(3, 8, .7, .6), .3, .7), cor('#8a7448'), cor('#d8c698')); d = m.no('TexVoronoi', {'Vector': m.no('CombineXYZ', {'X': m.conta('MULTIPLY', u, 4.0), 'Y': m.conta('MULTIPLY', v, 4.0)}).outputs[0], 'Scale': 1.0}, feature='DISTANCE_TO_EDGE').outputs['Distance']; x = m.mistura(m.conta('MULTIPLY', m.faixa(d, .014, .0), .7), x, cor('#2a1a0a')); x = m.mistura(m.faixa(g, .2, .7), x, cor('#0c0806')); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': .35, 'Coat Weight': .6, 'Coat Roughness': .05}).outputs[0])


def m_prata(c0='#4c515c', c1='#a4abb8', quina='#ffffff', sujo='#07080d', rug=(.14, .32), fio=None, f_fio=.026): return m_ferro(c0, c1, quina, sujo, fio, rug, f_fio)
def m_ceu(c0='#03050f', c1='#101a48', nevoa='#4a3a9a', estrela=5.0, esc=1.0, liso_=False):
    """pano feito de noite: azul fundo, uma névoa e estrelas de três tamanhos"""
    m = Material('ceu'); n = m.barulho(1.6 * esc, 8, .64, 1.2); x = m.mistura(m.faixa(n, .34, .66), cor(c0), cor(c1)); x = m.mistura(m.faixa(m.barulho(1.1 * esc, 7, .6, 2.0), .54, .74, 0, .8), x, cor(nevoa)); L = []
    for s, r, k in ((7, .075, 1.0), (15, .095, .8), (30, .120, .5)): d = m.no('TexVoronoi', {'Vector': pos(m), 'Scale': s * esc}, feature='F1').outputs['Distance']; L.append(m.conta('MULTIPLY', m.conta('MULTIPLY', m.faixa(d, r, r * .3), m.faixa(m.barulho(s * esc * .43, 2, .5), .44, .54)), k))
    e = m.conta('ADD', m.conta('ADD', L[0], L[1]), L[2]); x = m.mistura(m.faixa(ao(m), .2, .95, .8, 0), x, cor('#010208')); return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': .18 if liso_ else .62, 'Sheen Weight': 0 if liso_ else .08, 'Coat Weight': 1.0 if liso_ else 0, 'Coat Roughness': .03, 'Emission Color': m.mistura(m.conta('MULTIPLY', e, 1.0, prende=True), x, cor('#dfe8ff')), 'Emission Strength': m.conta('ADD', .34, m.conta('MULTIPLY', e, estrela)), 'Normal': m.relevo(m.barulho(30, 6, .7), .15, .008)}).outputs[0])


def m_espelho(c='#aeb8cc', trinca=False):
    """espelho antigo: reflete o escuro da sala e tem manchas na borda"""
    m = Material('espelho'); n = m.barulho(5, 8, .7, .8); return m.liga(m.no('BsdfPrincipled', {'Base Color': m.mistura(m.faixa(n, .52, .74, 0, .8), cor(c), cor('#14161e')), 'Metallic': 1.0, 'Roughness': m.faixa(n, .4, .75, .015, .25)}).outputs[0])


def m_porcelana(c0='#c9c3b8', c1='#f1eee8', ouro_='#e2a93c', larg=.012, esc=1.5, fio=.022, cru=None):
    """porcelana branca remendada com ouro: as trincas são de metal. cru = (eixo, de, até): onde a peça ainda é pedra por terminar"""
    m = Material('porcelana'); p = m.no('VectorMath', {0: pos(m), 1: m.no('VectorMath', {0: m.no('TexNoise', {'Scale': 2.0 * esc, 'Detail': 4}).outputs[1], 1: (.45 / esc,) * 3}, operation='MULTIPLY').outputs[0]}, operation='ADD').outputs[0]; v = m.no('TexVoronoi', {'Vector': p, 'Scale': esc}, feature='DISTANCE_TO_EDGE').outputs['Distance']; g = m.conta('MULTIPLY', m.faixa(v, larg, larg * .4), m.faixa(m.barulho(1.0 * esc, 2, .5), .38, .46)); d = m.atributo('borda'); g = m.conta('MAXIMUM', g, m.faixa(d, fio, fio - .005)) if fio else g; x = m.mistura(m.faixa(m.barulho(1.4, 7, .6, .5), .3, .7), cor(c0), cor(c1)); fi = m.no('TexVoronoi', {'Vector': p, 'Scale': esc * 5}, feature='DISTANCE_TO_EDGE').outputs['Distance']; x = m.mistura(m.conta('MULTIPLY', m.faixa(fi, .030, .0), .28), x, cor('#6a6258')); x = m.mistura(m.faixa(ao(m), .15, .95, .75, 0), x, cor('#3a342c')); x = m.mistura(g, x, cor(ouro_)); r = m.mistura(g, .12, .22) if False else m.conta('ADD', .11, m.conta('MULTIPLY', g, .10)); alt = m.conta('MULTIPLY', g, .7); met = g
    if cru: k = m.faixa(m.conta('ADD', m.no('SeparateXYZ', {'Vector': pos(m)}).outputs[cru[0]], m.conta('MULTIPLY', m.conta('SUBTRACT', m.barulho(4, 6, .65), .5), .30)), cru[1], cru[2]); n2 = m.barulho(30, 8, .76); x = m.mistura(k, x, m.mistura(m.faixa(m.barulho(5, 8, .7), .3, .7), cor('#8e877c'), cor('#c9c2b6'))); r = m.conta('ADD', r, m.conta('MULTIPLY', k, .75)); alt = m.conta('ADD', alt, m.conta('MULTIPLY', k, m.conta('ADD', n2, m.barulho(11, 5, .6)))); met = m.conta('MULTIPLY', g, m.conta('SUBTRACT', 1.0, k))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Metallic': met, 'Roughness': r, 'Coat Weight': .6 if not cru else 0, 'Coat Roughness': .03, 'Subsurface Weight': .05, 'Normal': m.relevo(alt, .5, .012)}).outputs[0])


def m_quitina(c0='#050406', c1='#1e1217', fio='#7a2c34', rug=(.14, .34), esc=1.0):
    """casca de bicho: preta, molhada, avermelhada onde é fina, com estrias"""
    m = Material('quitina'); n1, n2 = m.barulho(3.2 * esc, 8, .66, .7), m.barulho(22 * esc, 7, .7, .8); f = m.no('LayerWeight', {'Blend': .40}).outputs['Facing']; q = m.quina(); x = m.mistura(m.faixa(n1, .32, .68), cor(c0), cor(c1)); x = m.mistura(m.conta('MULTIPLY', m.faixa(q, .505, .57), .85), x, cor(fio)); x = m.mistura(m.conta('MULTIPLY', m.faixa(f, .45, 1.0), .55), x, cor(fio)); d = m.atributo('borda'); x = m.mistura(m.faixa(d, .030, .0, 0, .8), x, cor(fio)); x = m.mistura(m.faixa(ao(m), .2, .9, .95, 0), x, cor('#010101'))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Roughness': m.faixa(n2, .3, .7, *rug), 'Coat Weight': .9, 'Coat Roughness': .10, 'Normal': m.relevo(m.conta('ADD', n2, m.conta('MULTIPLY', m.barulho(60 * esc, 4, .6), .4)), .45, .012 / esc)}).outputs[0])


def m_brasa(c0='#0a0809', c1='#2a2528', fogo=('#d02a04', '#ff9a2a'), larg=.05, esc=1.7, forca=1.6, onde=None, cinza=.35, metal=0.0, rug=(.45, .85), quina='#8a8486', espec=.5):
    """crosta queimada com brasa nas rachaduras; onde = (eixo, frio, quente) concentra o calor numa ponta"""
    m = Material('brasa'); v = m.no('VectorMath', {0: pos(m), 1: m.no('VectorMath', {0: m.no('TexNoise', {'Scale': 2.4 * esc, 'Detail': 6, 'Roughness': .65}).outputs[1], 1: (.75 / esc,) * 3}, operation='MULTIPLY').outputs[0]}, operation='ADD').outputs[0]; d = m.no('TexVoronoi', {'Vector': v, 'Scale': esc}, feature='DISTANCE_TO_EDGE').outputs['Distance']; d2 = m.no('TexVoronoi', {'Vector': v, 'Scale': esc * 2.7}, feature='DISTANCE_TO_EDGE').outputs['Distance']; k = m.faixa(m.barulho(.9 * esc, 3, .5), .40, .60)
    if onde: k = m.conta('MULTIPLY', m.conta('ADD', .35, m.conta('MULTIPLY', k, .65)), m.faixa(m.no('SeparateXYZ', {'Vector': pos(m)}).outputs[onde[0]], onde[1], onde[2]))
    w = m.conta('MULTIPLY', k, larg); f = m.conta('SUBTRACT', w, d); r, r2 = m.faixa(f, -.010, .012), m.faixa(f, .0, larg * .8); r3 = m.conta('MULTIPLY', m.faixa(d2, .018, .0), k); n1, n2 = m.barulho(3.4, 8, .68, .6), m.barulho(24, 8, .74); q = m.quina(); x = m.mistura(m.faixa(n1, .3, .7), cor(c0), cor(c1)); x = m.mistura(m.conta('MULTIPLY', m.faixa(q, .505, .57), .8), x, cor(quina)); x = m.mistura(m.conta('MULTIPLY', m.faixa(m.barulho(5, 8, .72, .8), .52, .68), cinza), x, cor('#9a9496')); x = m.mistura(m.faixa(ao(m), .2, .9, .92, 0), x, cor('#020102')); d_ = m.atributo('borda'); x = m.mistura(m.faixa(d_, .026, .018, 0, .7), x, cor('#6a6468'))
    return m.liga(m.no('BsdfPrincipled', {'Base Color': x, 'Metallic': metal, 'Specular IOR Level': espec, 'Roughness': m.faixa(n2, .3, .7, *rug), 'Emission Color': m.mistura(r2, cor(fogo[0]), cor(fogo[1])), 'Emission Strength': m.conta('MULTIPLY', m.conta('ADD', m.conta('MULTIPLY', r, .7), m.conta('ADD', m.conta('MULTIPLY', r2, 1.0), m.conta('MULTIPLY', r3, .45))), forca), 'Normal': m.relevo(m.conta('SUBTRACT', m.conta('MULTIPLY', n2, .7), m.conta('MULTIPLY', r, 1.5)), .8, .03)}).outputs[0])


def m_liso(c, rug=.15, metal=0.0, verniz=1.0):
    """superfície lisa de uma cor só: esmalte, laca, vidro escuro"""
    m = Material('liso'); return m.liga(m.no('BsdfPrincipled', {'Base Color': cor(c), 'Roughness': rug, 'Metallic': metal, 'Coat Weight': verniz, 'Coat Roughness': .04}).outputs[0])


def m_breu(): m = Material('breu'); return m.liga(m.no('BsdfPrincipled', {'Base Color': cor('#020203'), 'Roughness': 1.0, 'Specular IOR Level': 0.0}).outputs[0])


# ---------------------------------------------------------------- luz de vitrine: o metal precisa ter o que refletir
def faixa_de_luz(p, alvo, forca, c, larg, alt):
    o = luz('AREA', p, alvo, forca, c, larg); o.data.shape = 'RECTANGLE'; o.data.size, o.data.size_y = larg, alt; return o


def vitrine(alvo=(0, 0, 0), t=1.0, forca=1.0, c_chave='#fff0dc', c_borda='#c2d0ec', c_borda2='#8fd8b0', mundo='#22252f', f_mundo=.55):
    """uma janela grande em cima à esquerda, um fio de luz fria à direita por trás e outro da cor do conjunto à esquerda. t = tamanho da peça"""
    A = np.array(alvo, float); p = lambda x, y, z: tuple(A + np.array((x, y, z)) * t); k = forca * t * t
    faixa_de_luz(p(-2.8, -3.8, 4.0), alvo, 430 * k, c_chave, 2.4 * t, 2.4 * t); faixa_de_luz(p(-3.8, -2.4, .6), alvo, 90 * k, '#e8ecff', .8 * t, 3.4 * t); faixa_de_luz(p(1.6, -4.6, 1.0), alvo, 60 * k, '#c8d4ff', 3.0 * t, 3.0 * t); faixa_de_luz(p(3.4, 1.7, 1.6), alvo, 360 * k, c_borda, .7 * t, 3.6 * t); faixa_de_luz(p(-3.2, 2.9, .8), alvo, 100 * k, c_borda2, .4 * t, 3.2 * t); faixa_de_luz(p(0, 1.4, 4.4), alvo, 190 * k, '#ffffff', 2.6 * t, .8 * t)
    w = bpy.data.worlds.new('mundo'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; fu = nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground'); co, se, mp, ra = (nt.nodes.new('ShaderNode' + x) for x in ('TexCoord', 'SeparateXYZ', 'MapRange', 'ValToRGB')); mp.inputs[1].default_value, mp.inputs[2].default_value = -1, 1
    for a, b in ((co.outputs['Generated'], se.inputs[0]), (se.outputs[2], mp.inputs[0]), (mp.outputs[0], ra.inputs[0]), (ra.outputs[0], fu.inputs[0])): nt.links.new(a, b)
    e = ra.color_ramp.elements; e.new(.5); e.new(.62)
    for x, (h, c) in zip(e, ((0, '#050506'), (.47, mundo), (.56, '#8a94ac'), (1, '#0e1016'))): x.position = h; x.color = cor(c)
    fu.inputs[1].default_value = f_mundo


# ---------------------------------------------------------------- peças que se repetem
def solta(L, comp=0.0):
    """junta malhas que não têm os mesmos atributos"""
    R = []
    for p in L: a = p[2] if len(p) > 2 else {}; n = len(p[0]); R.append((np.asarray(p[0], F), np.asarray(p[1]), {k: np.asarray(a.get(k, np.full(n, comp if k == 'comp' else 9.0 if k == 'borda' else 0.0)), F) for k in ('comp', 'borda', 'sulco', 'aceso', 'u', 'v')}))
    return junta(R)


def poe(m, lugar=(0, 0, 0), giro=(0, 0, 0), esc=1.0):
    """gira (graus, em x, y e z), aumenta e leva para o lugar"""
    M = np.array(mathutils.Euler([math.radians(g) for g in giro], 'XYZ').to_matrix(), F); return ((np.asarray(m[0], F) * esc) @ M.T + np.array(lugar, F), m[1], m[2] if len(m) > 2 else {})


def espelho(m): v = np.asarray(m[0]).copy(); v[:, 0] *= -1; return v, np.asarray(m[1])[:, ::-1], m[2] if len(m) > 2 else {}


def cranio(passo=.0115, mandibula=True, abre=.05, dentes=True, trinca=7):
    """caveira com anatomia de gente: uns 2,2 de altura, olhando para -y. Vem com o atributo 'aceso' no fundo das órbitas"""
    V = Volume((-.92, -1.16, -1.40 if mandibula else -.86), (.92, 1.16, 1.22), passo); G = lambda g, e='y': np.array(mathutils.Matrix.Rotation(math.radians(g), 3, e.upper()), F)
    V.bola((0, .20, .50), (.70, .87, .62), .02); V.bola((0, -.27, .56), (.59, .50, .47), .22); V.bola((0, .62, .22), (.44, .42, .40), .18); V.bola((0, -.24, .02), (.50, .50, .46), .16); V.bola((0, .02, -.36), (.38, .46, .30), .16)      # o crânio, a testa, a nuca, o miolo do rosto e a base
    for l in (-1, 1): V.bola((.89 * l, -.44, .14), (.19, .30, .32), .16, True)                                                                                 # as têmporas
    V.tubo([(-.56, -.53, .26), (-.40, -.70, .355), (-.17, -.81, .300), (0, -.82, .225), (.17, -.81, .300), (.40, -.70, .355), (.56, -.53, .26)], [.030, .044, .056, .050, .056, .044, .030], .15)      # as sobrancelhas
    V.bola((0, -.50, -.34), (.36, .38, .33), .14); V.cone((0, -.80, .26), (0, -.945, .02), .070, .050, .07)                                                     # o maxilar e o osso do nariz
    for l in (-1, 1):
        V.bola((.45 * l, -.60, -.155), (.140, .14, .098), .09); V.tubo([(.42 * l, -.66, -.14), (.565 * l, -.52, -.11), (.655 * l, -.20, -.04), (.655 * l, .12, .02)], [.080, .054, .034, .034], .08); V.tubo([(.55 * l, -.53, .22), (.555 * l, -.56, .04), (.50 * l, -.60, -.10)], [.036, .034, .055], .11)      # a maçã do rosto, o arco e a borda de fora da órbita
    for l in (-1, 1):
        V.bola((.285 * l, -.86, .085), (.205, .29, .165), .035, True, G(20 * l)); V.bola((.300 * l, -.84, .035), (.170, .27, .150), .035, True, G(-10 * l)); V.bola((.250 * l, -.64, .075), (.145, .24, .125), .05, True); V.bola((.056 * l, -.95, -.205), (.064, .26, .105), .025, True, G(-14 * l)); V.bola((.225 * l, -.96, -.36), (.07, .085, .10), .07, True); V.bola((.66 * l, -.34, -.40), (.17, .30, .20), .07, True)      # órbitas, nariz e faces fundas
    V.bola((0, -.95, -.085), (.050, .25, .12), .025, True); V.cone((0, -.86, -.31), (0, -.93, -.30), .030, .012, .03)
    arco = lambda g, rx, ry, y, z: (rx * math.sin(math.radians(g)), y - ry * math.cos(math.radians(g)), z); T = [(-6.5, 1.12), (6.5, 1.12), (19, .92), (-19, .92), (32, 1.10), (-32, 1.10), (45, 1.0), (-45, 1.0), (57, 1.0), (-57, 1.0), (70, 1.15), (-70, 1.15), (83, 1.1), (-83, 1.1)]
    if dentes:
        for g, w in T: x, y, z = arco(g, .318, .385, -.50, -.585); V.cone((x * .96, y * .985, z + .10), (x, y, z + .02), .034 * w, .040 * w, .020); V.caixa((x, y, z - .030), (.036 * w, .024, .052), .022, .012, G(g, 'z'))
    if mandibula:
        z0 = -abre; V.tubo([(-.54, .02, -.18 + z0 * .1), (-.535, -.04, -.52 + z0 * .3), (-.485, -.24, -.80 + z0 * .7), (-.345, -.58, -.930 + z0), (-.15, -.82, -.99 + z0), (.15, -.82, -.99 + z0), (.345, -.58, -.930 + z0), (.485, -.24, -.80 + z0 * .7), (.535, -.04, -.52 + z0 * .3), (.54, .02, -.18 + z0 * .1)], [.040, .062, .088, .088, .096, .096, .088, .088, .062, .040], .05); V.bola((0, -.85, -1.015 + z0), (.17, .10, .105), .08)
        for l in (-1, 1): V.bola((.09 * l, -.89, -1.05 + z0), (.075, .055, .055), .05); V.bola((.505 * l, -.14, -.62 + z0 * .5), (.045, .15, .20), .05)
        V.tubo([(-.29, -.50, -.85 + z0), (-.16, -.79, -.87 + z0), (0, -.85, -.87 + z0), (.16, -.79, -.87 + z0), (.29, -.50, -.85 + z0)], [.058, .060, .060, .060, .058], .06)
        if dentes:
            for g, w in T[:12]: x, y, z = arco(g, .285, .355, -.49, -.735 + z0); V.cone((x, y, z - .10), (x, y, z - .03), .032 * w, .036 * w, .020); V.caixa((x, y, z + .018), (.031 * w, .022, .046), .020, .012, G(g, 'z'))
    V.D += .010 * V.ruido(.30, trinca, 3) + .004 * V.ruido(.07, trinca + 1, 2); X, Y, Z = np.meshgrid(*V.eixos, indexing='ij'); ac = np.zeros(V.n, F)
    for l in (-1, 1): ac = np.maximum(ac, np.clip(1 - np.sqrt(((X - .235 * l - .25 * l * (Z - .06)) / .075) ** 2 + ((Y + .42) / .09) ** 2 + ((Z - .060) / .036) ** 2), 0, 1))
    v, f, at = V.malha({'aceso': ac}); at['comp'] = np.full(len(v), .7, F); return v, f, at


def tubo_(pts, raios, m=12, n=8): v, f, at = raiz(pts, raios, 0, 5, 0, 0, 0, n, m); return v, f, {'comp': at['comp']}
def aro(c, r, g, eixo='z', m=96, k=14, achata=1.0):
    """anel fechado de grossura g; eixo = para onde aponta o furo"""
    a, b = np.meshgrid(np.linspace(0, 2 * np.pi, m, endpoint=False), np.linspace(0, 2 * np.pi, k, endpoint=False), indexing='ij'); R = r + g * np.cos(b); P = np.stack([R * np.cos(a), R * np.sin(a), g * achata * np.sin(b)], -1).reshape(-1, 3); f = [];
    for i in range(m):
        for j in range(k): p, q, s, t = i * k + j, ((i + 1) % m) * k + j, ((i + 1) % m) * k + (j + 1) % k, i * k + (j + 1) % k; f += [(p, q, s), (p, s, t)]
    P = P[:, [2, 0, 1]] if eixo == 'x' else P[:, [0, 2, 1]] * np.array((1, -1, 1)) if eixo == 'y' else P; return (P + np.array(c)).astype(F), np.array(f), {'comp': np.zeros(len(P), F)}


def gema(r, alto=.55, lados=8, mesa=.55):
    """pedra facetada, olhando para +z: mesa, coroa e fundo"""
    a = np.linspace(0, 2 * np.pi, lados, endpoint=False); L = [np.stack([np.cos(a + (np.pi / lados if k == 1 else 0)) * q, np.sin(a + (np.pi / lados if k == 1 else 0)) * q, np.full(lados, z)], 1) for k, (q, z) in enumerate(((mesa * r, alto * r), (.86 * r, .62 * alto * r), (r, 0.0), (.10 * r, -.7 * r)))]; v = np.concatenate(L + [[(0, 0, alto * r)], [(0, 0, -.72 * r)]]); f = []
    for k in range(3):
        for j in range(lados): p, q, s, t = k * lados + j, k * lados + (j + 1) % lados, (k + 1) * lados + (j + 1) % lados, (k + 1) * lados + j; f += [(p, t, s), (p, s, q)]
    for j in range(lados): f += [(4 * lados, j, (j + 1) % lados), (4 * lados + 1, 3 * lados + (j + 1) % lados, 3 * lados + j)]
    return v.astype(F), np.array(f), {'comp': np.full(len(v), .6, F)}


def elo(comp, larg, g, m=40, k=10):
    """um elo de corrente, comprido em x"""
    t = np.linspace(0, 2 * np.pi, m, endpoint=False); c, s = np.cos(t), np.sin(t); reto = max(comp - larg, 0) / 2; P = np.stack([c * larg / 2 + np.sign(c) * reto * np.clip(np.abs(c) * 3, 0, 1), s * larg / 2, 0 * t], 1); tg = np.roll(P, -1, 0) - np.roll(P, 1, 0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); n = np.stack([tg[:, 1], -tg[:, 0], 0 * t], 1); b = np.linspace(0, 2 * np.pi, k, endpoint=False); v = (P[:, None] + g * (np.cos(b)[None, :, None] * n[:, None] + np.sin(b)[None, :, None] * np.array((0, 0, 1)))).reshape(-1, 3); f = []
    for i in range(m):
        for j in range(k): p, q, s_, t_ = i * k + j, ((i + 1) % m) * k + j, ((i + 1) % m) * k + (j + 1) % k, i * k + (j + 1) % k; f += [(p, q, s_), (p, s_, t_)]
    return v.astype(F), np.array(f), {'comp': np.zeros(len(v), F)}


def corrente(pts, comp=.15, larg=.10, g=.018, treme=9, sem=1):
    """elos ao longo de uma curva, um deitado e um de lado, cada um torto do seu jeito"""
    c = curva(pts, 40); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]); passo = comp - 2.2 * g; n = int(d[-1] / passo); L = []; rs = np.random.RandomState(sem)
    for i in range(n):
        s = (i + .5) * d[-1] / n; p = np.array([np.interp(s, d, c[:, k]) for k in range(3)]); q = np.array([np.interp(s + .02, d, c[:, k]) for k in range(3)]) - np.array([np.interp(s - .02, d, c[:, k]) for k in range(3)]); x = q / (np.linalg.norm(q) + 1e-9); y = np.cross((0, -1, 0) if abs(x[1]) < .9 else (1, 0, 0), x); y /= np.linalg.norm(y); z = np.cross(x, y); a = math.radians((90 if i % 2 else 0) + rs.uniform(-treme, treme)); y2 = y * math.cos(a) + z * math.sin(a); z2 = np.cross(x, y2); v, f, at = elo(comp, larg, g); L.append(((v @ np.stack([x, y2, z2])).astype(F) + p.astype(F), f, at))
    return junta(L)


# ---------------------------------------------------------------- a foto
def foto(saida, centro=None, alto=None, lado=-24, cima=10, px=None, am=None, vista='AgX', expo=.35, folga=1.10, fora=()):
    """a câmera enquadra sozinha tudo o que foi esculpido (menos os nomes em 'fora'): nada sai cortado e a peça enche o ícone"""
    bpy.context.view_layer.update(); a, b = math.radians(lado), math.radians(cima); d, r, u = np.array((math.sin(a) * math.cos(b), -math.cos(a) * math.cos(b), math.sin(b))), np.array((math.cos(a), math.sin(a), 0)), np.array((-math.sin(a) * math.sin(b), math.cos(a) * math.sin(b), math.cos(b))); L = []
    for o in bpy.data.objects:
        if o.type != 'MESH' or o.name.split('.')[0] in fora: continue
        n = len(o.data.vertices); v = np.empty(n * 3, np.float32); o.data.vertices.foreach_get('co', v); M = np.array(o.matrix_world); L.append(v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3])
    P = np.concatenate(L); x, y, z = P @ r, P @ u, P @ d; c = r * (x.min() + x.max()) / 2 + u * (y.min() + y.max()) / 2 + d * (z.min() + z.max()) / 2; h = max(np.ptp(x), np.ptp(y)) * folga; n = int(px or arg('px', '512')); fotografa(saida, n, n, tuple(c), h, int(am or arg('am', '48')), lado, cima, expo, vista)
