import os, json, make_sets_all as M
from content import TOPICS
import sets_pra01v2 as A1, sets_pra02v3 as A2
os.makedirs('pdfsets', exist_ok=True)
T = {x['code']: dict(x) for x in TOPICS}
jobs = []
def go(code, lvl, label, sets, key, task=None, text=False):
    t = dict(T[code])
    if task: t['task1'] = t['task2'] = task
    M.LV[lvl] = label
    for i, x in enumerate(sets, 1):
        name, items = x[0], x[1]
        fn = 'pdfsets/%s_%s%02d.pdf' % (code, key, i)
        n, c = M.set_pdf(t, lvl, i, name, [items] if text else items, fn)
        assert n == 20, (fn, n)
        jobs.append(dict(fn=os.path.abspath(fn), title='%s Úroveň %d – %s.pdf' % (code, lvl, name), key='%s|%s|%d' % (code, key, i - 1), ch=c))
VSMIX = 'Doplň i/í, nebo y/ý. Slova jsou ze všech řad vyjmenovaných slov.'
go('PRA-01', 1, 'Úroveň 1 – základní · Podle písmen', A1.LETTERS, 'pis', 'Doplň i/í, nebo y/ý.')
go('PRA-01', 1, 'Úroveň 1 – základní · Mix vyjmenovaných slov', A1.MIXE, 'mixz', VSMIX)
go('PRA-01', 2, 'Úroveň 2 – pokročilá · Texty', A1.TEXTS, 'txt', None, True)
go('PRA-01', 1, 'Úroveň 2 – pokročilá · Mix vyjmenovaných slov', A1.MIXH, 'mixp', VSMIX)
K = 'Doplň i/í, nebo y/ý. Urči si rod, vzor a pád.'
go('PRA-02', 1, 'Úroveň 1 – základní · Podle rodů', A2.R, 'rod', K)
go('PRA-02', 1, 'Úroveň 1 – základní · Mix – lehčí slova', A2.MZ, 'mixz', K)
go('PRA-02', 1, 'Úroveň 2 – pokročilá · Mix – těžší slova a chytáky', A2.MP, 'mixp', K)
# opravit titulky Úroveň 2 u pokročilých mixů (vykresleny jako lvl 1)
for j in jobs:
    if j['key'].split('|')[1] == 'mixp': j['title'] = j['title'].replace('Úroveň 1', 'Úroveň 2')
json.dump(jobs, open('v3_jobs.json', 'w'), ensure_ascii=False, indent=0)
print(len(jobs))
