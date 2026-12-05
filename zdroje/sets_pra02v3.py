# PRA-02 – verze 3: 20 míst v každém cvičení, rod mužský sloučený
import re
import sets_pra02 as O
import sets_pra02v2 as V
from sets_pra02v2 import g, ZE, RU, ME, MO, POLE, MZ4, MUZ

fill = lambda s: re.sub(r'\{!?([^|]*)\|[^}]*\}', r'\1', s)
def rod(s, r):
    # doplní rod do zdůvodnění starší věty
    return re.sub(r'\{(!?[^|]*)\|([^|]*)\|([^}]*)\}', lambda m: '{%s|%s|%s}' % (m.group(1), m.group(2), m.group(3) if 'rod ' in m.group(3) else r + m.group(3)), s)
def mzrod(s):
    return s.replace('rod mužský životný', 'rod mužský').replace('rod mužský neživotný', 'rod mužský')

Z2 = 'rod ženský, vzor žena (bez ženy) → y'
KOST = lambda w, f: 'rod ženský: %s → %s, vzor kost (bez kosti) → i' % (w, f)
PIS = lambda w, f: 'rod ženský: %s → %s, vzor píseň (v písni) → i' % (w, f)
BRE = 'rod ženský: Břeclav → do Břeclavi, vzor kost (do kosti) → i. Pozor, nejde podle vzoru žena.'
OBUV = 'rod ženský: obuv → bez obuvi, vzor kost (bez kosti) → i'
ST = lambda w: 'rod mužský: %s → bez %s → vzor stroj (se stroji) → i' % w
ZA = lambda kdo: 'rod mužský, podmět stojí až za slovesem: kdo %s? ti páni → i' % kdo
ZA4 = lambda kdo: 'rod mužský, 4. pád mn. č. (%s koho? ty pány) → y. Podmětem je někdo jiný.' % kdo
PAN = lambda w, f: 'rod mužský: %s → bez %s → vzor pán (s pány) → y' % (w, f)
MN = 'rod mužský neživotný, vzor hrad (ty hrady) → y'
MUZ2 = 'rod mužský, vzor muž (s muži) → i'

# ---------- podle rodů ----------
R = [
 ('Rod mužský', [mzrod(s) for s in V.R[0][1] + V.R[1][1]]),
 ('Rod ženský', V.R[2][1] + [
  'Na stole nebyla ani kapka vod' + g('y', Z2) + '.',
  'Babička uvařila kávu a nalila ji do konv' + g('i', PIS('konev', 'do konve, v konvi'), True) + '.',
  'Na pastvě se pásly kobyl' + g('y', ZE) + '.',
  'Maminka smažila palačinky na pánv' + g('i', PIS('pánev', 'na pánvi'), True) + '.',
  'V oceánu se proháněly velryb' + g('y', ZE) + '.',
  'Na zahradě dozrávaly švestky a slív' + g('y', ZE) + '.',
  'Odpoledne jsme jeli vlakem do Jihlav' + g('y', 'rod ženský: Jihlava → vzor žena (do ženy) → y') + '.',
  'Na tržišti prodávali dýně a cibul' + g('i', RU) + '.',
  'Nůž byl vyrobený z ocel' + g('i', KOST('ocel', 'z oceli'), True) + '.',
  'Večer jsme se vrátili z Opav' + g('y', 'rod ženský: Opava → vzor žena (ze ženy) → y') + '.']),
 ('Rod střední', V.R[3][1] + [
  'Námořníci veslovali dlouhými vesl' + g('y', ME) + '.',
  'Hráči se řídili pravidl' + g('y', ME) + '.',
  'Chobotnice mávala chapadl' + g('y', ME) + '.',
  'Na neb' + g('i', 'rod střední, nebe jde podle vzoru moře (na moři) → i') + ' svítil měsíc.',
  'V muzeu jsme viděli staré lodě s kormidl' + g('y', ME) + '.',
  'Mezi strašidl' + g('y', 'rod střední, vzor město (mezi městy) → y') + ' v pohádce byl i vodník.',
  'Počítače ve škole jsou chráněné hesl' + g('y', ME) + '.',
  'Na pol' + g('i', MO) + ' za vsí se pásly krávy.',
  'Hadi se plazili celými těl' + g('y', ME) + '.',
  'Cesta vedla mezi kopci a pol' + g('i', POLE, True) + '.']),
]
R = [(n, [mzrod(s) for s in it]) for n, it in R]

