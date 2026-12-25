# Faz uma relíquia:  $PY fazer.py --peca=casulo_larvamae --saida=/tmp/e/casulo_larvamae.png [--px=720 --am=26]      sem --peca, lista todas
import glob, importlib, os, sys
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
from rbase import arg, limpa
PECAS = {}
for f in sorted(glob.glob(AQ + '/r[0-9]*.py')):
    m = importlib.import_module(os.path.basename(f)[:-3]); PECAS.update({k: v for k, v in vars(m).items() if callable(v) and getattr(v, '__module__', '') == m.__name__ and not k.startswith('_')})
if __name__ == '__main__':
    if arg('peca'): limpa(); PECAS[arg('peca')]()
    else: print(' '.join(PECAS))
