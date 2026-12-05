# PRA-02 Koncovky podstatných jmen – nová struktura (4. 12. 2026)
# R  = 4 cvičení podle rodů (úroveň 1, kategorie rozboru 0–3)
# MZ = 10 smíšených cvičení – základní (lehká slova)
# MP = 10 smíšených cvičení – pokročilá (těžší slova a chytáky)

def g(a, r, ch=False, o='i/y'):
    return '{%s%s|%s|%s}' % ('!' if ch else '', a, o, r)

# --- opakované zdůvodnění (klíčová slova rodů čte cats.pra02) ---
MZ1 = 'rod mužský životný, 1. pád mn. č. (ti páni) → i'
MZ4 = 'rod mužský životný, 4. pád mn. č. (ty pány) → y'
MZ7 = 'rod mužský životný, 7. pád mn. č. (s pány) → y'
MUZ = 'rod mužský životný, vzor muž (s muži) → i'
MUZ3 = 'rod mužský životný, vzor muž (muži) → i'
ZA = lambda kdo: 'rod mužský životný, podmět stojí až za slovesem: kdo %s? ti páni → i' % kdo
MN = 'rod mužský neživotný, vzor hrad (ty hrady) → y'
MN7 = 'rod mužský neživotný, vzor hrad (s hrady, mezi hrady) → y'
PEN = 'rod mužský neživotný: peníz → bez peníze → vzor stroj (se stroji) → i'
LES = 'rod mužský neživotný, vzor hrad, ale v 6. pádě mn. č. má koncovku -ích (v lesích)'
ZE = 'rod ženský, vzor žena (ty ženy) → y'
RU = 'rod ženský, vzor růže (tu růži) → i'
SUL = 'rod ženský: sůl → bez soli, vzor kost (bez kosti) → i'
ME = 'rod střední, vzor město (s městy) → y'
MO = 'rod střední, vzor moře (na moři) → i'
POLE = 'rod střední: pole jde podle vzoru moře (mezi moři) → i, ne podle vzoru město'
FR = 'rod mužský životný: Francouz → bez Francouze → vzor muž (s muži) → i'
SP = 'rod mužský životný: Španěl → bez Španěla → vzor pán (s pány) → y'
IT = 'rod mužský životný: Ital → bez Itala → vzor pán (s pány) → y'
GEN = 'rod mužský životný: generál → bez generála → vzor pán (s pány) → y, ne vzor muž'
KOSA = 'rod ženský (ta kosa – nástroj na sekání trávy), vzor žena → y. Nejde o ptáky kosy.'

