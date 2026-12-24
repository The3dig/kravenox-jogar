#!/bin/bash
# faz_heroi.sh HEROI PASTA PALETAS FORMAS : os modelos .glb de um herói, em partes ao mesmo tempo
#   ex.: PY=/caminho/python ./faz_heroi.sh lyra /tmp/lyra "0 3 6 9" "0 1 2 3 4 5 6 7 8 9"
H=$1; O=$2; PY=${PY:-python}; cd "$(dirname "$0")"; mkdir -p "$O"; rm -f "$O/pronto" "$O/feito.txt"
$PY menina_glb.py --heroi=$H --so=base > "$O/base.log" 2>&1; echo base >> "$O/feito.txt"
printf '%s\n' $3 | xargs -P4 -I{} sh -c "$PY menina_glb.py --heroi=$H --so=cor --forma={} > '$O/cor-{}.log' 2>&1; echo cor-{} >> '$O/feito.txt'"
printf '%s\n' $4 | xargs -P4 -I{} sh -c "$PY menina_glb.py --heroi=$H --forma={} --saida='$O' > '$O/{}.log' 2>&1 && echo {} >> '$O/feito.txt' || echo ERRO-{} >> '$O/feito.txt'"
touch "$O/pronto"
