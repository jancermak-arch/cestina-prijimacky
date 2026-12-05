import sys, importlib
from parse import parse, kparse, ngaps
for code in sys.argv[1:]:
    m = importlib.import_module('sets_pra%02d' % int(code))
    kor = code == '10'
    P = kparse if kor else parse
    bad = 0
    for lvl, sets in ((1, m.B), (2, m.A)):
        assert len(sets) == 10, (lvl, len(sets))
        for name, it in sets:
            its = it if lvl == 1 else [it]
            n = sum(ngaps(P(x)) for x in its)
            per = [ngaps(P(x)) for x in its]
            if n != 10 or (lvl == 1 and (len(its) != 10 or set(per) != {1})): print('POČET', lvl, name, per); bad += 1
            if not kor:
                for x in its:
                    for k, v in P(x):
                        if k == 'g' and v['a'] not in v['o']: print('ODPOVĚĎ', name, v); bad += 1
                    if '{' in ''.join(v for k, v in P(x) if k == 't') or '}' in ''.join(v for k, v in P(x) if k == 't'): print('ZÁVORKA', name, x[:60]); bad += 1
            ch = sum(1 for x in its for k, v in P(x) if k == 'g' and v.get('ch'))
            print(code, lvl, name, 'chyt', ch)
    print(code, 'CHYB', bad)
