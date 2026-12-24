# O rosto das heroínas, pintado como em boneco de vinil e projetado de frente. Cada uma manda a sua ficha:
#   janela (x0, x1, z0, z1) · olho (x, z, meia largura, meia altura, quanto sobe para fora) · iris (rx, rz, desce, cores)
#   cilio, sombra, sobrancelha, boca, faces. Tudo nas medidas da escultura, com os pés em z=0.
from materiais import *
from lyra import imagem


def pinta(o, px=1400):
    from PIL import Image as Im, ImageDraw, ImageFilter
    x0, x1, z0, z1 = o['janela']; w, h = int((x1 - x0) * px), int((z1 - z0) * px); P = lambda x, z: ((x - x0) * px, (z1 - z) * px); hx = lambda c: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)); cor_ = np.zeros((h, w, 3), F); alfa = np.zeros((h, w), F); luz_ = np.zeros((h, w), F)
    def masc(pts, borra=0): m = Im.new('L', (w, h), 0); ImageDraw.Draw(m).polygon([P(*p) for p in pts], fill=255); m = m.filter(ImageFilter.GaussianBlur(1.2 + borra * px)); return np.asarray(m).astype(F) / 255
    def poe(m, c):
        nonlocal cor_, alfa
        c = np.array(hx(c), F) / 255 if isinstance(c, str) else c; a = m + alfa * (1 - m); cor_ = np.where(a[..., None] > 1e-4, (c * m[..., None] + cor_ * (alfa * (1 - m))[..., None]) / np.maximum(a, 1e-4)[..., None], cor_); alfa = a
    el = lambda cx, cz, rx, rz, n=60: [(cx + rx * math.cos(t), cz + rz * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]; s = np.linspace(-1, 1, 60); yy = z1 - (np.arange(h) + .5) / px
    def risco(c, e): c = np.array(c, np.float64); d = np.gradient(c, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); n = np.stack([-d[:, 1], d[:, 0]], 1) * np.interp(np.linspace(0, 1, len(c)), np.linspace(0, 1, len(e)), e)[:, None]; return list(map(tuple, c + n)) + list(map(tuple, (c - n)[::-1]))
    suave = lambda pts, n=12: curva([(*p, 0) for p in pts], n)[:, :2]; ex, ez, la, al, so = o['olho']; rx, rz, desce, tons = o['iris']
    for l in (-1, 1):
        if o.get('faces'): c, k = o['faces']; poe(masc(el((ex + .13) * l, ez - .255, .15, .085), .035) * k, c)
        # a pálpebra de cima é mais reta e alta no lado de fora: o olhar fica firme
        cima = [(l * (ex + la * q), ez + al * (1 - abs(q) ** o.get('reto', 3.0)) * (1 + .10 * q) + so * q) for q in s]; baixo = [(l * (ex + la * .96 * q), ez - al * .86 * (1 - abs(q) ** 2.4) + so * q * .92) for q in s]; olho = masc(cima + baixo[::-1])
        if o.get('sombra'): c, k = o['sombra']; poe(masc([(x, z + .10 * al / .13) for x, z in cima] + [(x, z - .01) for x, z in cima][::-1], .022) * k, c)
        poe(olho, o.get('branco', '#fbf8fb')); poe(olho * masc([(x, z + .02) for x, z in cima] + [(x, z - al * .42) for x, z in cima][::-1], .016) * .6, '#7d789c')
        ix, iz = l * (ex - .010), ez - desce; ir = masc(el(ix, iz, rx, rz)) * olho; g = np.clip((iz + rz - yy) / (2 * rz), 0, 1)[:, None]; a, b, c = (np.array(hx(q), F) / 255 for q in tons); poe(ir, np.where(g < .55, a + (b - a) * g / .55, b + (c - b) * (g - .55) / .45)[:, None, :] * np.ones((1, w, 1), F)); luz_ = np.maximum(luz_, ir * g)
        poe(np.clip(masc(el(ix, iz, rx, rz)) - masc(el(ix, iz, rx * .85, rz * .88)), 0, 1) * olho * .85, tons[0]); poe(masc(el(ix, iz + rz * .05, rx * .36, rz * .45)) * olho, o.get('pupila', '#0a0612')); poe(masc(el(ix - rx * .34, iz + rz * .40, rx * .30, rz * .25)) * olho, '#ffffff'); poe(masc(el(ix + rx * .36, iz - rz * .44, rx * .15, rz * .14)) * olho, '#f4eaff'); luz_ *= 1 - masc(el(ix, iz + rz * .05, rx * .36, rz * .45))
        k = o.get('cilio', 1.0); poe(masc(risco([(x, z + .010) for x, z in cima], np.array([.006, .020, .031, .035, .018]) * k)), '#171222'); f = np.array(cima[-1])
        for dx, dz, e in o.get('pontas', ((.095, .062, .016), (.055, .085, .011))): poe(masc(risco([f + (-.045 * l, .004), f + (dx * .5 * l, dz * .30), f + (dx * l, dz)], [e, e * .75, .001])), '#171222')
        poe(masc(risco(baixo[22:58], [.001, .006, .009, .004])) * .9, '#3a3150'); poe(masc(risco([(x, z + .058) for x, z in cima[9:54]], [.001, .006, .006, .001])) * .55, o.get('dobra', '#a07a86'))
        poe(masc(risco(suave([(l * x, z) for x, z in o['sobrancelha'][0]]), o['sobrancelha'][1])), o['sobrancelha'][2])
    b = o['boca']; cs = suave(b['linha']); poe(masc(el(0, o['nariz'], .036, .014), .009) * .5, b.get('sombra', '#c98d88'))
    if b.get('labio'): c, k = b['labio']; m, e = cs[len(cs) // 2], cs[0]; f = cs[-1]; poe(masc(list(map(tuple, suave([e, (e + m) / 2 + (0, .030), m + (-.022, .034), m + (0, .024), m + (.022, .034), (f + m) / 2 + (0, .030), f]))) + list(map(tuple, suave([f, (f + m) / 2 - (0, .034), m - (0, .046), (e + m) / 2 - (0, .034), e]))), .002) * k, c); poe(masc(el(m[0] - .02, m[1] - .024, .034, .009), .006) * .5, '#ffe9ea')
    poe(masc(risco(cs, [.002, .008, .009, .008, .002])), b['cor']); return np.dstack([cor_, alfa]), luz_


_feito = {}
def m_rosto(o, e=1.0, brilho=0.0, tons=('#e9cfc8', '#f8e6df'), quina_='#a86e6c'):
    """a pele com o rosto da ficha; brilho = quanto a íris acende"""
    k = str(o); a, lz = _feito.setdefault(k, pinta(o)) if k in _feito else _feito.setdefault(k, pinta(o)); x0, x1, z0, z1 = o['janela']; m = Material('pele'); n = m.barulho(5, 4, .5); c = m.mistura(m.faixa(n, .3, .7), cor(tons[0]), cor(tons[1])); s = m.no('SeparateXYZ', {'Vector': m.no('NewGeometry').outputs['Position']}).outputs; vx = m.no('CombineXYZ', {'X': m.faixa(s[0], x0 * e, x1 * e), 'Y': m.faixa(s[2], z0 * e, z1 * e)}).outputs[0]; t = m.no('TexImage', {'Vector': vx}, extension='CLIP'); t.image = imagem('rosto', a); frente = m.conta('MULTIPLY', m.faixa(s[1], -.24 * e, -.30 * e), m.atributo('cabeca')); c = m.mistura(m.conta('MULTIPLY', t.outputs['Alpha'], frente), c, t.outputs['Color']); c = m.mistura(m.faixa(m.quina(), .42, .49, .35, 0), c, cor(quina_))
    ent = {'Base Color': c, 'Roughness': .46, 'Subsurface Weight': .14, 'Subsurface Radius': (.9, .35, .25), 'Subsurface Scale': .09}
    if brilho: l = m.no('TexImage', {'Vector': vx}, extension='CLIP'); l.image = imagem('iris', np.dstack([lz] * 3 + [np.ones_like(lz)]), False); ent.update({'Emission Color': cor(o['luz']), 'Emission Strength': m.conta('MULTIPLY', m.conta('MULTIPLY', l.outputs['Color'], frente), brilho)})
    return m.liga(m.no('BsdfPrincipled', ent).outputs[0])
