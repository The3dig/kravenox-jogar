# Para a escultura feita com os materiais da forja virar um modelo leve sem perder o desenho (Guardião e bichos do céu, 25/12/2026):
# - as malhas de volume e a "ponta" saem com as faces para dentro. Na foto tanto faz; ao assar, a sombra dos cantos e o fio claro das quinas saíam
#   do lado errado (máscara e fechadura pretas). Aqui tudo nasce virado para fora;
# - no modelo leve a chapa tem só o lado de fora e a beirada: as duas faces coladas brigavam (os dedos saíam manchados) e gastavam o dobro.
# importancia(nome=(triângulos, textura)) diz quanto cada peça pesa na divisão dos triângulos e do espaço da textura.
import os, sys
_K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); sys.path[:0] = [os.path.join(_K, *p) for p in (('equipamentos', 'fonte'), ('reliquias', 'fonte'), ('herois', 'fonte'))]
import numpy as np
import forja, oficina, placas, bases, rbase
from oficina import arg, bpy, F
LEVE = str(arg('glb', '')).endswith('.glb'); MODULOS = (oficina, placas, forja, bases, rbase)
def troca(nome, novo): [setattr(m, nome, novo) for m in MODULOS if hasattr(m, nome)]; return novo
def vira(m): return m[0], np.asarray(m[1])[:, ::-1], m[2] if len(m) > 2 else {}


_malha = oficina.Volume.malha
def malha(self, *a, **k): return vira(_malha(self, *a, **k))
oficina.Volume.malha = malha
_ponta = bases.ponta; ponta = troca('ponta', lambda *a, **k: vira(_ponta(*a, **k))); _placa = placas.placa


def placa_leve(P, grossa=.045, volta=False, avesso=.35):
    """a chapa só com o lado de fora: a beirada desce até o meio da grossura"""
    v, f, at = _placa(P, grossa, volta, avesso); a, b = np.asarray(P).shape[:2]
    if volta: n = (a + 1) * b; k = np.arange(len(v)) < n; q = np.concatenate([v[:b], v[b:n]]); d = at['borda'][:n]; return q, _grade(a + 1, b, True, f, n), {'borda': d}      # beirada de baixo + lado de fora
    c = 2 * b; fora_ = [i * c + j for i in range(1, a + 1) for j in range(b)]; de = np.full(len(v), -1); de[fora_] = np.arange(len(fora_)); g = f[(de[f] >= 0).all(1)]; return v[fora_], de[g], {'borda': at['borda'][fora_]}
def _grade(a, b, volta, f, n): return f[(f < n).all(1)]
if LEVE: troca('placa', placa_leve)
placa = placas.placa


if LEVE:      # anel, tubo, garra e bolinha já nascem com poucos lados: reduzidos depois, viravam fiapos
    _aro, _tubo, _bol, _pt, _esp = bases.aro, bases.tubo_, bases.bolota_, bases.ponta, oficina.espinho; troca('espinho', lambda base, ponta, r, curva_=(0, 0, 0), m=14, n=9, lados=0.0: _esp(base, ponta, r, curva_, max(4, m // 2), max(3, n // 2), lados))
    troca('aro', lambda c, r, g, eixo='z', m=96, k=14, achata=1.0: _aro(c, r, g, eixo, max(12, m // 5), max(5, k // 2), achata)); troca('tubo_', lambda pts, raios, m=12, n=8: _tubo(pts, raios, max(6, m // 2), max(2, n // 3))); troca('bolota_', lambda r, m=26, n=16: _bol(r, max(8, m // 3), max(6, n // 3))); troca('ponta', lambda a, b, larg, grossa, curva_=(0, 0, 0), frente=(0, -1, 0), n=22, m=28, exp=1.25, afina=.85: _pt(a, b, larg, grossa, curva_, frente, max(4, n // 4), max(6, m // 3), exp, afina))
aro, tubo_, bolota_, ponta, espinho = bases.aro, bases.tubo_, bases.bolota_, bases.ponta, bases.espinho


def importancia(**q):
    """(triângulos, textura) por nome; o que não está na lista vale 1. Marca tudo como virado para fora"""
    for o in bpy.data.objects:
        if o.type == 'MESH': t, u = q.get(o.name.split('.')[0], (1.0, 1.0)); o['cota'], o['detalhe'], o['certo'] = float(t), float(u), 1
def para_fora(m, de=(0, 0, 0), z=False):
    """pano aberto (manto, forro): vira as faces para longe do ponto 'de', olhando de cima se z = False"""
    v, f = np.asarray(m[0], float), np.asarray(m[1]); a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; d = (a + b + c) / 3 - np.array(de, float); d[:, 2] *= bool(z); return m if np.einsum('ij,ij->', np.cross(b - a, c - a), d) > 0 else vira(m)
