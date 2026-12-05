import sys
from parse import parse, kparse
from cats import annotate
from sets_pra01 import B as B1, A as A1
from mix_pra01 import MIX
from sets_all import SETS
ALL = dict(SETS); ALL['PRA-01'] = (B1, A1)
for code in sorted(ALL):
    B, A = ALL[code]; P = kparse if code == 'PRA-10' else parse
    agree = tot = 0; dis = []; none = 0; dist = {}
    for i, (n, items) in enumerate(B):
        for s in items:
            for k, v in annotate(code, P(s)):
                if k == 't': continue
                if not v['c']: none += 1
                if i < 9:
                    tot += 1
                    if i in v['c']: agree += 1
                    else: dis.append((i, v['c'], (v.get('r') or v.get('why'))[:70]))
    for n, x in A + (MIX if code == 'PRA-01' else []):
        xs = x if isinstance(x, list) else [x]
        for s in xs:
            for k, v in annotate(code, P(s)):
                if k != 't':
                    for c in v['c']: dist[c] = dist.get(c, 0) + 1
                    if not v['c']: none += 1
    print(code, 'shoda %d/%d' % (agree, tot), 'nezařazeno', none, 'rozložení L2', dict(sorted(dist.items())))
    if '-v' in sys.argv:
        for d in dis: print('   ', d)
