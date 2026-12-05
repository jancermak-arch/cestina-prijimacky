import importlib
SETS = {}
for n in range(2, 11):
    code = 'PRA-%02d' % n
    try:
        try: m = importlib.import_module('sets_pra%02d_20' % n)  # 20 míst v každém cvičení
        except ModuleNotFoundError: m = importlib.import_module('sets_pra%02d' % n)
        SETS[code] = (m.B, m.A)
    except ModuleNotFoundError:
        pass
TASK2 = {  # zadání pro úroveň 2 v nové podobě (jeden text)
    'PRA-10': 'V textu je 10 chyb. Klikni na chybná slova a pak dej Zkontrolovat.',
}
TASK2PDF = {'PRA-10': 'V textu je 10 chyb. Chybná slova podtrhni a oprav nad nimi.'}