# ---------- mix základní: +5 nových (ženský, střední) + 5 starších (mužský) ----------
ZM = [
 ['Děti běžely ze škol' + g('y', 'rod ženský, vzor žena (ze ženy) → y') + ' domů.',
  'Za domem rostly dvě líp' + g('y', ZE) + '.',
  'Babička se pomodlila v malé kapl' + g('i', 'rod ženský, vzor růže (v růži) → i') + '.',
  'Rybáři pádlovali dlouhými vesl' + g('y', ME) + '.',
  'Na neb' + g('i', 'rod střední, nebe jde podle vzoru moře (na moři) → i') + ' letěl drak.'],
 ['Na okně stály tři váz' + g('y', ZE) + '.',
  'Bez vod' + g('y', Z2) + ' by rostliny uschly.',
  'Hráči se řídili jednoduchými pravidl' + g('y', ME) + '.',
  'Na pol' + g('i', MO) + ' stál strašák.',
  'Sestra si oblékla svou nejhezčí košil' + g('i', RU) + '.'],
 ['Na louce kvákaly žáb' + g('y', ZE) + '.',
  'Maminka nakrájela cibul' + g('i', RU) + '.',
  'Na neb' + g('i', 'rod střední, nebe jde podle vzoru moře (na moři) → i') + ' svítily hvězdy.',
  'Kráv' + g('y', ZE) + ' dávají mléko.',
  'U mám' + g('y', 'rod ženský, vzor žena (u ženy) → y') + ' v kuchyni vonělo cukroví.'],
 ['Na stěně visely staré map' + g('y', ZE) + '.',
  'Na pol' + g('i', MO) + ' pracovali zemědělci.',
  'V neděl' + g('i', 'rod ženský, vzor růže (neděle – bez neděle) → i') + ' půjdeme do zoo.',
  'Učitel nás učil počítat s velkými čísl' + g('y', ME) + '.',
  'Kolem skál' + g('y', 'rod ženský, vzor žena (kolem ženy) → y') + ' vedla úzká stezka.'],
 ['Na louce se pásly kobyl' + g('y', ZE) + '.',
  'Děti malovaly obrázky s letadl' + g('y', ME) + '.',
  'Po škole jsme šli na chvíl' + g('i', RU) + ' ven.',
  'Na neb' + g('i', 'rod střední, nebe jde podle vzoru moře (na moři) → i') + ' nebyl ani mráček.',
  'Vrátili jsme se z Opav' + g('y', 'rod ženský: Opava → vzor žena (ze ženy) → y') + '.'],
 ['Na zahradě zrály slív' + g('y', ZE) + '.',
  'Na pol' + g('i', MO) + ' rostly brambory.',
  'Kovář pracoval s kladiv' + g('y', ME) + '.',
  'V sobotu a v neděl' + g('i', 'rod ženský, vzor růže (neděle – bez neděle) → i') + ' nejdeme do školy.',
  'U babiččiny chalup' + g('y', 'rod ženský, vzor žena (u ženy) → y') + ' roste ořešák.'],
 ['Za vesnicí se tyčily skál' + g('y', ZE) + '.',
  'Maminka mi vyprala košil' + g('i', RU) + '.',
  'Na pol' + g('i', MO) + ' hledal zajíc potravu.',
  'Hasiči přijeli s modrými světl' + g('y', ME) + '.',
  'Cesta vedla kolem škol' + g('y', 'rod ženský, vzor žena (kolem ženy) → y') + '.'],
 ['V atlase jsme hledali map' + g('y', ZE) + ' Evropy.',
  'Na chvíl' + g('i', RU) + ' jsme se zastavili.',
  'Kluci si vymysleli hru s vlastními pravidl' + g('y', ME) + '.',
  'Na pol' + g('i', MO) + ' stál traktor.',
  'Ze škol' + g('y', 'rod ženský, vzor žena (ze ženy) → y') + ' jsme šli rovnou na trénink.'],
 ['Po louce běhaly koz' + g('y', ZE) + '.',
  'Babička si do vlasů uvázala mašl' + g('i', RU) + '.',
  'Na neb' + g('i', 'rod střední, nebe jde podle vzoru moře (na moři) → i') + ' se objevil měsíc.',
  'Na stěně visel obraz s letadl' + g('y', ME) + '.',
  'U líp' + g('y', 'rod ženský, vzor žena (u ženy) → y') + ' stála lavička.'],
 ['Na skále hnízdily sov' + g('y', ZE) + '.',
  'Na pol' + g('i', MO) + ' kvetly vlčí máky.',
  'Učitelka nás pochválila hezkými slov' + g('y', ME) + '.',
  'Na sobě měl starou košil' + g('i', RU) + '.',
  'Od mám' + g('y', 'rod ženský, vzor žena (od ženy) → y') + ' jsem dostal dárek.'],
]

