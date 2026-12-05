# PDF pro témata PRA-03 až PRA-09 ve verzi s 20 místy v každém cvičení.
import os, sys, json, make_sets_all as M
from content import TOPICS
from sets_all import SETS
T = {x['code']: x for x in TOPICS}
codes = sys.argv[1:]
os.makedirs('pdfsets', exist_ok=True)
jobs = []
for code in codes:
    B, A = SETS[code]
    for lvl, sets in ((1, B), (2, A)):
        for i, (name, items) in enumerate(sets, 1):
            fn = 'pdfsets/%s_20_u%d_%02d.pdf' % (code, lvl, i)
            n, c = M.set_pdf(T[code], lvl, i, name, items if lvl == 1 else [items], fn)
            assert n == 20, (fn, n)
            jobs.append(dict(fn=os.path.abspath(fn), title='%s Úroveň %d – %s.pdf' % (code, lvl, name), key='%s|u%d|%d' % (code, lvl, i - 1), ch=c))
json.dump(jobs, open('jobs_20.json', 'w'), ensure_ascii=False, indent=0)
print(len(jobs))
