#!/bin/bash
# exemplo do lote usado em 27/12: trocar os caminhos /tmp pelos seus
# capn.sh "ids" quantos : exporta os elmos inteiros, alguns por vez
cd /home/user/kravenox-jogar/kit-kravenox/equipamentos/fonte; export KIT=/home/user/kravenox-jogar/kit-kravenox/herois/fonte OMP_NUM_THREADS=2
printf '%s\n' $1 | xargs -P ${2:-3} -I{} bash -c "timeout 500 /home/user/ferr/bl/bin/python -W ignore inteiro_glb.py --peca={} --saida=/tmp/w/n3 > /tmp/w/n3/{}.log 2>&1; tail -1 /tmp/w/n3/{}.log | cut -c1-300"