R = [
('Rod mužský životný', [
 'Na stromě hlasitě zpívali kos' + g('i', MZ1) + '.',
 'Děti v parku krmily holub' + g('y', MZ4) + '.',
 'Myslivec vyrazil do lesa se sokol' + g('y', MZ7) + '.',
 'Půjčil jsem kolo svému přítel' + g('i', 'rod mužský životný, 3. pád j. č., vzor muž (muži) → i') + '.',
 'Na schůzi jsme mluvili s předsed' + g('y', 'rod mužský životný, vzor předseda (s předsedy) → y') + ' obou klubů.',
 'Lv' + g('i', MZ1) + ' odpočívali ve stínu skály.',
 'Ošetřovatel zavedl osl' + g('y', MZ4) + ' do stáje.',
 'Starosta se sešel s obyvatel' + g('i', MUZ) + ' města.',
 'Kolem rybníka se pomalu procházeli čáp' + g('i', ZA('se procházel'), True) + '.',
 'Za stádem ovcí běželi dva velcí ps' + g('i', ZA('běžel'), True) + '.']),
('Rod mužský neživotný', [
 'Na kraji vesnice rostly mohutné dub' + g('y', MN) + '.',
 'Ve třídě stály nové stol' + g('y', MN) + '.',
 'V lese jsme našli tři hřib' + g('y', MN) + '.',
 'Na stěnách galerie visely vzácné obraz' + g('y', MN) + '.',
 'Mezi strom' + g('y', MN7) + ' vedla úzká pěšina.',
 'Řeka vytvořila v údolí malé ostrov' + g('y', MN) + '.',
 'Kolem cesty stály dřevěné sloup' + g('y', MN) + '.',
 'Z řeky trčely staré kůl' + g('y', 'rod mužský neživotný (ten kůl), vzor hrad → y. Nejde o živé bytosti.') + '.',
 'Za zmrzlinu jsem zaplatil drobnými peněz' + g('i', PEN, True) + '.',
 'V les' + g('í', LES, True, 'í/ý') + 'ch kolem chaty roste mnoho borůvek.']),
('Rod ženský', [
 'V potoce plavaly malé ryb' + g('y', ZE) + '.',
 'V neděl' + g('i', 'rod ženský, vzor růže (neděle – bez neděle) → i') + ' pojedeme k babičce.',
 'Na návsi rostly staré líp' + g('y', ZE) + '.',
 'Počkej prosím chvíl' + g('i', RU) + '.',
 'Polévka byla úplně bez sol' + g('i', SUL, True) + '.',
 'Na stole ležely staré map' + g('y', ZE) + '.',
 'Ke koncertu si vezmi bílou košil' + g('i', RU) + '.',
 'Nad mořem se tyčily strmé skál' + g('y', ZE) + '.',
 'Na pláži rostly vysoké palm' + g('y', 'rod ženský (ta palma), vzor žena → y. Měkké i patří jen k měkkým vzorům.', True) + '.',
 'Na stěně stodoly visely staré kos' + g('y', KOSA, True) + '.']),
('Rod střední', [
 'Ptáci mávali silnými křídl' + g('y', ME) + '.',
 'Na pol' + g('i', MO) + ' rostla kukuřice.',
 'Básník si rád hraje se slov' + g('y', ME) + '.',
 'Na neb' + g('i', 'rod střední, nebe jde podle vzoru moře (na moři) → i') + ' zářily tisíce hvězd.',
 'Kovář pracoval těžkými kladiv' + g('y', ME) + '.',
 'Před divadl' + g('y', 'rod střední, vzor město (před městy) → y') + ' stály dlouhé fronty.',
 'Auta jezdila v mlze s rozsvícenými světl' + g('y', ME) + '.',
 'Cesta vedla mezi pol' + g('i', POLE, True) + '.',
 'Pod čísl' + g('y', 'rod střední, vzor město (pod městy) → y') + ' na tabuli byly obrázky.',
 'Pejsek si hrál se starými kol' + g('y', ME) + ' od kočárku.']),
]

