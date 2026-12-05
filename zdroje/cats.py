# Zařazení každého místa k doplnění / chyby do „dovednosti“ = index cvičení úrovně 1 daného tématu.
# Rozbor na webu pak sčítá chyby podle těchto dovedností a nabízí proklik na příslušné cvičení úrovně 1.
import re

def _any(r, *ws):
    return any(w in r for w in ws)

LETTER01 = {'b': 0, 'l': 1, 'm': 2, 'p': 3, 's': 4, 'v': 5, 'z': 6, 'f': 6}

def pra01(g, prev):
    r = g['r']; c = []
    ch = prev.rstrip()[-1:].lower() if prev else ''
    if prev and not prev[-1:].isspace() and ch in LETTER01:
        c.append(LETTER01[ch])
    if 'předpona vy-' in r and 5 not in c:
        c.append(5)
    return c

def pra02(g, prev):
    r = g['r']
    if 'rod mužský' in r: return [0]
    if 'rod ženský' in r: return [1]
    if 'rod střední' in r: return [2]
    return []

def pra03(g, prev):
    r = g['r']; o = '/'.join(g['o'])
    if o == 'i/y':
        return [5] if 'podstatné jméno' in r else [4]
    if 'za slovesem' in r: return [1]
    if _any(r, 'shoda s podmětem', 'v přísudku', 'oslovujeme'): return [8]
    if _any(r, 'druhové', 'měkké', 'jarní'): return [3]
    if g['a'] == 'é' or _any(r, 'neživotný', 'rod střední'): return [6]
    if g['a'] in ('ých', 'ích', 'ým', 'ím', 'ými', 'ími'): return [2]
    if 'tvrdé' in r: return [7]
    return [0]

def pra04(g, prev):
    r = g['r']
    if r.startswith('(') or 'nevyjádřený' in r: return [7]
    if _any(r, 'za slovesem', 'až za slovesem', 'až na konci', 'je až'): return [6]
    if _any(r, 'několikanásobný', 'oba podměty', 'v podmětu je', 'rod ženský a', 'rod střední a', 'všechny podměty') or ' a ' in r.split(' – ')[0] or ' s ' in r.split(' – ')[0]: return [5]
    if _any(r.split(' – ')[0], 'děti', 'lidé', 'rodiče'): return [4]
    if 'rod střední' in r: return [3]
    if 'rod ženský' in r: return [2]
    if 'neživotný' in r: return [1]
    if 'životný' in r: return [0]
    return []

def pra05(g, prev):
    r = g['r']
    if _any(r, 'zhlédnout', 'shlédnout'): return [7]
    if 'předložka z' in r: return [6]
    if _any(r, 'předložka s', 's sebou'): return [5]
    if 'vz-' in r: return [4]
    if 'shora dolů' in r: return [0]
    if _any(r, 'dohromady', 'z povrchu'): return [1]
    if 'změna stavu' in r: return [2]
    if 'dokončení' in r: return [3]
    return [8]

def pra06(g, prev):
    r = g['r']; a = g['a'].lower()
    if a in ('ě', 'je'):
        ch = prev[-1:].lower() if prev else ''
        return {'b': [0], 'v': [1], 'p': [2]}.get(ch, [])
    pron = _any(r, 'koho', 'komu', 'o kom', 'při kom', 'na kom', 'pád')
    if pron: return [5] if a == 'mě' else [6]
    return [3] if a == 'mě' else [4]

