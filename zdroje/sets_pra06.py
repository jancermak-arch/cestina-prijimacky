# PRA-06 bě/bje, vě/vje, pě, mě/mně
def e(a, r, ch=False): return '{%s%s|ě/je|%s}' % ('!' if ch else '', a, r)
def m(a, r, ch=False):
    o = 'Mě/Mně' if a[0] == 'M' else 'mě/mně'
    return '{%s%s|%s|%s}' % ('!' if ch else '', a, o, r)
BJ = 'předpona ob- + kořen s j → bje'
VJ = 'předpona v- + kořen s j → vje'
NJ = 'v kořeni není j, nejde o předponu → ě'
PE = 'po p píšeme vždy pě'
MS = 'v příbuzném slově není n → mě'
MN = 'v příbuzném slově je n → mně'
M24 = 'zájmeno já ve 2. nebo 4. pádě (koho?) → mě'
M36 = 'zájmeno já ve 3. nebo 6. pádě (komu? o kom?) → mně'
B = [
('bě × bje', [
 'K ob' + e('ě', 'oběd – ' + NJ) + 'du byla rajská polévka.',
 'Vědci ob' + e('je', 'objevit – ' + BJ) + 'vili novou kometu.',
 'Kluci rychle ob' + e('ě', 'oběhnout – předpona ob- + kořen běh- (běhat) → bě', True) + 'hli celé hřiště.',
 'Láhev má ob' + e('je', 'objem – ' + BJ) + 'm jeden litr.',
 'Musíme ob' + e('je', 'objet – ob- + jet → bje') + 't uzavřenou silnici.',
 'Zítra si ob' + e('je', 'objednat – ' + BJ) + 'dnáme pizzu.',
 'Ob' + e('ě', 'obě – ' + NJ) + ' sestry chodí do stejné třídy.',
 'Pes rád b' + e('ě', 'běhat – ' + NJ) + 'há po louce.',
 'Fotograf vyměnil ob' + e('je', 'objektiv – ' + BJ) + 'ktiv.',
 'Při nehodě naštěstí nebyly žádné ob' + e('ě', 'oběť – nejde o předponu ob-, v kořeni není j → bě', True) + 'ti.']),
('vě × vje', [
 'Auto v' + e('je', 'vjet – ' + VJ) + 'lo do garáže.',
 'Před v' + e('je', 'vjezd – ' + VJ) + 'zdem stál strážník.',
 'Na stole ležela zvláštní v' + e('ě', 'věc – ' + NJ) + 'c.',
 'Na louce rozkvetl první kv' + e('ě', 'květ – ' + NJ) + 't.',
 'Na náměstí stojí vysoká v' + e('ě', 'věž – ' + NJ) + 'ž.',
 'Na kluziště nesmíte v' + e('je', 'vjet – v- + jet → vje') + 't na kole.',
 'Tvůj pes je velmi v' + e('ě', 'věrný – ' + NJ) + 'rný.',
 'Kabát pověs na v' + e('ě', 'věšák – ' + NJ) + 'šák.',
 'Babička mi dala do vlasů v' + e('ě', 'věnec – ' + NJ) + 'nec z kopretin.',
 'Princezna se ovívala v' + e('ě', 'vějíř – nejde o předponu v-, slovo se píše vě', True) + 'jířem.']),
('pě a předpony ob-, v-', [
 'Na stole leželo p' + e('ě', 'pět – ' + PE) + 't jablek.',
 'Kluk vztekle zatnul p' + e('ě', 'pěst – ' + PE) + 'st.',
 'Je to opravdu p' + e('ě', 'pěkný – ' + PE) + 'kný obrázek.',
 'Ze sálu se ozýval krásný zp' + e('ě', 'zpěv – ' + PE) + 'v.',
 'Do školy chodím p' + e('ě', 'pěšky – ' + PE) + 'šky.',
 'Na horké čokoládě byla p' + e('ě', 'pěna – ' + PE) + 'na.',
 'Musím sp' + e('ě', 'spěchat – ' + PE) + 'chat na autobus.',
 'Z diktátu jsem dostal p' + e('ě', 'pětka – ' + PE) + 'tku.',
 'Za rohem se ob' + e('je', 'objevit se – ' + BJ) + 'vil kamarád.',
 'Do zatáčky v' + e('je', 'vjet – ' + VJ) + 'l motorkář příliš rychle.']),
('mě ve slovech', [
 'Bydlím ve velkém ' + m('mě', 'město – ' + MS) + 'stě.',
 'Na nebi svítil ' + m('mě', 'měsíc – ' + MS) + 'síc.',
 'Na ná' + m('mě', 'náměstí – ' + MS) + 'stí stojí socha.',
 'Polštář je krásně ' + m('mě', 'měkký – ' + MS) + 'kký.',
 'V rozvrhu je nějaká z' + m('mě', 'změna – ' + MS) + 'na.',
 'Kotel je vyrobený z ' + m('mě', 'měď – ' + MS) + 'di.',
 'Tatínek ' + m('mě', 'měřit – ' + MS) + 'řil délku pokoje.',
 'Dědeček je ze' + m('mě', 'zemědělec – ' + MS) + 'dělec.',
 'Malý Jakub už u' + m('mě', 'umět – v příbuzném slově není n → mě', True) + 'l číst.',
 'Dědeček zapo' + m('mně', 'zapomněl – od zapomenout, ' + MN) + 'l brýle.']),
('mně ve slovech', [
 'Sestra zapo' + m('mně', 'zapomněla – od zapomenout, ' + MN) + 'la klíče.',
 'Dědeček si vzpo' + m('mně', 'vzpomněl – od vzpomenout, ' + MN) + 'l na mládí.',
 'Učitel nám připo' + m('mně', 'připomněl – od připomenout, ' + MN) + 'l domácí úkol.',
 'Na louce kvetly modré po' + m('mně', 'pomněnka – příbuzné s pomnít, zapomenout → mně', True) + 'nky.',
 'Rozpo' + m('mně', 'rozpomněl – od rozpomenout se, ' + MN) + 'l jsem se, kde jsem nechal míč.',
 'Staré lavice jsme vy' + m('mě', 'vyměnit – kořen měn-, n je až za ě → mě', True) + 'nili za nové.',
 'Kdo zapo' + m('mně', 'zapomněl – od zapomenout, ' + MN) + 'l svačinu?',
 'Rozu' + m('mě', 'rozumět – od rozum, není tam n → mě', True) + 'l jsi tomu?',
 'Ta píseň mi připo' + m('mně', 'připomněla – od připomenout, ' + MN) + 'la prázdniny.',
 'Ve škole se nám z' + m('mě', 'změnit – ' + MS) + 'nil rozvrh.']),
('Zájmeno mě (2. a 4. pád)', [
 'Pozvali ' + m('mě', 'pozvali koho? mě – ' + M24) + ' na oslavu.',
 'Bez ' + m('mě', 'bez koho? bez mě – ' + M24) + ' nikam nechoď.',
 'Zeptal se ' + m('mě', 'zeptal se koho? mě – ' + M24) + ' na cestu.',
 'Kamarádi ' + m('mě', 'čekali koho? mě – ' + M24) + ' čekali před školou.',
 'Ten film ' + m('mě', 'nebavil koho? mě – ' + M24) + ' vůbec nebavil.',
 'Učitelka ' + m('mě', 'pochválila koho? mě – ' + M24) + ' pochválila.',
 'Pes ' + m('mě', 'kousl koho? mě – ' + M24) + ' kousl do nohy.',
 'Babička ' + m('mě', 'objala koho? mě – ' + M24) + ' objala.',
 'Dej to ' + m('mně', 'dej komu? mně – ' + M36, True) + '.',
 'Vezmi ' + m('mě', 'vezmi koho? mě – ' + M24) + ' s sebou!']),
('Zájmeno mně (3. a 6. pád)', [
 'Půjč ' + m('mně', 'půjč komu? mně – ' + M36) + ' prosím tužku.',
 'Mluvili o ' + m('mně', 'o kom? o mně – ' + M36) + ' celý večer.',
 'Řekni ' + m('mně', 'řekni komu? mně – ' + M36) + ' pravdu.',
 'Dědeček ' + m('mně', 'vyprávěl komu? mně – ' + M36) + ' vyprávěl pohádku.',
 'Je ' + m('mně', 'je komu zima? mně – ' + M36) + ' zima.',
 'Kamarádka ' + m('mně', 'poslala komu? mně – ' + M36) + ' poslala dopis.',
 'Kluci ke ' + m('mně', 'ke komu? ke mně – ' + M36) + ' přiběhli.',
 'Stůj při ' + m('mně', 'při kom? při mně – ' + M36) + '.',
 'Neruš ' + m('mě', 'neruš koho? mě – ' + M24, True) + ', učím se.',
 'Na ' + m('mně', 'na kom? na mně – ' + M36) + ' nezáleží.']),
('Mě × mně v zájmenu', [
 'Pochválili ' + m('mě', 'koho? mě – ' + M24) + ' za úkol.',
 'Dali ' + m('mně', 'komu? mně – ' + M36) + ' jedničku.',
 'Přišli ke ' + m('mně', 'ke komu? mně – ' + M36) + ' na návštěvu.',
 'Zastav se pro ' + m('mě', 'pro koho? pro mě – 4. pád → mě', True) + '.',
 'Kvůli ' + m('mně', 'kvůli komu? kvůli mně – 3. pád → mně', True) + ' jsme přišli pozdě.',
 'Kromě ' + m('mě', 'kromě koho? kromě mě – 2. pád → mě', True) + ' přišli všichni.',
 'Proti ' + m('mně', 'proti komu? proti mně – 3. pád → mně') + ' hrál Ondra.',
 'Bolí ' + m('mě', 'bolí koho? mě – ' + M24) + ' hlava.',
 'Líbí se ' + m('mně', 'líbí se komu? mně – ' + M36) + ' tvoje kolo.',
 'Zapomněli na ' + m('mě', 'na koho? na mě – 4. pád → mě', True) + '.']),
('Chytáky', [
 'Pes ob' + e('ě', 'oběhnout – ob- + běh- (běhat) → bě', True) + 'hl dům dvakrát.',
 'Ob' + e('ě', 'obětavý – od oběť, v kořeni není j → bě', True) + 'tavá sestra pečovala o nemocné.',
 'Musíš se naučit u' + m('mě', 'umět – ' + MS, True) + 't prohrávat.',
 'Rozu' + m('mě', 'rozumět – od rozum → mě', True) + 'l jsem každému slovu.',
 'Po' + m('mně', 'pomněnka – příbuzné s zapomenout → mně', True) + 'nky kvetou na jaře.',
 'Pro ' + m('mě', 'pro koho? pro mě – 4. pád → mě', True) + ' je to snadné.',
 'Jdeme správným s' + m('mě', 'směr – ' + MS) + 'rem.',
 'Na stole stála ob' + e('je', 'objemný – od objem, ' + BJ) + 'mná krabice.',
 m('Mně', 'komu se to nelíbí? mně – 3. pád → mně', True) + ' se to nelíbí.',
 'V místnosti je potřeba v' + e('ě', 'větrat – od vítr, nejde o předponu v- → vě', True) + 'trat.']),
('Mix', [
 'Ve ' + m('mě', 'město – ' + MS) + 'stě je hodně aut.',
 'Ob' + e('je', 'objednat – ' + BJ) + 'dnal jsem si knihu.',
 'Na zahradě kvetly kv' + e('ě', 'květina – ' + NJ) + 'tiny.',
 'Zapo' + m('mně', 'zapomněl – od zapomenout, ' + MN) + 'l jsem si klíče.',
 'Řekni ' + m('mně', 'komu? mně – ' + M36) + ', co se stalo.',
 'Zp' + e('ě', 'zpěvák – ' + PE) + 'vák zazpíval novou píseň.',
 'Auto v' + e('je', 'vjet – ' + VJ) + 'lo do lesa.',
 'Rodiče ' + m('mě', 'pustili koho? mě – ' + M24) + ' pustili na výlet.',
 'Ob' + e('ě', 'obě – ' + NJ) + ' družstva hrála skvěle.',
 'O ' + m('mně', 'o kom? o mně – ' + M36, True) + ' se nebojte.']),
]
A = [
('Oběd u babičky', 'V neděli jsme jeli k babičce na ob' + e('ě', 'oběd – ' + NJ) + 'd. Babička ' + m('mě', 'objala koho? mě – ' + M24) + ' hned u dveří objala. Na stole stála mísa s polévkou a vedle ležela ob' + e('je', 'objemný – od objem, ' + BJ) + 'mná bábovka. Babička ' + m('mně', 'nabídla komu? mně – ' + M36) + ' nabídla největší kus. Při jídle jsme si povídali o ' + m('mě', 'město – ' + MS) + 'stě, kde babička kdysi bydlela. Dědeček si vzpo' + m('mně', 'vzpomněl – od vzpomenout, ' + MN) + 'l na svou první práci. Byl prý ze' + m('mě', 'zemědělec – ' + MS) + 'dělcem a jezdil s traktorem. Po obědě jsme šli p' + e('ě', 'pěšky – ' + PE) + 'šky na procházku. Na louce kvetly po' + m('mně', 'pomněnka – příbuzné se zapomenout → mně', True) + 'nky a sedmikrásky. Babička ' + m('mě', 'naučila koho? mě – ' + M24) + ' naučila, jak z nich uplést věneček.'),
('Výlet do Prahy', 'V sobotu ' + m('mě', 'vzal koho? mě – ' + M24) + ' tatínek vzal do Prahy. Nejdřív jsme šli na Staro' + m('mě', 'Staroměstské – od město, ' + MS) + 'stské náměstí. Na ná' + m('mě', 'náměstí – ' + MS) + 'stí stála spousta turistů. Pak jsme vylezli na v' + e('ě', 'věž – ' + NJ) + 'ž a dívali se na střechy. Tatínek ' + m('mně', 'ukazoval komu? mně – ' + M36) + ' ukazoval, kde je Pražský hrad. Pak jsme jeli tramvají. Tramvaj v' + e('je', 'vjet – ' + VJ) + 'la do úzké ulice a zastavila u parku. V parku kvetly kv' + e('ě', 'květina – ' + NJ) + 'tiny. Tatínek si koupil kávu a ' + m('mně', 'koupil komu? mně – ' + M36, True) + ' zmrzlinu. Domů jsme se vraceli, když už na nebi svítil ' + m('mě', 'měsíc – ' + MS) + 'síc. Celou cestu jsem vyprávěl, co se ' + m('mně', 'líbilo se komu? mně – ' + M36) + ' nejvíc líbilo.'),
('Velcí objevitelé', 'Kryštof Kolumbus se v roce 1492 vydal na cestu přes oceán. Chtěl najít cestu do Indie, ale ob' + e('je', 'objevit – ' + BJ) + 'vil Ameriku. Námořníci se báli, že na konci sv' + e('ě', 'svět – ' + NJ) + 'ta spadnou do propasti. Mnozí chtěli, aby se lodě obrátily zp' + e('ě', 'zpět – ' + PE) + 't. Později se Ferdinand Magellan pokusil ob' + e('je', 'objet – ob- + jet → bje') + 't celou zeměkouli. Objevitelé přiváželi do Evropy nové v' + e('ě', 'věc – ' + NJ) + 'ci: brambory, kukuřici a kakao. Lidé zpočátku p' + e('ě', 'pěstovat – ' + PE) + 'stovali brambory jen pro květy. Dnes si bez nich ob' + e('ě', 'oběd – ' + NJ) + 'd neumíme představit. Když čtu o objevitelích, ' + m('mě', 'napadne koho? mě – ' + M24) + ' vždycky napadne, jestli ještě zbývá co objevovat. Paní učitelka ' + m('mně', 'odpověděla komu? mně – ' + M36) + ' odpověděla, že ano – třeba hlubiny oceánů. Možná je jednou ob' + e('je', 'objevit – ' + BJ) + 'vím já.'),
('Zapomenutý klíč', 'Včera jsem zjistil, že jsem zapo' + m('mně', 'zapomněl – od zapomenout, ' + MN) + 'l klíč od domu. Rodiče byli v práci. Bylo ' + m('mně', 'bylo komu jasné? mně – ' + M36) + ' jasné, že musím něco vymyslet. Nejdřív jsem ob' + e('ě', 'oběhnout – ob- + běh- → bě', True) + 'hl celý dům a hledal otevřené okno. Pak jsem si vzpo' + m('mně', 'vzpomněl – od vzpomenout, ' + MN) + 'l, že sousedka má náhradní klíč. Zazvonil jsem u ní, ale nikdo ' + m('mně', 'neotevřel komu? mně – ' + M36) + ' neotevřel. Ve stejnou chvíli do ulice v' + e('je', 'vjet – ' + VJ) + 'lo auto. Byla to maminka! Přijela dřív, protože ' + m('mě', 'překvapit koho? mě – ' + M24) + ' chtěla překvapit. Nemusel jsem jí nic vysv' + e('ě', 'vysvětlovat – od světlo, ' + NJ) + 'tlovat. Doma ' + m('mně', 'uvařila komu? mně – ' + M36) + ' uvařila kakao. Od té doby nosím klíč na krku na p' + e('ě', 'pěkný – ' + PE) + 'kné šňůrce.'),
('Jarní louka', 'Na jaře se louka za vesnicí z' + m('mě', 'změnit – ' + MS) + 'ní v barevný koberec. Rozkvetou na ní první kv' + e('ě', 'květ – ' + NJ) + 'ty. Na kraji louky rostou modré po' + m('mně', 'pomněnka – příbuzné se zapomenout → mně', True) + 'nky. Ob' + e('je', 'objevovat se – ' + BJ) + 'vují se i první motýli. Děti z vesnice sem chodí p' + e('ě', 'pěšky – ' + PE) + 'šky po škole. Když jsem byl malý, kamarádi ' + m('mě', 'našli koho? mě – ' + M24) + ' tu při schovávané vždycky našli první. Z louky je krásný výhled na ' + m('mě', 'městečko – ' + MS) + 'stečko v údolí. Dědeček ' + m('mně', 'prozradil komu? mně – ' + M36) + ' prozradil, že tu viděl i liščí mládě. Z lesa se ozývá zp' + e('ě', 'zpěv – ' + PE) + 'v kosů. Louka je pro ' + m('mě', 'pro koho? pro mě – 4. pád → mě', True) + ' nejkrásnější místo na světě.'),
('Pěvecký sbor', 'Ve škole chodím do p' + e('ě', 'pěvecký – ' + PE) + 'veckého sboru. Zkoušky máme dvakrát týdně po ob' + e('ě', 'oběd – ' + NJ) + 'dě. Paní učitelka ' + m('mě', 'zařadila koho? mě – ' + M24) + ' zařadila mezi soprány. Zpočátku jsem se bála, ale ostatní ' + m('mně', 'pomohli komu? mně – ' + M36) + ' pomohli. Před koncertem jsme museli umět všechny písně zpa' + m('mě', 'zpaměti – od paměť, ' + MS, True) + 'ti. Na koncertě v kostele sedělo p' + e('ě', 'pět – ' + PE) + 't set lidí. Ve chvíli, kdy jsme začali, jsem zapo' + m('mně', 'zapomněla – od zapomenout, ' + MN) + 'la první sloku. Naštěstí mi ji sousedka pošeptala a já jsem si hned vzpo' + m('mně', 'vzpomněla – od vzpomenout, ' + MN) + 'la. Po koncertě ' + m('mně', 'přinesla komu? mně – ' + M36) + ' babička přinesla kytici. Pro ' + m('mě', 'pro koho? pro mě – 4. pád → mě', True) + ' to byl nejkrásnější zážitek roku.'),
('Cesta k moři', 'O prázdninách jsme jeli autem k moři. Táta ' + m('mě', 'vzbudil koho? mě – ' + M24) + ' vzbudil ve čtyři ráno. Na střechu auta jsme připevnili ob' + e('ě', 'obě – ' + NJ) + ' kola. Na dálnici byla kolona, a tak jsme museli ob' + e('je', 'objet – ob- + jet → bje') + 't celé město. Sestra se každých p' + e('ě', 'pět – ' + PE) + 't minut ptala, kdy už tam budeme. Mamka ' + m('mně', 'půjčila komu? mně – ' + M36) + ' půjčila svůj telefon. Na hranicích jsme v' + e('je', 'vjet – ' + VJ) + 'li do dlouhé řady aut. Večer jsme dorazili do malého ' + m('mě', 'městečko – ' + MS) + 'stečka u moře. Ve v' + e('je', 'vjezd – ' + VJ, True) + 'zdu do dvora na nás mával starý pán. Ráno ' + m('mě', 'oslnilo koho? mě – ' + M24) + ' moře úplně oslnilo. Na tu cestu jsem dodnes nezapo' + m('mně', 'nezapomněl – od zapomenout, ' + MN) + 'l.'),
('Dopis z tábora', 'Milá Aničko, píšu Ti z tábora. Je tu krásně, ale moc ' + m('mně', 'chybíš komu? mně – ' + M36) + ' chybíš. Ráno nás budí zp' + e('ě', 'zpěv – ' + PE) + 'v ptáků. Včera jsme hráli na zlatokopy a já jsem musela ob' + e('ě', 'oběhnout – ob- + běh- → bě', True) + 'hnout celý les. Moje družstvo vyhrálo a vedoucí ' + m('mě', 'pochválil koho? mě – ' + M24) + ' pochválil. Na ob' + e('ě', 'oběd – ' + NJ) + 'd máme většinou knedlíky. Večer u ohně nám vedoucí vypráví pov' + e('ě', 'pověst – ' + NJ) + 'sti. Jedna byla o zakletém ' + m('mě', 'město – ' + MS) + 'stě pod jezerem. Ten příběh se ' + m('mně', 'zdál se komu? mně – ' + M36) + ' pak zdál celou noc. Napiš ' + m('mně', 'napiš komu? mně – ' + M36) + ' brzy, co je u vás nového. Doufám, že jsi na ' + m('mě', 'na koho? na mě – 4. pád → mě', True) + ' nezapomněla. Tvoje Klára'),
('Hrad na kopci', 'Nad naší vesnicí stojí zřícenina hradu. Vede k ní strmá cesta, po které se dá jít jen p' + e('ě', 'pěšky – ' + PE) + 'šky. O rytíři, který tu kdysi žil, se vypráví pov' + e('ě', 'pověst – ' + NJ) + 'st. Prý ukryl poklad ve v' + e('ě', 'věž – ' + NJ) + 'ži a nikdo ho dodnes nenašel. Hledači pokladů prohledali každý kámen, ale nic neob' + e('je', 'objevit – ' + BJ) + 'vili. Loni jsme se tam vydali s kamarády. Brácha ' + m('mě', 'strašil koho? mě – ' + M24) + ' celou cestu strašil, že nás chytí duch. Zdi zakrývaly v' + e('ě', 'větev – ' + NJ) + 'tve starých stromů. Z hradeb jsme se dívali na ' + m('mě', 'městečko – ' + MS) + 'stečko pod námi. Najednou se ozval zvláštní zvuk a ' + m('mně', 'rozbušilo se srdce komu? mně – ' + M36, True) + ' se rozbušilo srdce. Byla to jen sova. Cestou domů jsme si slíbili, že se vrátíme a poklad ob' + e('je', 'objevit – ' + BJ) + 'víme. Od té doby ' + m('mě', 'láká koho? mě – ' + M24) + ' ten hrad láká víc než kdy dřív.'),
('Den s dědečkem', 'V sobotu jsem byl celý den s dědečkem. Dědeček ' + m('mě', 'vzal koho? mě – ' + M24) + ' vzal do své dílny. Má v ní spoustu nástrojů a v' + e('ě', 'věc – ' + NJ) + 'cí, které sám vyrobil. Ukázal ' + m('mně', 'ukázal komu? mně – ' + M36) + ', jak se pracuje se dřevem. Spolu jsme vyrobili ptačí budku. Nejdřív jsme prkna z' + m('mě', 'změřit – od měřit, ' + MS) + 'řili a pak je řezali. Dědeček si vzpo' + m('mně', 'vzpomněl – od vzpomenout, ' + MN) + 'l, že stejnou budku vyráběl se svým tátou. Při práci ' + m('mně', 'vyprávěl komu? mně – ' + M36) + ' vyprávěl o svém dětství. Na ob' + e('ě', 'oběd – ' + NJ) + 'd jsme si ohřáli polévku od babičky. Odpoledne jsme budku pov' + e('ě', 'pověsit – ' + NJ) + 'sili na strom. Hned druhý den se v ní ob' + e('je', 'objevit se – ' + BJ) + 'vila sýkorka. Dědeček řekl, že jsem šikovný, a ' + m('mě', 'potěšilo koho? mě – ' + M24, True) + ' to moc potěšilo.'),
]
