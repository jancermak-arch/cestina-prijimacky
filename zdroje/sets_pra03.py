# PRA-03 Koncovky přídavných jmen: 10 základních cvičení (10 vět) + 10 pokročilých textů (10 mezer)
OPT = {'ých': 'ích/ých', 'ích': 'ích/ých', 'ým': 'ím/ým', 'ím': 'ím/ým', 'ými': 'ími/ými', 'ími': 'ími/ými'}
def g(a, r, ch=False, o=None):
    if o is None:
        o = 'í/ý' if a in ('í', 'ý') else ('i/y' if a in ('i', 'y') else OPT.get(a, 'í/é/ý'))
    return '{%s%s|%s|%s}' % ('!' if ch else '', a, o, r)
def e(a, r, ch=False): return g(a, r, ch, 'í/é/ý')
M1 = '1. pád j. č. rodu mužského (ten mladý) → ý'
MZ = '1. pád mn. č. rodu mužského životného (ti mladí) → í'
JA = 'měkké přídavné jméno (vzor jarní) → vždy í'
DR = 'druhové přídavné jméno (čí? jaký?) se skloňuje jako jarní → vždy í'
PM = 'přivlastňovací přídavné jméno: 1. pád mn. č. rodu mužského životného (otcovi bratři) → i'
PY = 'přivlastňovací přídavné jméno: ve všech ostatních případech → y'
B = [
('Ten mladý × ti mladí', [
 'Mal' + g('ý', 'malý – ' + M1) + ' kluk se rozplakal.',
 'Mal' + g('í', 'malí – ' + MZ) + ' kluci si stavěli bunkr.',
 'Zvědav' + g('ý', 'zvědavý – ' + M1) + ' pes čenichal u plotu.',
 'Zvědav' + g('í', 'zvědaví – ' + MZ) + ' turisté fotili každý kámen.',
 'Ospal' + g('ý', 'ospalý – ' + M1) + ' žák zíval celou hodinu.',
 'Ospal' + g('í', 'ospalí – ' + MZ) + ' žáci zívali celou hodinu.',
 'Zdvořil' + g('ý', 'zdvořilý – ' + M1) + ' prodavač nám poradil.',
 'Zdvořil' + g('í', 'zdvořilí – ' + MZ) + ' číšníci nás usadili ke stolu.',
 'Bos' + g('í', 'bosí – ' + MZ) + ' chlapci běhali po pláži.',
 'Nov' + g('ý', 'nový – 1. pád j. č. rodu mužského (ten mladý). Spolužák je jen jeden, i když se mluví o celé třídě.', True) + ' spolužák se celé třídě představil.']),
('Ti mladí – podmět za slovesem', [
 'Na hřišti hráli fotbal vesel' + g('í', 'veselí – podmět za slovesem: kdo hrál? ti mladí kluci → í', True) + ' kluci.',
 'Do třídy vešli dva nov' + g('í', 'noví – podmět za slovesem: kdo vešel? ti mladí žáci → í', True) + ' žáci.',
 'U řeky seděli trpěliv' + g('í', 'trpěliví – podmět za slovesem (ti mladí rybáři) → í', True) + ' rybáři.',
 'Ze zoo utekli dva mal' + g('í', 'malí – podmět za slovesem: kdo utekl? ti mladí tučňáci → í', True) + ' tučňáci.',
 'V lese bydleli zl' + g('í', 'zlí – podmět za slovesem: kdo bydlel? ti mladí loupežníci → í', True) + ' loupežníci.',
 'Po chodbě se procházel ospal' + g('ý', 'ospalý – ' + M1) + ' školník.',
 'Na zahradě dováděli hrav' + g('í', 'hraví – ' + MZ) + ' kocouři.',
 'Na pódiu stál nesměl' + g('ý', 'nesmělý – ' + M1) + ' zpěvák.',
 'Z autobusu vystoupili ospal' + g('í', 'ospalí – ' + MZ) + ' výletníci.',
 'Za plotem štěkal zl' + g('ý', 'zlý – ' + M1) + ' pes.']),
('Ostatní pády', [
 'Hráli jsme si s mal' + g('ými', 'malými – 7. pád mn. č. (s mladými) → ými') + ' koťaty.',
 'Seděli jsme v nov' + g('ých', 'nových – 6. pád mn. č. (v mladých) → ých') + ' lavicích.',
 'Pomáhali jsme slab' + g('ým', 'slabým – 3. pád mn. č. (mladým) → ým') + ' spolužákům.',
 'Nerad si povídám s ciz' + g('ími', 'cizími – měkké přídavné jméno (s jarními) → ími') + ' lidmi.',
 'Na stole ležely klíče od ciz' + g('ích', 'cizích – měkké přídavné jméno (od jarních) → ích') + ' aut.',
 'Mluvili jsme o zvědav' + g('ých', 'zvědavých – 6. pád mn. č. (o mladých) → ých') + ' sousedech.',
 'Babička rozdávala sladkosti mal' + g('ým', 'malým – 3. pád mn. č. (mladým) → ým') + ' dětem.',
 'Na sněhu bylo plno ps' + g('ích', 'psích – psí je druhové přídavné jméno, skloňuje se jako jarní (jarních) → ích', True) + ' stop.',
 'Na výletě jsme se fotili s vesel' + g('ými', 'veselými – 7. pád mn. č. (s mladými) → ými') + ' průvodci.',
 'O hloup' + g('ých', 'hloupých – 6. pád mn. č. (o mladých) → ých') + ' vtipech se nebavíme.']),
('Vzor jarní a druhová přídavná jména', [
 'K domu přiběhl ciz' + g('í', 'cizí – ' + JA + ', i v jednotném čísle', True) + ' pes.',
 'Pes spal ve své ps' + g('í', 'psí – ' + DR) + ' boudě.',
 'Lev má mohutnou lv' + g('í', 'lví – ' + DR) + ' hřívu.',
 'Na trhu prodávali koz' + g('í', 'kozí – ' + DR, True) + ' sýr.',
 'Babička uvařila ryb' + g('í', 'rybí – ' + DR) + ' polévku.',
 'U cesty seděl slep' + g('ý', 'slepý – tvrdé přídavné jméno, ' + M1) + ' žebrák.',
 'Na stromě viselo holub' + g('í', 'holubí – ' + DR) + ' hnízdo.',
 'K obědu byl jen slab' + g('ý', 'slabý – tvrdé přídavné jméno, ' + M1) + ' čaj.',
 'Severští pastevci nosí sob' + g('í', 'sobí – ' + DR) + ' kožešiny.',
 'Na louce jsme našli motýl' + g('í', 'motýlí – ' + DR) + ' křídlo.']),
('Přivlastňovací – otcův', [
 'Otcov' + g('y', 'otcovy boty – ' + PY) + ' boty stály u dveří.',
 'Otcov' + g('i', 'otcovi kamarádi – ' + PM) + ' kamarádi přišli na návštěvu.',
 'Na stole ležely bratrov' + g('y', 'bratrovy sešity – ' + PY) + ' sešity.',
 'Sousedov' + g('i', 'sousedovi psi – ' + PM) + ' psi štěkali celou noc.',
 'Na louce jsem viděl sousedov' + g('y', 'sousedovy psy – 4. pád (viděl koho?) → y. I u životných je i jen v 1. pádě.', True) + ' psy.',
 'Dědov' + g('y', 'dědovy hodinky – ' + PY) + ' hodinky se zastavily.',
 'Petrov' + g('i', 'Petrovi rodiče – ' + PM) + ' rodiče jsou lékaři.',
 'Mamka vyprala Honzov' + g('y', 'Honzovy kalhoty – ' + PY) + ' kalhoty.',
 'Kapitánov' + g('i', 'kapitánovi námořníci – ' + PM) + ' námořníci se vrátili domů.',
 'Učitel pochválil Karlov' + g('y', 'Karlovy spolužáky – 4. pád (pochválil koho?) → y', True) + ' spolužáky.']),
('Otcovi × otcovy', [
 'Na Vánoce jsem dal dárek otcov' + g('i', 'otcovi – podstatné jméno ve 3. pádě (komu?) → i') + '.',
 'Otcov' + g('y', 'otcovy dárky – ' + PY) + ' dárky ležely pod stromkem.',
 'Za pomoc jsme poděkovali strýcov' + g('i', 'strýcovi – podstatné jméno ve 3. pádě (komu?) → i') + '.',
 'Strýcov' + g('y', 'strýcovy děti – děti jsou v množném čísle rodu ženského → y', True) + ' děti přijely na prázdniny.',
 'Pes přinesl míček Pavlov' + g('i', 'Pavlovi – podstatné jméno ve 3. pádě (komu?) → i') + '.',
 'Pavlov' + g('i', 'Pavlovi spolužáci – ' + PM) + ' spolužáci mu pomohli s úkolem.',
 'Zítra napíšu dopis dědečkov' + g('i', 'dědečkovi – podstatné jméno ve 3. pádě (komu?) → i') + '.',
 'Dědečkov' + g('y', 'dědečkovy brýle – ' + PY) + ' brýle ležely na stole.',
 'Mamka koupila tátov' + g('i', 'tátovi – podstatné jméno ve 3. pádě (komu?) → i') + ' nový svetr.',
 'Na oslavu jsme pozvali i tátov' + g('y', 'tátovy kamarády – 4. pád (pozvali koho?) → y', True) + ' kamarády.']),
('Ti malí kluci × ty malé stromy', [
 'Na zahradě rostly mal' + e('é', 'malé stromky – rod mužský neživotný v 1. pádě mn. č. → é') + ' stromky.',
 'Na zahradě si hráli mal' + e('í', 'malí kluci – ' + MZ) + ' kluci.',
 'Ve stáji stáli čil' + e('í', 'čilí koně – kůň je rod mužský životný → í') + ' koně.',
 'Na parkovišti stály nov' + e('é', 'nové autobusy – rod mužský neživotný → é', True) + ' autobusy.',
 'Po zahradě pobíhali hrav' + e('í', 'hraví psi – ' + MZ) + ' psi.',
 'Po obloze pluly šediv' + e('é', 'šedivé mraky – rod mužský neživotný → é') + ' mraky.',
 'Na šňůře visely bíl' + e('é', 'bílé ručníky – rod mužský neživotný → é') + ' ručníky.',
 'Do třídy přišli dva nesměl' + e('í', 'nesmělí prvňáci – ' + MZ) + ' prvňáci.',
 'Na stromech seděli zl' + e('í', 'zlí krkavci – ' + MZ) + ' krkavci.',
 'V garáži stály tři mal' + e('é', 'malé traktory – traktor je věc, rod mužský neživotný → é', True) + ' traktory.']),
('Tvrdá × měkká', [
 'Na talíři ležel krab' + g('í', 'krabí – ' + DR) + ' salát.',
 'Na lavičce seděl osaměl' + g('ý', 'osamělý – tvrdé přídavné jméno, ' + M1) + ' stařeček.',
 'Do lesa se vydal směl' + g('ý', 'smělý – tvrdé přídavné jméno, ' + M1) + ' chlapec.',
 'K večeři byl obalovaný ryb' + g('í', 'rybí – ' + DR) + ' filet.',
 'Kluk si natrhl lev' + g('ý', 'levý – tvrdé přídavné jméno (ten mladý), nesouvisí se lvem', True) + ' rukáv.',
 'Na štítu byl namalovaný lv' + g('í', 'lví – ' + DR) + ' ocas.',
 'Na stole ležel ciz' + g('í', 'cizí – ' + JA) + ' deštník.',
 'V obchodě nás obsluhoval drz' + g('ý', 'drzý – tvrdé přídavné jméno (ten mladý) → ý', True) + ' prodavač.',
 'Ze dvora se ozval hlasitý hus' + g('í', 'husí – ' + DR) + ' křik.',
 'Starý pes byl už napůl slep' + g('ý', 'slepý – tvrdé přídavné jméno, rod mužský j. č. → ý') + '.']),
('Přívlastek × přísudek', [
 'Sousedovi psi byli opravdu zl' + g('í', 'zlí – přídavné jméno v přísudku se shoduje s podmětem psi (ti mladí) → í', True) + '.',
 'Sousedův pes byl opravdu zl' + g('ý', 'zlý – shoda s podmětem pes (ten mladý) → ý') + '.',
 'Kluci byli po zápase ospal' + g('í', 'ospalí – shoda s podmětem kluci (ti mladí) → í') + '.',
 'Žáci byli celou hodinu zvědav' + g('í', 'zvědaví – shoda s podmětem žáci → í') + '.',
 'Vojáci se vrátili z války živ' + g('í', 'živí – shoda s podmětem vojáci (rod mužský životný) → í', True) + ' a zdraví.',
 'Ten film byl opravdu hloup' + g('ý', 'hloupý – shoda s podmětem film (ten mladý) → ý') + '.',
 'Kluci, buďte na paní kuchařku zdvořil' + g('í', 'zdvořilí – oslovujeme kluky (ti mladí) → í', True) + '!',
 'Moji prarodiče jsou velmi mil' + g('í', 'milí – shoda s podmětem prarodiče (rod mužský životný) → í') + '.',
 'Starý dub je pořád živ' + g('ý', 'živý – shoda s podmětem dub (ten mladý) → ý') + '.',
 'Všichni hosté byli na oslavě vesel' + g('í', 'veselí – shoda s podmětem hosté → í') + '.']),
('Mix', [
 'Otcov' + g('i', 'otcovi přátelé – ' + PM) + ' přátelé přijeli až večer.',
 'Mal' + g('í', 'malí – ' + MZ) + ' turisté se ztratili v lese.',
 'Babička nám dala koz' + g('í', 'kozí – ' + DR) + ' mléko.',
 'Ten kluk je hrozně drz' + g('ý', 'drzý – shoda s podmětem kluk (ten mladý) → ý') + '.',
 'Sousedov' + g('y', 'sousedovy kočky – ' + PY) + ' kočky spaly na plotě.',
 'Hráli jsme si s mal' + g('ými', 'malými – 7. pád mn. č. (s mladými) → ými') + ' štěňaty.',
 'Dal jsem bratrov' + g('i', 'bratrovi – podstatné jméno ve 3. pádě (komu?) → i', True) + ' míč.',
 'Ve škole byli všichni zvědav' + g('í', 'zvědaví – shoda s podmětem všichni → í') + '.',
 'Na stole ležely ciz' + g('í', 'cizí – ' + JA) + ' klíče.',
 'Na tribuně seděli vesel' + g('í', 'veselí – podmět za slovesem: kdo seděl? ti mladí fanoušci → í', True) + ' fanoušci.']),
]
A = [
('Výlet na hrad', 'V sobotu jsme jeli s rodiči na starý hrad. U brány nás vítali vesel' + g('í', 'veselí průvodci – ' + MZ) + ' průvodci v dobových kostýmech. Mal' + g('í', 'malí kluci – ' + MZ) + ' kluci hned obdivovali meče a štíty. Průvodce nám ukázal rytířov' + g('y', 'rytířovy zbraně – ' + PY) + ' zbraně a vyprávěl o jeho vítězstvích. V hodovní síni stál dlouhý dubový stůl. Sedávali u něj králov' + g('i', 'královi rytíři – ' + PM) + ' rytíři. Na stěnách visely štíty se lv' + g('ími', 'lvími – druhové přídavné jméno se skloňuje jako jarní (s jarními) → ími', True) + ' hlavami. Průvodce vyprávěl, že v hladomorně kdysi seděli zl' + g('í', 'zlí – podmět za slovesem: kdo seděl? ti mladí loupežníci → í', True) + ' loupežníci. Na nádvoří předváděl kejklíř kousky se dvěma hrav' + g('ými', 'hravými – 7. pád mn. č. (s mladými) → ými') + ' pejsky. Při odchodu jsme koupili dědečkov' + g('i', 'dědečkovi – podstatné jméno ve 3. pádě (komu?) → i', True) + ' dřevěný meč. Doma jsme dědovi vyprávěli o všech zl' + g('ých', 'zlých – 6. pád mn. č. (o mladých) → ých') + ' loupežnících. Děda prohlásil, že takov' + g('í', 'takoví loupežníci – ' + MZ) + ' loupežníci by dnes neobstáli.'),
('Na pouti', 'V neděli byla ve vesnici pouť. Na náměstí stály barevné stánky a kolotoče. Mal' + g('í', 'malí – ' + MZ + ' (malí i velcí lidé)') + ' i velcí se těšili na houpačky. Bratrov' + g('i', 'bratrovi kamarádi – ' + PM) + ' kamarádi hned běželi ke střelnici. U jednoho stánku prodával usměvav' + g('ý', 'usměvavý pán – ' + M1) + ' pán dřevěné hračky. Táta koupil mamince hrnek s holub' + g('ím', 'holubím – druhové přídavné jméno se skloňuje jako jarní (s jarním) → ím', True) + ' motivem. Na pódiu hráli dechovku dva šediv' + g('í', 'šediví – podmět za slovesem: kdo hrál? ti mladí muzikanti → í', True) + ' muzikanti. Mezi lidmi se proplétali zvědav' + g('í', 'zvědaví psi – ' + MZ) + ' psi. Odpoledne začalo pršet, ale naši sousedé tančili dál. Sousedov' + g('y', 'sousedovy děti – děti jsou v množném čísle rodu ženského → y', True) + ' děti se smály, že jsou úplně mokré. Doma jsem dal tátov' + g('i', 'tátovi – podstatné jméno ve 3. pádě (komu?) → i') + ' perníkové srdce. Mamka zavěsila hrnek vedle ostatních mal' + g('ých', 'malých – 2. pád mn. č. (vedle mladých) → ých') + ' hrnků. Už teď se těším, až pouť přijede zas a s ní i ti vesel' + g('í', 'veselí muzikanti – ' + MZ) + ' muzikanti.'),
('Na farmě', 'O prázdninách jsme byli u tety na farmě. Teta chová kozy a z mléka vyrábí koz' + g('í', 'kozí – ' + DR) + ' sýr. Stádo ovcí hlídají strýcov' + g('i', 'strýcovi psi – podmět za slovesem, ' + PM, True) + ' psi. Jsou to čil' + g('í', 'čilí ovčáci – ' + MZ) + ' a poslušní ovčáci. Ve stodole jsme našli pelíšek s mal' + g('ými', 'malými – 7. pád mn. č. (s mladými) → ými') + ' koťaty. Odpoledne jsme jezdili na strýcov' + g('ých', 'strýcových – 6. pád mn. č. přivlastňovacího přídavného jména (na mladých) → ých') + ' koních. Nejvíc se mi líbil hrav' + g('ý', 'hravý hnědák – ' + M1) + ' hnědák jménem Blesk. Večer u ohně strýc vyprávěl o ciz' + g('ích', 'cizích – měkké přídavné jméno (o jarních) → ích') + ' zemích, které navštívil. Prý tam slyšel v noci řvát lv' + g('í', 'lví – ' + DR, True) + ' smečku. My jsme se smáli, že to byli jen ospal' + g('í', 'ospalí kocouři – ' + MZ) + ' kocouři. Poslední den jsem tetě i strýcov' + g('i', 'strýcovi – podstatné jméno ve 3. pádě (komu?) → i', True) + ' poděkoval za krásné prázdniny.'),
('Školní besídka', 'Před Vánoci jsme měli ve škole besídku. Na pódium nejdřív vystoupili mal' + e('í', 'malí prvňáci – podmět za slovesem (ti mladí) → í', True) + ' prvňáci a zazpívali koledy. Pak hrála naše třída divadlo. Hrál jsem čaroděje a měl jsem na sobě dědečkov' + g('y', 'dědečkovy kalhoty – ' + PY) + ' staré kalhoty. Spolužáci hráli hloup' + e('é', 'hloupé trpaslíky – 4. pád mn. č. (vidím ty mladé muže) → é', True) + ' trpaslíky. Tátov' + g('i', 'tátovi kamarádi – ' + PM) + ' kamarádi natáčeli celé představení na mobil. Po divadle zpívali starší žáci s nov' + g('ým', 'novým – 7. pád j. č. (s mladým) → ým') + ' sbormistrem. Nakonec přišel ředitel a pochválil všechny mal' + e('é', 'malé herce – 4. pád mn. č. (pochválil ty mladé) → é') + ' i velké herce. Každý dostal sáček se sladkostmi a mal' + g('ým', 'malým – 7. pád j. č. (s mladým) → ým') + ' dárkem. Paní učitelka dostala knihu o ciz' + g('ích', 'cizích – měkké přídavné jméno (o jarních) → ích') + ' zemích. Domů jsme šli pozdě večer a byli jsme strašně ospal' + g('í', 'ospalí – shoda s podmětem my (kluci a holky, rod mužský životný) → í') + '. Mamka říkala, že jsme hráli jako opravdov' + g('í', 'opravdoví herci – ' + MZ) + ' herci.'),
('Ztracený pes', 'Minulý týden se ztratil sousedův pes Bert. Sousedov' + g('y', 'sousedovy děti – děti jsou v množném čísle rodu ženského → y', True) + ' děti plakaly a celá ulice ho hledala. Bert je mal' + g('ý', 'malý – ' + M1) + ' hnědý pes s bílou skvrnou na hlavě. Druhý den nám zavolali ciz' + g('í', 'cizí – ' + JA) + ' lidé z vedlejší vesnice. Prý u nich na zahradě spí ospal' + g('ý', 'ospalý pejsek – ' + M1) + ' pejsek. Hned jsme tam jeli. Bert ležel v jejich ps' + g('í', 'psí – ' + DR) + ' boudě vedle jejich psa. Oba psi byli hrav' + g('í', 'hraví – přídavné jméno v přísudku se shoduje s podmětem psi → í', True) + ' a nechtěli se rozdělit. Sousedov' + g('i', 'sousedovi kluci – ' + PM) + ' kluci Berta objali a odvezli domů. Ciz' + g('ím', 'cizím – měkké přídavné jméno (jarním) → ím') + ' lidem jsme poděkovali a přivezli jim bábovku. Bert teď každý den běhá za svými nov' + g('ými', 'novými – 7. pád mn. č. (za mladými) → ými') + ' kamarády. Mamka říká, že i psi potřebují mil' + e('é', 'milé kamarády – 4. pád mn. č. (potřebují ty mladé) → é', True) + ' kamarády.'),
('Fotky ze safari', 'Tátův kamarád Marek byl na safari v Africe. Markov' + g('y', 'Markovy fotky – ' + PY) + ' fotky jsme si prohlíželi celý večer. Na jedné odpočívali ve stínu dva ospal' + g('í', 'ospalí – podmět za slovesem: kdo odpočíval? ti mladí lvi → í', True) + ' lvi. Na další bylo vidět lv' + g('í', 'lví – ' + DR) + ' mládě, jak si hraje s ocasem. Marek vyprávěl, že se nejvíc bál zl' + g('ých', 'zlých – 2. pád mn. č. (bál se mladých) → ých') + ' hyen. Při jízdě džípem potkali stádo slonů a mezi nimi i mal' + e('é', 'malé slůně – rod střední v j. č. (to mladé) → é') + ' slůně. Místní průvodci byli trpěliv' + g('í', 'trpěliví – shoda s podmětem průvodci → í') + ' a vtipní. Jeden z nich daroval Markov' + g('i', 'Markovi – podstatné jméno ve 3. pádě (komu?) → i', True) + ' náramek. Večer prý u ohně poslouchali hlasy ciz' + g('ích', 'cizích – měkké přídavné jméno (jarních) → ích') + ' zvířat. Nakonec nám ukázal fotku ptáků s bíl' + g('ými', 'bílými – 7. pád mn. č. (s mladými) → ými') + ' křídly. Táta prohlásil, že takov' + g('ý', 'takový výlet – ' + M1) + ' výlet bychom jednou měli podniknout i my.'),
('Babiččina kuchyně', 'Babička vaří nejlepší jídla na světě. Řízky smaží na hus' + g('ím', 'husím – druhové přídavné jméno se skloňuje jako jarní (na jarním) → ím', True) + ' sádle. Dědečkov' + g('y', 'dědečkovy knedlíky – ' + PY) + ' oblíbené knedlíky dělá vždycky v sobotu. V kuchyni má plno mal' + g('ých', 'malých – 2. pád mn. č. (plno mladých) → ých') + ' hrnečků s kořením. Na poličce stojí láhev s koz' + g('ím', 'kozím – druhové přídavné jméno (s jarním) → ím') + ' mlékem. Dědeček nám u oběda vypráví o mal' + g('ých', 'malých – 6. pád mn. č. (o mladých) → ých') + ' klucích, kteří kdysi kradli babičce jablka. Prý to byli zl' + g('í', 'zlí kluci – ' + MZ) + ' kluci z vedlejší vesnice. Bratr vždycky sní tolik koláčů, že je pak celé odpoledne ospal' + g('ý', 'ospalý – shoda s podmětem bratr (ten mladý) → ý') + '. Já si pár koláčů schovám pro tátu a doma je dám tátov' + g('i', 'tátovi – podstatné jméno ve 3. pádě (komu?) → i', True) + '. Táta tvrdí, že jsou lepší než koláče ze všech nov' + g('ých', 'nových – 2. pád mn. č. (ze všech mladých) → ých') + ' cukráren. Babička se začervená a řekne, že jsme hloup' + g('í', 'hloupí lichotníci – ' + MZ) + ' lichotníci.'),
('Na hvězdárně', 'S třídou jsme byli večer na hvězdárně. Uvítali nás dva usměvav' + g('í', 'usměvaví – podmět za slovesem: kdo nás uvítal? ti mladí astronomové → í', True) + ' astronomové. Nejdřív jsme pozorovali Měsíc a viděli jsme ciz' + g('í', 'cizí – ' + JA) + ' krajinu plnou kráterů. Saturn s prstenci vypadal jako mal' + g('ý', 'malý klobouk – ' + M1) + ' klobouk. Zvědav' + g('í', 'zvědaví spolužáci – ' + MZ) + ' spolužáci se ptali na černé díry. Astronom vyprávěl o žhav' + g('ých', 'žhavých – 6. pád mn. č. (o mladých) → ých') + ' hvězdách. Na fotce z vesmírné stanice vypadali astronauti jako mal' + g('í', 'malí panáčci – ' + MZ) + ' panáčci. Spolužák se ptal, jestli ve vesmíru žijí ciz' + g('í', 'cizí bytosti – ' + JA) + ' bytosti. Domů jsme se vraceli pozdě a všichni jsme byli ospal' + g('í', 'ospalí – shoda s podmětem my (rod mužský životný) → í') + '. Doma jsem tátov' + g('i', 'tátovi – podstatné jméno ve 3. pádě (komu?) → i', True) + ' ukázal na obloze Velký vůz. Táta řekl, že takov' + g('í', 'takoví astronomové – ' + MZ) + ' astronomové jako my se jen tak nevidí.'),
('Sportovní den', 'V pátek byl na naší škole sportovní den. Naše družstvo vedl nov' + g('ý', 'nový tělocvikář – podmět za slovesem, ' + M1, True) + ' tělocvikář. Nejrychlejší byli deváťáci, ale ani mal' + g('í', 'malí prvňáci – ' + MZ) + ' prvňáci se nedali zahanbit. Spolužák Ondra skočil do dálky skoro pět metrů a všichni obdivovali, jak je čil' + g('ý', 'čilý – shoda s podmětem Ondra (ten mladý) → ý') + '. Při hodu míčkem se Petrov' + g('i', 'Petrovi kamarádi – ' + PM) + ' kamarádi předháněli, kdo hodí dál. Petrov' + g('y', 'Petrovy hody – ' + PY) + ' hody ale byly nejdelší. Někteří kluci si v přestávce lehli do trávy a vypadali jako ospal' + g('í', 'ospalí medvědi – ' + MZ) + ' medvědi. Odpoledne hráli fotbal učitelé proti žákům. Učitelé byli překvapivě rychl' + g('í', 'rychlí – shoda s podmětem učitelé → í') + '. Žáci však byli vytrval' + g('í', 'vytrvalí – shoda s podmětem žáci → í') + ' a nakonec vyhráli. Nejlepší sportovci dostali mal' + e('é', 'malé poháry – rod mužský neživotný ve 4. pádě mn. č. → é', True) + ' poháry. Domů jsme odcházeli unavení, ale vesel' + g('í', 'veselí – shoda s podmětem my (rod mužský životný) → í') + '.'),
('Nový spolužák', 'Do naší třídy přišel nov' + g('ý', 'nový spolužák – podmět za slovesem, ' + M1, True) + ' spolužák Tomáš. Přistěhoval se z ciz' + g('í', 'cizí – ' + JA) + ' země a česky zatím mluví jen trochu. Ostatní kluci byli zpočátku nedůvěřiv' + g('í', 'nedůvěřiví – shoda s podmětem kluci → í') + '. Tomáš byl ale tak mil' + g('ý', 'milý – shoda s podmětem Tomáš (ten mladý) → ý') + ', že se s ním brzy všichni skamarádili. Na jeho fotkách byly vysoké hory a mal' + e('é', 'malé vesničky – rod ženský → é') + ' vesničky. Tomášov' + g('i', 'Tomášovi rodiče – ' + PM) + ' rodiče pracují v nemocnici. Tomášov' + g('y', 'Tomášovy sestry – ' + PY) + ' sestry chodí do školky. Nejvíc ho baví naše hloup' + e('é', 'hloupé vtipy – rod mužský neživotný → é', True) + ' vtipy. Paní učitelka nás pochválila, že jsme k Tomášovi tak zdvořil' + g('í', 'zdvořilí – shoda s podmětem my (rod mužský životný) → í') + '. Tomáš tvrdí, že jeho nov' + g('í', 'noví kamarádi – ' + MZ) + ' kamarádi jsou ti nejlepší.'),
]