MZ = [
('Mix 1', [
 'Dva ps' + g('i', MZ1) + ' štěkali na zahradě.',
 'V lese rostly vysoké strom' + g('y', MN) + '.',
 'V rybníce plavaly ryb' + g('y', ZE) + '.',
 'Děti si hrály na pol' + g('i', MO) + '.',
 'Holub' + g('i', MZ1) + ' vrkali na střeše.',
 'Na stole stály dvě váz' + g('y', ZE) + '.',
 'Ve sklepě ležely staré sud' + g('y', MN) + '.',
 'Tatínek šel na procházku se ps' + g('y', MZ7) + '.',
 'Na louce se pásly koz' + g('y', ZE) + '.',
 'Učitel nám na tabuli ukázal příklad s čísl' + g('y', ME) + '.']),
('Mix 2', [
 'V parku rozkvetly líp' + g('y', ZE) + '.',
 'Kos' + g('i', MZ1) + ' zpívali na střeše.',
 'Ve třídě stály nové lavice a stol' + g('y', MN) + '.',
 'Na pol' + g('i', MO) + ' pracoval traktor.',
 'Maminka koupila tři ryb' + g('y', ZE) + '.',
 'Kluci krmili na náměstí holub' + g('y', MZ4) + '.',
 'V neděl' + g('i', 'rod ženský, vzor růže (neděle – bez neděle) → i') + ' jsme byli v kině.',
 'Na stěně visely obraz' + g('y', MN) + '.',
 'Tatínek mluvil s učitel' + g('i', MUZ) + '.',
 'Na kopci stály tři sloup' + g('y', MN) + '.']),
('Mix 3', [
 'V lese houkaly sov' + g('y', ZE) + '.',
 'Osl' + g('i', MZ1) + ' stáli v ohradě.',
 'Vlak projížděl mezi strom' + g('y', MN7) + '.',
 'Počkej chvíl' + g('i', RU) + ', hned přijdu.',
 'V zoo jsme viděli lv' + g('y', MZ4) + '.',
 'Na stole ležely map' + g('y', ZE) + '.',
 'Na neb' + g('i', 'rod střední, nebe jde podle vzoru moře (na moři) → i') + ' svítilo slunce.',
 'Na zahradě rostly dub' + g('y', MN) + '.',
 'Dědeček seděl na lavičce s přátel' + g('i', MUZ) + '.',
 'Kráv' + g('y', ZE) + ' se pásly na louce.']),
('Mix 4', [
 'Rybář chytil dva losos' + g('y', MZ4) + '.',
 'Na louce rostly vysoké tráv' + g('y', ZE) + '.',
 'Po silnici jezdily autobus' + g('y', MN) + '.',
 'Mezi letadl' + g('y', 'rod střední, vzor město (mezi městy) → y') + ' jezdilo hasičské auto.',
 'Děti volaly na ps' + g('y', 'rod mužský životný, 4. pád mn. č. (volaly na ty pány) → y') + '.',
 'Ve vodě plavaly žáb' + g('y', ZE) + '.',
 'V pokoji visely nové závěs' + g('y', MN) + '.',
 'Čáp' + g('i', MZ1) + ' seděli na komíně.',
 'Maminka si koupila novou košil' + g('i', RU) + '.',
 'Ptáci mávali křídl' + g('y', ME) + '.']),
('Mix 5', [
 'Na rybníku plavaly hus' + g('y', ZE) + '.',
 'Pastýř hlídal ovce se ps' + g('y', MZ7) + '.',
 'U silnice stály dřevěné sloup' + g('y', MN) + '.',
 'Na pol' + g('i', MO) + ' rostlo obilí.',
 'Sob' + g('i', MZ1) + ' táhli saně.',
 'Ve městě jsou tři škol' + g('y', ZE) + '.',
 'Na dvoře stály dva voz' + g('y', MN) + '.',
 'Na výlet jsme jeli s učitel' + g('i', MUZ) + '.',
 'Sysl' + g('i', MZ1) + ' vykukovali z nor.',
 'Hráli jsme si se slov' + g('y', ME) + '.']),
('Mix 6', [
 'Na louce jsme viděli osl' + g('y', MZ4) + '.',
 'Na hoře se tyčily skál' + g('y', ZE) + '.',
 'Dub' + g('y', MN) + ' rostly u řeky.',
 'Traktor oral na pol' + g('i', MO) + '.',
 'Kos' + g('i', MZ1) + ' hledali v trávě žížaly.',
 'Na sobě měl modrou košil' + g('i', RU) + '.',
 'V lese jsme našli hřib' + g('y', MN) + '.',
 'Před domem si hráli kluci se ps' + g('y', MZ7) + '.',
 'Kluci si hráli s letadl' + g('y', ME) + '.',
 'Na dvoře se procházely koz' + g('y', ZE) + '.']),
('Mix 7', [
 'Holub' + g('i', MZ1) + ' sedí na střeše.',
 'Ve vesnici stály staré dom' + g('y', MN) + '.',
 'V aleji rostly staré líp' + g('y', ZE) + '.',
 'Na neb' + g('i', 'rod střední, nebe jde podle vzoru moře (na moři) → i') + ' se objevila duha.',
 'Ve výběhu jsme pozorovali sob' + g('y', MZ4) + '.',
 'Táta jel autem s rozsvícenými světl' + g('y', ME) + '.',
 'V neděl' + g('i', 'rod ženský, vzor růže (neděle – bez neděle) → i') + ' jsme jeli k babičce.',
 'Kluci si zahráli fotbal s učitel' + g('i', MUZ) + '.',
 'Orl' + g('i', MZ1) + ' kroužili nad údolím.',
 'Na louce se pásly ovce a kráv' + g('y', ZE) + '.']),
('Mix 8', [
 'Ve městě jsou dvě škol' + g('y', ZE) + '.',
 'Myslivec šel do lesa se ps' + g('y', MZ7) + '.',
 'Kolem hradu se rozkládaly husté les' + g('y', MN) + '.',
 'Pes běžel po pol' + g('i', MO) + '.',
 'Ve vodě se koupaly kachny a hus' + g('y', ZE) + '.',
 'Lv' + g('i', MZ1) + ' spali ve stínu.',
 'V zimě bývají silné mraz' + g('y', MN) + '.',
 'Počkej na mě chvíl' + g('i', RU) + '.',
 'Na výstavě jsme obdivovali motýl' + g('y', MZ4) + '.',
 'Strom byl ozdobený světl' + g('y', ME) + '.']),
('Mix 9', [
 'Děti pozorovaly na zahradě kos' + g('y', 'rod mužský životný (ten kos – pták), 4. pád mn. č. (ty pány) → y') + '.',
 'Ve sklepě stály sud' + g('y', MN) + ' s vínem.',
 'Ve škole jsme kreslili map' + g('y', ZE) + '.',
 'Zajíc se schoval na pol' + g('i', MO) + '.',
 'Osl' + g('i', MZ1) + ' nesli těžké náklady.',
 'U rybníka stály staré vrb' + g('y', ZE) + '.',
 'Kluci si stavěli bunkr se svými přátel' + g('i', MUZ) + '.',
 'Řeka tekla mezi ostrov' + g('y', MN7) + '.',
 'Na neb' + g('i', 'rod střední, nebe jde podle vzoru moře (na moři) → i') + ' bylo plno mraků.',
 'Na louce jsme viděli dva čáp' + g('y', MZ4) + '.']),
('Mix 10', [
 'Ps' + g('i', MZ1) + ' štěkali na pošťáka.',
 'Ve třídě jsou nové stol' + g('y', MN) + ' a židle.',
 'Maminka uvařila polévku z ryb' + g('y', 'rod ženský, vzor žena (z ženy) → y') + '.',
 'Napsali jsme dopis paní učitelce a panu učitel' + g('i', MUZ3) + '.',
 'Na pol' + g('i', MO) + ' jsme viděli bažanta.',
 'V zoo krmili ošetřovatelé lv' + g('y', MZ4) + '.',
 'Pod strom' + g('y', 'rod mužský neživotný, vzor hrad (pod hrady) → y') + ' ležely žaludy.',
 'Na stole leží dvě map' + g('y', ZE) + '.',
 'Do školy jsme přinesli obrázky s čísl' + g('y', ME) + '.',
 'V neděl' + g('i', 'rod ženský, vzor růže (neděle – bez neděle) → i') + ' jdeme do divadla.']),
]

