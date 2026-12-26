# Do desenho grande ao ícone: o mesmo acabamento dos equipamentos, com a cor de halo de cada material.   python3 acabamento.py PASTA_DOS_PNG PASTA_DE_SAIDA [nome ...]
import os
AQUI = os.path.dirname(os.path.abspath(__file__)); CODIGO = open(os.path.join(AQUI, '..', '..', 'equipamentos', 'fonte', 'acabamento.py')).read().replace("def le(f):", "HALO.update(MATERIAIS)\ndef le(f):", 1)
HALOS = 'osso_oco c8b080 pluma_acorrentada a89078 pena_espinho b83828 pena_tinta 4a5ac0 cinza_ninho c87838 pena_breu 7a5ad0 pena_estelar 4a7aff lembranca_ninho 5ab0e8 pena_sem_nome dfe2f0'.split()
exec(compile(CODIGO, 'acabamento.py', 'exec'), {'__name__': '__main__', 'MATERIAIS': dict(zip(HALOS[::2], HALOS[1::2]))})