used = {fill(s) for L in (V.R, V.MZ, V.MP) for n, it in L for s in it}
pref = {0: 'rod mužský, ', 1: 'rod mužský, ', 2: 'rod mužský, ', 3: 'rod mužský, ', 4: 'rod mužský, ', 5: 'rod mužský, ', 6: 'rod ženský, ', 7: 'rod střední, '}
easy_old = []
for k in range(8):
    for s in O.B[k][1]:
        if fill(s) in used or '{!' in s: continue
        easy_old.append(mzrod(rod(s, pref[k])))
# rozdělit staré věty po pěti do každého mixu (střídavě z různých témat)
easy_old = [s for s in easy_old if 'rod mužský' in s][:50]
MZ = []
for i, (n, it) in enumerate(V.MZ):
    MZ.append((n, [mzrod(s) for s in it] + ZM[i] + easy_old[i::10][:5]))

# ---------- mix pokročilý: +10 ----------
PM = [
 'Sestra jezdí každý týden vlakem do Břeclav' + g('i', BRE, True) + '.',
 'Na rohu ulice je malá opravna obuv' + g('i', OBUV, True) + '.',
 'Do Jihlav' + g('y', 'rod ženský: Jihlava → vzor žena (do ženy) → y. Srovnej: do Břeclavi.', True) + ' jsme jeli autobusem.',
 'Polévku jsme ohřáli na pánv' + g('i', PIS('pánev', 'na pánvi'), True) + '.',
 'Na zahradě stála plechová konev a v konv' + g('i', PIS('konev', 'v konvi'), True) + ' byla dešťová voda.',
 'Klika na dveřích byla z lesklé mosaz' + g('i', KOST('mosaz', 'z mosazi'), True) + '.',
 'Na výletě jsme se zastavili v Litomyšl' + g('i', PIS('Litomyšl', 'v Litomyšli'), True) + '.',
 'Babička se narodila v Mladé Boleslav' + g('i', KOST('Boleslav', 'v Boleslavi'), True) + '.',
 'Do Opav' + g('y', 'rod ženský: Opava → vzor žena (do ženy) → y', True) + ' jsme dorazili večer.',
 'Po silnici se courali pštros' + g('i', ZA('se coural'), True) + '.',
 'V zoo jsme fotili pštros' + g('y', 'rod mužský, 4. pád mn. č. (fotili ty pány) → y') + '.',
 'Na hranici jsme se setkali se Srb' + g('y', PAN('Srb', 'Srba'), True) + '.',
 'Kronikář psal o válkách s Mongol' + g('y', PAN('Mongol', 'Mongola'), True) + '.',
 'Brambory jsme nosili ve velkých pytl' + g('í', 'rod mužský: pytel → bez pytle → vzor stroj (ve strojích) → í', True, 'í/ý') + 'ch.',
 'Dělníci se s těžkými pytl' + g('i', ST(('pytel', 'pytle')), True) + ' sotva vlekli.',
 'V kotelně se mezi kotl' + g('i', ST(('kotel', 'kotle')), True) + ' nedalo projít.',
 'Krajina byla poznamenaná starými dol' + g('y', 'rod mužský: důl → bez dolu → vzor hrad (ty hrady) → y') + '.',
 'Sportovec před závodem protáhl všechny sval' + g('y', MN.replace(' neživotný', '')) + '.',
 'Na zámku byly dva velké taneční sál' + g('y', MN.replace(' neživotný', '')) + '.',
 'Rytíři přijeli na koních s nablýskanými sedl' + g('y', ME) + '.',
 'Na zahradě poletovali čmeláci a motýl' + g('i', ZA('poletoval'), True) + '.',
 'V lese se pásli los' + g('i', ZA('se pásl'), True) + '.',
 'Myslivci v zimě počítali los' + g('y', 'rod mužský, 4. pád mn. č. (počítali ty pány) → y') + '.',
 'Na výstavě vystavovali chovatelé holub' + g('y', ZA4('vystavovali'), True) + '.',
 'Na louce pásli pastevci osl' + g('y', ZA4('pásli'), True) + '.',
 'V hnízdě krmili dospělí ptáci mladé sokol' + g('y', ZA4('krmili'), True) + '.',
 'Vedoucí tábora se radil s vychovatel' + g('i', MUZ2) + '.',
 'Lékař prohlédl pacientovi kloub' + g('y', 'rod mužský: kloub → vzor hrad (ty hrady) → y') + '.',
 'Fotograf vyfotil na Šumavě dva rys' + g('y', 'rod mužský, 4. pád mn. č. (vyfotil ty pány) → y') + '.',
 'Vyrazili jsme na výpravu s jasnými cíl' + g('i', ST(('cíl', 'cíle')), True) + '.',
 'Do Ostrav' + g('y', 'rod ženský: Ostrava → vzor žena (do ženy) → y', True) + ' jezdí rychlík každou hodinu.',
 'Na pol' + g('í', 'rod střední: pole jde podle vzoru moře (na mořích) → í', True, 'í/ý') + 'ch dozrávalo obilí.',
 'Děti si vyprávěly příběhy se strašidl' + g('y', ME) + '.',
 'Vojáci táhli děla s velkými kol' + g('y', ME) + '.',
 'V zámeckém parku se procházeli páv' + g('i', ZA('se procházel'), True) + '.',
 'Na krmítko se slétli vrabci a sýkor' + g('y', ZE) + '.',
 'Na farmě chovali farmáři pštros' + g('y', ZA4('chovali'), True) + '.',
 'Ráno nás vzbudili kohouti a holub' + g('i', ZA('nás vzbudil'), True) + '.',
 'V hnízdě pípali malí kos' + g('i', ZA('pípal'), True) + '.',
 'Ve stáji ržáli koně a hýkali osl' + g('i', ZA('hýkal'), True) + '.',
 'Po zahradě pobíhali vystrašení králíci a sysl' + g('i', ZA('pobíhal'), True) + '.',
 'Na pastvu vyhnal pastýř osl' + g('y', ZA4('vyhnal'), True) + ' i kozy.',
 'Večer přilétali k rybníku čáp' + g('i', ZA('přilétal'), True) + '.',
 'Ve voliéře se čechrali papoušci a páv' + g('i', ZA('se čechral'), True) + '.',
 'Na stavbě se otáčely obrovské jeřáb' + g('y', 'rod mužský neživotný (ten jeřáb – stroj na stavbě), vzor hrad → y', True) + '.',
 'Vojáci vykopali hluboké zákop' + g('y', 'rod mužský: zákop → vzor hrad (ty hrady) → y') + '.',
 'Ve skříni ležely svetry a šál' + g('y', 'rod mužský: šál → vzor hrad (ty hrady) → y') + '.',
 'Na táboře jsme spali ve spacích pytl' + g('í', 'rod mužský: pytel → bez pytle → vzor stroj (ve strojích) → í', True, 'í/ý') + 'ch.',
 'Kluci se schovali mezi pytl' + g('i', ST(('pytel', 'pytle')), True) + ' s moukou.',
 'V zimě se silnice sypou sol' + g('í', 'rod ženský: sůl → solí, vzor kost (kostí) → í', True, 'í/ý') + '.',
 'Na nové obuv' + g('i', 'rod ženský: obuv → na obuvi, vzor kost (na kosti) → i', True) + ' se objevila skvrna.',
 'Ve Břeclav' + g('i', 'rod ženský: Břeclav → ve Břeclavi, vzor kost (v kosti) → i', True) + ' jsme přestupovali na rychlík.',
 'Babička bydlí nedaleko Břeclav' + g('i', BRE.replace('do Břeclavi', 'nedaleko Břeclavi'), True) + '.',
 'Prodavač nám nabídl velký výběr obuv' + g('i', OBUV, True) + '.',
 'Bydlíme kousek od Jihlav' + g('y', 'rod ženský: Jihlava → vzor žena (od ženy) → y', True) + '.',
 'Pod křídl' + g('y', 'rod střední, vzor město (pod městy) → y') + ' letadla visely nádrže.',
 'Indiáni pádlovali kánoemi s krátkými vesl' + g('y', ME) + '.',
 'V obchodě prodávali ručně vyrobená mýdla a košíky s mýdl' + g('y', ME) + '.',
 'V hodinářství tikaly staré hodiny s kyvadl' + g('y', ME) + '.',
 'Za vesnicí se rozkládala krajina s rozlehlými pol' + g('i', 'rod střední: pole jde podle vzoru moře (s moři) → i, ne podle vzoru město', True) + '.',
 'V zoo jsme krmili želv' + g('y', ZE) + '.',
 'V horách jsme viděli lam' + g('y', ZE) + '.',
 'Ve výběhu se pásly žiraf' + g('y', ZE) + '.',
 'Přátelé se rozloučili s hostitel' + g('i', MUZ2) + '.',
 'Na schůzi se ředitel radil se zaměstnavatel' + g('i', MUZ2) + '.',
 'Pravěcí lidé lovili mamuty a los' + g('y', 'rod mužský, 4. pád mn. č. (lovili ty pány) → y') + '.',
 'Do vesnice se na jaře vrátili čáp' + g('i', ZA('se vrátil'), True) + '.',
 'V aleji rostly vysoké topol' + g('y', 'rod mužský: topol → vzor hrad (ty hrady) → y') + '.',
 'Na hřbitově rostly staré tis' + g('y', 'rod mužský: tis → vzor hrad (ty hrady) → y') + '.',
 'V parku rostly mohutné jilm' + g('y', 'rod mužský: jilm → vzor hrad (ty hrady) → y') + '.',
 'U potoka rostly jív' + g('y', ZE) + '.',
 'Ve sklepě jsme našli staré rám' + g('y', 'rod mužský: rám → vzor hrad (ty hrady) → y') + ' od obrazů.',
 'Kostel stál uprostřed vs' + g('i', 'rod ženský: ves → uprostřed vsi, vzor kost (uprostřed kosti) → i', True) + '.',
 'Do školy nechoď v mokré obuv' + g('i', 'rod ženský: obuv → v obuvi, vzor kost (v kosti) → i', True) + '.',
 'Mezi Brnem a Břeclav' + g('í', 'rod ženský: Břeclav → mezi Břeclaví, vzor kost (kostí) → í', True, 'í/ý') + ' jezdí vlaky často.',
 'Za vesnicí začínala pole a hned za pol' + g('i', POLE, True) + ' les.',
 'Babička vařila guláš ve velké pánv' + g('i', PIS('pánev', 've pánvi'), True) + '.',
 'Na kopci se tyčily dva staré dub' + g('y', 'rod mužský: dub → vzor hrad (ty hrady) → y') + '.',
 'Odpoledne jsme jeli z Břeclav' + g('i', 'rod ženský: Břeclav → z Břeclavi, vzor kost (z kosti) → i', True) + ' domů.',
 'Mezi diváky seděli dva Francouz' + g('i', 'rod mužský: Francouz → vzor muž (ti muži) → i', True) + ' a jeden Španěl.',
]
old_hard = [mzrod(rod(s, 'rod mužský, ')) for s in O.B[8][1] if fill(s) not in used]
old_hard += [mzrod(rod(s, 'rod ženský, ' if ('vzor žena' in s or 'vzor růže' in s) else 'rod mužský, ')) for s in O.B[9][1] if fill(s) not in used and '|i/y|' in s]
pool = [mzrod(s) for s in PM] + old_hard
MP = []
for i, (n, it) in enumerate(V.MP):
    MP.append((n, [mzrod(s) for s in it] + pool[i::10][:10]))