def pra07(g, prev):
    r = g['r']
    if _any(r, 'svátek', 'svátku', 'názvy měsíců', 'názvy dnů'): return [7]
    if _any(r, 'historick', 'svatý', 'světce', 'Velká Morava', 'období', 'Metoděj'): return [8]
    if _any(r, 'názvy jazyků', 'příslovce', 'přídavné jméno', 'obyvatel', 'příslušník'): return [2]
    if _any(r, 'ulice', 'náměstí', 'třída', 'po předložce'): return [4]
    if _any(r, 'instituc', 'divadlo', 'muzeum', 'televize', 'unie', 'galerie', 'Univerzita', 'univerzita', 'gymnázium', 'nemocnice', 'sněmovna', 'Organizace', 'zoologická'): return [5]
    if _any(r, 'knihy', 'díla', 'názvu díla', 'Malý princ', 'Ostrov', 'Bylo nás', 'Pyšná', 'Děti z', 'Staré pověsti', 'film', 'Babička – název'): return [6]
    if _any(r, 'víceslovn', 'republika', 'Spojené státy', 'Severní', 'Krkonošský', 'Orlické', 'Ústí', 'Malá Strana', 'Kutná Hora', 'Staré bělidlo', 'jezera', 'Lysá hora', 'Černé moře', 'Jizerské', 'Karlův most', 'Špindlerův', 'Rychnov'): return [3]
    if _any(r, 'jméno zvířete', 'jméno člověka', 'jméno postavy', 'babička', 'učitelka', 'teta', 'královna', 'pes – obecné', 'Bullerbyn'): return [0]
    return [1]

def pra08(g, prev):
    r = g['r']
    if 'Panna' in r: return [8]
    if 'raný' in r: return [5]
    if 'kořen nekončí na n' in r or 'poledn' in r: return [1]
    if _any(r, 'kamenit', 'kameník', 'kamení', 'kámen', 'plamen', 'koření'): return [6]
    if _any(r, 'telefon', 'sezon', 'citron', 'balon', 'milion', 'beton', 'balkon', 'bonbon', 'masiv'): return [7]
    if _any(r, 'ěný', '-ený', '-ění', '-en '): return [3]
    if _any(r, 'od denní', 'od cenný', 'od povinný', '-ík', '-ovka', '-ice', '-ově', 'od ocenit', 'od zranit', 'cennost', 'denně'): return [4]
    if g['a'] == 'nn' and '-ný' in r: return [0]
    if g['a'] == 'nn' and '-ní' in r: return [1]
    if g['a'] == 'nn': return [0]
    return [2]

def pra09(g, prev):
    r = g['r']
    if _any(r, 'vložen', 'uzavírá vloženou'): return [8]
    if 'oslovení' in r: return [2]
    if 'přístavek' in r: return [4]
    if _any(r, 'výčet', 'výčtu'): return [3]
    if _any(r, 'srovnání', 'než ', 'jako', 'jak uvozuje'): return [7]
    if 'vztažná' in r: return [1]
    if _any(r, 'a proto', 'a tak', 'a tudíž', 'a přesto', 'prosté a'): return [5]
    if _any(r, 'ale', 'avšak', 'nebo', 'jenže', 'bez spojky'): return [6]
    return [0]

def pra10(k, prev):
    r = k['why']
    if 'čárk' in r: return [8]
    if _any(r, 'písmeno', 'první slovo', 'druhé slovo malé', 'slovo svatý', 'obecné slovo v názvu'): return [6]
    if ' nn' in r or 'jedno n' in r: return [7]
    if _any(r, 'vyjmenovan', 'vy-', 'mýtit', 'výr =', 'mít =', 'bil =', 'lipový', 'pyramida'): return [0]
    if _any(r, 'mně', 'mě –', 'bje', 'vje', '→ bě', '→ vě', '→ mě'): return [5]
    if _any(r, 'z + 2. pád', 's + 7. pád', '→ s-', '→ z-', '→ vz-'): return [4]
    if _any(r, '→ í', '→ é', 'ými', 'přivlastňovací', 'podstatné jméno ve 3. pádě', 'sousedovy děti', 'shoda s podmětem psi', 'shoda s podmětem Angličané', 'shoda s podmětem my'): return [2]
    if _any(r, '(ti páni)', '(ty pány)', '(s pány)', 'vzor'): return [1]
    return [3]

FUN = {'PRA-01': pra01, 'PRA-02': pra02, 'PRA-03': pra03, 'PRA-04': pra04, 'PRA-05': pra05,
       'PRA-06': pra06, 'PRA-07': pra07, 'PRA-08': pra08, 'PRA-09': pra09, 'PRA-10': pra10}

def annotate(code, seq):
    """Doplní do každého místa ('g') / chyby ('k') pole c = seznam indexů dovedností."""
    f = FUN[code]; prev = ''
    for kind, v in seq:
        if kind == 't':
            prev = v
        else:
            v['c'] = f(v, prev)
            prev = ''
    return seq