MP = [
('Mix 1', [
 'S Francouz' + g('i', FR, True) + ' jsme se domluvili anglicky.',
 'V les' + g('í', LES, True, 'í/ý') + 'ch na Šumavě žijí rysové.',
 'Na hřišti se honili kluci se Španěl' + g('y', SP, True) + '.',
 'Na stěně stodoly visely staré kos' + g('y', KOSA, True) + ' a hrábě.',
 'Ve výběhu se celé odpoledne vyhřívali lv' + g('i', ZA('se vyhříval'), True) + '.',
 'Generál přehlížel vojáky spolu s admirál' + g('y', 'rod mužský životný: admirál → bez admirála → vzor pán (s pány) → y, ne vzor muž', True) + '.',
 'Do těsta nedávej moc sol' + g('i', SUL, True) + '.',
 'Hrad obklopovaly hluboké příkop' + g('y', MN) + '.',
 'Malíř namaloval krajinu s pol' + g('i', 'rod střední: pole jde podle vzoru moře (s moři) → i', True) + ' a lesy.',
 'Proti proudu řeky táhli losos' + g('i', ZA('táhl'), True) + '.']),
('Mix 2', [
 'Na konferenci jsme se setkali s Ital' + g('y', IT, True) + '.',
 'Vojáci zasalutovali před generál' + g('y', GEN, True) + '.',
 'Z nory vykoukli zvědaví sysl' + g('i', ZA('vykoukl'), True) + '.',
 'Krmítko jsme zavěsili na větev mezi dvě líp' + g('y', ZE) + '.',
 'Nevím, co mám dělat s těmi peněz' + g('i', 'rod mužský neživotný: peníz → bez peníze → vzor stroj (s těmi stroji) → i', True) + '.',
 'Mezi diváky seděli i dva Francouz' + g('i', 'rod mužský životný: Francouz → vzor muž (ti muži) → i', True) + '.',
 'Celou noc nás budily silné náraz' + g('y', MN) + ' větru.',
 'Táta se vrátil z hor s plnými zavazadl' + g('y', 'rod střední: zavazadlo → vzor město (s městy) → y') + '.',
 'Ornitologové počítali na rybníce jeřáb' + g('y', 'rod mužský životný (ten jeřáb – pták), 4. pád mn. č. (ty pány) → y') + '.',
 'Náš tým porazil v hokeji Rus' + g('y', 'rod mužský životný: Rus → bez Rusa → vzor pán (ty pány) → y', True) + '.']),
('Mix 3', [
 'Naše třída si dopisuje se Španěl' + g('y', SP, True) + '.',
 'O les' + g('í', LES + ' (o lesích)', True, 'í/ý') + 'ch se v té knize píše hodně.',
 'Ztratil jsem peněženku i s peněz' + g('i', PEN, True) + '.',
 'U krmítka se střídali kos' + g('i', ZA('se střídal'), True) + ' a drozdi.',
 'Strýc přivezl z Norska fotky se sob' + g('y', MZ7) + '.',
 'Před senosečí bylo potřeba naostřit všechny kos' + g('y', KOSA, True) + '.',
 'Kuchař ochutnal omáčku a přidal špetku sol' + g('i', SUL, True) + '.',
 'Motýl zamával barevnými křídl' + g('y', ME) + '.',
 'Vojáci se kryli za val' + g('y', 'rod mužský neživotný: val → vzor hrad (za hrady) → y') + '.',
 'Ředitel se před školou pozdravil se dvěma učitel' + g('i', 'rod mužský životný, vzor muž (se dvěma muži) → i') + '.']),
('Mix 4', [
 'Francouz' + g('i', 'rod mužský životný, 1. pád mn. č.: Francouz → vzor muž (ti muži) → i', True) + ' jsou známí svou kuchyní.',
 'Nad rybníkem zakroužili čáp' + g('i', ZA('zakroužil'), True) + '.',
 'Babička nás k Vánocům obdarovala peněz' + g('i', PEN, True) + '.',
 'Myslivci chrání v les' + g('í', LES, True, 'í/ý') + 'ch zvěř.',
 'V sadu zrály hrušky a slív' + g('y', ZE) + '.',
 'Na trhu jsme smlouvali s Arab' + g('y', 'rod mužský životný: Arab → bez Araba → vzor pán (s pány) → y', True) + '.',
 'Nad pol' + g('i', 'rod střední: pole jde podle vzoru moře (nad moři) → i, ne podle vzoru město', True) + ' se vznášel skřivan.',
 'Celou noc u sousedů štěkali ps' + g('i', ZA('štěkal'), True) + '.',
 'Pravěcí lovci lovili mamuty a sob' + g('y', MZ4) + '.',
 'Během bouřky jsme slyšeli silné hrom' + g('y', MN) + '.']),
('Mix 5', [
 'Naši hokejisté hráli finále s Rus' + g('y', 'rod mužský životný: Rus → bez Rusa → vzor pán (s pány) → y', True) + '.',
 'V les' + g('í', LES, True, 'í/ý') + 'ch na severu žijí losi.',
 'Bez sol' + g('i', SUL, True) + ' je jídlo mdlé.',
 'Kolem nás proběhli dva ps' + g('i', ZA('proběhl'), True) + '.',
 'V moři žijí velryb' + g('y', ZE) + '.',
 'Rodiče se dlouho radili s ředitel' + g('i', MUZ) + ' obou škol.',
 'Sousedé se na dovolené seznámili s Francouz' + g('i', FR, True) + '.',
 'Kouzelník čaroval se zrcadl' + g('y', 'rod střední: zrcadlo → vzor město (s městy) → y') + '.',
 'Zloději vnikli do domu a ukradli obraz' + g('y', MN) + '.',
 'Na podzim odlétají do teplých krajin čáp' + g('i', ZA('odlétá'), True) + '.']),
('Mix 6', [
 'S Ital' + g('y', IT, True) + ' jsme se domlouvali rukama nohama.',
 'Na pobřeží jsme obdivovali vysoké útes' + g('y', MN) + '.',
 'Rybáři z vesnice lovili losos' + g('y', 'rod mužský životný (ten losos), 4. pád mn. č. (ty pány) → y') + '.',
 'Pradědeček si pamatoval mrazivé zim' + g('y', ZE) + '.',
 'S peněz' + g('i', PEN, True) + ' musíš zacházet opatrně.',
 'Mezi dvěma pol' + g('i', POLE, True) + ' stál osamělý strom.',
 'Prezident se setkal s generál' + g('y', GEN, True) + ' armády.',
 'Kuchařka nakrájela cibul' + g('i', RU) + '.',
 'Na střeše hlasitě hvízdali kos' + g('i', ZA('hvízdal'), True) + '.',
 'Po silnici se valily nákladní voz' + g('y', MN) + '.']),
('Mix 7', [
 'Na výletě nás provázeli dva Francouz' + g('i', 'rod mužský životný, podmět za slovesem: Francouz → vzor muž (ti muži) → i', True) + '.',
 'V těch les' + g('í', LES, True, 'í/ý') + 'ch jsme loni sbírali houby.',
 'Nad jezerem kroužili dva orl' + g('i', ZA('kroužil'), True) + '.',
 'Na zahradě stály tři včelí úl' + g('y', 'rod mužský neživotný: úl → vzor hrad (ty hrady) → y') + '.',
 'Na trhu se dalo platit i cizími peněz' + g('i', PEN, True) + '.',
 'Z jeskyně jsme vylezli celí od hlín' + g('y', 'rod ženský, vzor žena (od ženy) → y') + '.',
 'Ošetřovatel v zoo krmil sup' + g('y', 'rod mužský životný (ten sup), 4. pád mn. č. (ty pány) → y') + '.',
 'Na slavnosti jsme ozdobili zahradu svítidl' + g('y', 'rod střední: svítidlo → vzor město (s městy) → y') + '.',
 'Ve finále se naši fotbalisté utkali se Španěl' + g('y', SP, True) + '.',
 'Ve vs' + g('i', 'rod ženský: ves → ve vsi, vzor kost (v kosti) → i', True) + ' stál starý kostel.']),
('Mix 8', [
 'Na táboře jsme se spřátelili s Francouz' + g('i', FR, True) + '.',
 'Myslivec nám vyprávěl o les' + g('í', LES + ' (o lesích)', True, 'í/ý') + 'ch kolem vesnice.',
 'Ze stodoly vyběhli vyplašení osl' + g('i', ZA('vyběhl'), True) + '.',
 'Na polních cestách se tvořily hluboké výmol' + g('y', 'rod mužský neživotný: výmol → vzor hrad (ty hrady) → y') + '.',
 'Bratr sbírá porcelánové sov' + g('y', ZE) + '.',
 'Rytíři statečně bojovali s nepřátel' + g('i', 'rod mužský životný: nepřítel → vzor muž (s muži) → i') + '.',
 'Za kolo jsem zaplatil vlastními peněz' + g('i', PEN, True) + '.',
 'Celé dopoledne jsme jezdili po pol' + g('í', 'rod střední: pole jde podle vzoru moře (po mořích) → í', True, 'í/ý') + 'ch.',
 'Děti chytaly do síťky motýl' + g('y', MZ4) + '.',
 'Po dešti se na louce objevily bedl' + g('y', 'rod ženský: bedla (houba) → vzor žena (ty ženy) → y') + '.']),
('Mix 9', [
 'Turisté se nechali vyfotit se dvěma Španěl' + g('y', SP, True) + '.',
 'Rád se toulám po les' + g('í', LES + ' (po lesích)', True, 'í/ý') + 'ch.',
 'Ve stínu stromů odpočívali sob' + g('i', ZA('odpočíval'), True) + '.',
 'Do těsta se přidává špetka sol' + g('i', SUL, True) + '.',
 'Lupiči utekli se všemi peněz' + g('i', PEN, True) + '.',
 'Ve vesnici stály dřevěné chalup' + g('y', ZE) + '.',
 'Kluci postavili na potoce z kamenů dva splav' + g('y', MN) + '.',
 'Na výlet jsme vyrazili s přáteli z Brna a s jejich učitel' + g('i', MUZ) + '.',
 'Myš se schovala mezi stébl' + g('y', 'rod střední: stéblo → vzor město (mezi městy) → y') + ' trávy.',
 'Na výstavě jsme obdivovali exotické páv' + g('y', MZ4) + '.']),
('Mix 10', [
 'Na kurzu vaření jsme se učili s Francouz' + g('i', FR, True) + '.',
 'Na stole ležely plány a nákres' + g('y', MN) + '.',
 'Nad horami se vznášeli sup' + g('i', ZA('se vznášel'), True) + '.',
 'V pohádce vystupovaly tři víl' + g('y', ZE) + '.',
 'Na pouti jsme platili našetřenými peněz' + g('i', PEN, True) + '.',
 'Ráno se na loukách i na pol' + g('í', 'rod střední: pole jde podle vzoru moře (na mořích) → í', True, 'í/ý') + 'ch leskla rosa.',
 'Vojáci zdravili své generál' + g('y', 'rod mužský životný: generál → vzor pán (ty pány) → y, ne vzor muž', True) + '.',
 'V okolních vs' + g('í', 'rod ženský: ves → ve vsi → ve vsích → í', True, 'í/ý') + 'ch žilo jen pár lidí.',
 'Na půdě jsme našli staré obraz' + g('y', MN) + ' v rámech.',
 'O prázdninách jsme cestovali s Ital' + g('y', IT, True) + ' po Sicílii.']),
]