# doplnění, aby měla každá sada 20 míst
EASY_MORE = [
 'Kos' + g('i', 'rod mužský, 1. pád mn. č. (ti páni) → i') + ' hnízdili v keři u plotu.',
 'Na zahradě rostly dva vysoké dub' + g('y', 'rod mužský, vzor hrad (ty hrady) → y') + '.',
 'Na poli stály sloup' + g('y', 'rod mužský, vzor hrad (ty hrady) → y') + ' elektrického vedení.',
 'Ve sklepě jsme našli staré obraz' + g('y', 'rod mužský, vzor hrad (ty hrady) → y') + '.',
 'Chlap' + g('i', 'rod mužský, 1. pád mn. č. (ti páni) → i') + ' nesli těžkou skříň.',
 'Rybáři chytili tři losos' + g('y', 'rod mužský, 4. pád mn. č. (ty pány) → y') + '.',
]
HARD_MORE = [
 'Do Břeclav' + g('i', BRE, True) + ' jezdí autobus i vlak.',
 'V opravně obuv' + g('i', OBUV, True) + ' mi spravili boty.',
 'Mezi pol' + g('i', POLE, True) + ' se klikatil potok.',
 'Na výstavě předváděli chovatelé páv' + g('y', ZA4('předváděli'), True) + '.',
 'S vydělanými peněz' + g('i', ST(('peníz', 'peníze')), True) + ' šetřil na kolo.',
]
for (n, it) in MZ:
    while len(it) < 20: it.append(EASY_MORE.pop(0))
for (n, it) in MP:
    while len(it) < 20: it.append(HARD_MORE.pop(0))
import random
for k, L in enumerate((R, MZ, MP)):
    for i, (n, it) in enumerate(L):
        random.Random(100 * k + i).shuffle(it)
