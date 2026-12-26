# Faz um material:  $PY fazer.py --peca=osso_oco --saida=/tmp/m/osso_oco.png [--px=720 --am=26]      sem --peca, lista todos
# Depois: python3 acabamento.py /tmp/m ..      grava 512 e 128
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ave
PECAS = {k: v for k, v in vars(ave).items() if callable(v) and getattr(v, '__module__', '') == 'ave' and v.__doc__ and not k.startswith('_')}
if __name__ == '__main__':
    if ave.arg('peca'): ave.limpa(); PECAS[ave.arg('peca')]()
    else: print(' '.join(PECAS))
