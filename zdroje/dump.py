import sys, importlib
from parse import parse, kparse
for code in sys.argv[1:]:
    m = importlib.import_module('sets_pra%s' % code)
    kor = code == '10'
    for lvl, sets in ((1, m.B), (2, m.A)):
        for name, it in sets:
            its = it if lvl == 1 else [it]
            out = []
            for x in its:
                s = ''
                for k, v in (kparse if kor else parse)(x):
                    if k == 't': s += v
                    elif k == 'k': s += v['r']
                    else: s += ('' if v['a'] == 'bez' else v['a']).upper() if False else ('' if v['a'] == 'bez' else v['a'])
                out.append(s)
            print('##', code, lvl, name); print(' | '.join(out))
