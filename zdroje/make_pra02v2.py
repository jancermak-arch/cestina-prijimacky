import os, make_sets_all as M
from content import TOPICS
import sets_pra02v2 as m
t = dict([x for x in TOPICS if x['code'] == 'PRA-02'][0])
t['task1'] = t['task2'] = 'Doplň i/í, nebo y/ý. Urči si rod, vzor a pád.'
os.makedirs('pdfsets', exist_ok=True)
JOBS = []  # (fn, drive_title)
# set_pdf renders level-1 layout (numbered sentences); label comes from M.LV[1]
def go(label, sets, tag, title, pdfname=None):
    M.LV[1] = label
    out = []
    for i, (name, items) in enumerate(sets, 1):
        fn = 'pdfsets/PRA-02v2_%s%02d.pdf' % (tag, i)
        n, c = M.set_pdf(t, 1, i, pdfname or name, items, fn)
        assert n == 10, (fn, n)
        out.append((fn, title(i, name), c))
    return out
R = go('Úroveň 1 – základní · podle rodů', m.R, 'rod', lambda i, n: 'PRA-02 Úroveň 1 – podle rodů %d (%s).pdf' % (i, n))
Z = go('Úroveň 1 – základní · mix', m.MZ, 'mixz', lambda i, n: 'PRA-02 Úroveň 1 – mix %02d.pdf' % i, 'Mix koncovek')
P = go('Úroveň 2 – pokročilá · mix', m.MP, 'mixp', lambda i, n: 'PRA-02 Úroveň 2 – mix %02d.pdf' % i, 'Mix koncovek')
import json
json.dump(R + Z + P, open('pra02v2_jobs.json', 'w'), ensure_ascii=False, indent=0)
for x in R + Z + P: print(x)
