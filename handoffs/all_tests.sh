#!/bin/bash
# every test module, several at once; big modules split by class/test
cd "$(dirname "$0")/.."
D=${1:-$(mktemp -d)}; mkdir -p $D; echo "logs in $D"
python3 - > $D/list <<'P'
import sys,unittest
sys.path[:0]=[".","tests"]
def flat(s):
    for t in s:
        if isinstance(t,unittest.TestSuite): yield from flat(t)
        else: yield t
import collections
g=collections.OrderedDict()
for t in flat(unittest.TestLoader().discover("tests")):
    i=t.id(); g.setdefault(i.rsplit(".",1)[0],[]).append(i)
for c,ids in sorted(g.items(),key=lambda x:"journeys" not in x[0]): print(*(ids if "journeys" in c else [c]),sep="\n")
P
export QT_QPA_PLATFORM=offscreen
cat $D/list | xargs -P 6 -I{} sh -c 's=$(date +%s); PYTHONPATH=.:tests python3 -m unittest {} > '$D'/{}.log 2>&1; r=$?; echo "$r $(( $(date +%s)-s ))s {} $(grep -E "^Ran" '$D'/{}.log)"' > $D/result
grep -v "^0 " $D/result; echo "classes $(wc -l < $D/result), tests $(grep -oE "Ran [0-9]+" $D/result | awk '{n+=$2} END{print n}'), failed classes $(grep -vc "^0 " $D/result)"; sort -t' ' -k2 -rn $D/result | head -4
