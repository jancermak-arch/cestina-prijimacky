# PRA-03 v2: každé cvičení má 20 míst k doplnění (původních 10 + 10 nových).
from sets_pra03 import B as B0, A as A0, g, e, M1, MZ, JA, DR, PM, PY

ADD = [
 [  # Ten mladý × ti mladí
  'Hladov' + g('ý', 'hladový – ' + M1) + ' kocour mňoukal u dveří.',
  'Hladov' + g('í', 'hladoví – ' + MZ) + ' kocouři mňoukali u dveří.',
  'Unaven' + g('ý', 'unavený – ' + M1) + ' tatínek usnul u televize.',
  'Unaven' + g('í', 'unavení – ' + MZ) + ' hasiči se vrátili na stanici.',
  'Star' + g('ý', 'starý – ' + M1) + ' rybář vyprávěl o velké štice.',
  'Šikovn' + g('í', 'šikovní – ' + MZ) + ' truhláři opravili stůl.',
  'Šikovn' + g('ý', 'šikovný – ' + M1) + ' kuchař usmažil palačinky.',
  'Vesel' + g('í', 'veselí – ' + MZ) + ' muzikanti hráli celou noc.',
  'Odvážn' + g('í', 'odvážní – ' + MZ) + ' horolezci zdolali vrchol.',
  'Každ' + g('ý', 'každý – ' + M1 + '. Myslí se jeden žák z mnoha.', True) + ' žák dostal diplom.'],
 [  # Ti mladí – podmět za slovesem
  'Na schodech seděli unaven' + g('í', 'unavení – podmět za slovesem: kdo seděl? ti mladí turisté → í', True) + ' turisté.',
  'Do obchodu vběhli dva hlučn' + g('í', 'hluční – podmět za slovesem: kdo vběhl? ti mladí kluci → í', True) + ' kluci.',
  'Na stromě sedí moudr' + g('ý', 'moudrý – ' + M1) + ' výr.',
  'Na poli pracovali pracovit' + g('í', 'pracovití – podmět za slovesem (ti mladí zemědělci) → í', True) + ' zemědělci.',
  'Za školou se prali dva drz' + g('í', 'drzí – podmět za slovesem: kdo se pral? ti mladí kluci → í', True) + ' kluci.',
  'U vchodu stál přísn' + g('ý', 'přísný – ' + M1) + ' vrátný.',
  'Na nádraží čekali netrpěliv' + g('í', 'netrpěliví – podmět za slovesem (ti mladí cestující) → í', True) + ' cestující.',
  'Z lesa vyběhli dva vyděšen' + g('í', 'vyděšení – podmět za slovesem: kdo vyběhl? ti mladí zajíci → í', True) + ' zajíci.',
  'Ve vodě plaval odvážn' + g('ý', 'odvážný – ' + M1) + ' plavec.',
  'Na střeše hnízdili bíl' + g('í', 'bílí – podmět za slovesem: kdo hnízdil? ti mladí čápi → í', True) + ' čápi.'],
 [  # Ostatní pády
  'Sešli jsme se se star' + g('ými', 'starými – 7. pád mn. č. (s mladými) → ými') + ' kamarády.',
  'Pomáhali jsme unaven' + g('ým', 'unaveným – 3. pád mn. č. (mladým) → ým') + ' hasičům.',
  'Vyprávěli jsme o odvážn' + g('ých', 'odvážných – 6. pád mn. č. (o mladých) → ých') + ' rytířích.',
  'Bez tepl' + g('ých', 'teplých – 2. pád mn. č. (bez mladých) → ých') + ' rukavic venku zmrzneš.',
  'Rozdali jsme dárky všem hodn' + g('ým', 'hodným – 3. pád mn. č. (mladým) → ým') + ' dětem.',
  'Na výstavě jsme obdivovali obrazy star' + g('ých', 'starých – 2. pád mn. č. (mladých) → ých') + ' mistrů.',
  'Na louce bylo plno včel' + g('ích', 'včelích – druhové přídavné jméno se skloňuje jako jarní (jarních) → ích', True) + ' úlů.',
  'Ptáci se schovali v hust' + g('ých', 'hustých – 6. pád mn. č. (v mladých) → ých') + ' keřích.',
  'Mluvili jsme s ciz' + g('ími', 'cizími – měkké přídavné jméno (s jarními) → ími') + ' turisty.',
  'Děda dává drobky zmrzl' + g('ým', 'zmrzlým – 3. pád mn. č. (mladým) → ým') + ' ptáčkům.'],
 [  # Vzor jarní a druhová přídavná jména
  'Do čaje jsme si dali včel' + g('í', 'včelí – ' + DR) + ' med.',
  'Na kraji lesa jsme našli liš' + g('í', 'liščí – ' + DR) + ' noru.',
  'Z okna byl krásn' + g('ý', 'krásný – tvrdé přídavné jméno, ' + M1) + ' výhled.',
  'Na dvoře se válelo hus' + g('í', 'husí – ' + DR) + ' peří.',
  'Malý Pepík pije jen krav' + g('í', 'kraví – ' + DR) + ' mléko.',
  'Ve stodole jsme slyšeli sov' + g('í', 'soví – ' + DR) + ' houkání.',
  'Na plotě zůstal chomáč kočič' + g('í', 'kočičí – ' + DR) + ' srsti.',
  'Babička nosí v zimě tepl' + g('ý', 'teplý – tvrdé přídavné jméno, ' + M1) + ' kabát.',
  'Ten zimn' + g('í', 'zimní – ' + JA) + ' kabát je moc těžký.',
  'V potoce žil vodn' + g('í', 'vodní – ' + JA + ', i v jednotném čísle', True) + ' had.'],
 [  # Přivlastňovací – otcův
  'Tátov' + g('y', 'tátovy sandály – ' + PY) + ' sandály byly moc velké.',
  'Tátov' + g('i', 'tátovi kolegové – ' + PM) + ' kolegové přišli na oslavu.',
  'Jirkov' + g('y', 'Jirkovy sestry – ' + PY) + ' sestry chodí do tanečních.',
  'Jirkov' + g('i', 'Jirkovi bratři – ' + PM) + ' bratři hrají hokej.',
  'Viděl jsem Jirkov' + g('y', 'Jirkovy bratry – 4. pád (viděl koho?) → y', True) + ' bratry na stadionu.',
  'Strýcov' + g('i', 'strýcovi psi – ' + PM) + ' psi hlídají dům.',
  'Strýcov' + g('y', 'strýcovy slepice – ' + PY) + ' slepice snášejí velká vejce.',
  'Dědečkov' + g('i', 'dědečkovi přátelé – ' + PM) + ' přátelé hrají karty.',
  'Pohladil jsem sousedov' + g('y', 'sousedovy koně – 4. pád (pohladil koho?) → y', True) + ' koně.',
  'Učitelov' + g('y', 'učitelovy poznámky – ' + PY) + ' poznámky jsou psané úhledně.'],
 [  # Otcovi × otcovy
  'Mamka poslala pohled strýčkov' + g('i', 'strýčkovi – podstatné jméno ve 3. pádě (komu?) → i') + '.',
  'Strýčkov' + g('y', 'strýčkovy pohledy – ' + PY) + ' pohledy visí na lednici.',
  'Ke kávě jsme dali dědov' + g('i', 'dědovi – podstatné jméno ve 3. pádě (komu?) → i') + ' kus dortu.',
  'Dědov' + g('i', 'dědovi kamarádi – ' + PM) + ' kamarádi z mládí přijeli na návštěvu.',
  'Půjčil jsem Tomášov' + g('i', 'Tomášovi – podstatné jméno ve 3. pádě (komu?) → i') + ' kolo.',
  'Tomášov' + g('y', 'Tomášovy rukavice – ' + PY) + ' rukavice zůstaly ve škole.',
  'Babička upekla bábovku Lukášov' + g('i', 'Lukášovi – podstatné jméno ve 3. pádě (komu?) → i') + ' k narozeninám.',
  'Lukášov' + g('i', 'Lukášovi spolužáci – ' + PM) + ' spolužáci mu zazpívali.',
  'Paní učitelka vrátila Martinov' + g('i', 'Martinovi – podstatné jméno ve 3. pádě (komu?) → i') + ' sešit.',
  'Martinov' + g('y', 'Martinovy sešity – ' + PY + '. Sešit je věc, ne osoba.', True) + ' sešity mají ohnuté rohy.'],
 [  # Ti malí kluci × ty malé stromy
  'Na nádraží stály dlouh' + e('é', 'dlouhé vlaky – rod mužský neživotný → é') + ' vlaky.',
  'Na nástupišti čekali netrpěliv' + e('í', 'netrpěliví cestující – rod mužský životný → í') + ' cestující.',
  'Na poli stály star' + e('é', 'staré traktory – rod mužský neživotný → é') + ' traktory.',
  'Na poli pracovali siln' + e('í', 'silní dělníci – rod mužský životný → í') + ' dělníci.',
  'V obchodě visely drah' + e('é', 'drahé kabáty – rod mužský neživotný → é') + ' kabáty.',
  'Na rohu stáli dva mlčenliv' + e('í', 'mlčenliví policisté – rod mužský životný → í') + ' policisté.',
  'Ve vitríně ležely zlat' + e('é', 'zlaté prsteny – rod mužský neživotný → é') + ' prsteny.',
  'Průvod vedli hlasit' + e('í', 'hlasití bubeníci – podmět za slovesem, rod mužský životný → í', True) + ' bubeníci.',
  'Na louce se pásli černobíl' + e('í', 'černobílí býci – rod mužský životný → í') + ' býci.',
  'Ve stáji odpočívali unaven' + e('í', 'unavení koně – kůň je rod mužský životný → í', True) + ' koně.'],
 [  # Tvrdá × měkká
  'Na půdě jsme našli star' + g('ý', 'starý – tvrdé přídavné jméno, ' + M1) + ' kufr.',
  'Babička upletla svetr z ovč' + g('í', 'ovčí – ' + DR) + ' vlny.',
  'Kominík vylezl na vysok' + g('ý', 'vysoký – tvrdé přídavné jméno (na ten mladý) → ý') + ' komín.',
  'Z rybníka se ozýval žab' + g('í', 'žabí – ' + DR) + ' koncert.',
  'Ten den byl velmi hork' + g('ý', 'horký – tvrdé přídavné jméno, shoda s podmětem den → ý') + '.',
  'Na zahradě rostl obrovsk' + g('ý', 'obrovský – tvrdé přídavné jméno, ' + M1) + ' ořešák.',
  'Do vázy jsme dali poln' + g('í', 'polní – ' + JA) + ' kvítí.',
  'Ze sklepa se ozýval myš' + g('í', 'myší – ' + DR + '. Myš je sice vyjmenované slovo, ale tady jde o koncovku.', True) + ' pískot.',
  'Vlk má velmi ostr' + g('ý', 'ostrý – tvrdé přídavné jméno, ' + M1) + ' čich.',
  'Ve tmě svítil vlč' + g('í', 'vlčí – ' + DR) + ' pohled.'],
 [  # Přívlastek × přísudek
  'Hasiči byli po zásahu unaven' + g('í', 'unavení – shoda s podmětem hasiči → í') + '.',
  'Hasič byl po zásahu unaven' + g('ý', 'unavený – shoda s podmětem hasič → ý') + '.',
  'Turisté byli z výhledu nadšen' + g('í', 'nadšení – shoda s podmětem turisté → í') + '.',
  'Ten výlet byl opravdu poveden' + g('ý', 'povedený – shoda s podmětem výlet → ý') + '.',
  'Diváci byli celý zápas napjat' + g('í', 'napjatí – shoda s podmětem diváci → í') + '.',
  'Psi, buďte zticha a hodn' + g('í', 'hodní – oslovujeme psy (ti mladí) → í', True) + '!',
  'Kluci zůstali po škole ve třídě sam' + g('i', 'sami – krátký tvar přídavného jména, shoda s podmětem kluci → i', True) + '.',
  'Lékaři byli k pacientům laskav' + g('í', 'laskaví – shoda s podmětem lékaři → í') + '.',
  'Ten dort byl strašně sladk' + g('ý', 'sladký – shoda s podmětem dort → ý') + '.',
  'Rodiče byli na nás pyšn' + g('í', 'pyšní – shoda s podmětem rodiče → í') + '.'],
 [  # Mix
  'Dědov' + g('y', 'dědovy brýle – ' + PY) + ' brýle jsou zase ztracené.',
  'Ospal' + g('í', 'ospalí – ' + MZ) + ' cestující vystoupili z vlaku.',
  'Na pikniku jsme jedli ovč' + g('í', 'ovčí – ' + DR) + ' sýr.',
  'Ten nový film je hrozně dlouh' + g('ý', 'dlouhý – shoda s podmětem film → ý') + '.',
  'Poslali jsme pozdrav strýcov' + g('i', 'strýcovi – podstatné jméno ve 3. pádě (komu?) → i', True) + '.',
  'Na hřišti trénovali mlad' + g('í', 'mladí – podmět za slovesem: kdo trénoval? ti mladí hokejisté → í', True) + ' hokejisté.',
  'Babička peče koláče pro všechny hladov' + e('é', 'hladové kluky – 4. pád mn. č. (pro ty mladé) → é', True) + ' kluky.',
  'Seděli jsme s nov' + g('ými', 'novými – 7. pád mn. č. (s mladými) → ými') + ' spolužáky v jídelně.',
  'Na plotě sedí ciz' + g('í', 'cizí – ' + JA) + ' kocour.',
  'Učitelov' + g('i', 'učitelovi žáci – ' + PM) + ' žáci vyhráli soutěž.'],
]

TADD = [
 # Výlet na hrad
 'Cestou zpátky jsme se zastavili v mal' + e('é', 'malé – rod ženský, 6. pád j. č. (v té mladé) → é') + ' hospůdce. Číšník byl velmi ochotn' + g('ý', 'ochotný – shoda s podmětem číšník → ý') + ' a rychle nás obsloužil. Mamka si dala koz' + g('í', 'kozí – ' + DR) + ' sýr a táta pstruha. U vedlejšího stolu odpočívali dva usměvav' + g('í', 'usměvaví – podmět za slovesem (ti mladí cyklisté) → í', True) + ' cyklisté. Vyprávěli nám o dalších ciz' + g('ích', 'cizích – měkké přídavné jméno (o jarních) → ích') + ' hradech v okolí. Bratr se jich ptal, jestli tam bydlí zl' + g('í', 'zlí rytíři – podmět za slovesem (ti mladí) → í', True) + ' rytíři. Cyklisté se smáli, že dnes tam žijí jen ospal' + g('í', 'ospalí – ' + MZ) + ' kastelánové. Domů jsme dorazili za tmy a byli jsme moc unaven' + g('í', 'unavení – shoda s podmětem my (rod mužský životný) → í') + '. Táta zaparkoval auto vedle sousedov' + g('y', 'sousedovy garáže – ' + PY, True) + ' garáže. Do postele jsem si vzal svůj nov' + g('ý', 'nový štít – 4. pád rodu mužského neživotného je stejný jako 1. pád → ý') + ' dřevěný štít.',
 # Na pouti
 'Večer se nad náměstím rozzářil velk' + g('ý', 'velký ohňostroj – ' + M1) + ' ohňostroj. Mal' + e('é', 'malé děti – děti jsou v množném čísle rodu ženského → é', True) + ' děti si zakrývaly uši. Bratrov' + g('y', 'bratrovy kamarádky – ' + PY) + ' kamarádky nadšeně křičely. Kolem nás procházeli usměvav' + g('í', 'usměvaví prodavači – ' + MZ) + ' prodavači cukrové vaty. Táta koupil vatu i dvěma sousedov' + g('ým', 'sousedovým – 3. pád mn. č. přivlastňovacího přídavného jména (mladým) → ým', True) + ' klukům. Mamka si povídala s ciz' + g('í', 'cizí – ' + JA) + ' paní z vedlejší vesnice. Na kolotoči se točili vesel' + g('í', 'veselí – podmět za slovesem: kdo se točil? ti mladí kluci → í', True) + ' kluci z naší třídy. Na střelnici jsem trefil všechny bíl' + e('é', 'bílé terče – 4. pád mn. č. rodu mužského neživotného → é') + ' terče. Domů jsme šli ospal' + g('í', 'ospalí – shoda s podmětem my (rod mužský životný) → í') + ' a spokojení. Táta prohlásil, že takov' + g('ý', 'takový den – ' + M1) + ' den se musí zopakovat.',
 # Na farmě
 'Ráno nás budil hlasit' + g('ý', 'hlasitý kohout – podmět za slovesem, ' + M1) + ' kohout. Teta nám dala k snídani čerstv' + g('ý', 'čerstvý chléb – 4. pád rodu mužského neživotného je stejný jako 1. pád → ý') + ' chléb s domácím máslem. Pak jsme pomáhali krmit hladov' + e('é', 'hladové slepice – rod ženský → é') + ' slepice. Strýcov' + g('i', 'strýcovi pomocníci – ' + PM) + ' pomocníci zatím opravovali plot. Na dvoře se procházeli dva pyšn' + g('í', 'pyšní – podmět za slovesem: kdo se procházel? ti mladí krocani → í', True) + ' krocani. Bratr se jich bál, protože byli hrozně hlučn' + g('í', 'hluční – shoda s podmětem oni (krocani) → í') + '. Odpoledne jsme sbírali slepič' + g('í', 'slepičí – ' + DR) + ' vejce. Teta z nich upekla velk' + g('ý', 'velký koláč – 4. pád rodu mužského neživotného je stejný jako 1. pád → ý') + ' koláč. Večer jsme z verandy poslouchali sov' + g('í', 'soví – ' + DR) + ' houkání. Při loučení nám teta dala koš dobrot a strýc nám ukázal strýcov' + g('y', 'strýcovy fotky – ' + PY) + ' fotky z cest.',
 # Školní besídka
 'Druhý den jsme si ve třídě pouštěli video od Petrov' + g('ých', 'Petrových – 2. pád mn. č. přivlastňovacího přídavného jména (od mladých) → ých', True) + ' rodičů. Všichni jsme se smáli, jak byli trpaslíci nešikovn' + g('í', 'nešikovní – shoda s podmětem trpaslíci → í') + '. Nejvíc se nám líbil mal' + g('ý', 'malý trpaslík – ' + M1) + ' trpaslík, který zakopl o koberec. Paní učitelka řekla, že jsme byli skvěl' + g('í', 'skvělí – shoda s podmětem my (rod mužský životný) → í') + ' herci. Pak nám rozdala diplomy s barevn' + g('ými', 'barevnými – 7. pád mn. č. (s mladými) → ými') + ' obrázky. Ředitel nám poslal pochvalu i s pozdravem od všech nov' + g('ých', 'nových – 2. pád mn. č. (od mladých) → ých') + ' učitelů. Mamka uložila kostýmy do dědečkov' + g('y', 'dědečkovy skříně – ' + PY) + ' skříně. Dědeček se smál, že jeho star' + e('é', 'staré kalhoty – kalhoty jsou rodu ženského → é', True) + ' kalhoty konečně k něčemu byly. Příští rok chceme hrát pohádku, ve které budou vystupovat zl' + g('í', 'zlí draci – ' + MZ) + ' draci. Ostatní třídy už teď jsou na naše představení zvědav' + g('é', 'zvědavé – shoda s podmětem třídy (rod ženský) → é', False, 'í/é/ý') + '.',
 # Ztracený pes
 'Od té doby má Bert na obojku mal' + g('ý', 'malý štítek – 4. pád rodu mužského neživotného je stejný jako 1. pád → ý') + ' štítek s adresou. Sousedov' + g('i', 'sousedovi kluci – ' + PM) + ' kluci ho teď venčí každý den. Bert se s nimi prohání po celé ulici a je úplně spokojen' + g('ý', 'spokojený – shoda s podmětem Bert → ý') + '. Jednou za týden ho navštíví jeho nov' + g('ý', 'nový kamarád – podmět za slovesem, ' + M1, True) + ' kamarád z vedlejší vesnice. Oba psi pak běhají po zahradě a jsou šťastn' + g('í', 'šťastní – shoda s podmětem psi → í') + '. Ciz' + g('í', 'cizí – ' + JA) + ' lidé, kteří Berta našli, k nám teď jezdí na kávu. Sousedov' + g('y', 'sousedovy děti – děti jsou v množném čísle rodu ženského → y', True) + ' děti jim vždycky předvádějí, co Bert umí. Bertov' + g('y', 'Bertovy kousky – ' + PY) + ' kousky jsou opravdu k smíchu. Nejvíc se smějeme, když nosí v tlamě tátov' + g('y', 'tátovy pantofle – ' + PY) + ' pantofle. Táta tvrdí, že takov' + g('ý', 'takový pes – ' + M1) + ' pes by měl vystupovat v televizi.',
 # Fotky ze safari
 'Markov' + g('i', 'Markovi přátelé – ' + PM) + ' přátelé z Afriky mu prý píšou každý měsíc. Poslali mu i fotku, na které stojí dva mlad' + g('í', 'mladí – podmět za slovesem: kdo stojí? ti mladí strážci → í', True) + ' strážci parku. Nám Marek přivezl mal' + g('ý', 'malý dárek – 4. pád rodu mužského neživotného je stejný jako 1. pád → ý') + ' dárek, dřevěnou žirafu. Sestra si ji postavila mezi své plyšov' + e('é', 'plyšové medvídky – 4. pád mn. č. (mezi ty mladé) → é', True) + ' medvídky. Ve škole jsem pak vyprávěl o lv' + g('ích', 'lvích – druhové přídavné jméno se skloňuje jako jarní (o jarních) → ích') + ' mláďatech. Spolužáci byli strašně zvědav' + g('í', 'zvědaví – shoda s podmětem spolužáci → í') + '. Paní učitelka nám pustila film o divok' + g('ých', 'divokých – 6. pád mn. č. (o mladých) → ých') + ' zvířatech. Nejvíc nás bavily opice s dlouh' + g('ými', 'dlouhými – 7. pád mn. č. (s mladými) → ými') + ' ocasy. Po škole jsem napsal Markov' + g('i', 'Markovi – podstatné jméno ve 3. pádě (komu?) → i', True) + ' dopis s poděkováním. Odpověděl, že nás příště vezme s sebou, pokud budeme hodn' + g('í', 'hodní – shoda s podmětem my (rod mužský životný) → í') + '.',
 # Babiččina kuchyně
 'O Vánocích peče babička vanilkov' + e('é', 'vanilkové rohlíčky – rod mužský neživotný → é') + ' rohlíčky. Dědeček je schovává do plechov' + g('ých', 'plechových – 2. pád mn. č. (do mladých) → ých') + ' krabic. My s bratrem je ale vždycky najdeme, protože jsme hrozně mlsn' + g('í', 'mlsní – shoda s podmětem my (rod mužský životný) → í') + '. Babička nám pak hrozí vařečkou, ale je to jen hran' + g('ý', 'hraný hněv – ' + M1) + ' hněv. Na Štědrý den vaří babička ryb' + g('í', 'rybí – ' + DR) + ' polévku. Dědečkov' + g('i', 'dědečkovi bratři – ' + PM) + ' bratři k nám vždycky přijedou na večeři. Jsou to velmi vesel' + g('í', 'veselí pánové – ' + MZ) + ' pánové. U stolu vyprávějí o star' + g('ých', 'starých – 6. pád mn. č. (o mladých) → ých') + ' časech. Po večeři dostane každý host mal' + g('ý', 'malý balíček – 4. pád rodu mužského neživotného je stejný jako 1. pád → ý') + ' balíček s cukrovím. Babička říká, že bez rodiny by byly Vánoce smutn' + e('é', 'smutné – shoda s podmětem Vánoce (ty Vánoce, rod ženský) → é', True) + '.',
 # Na hvězdárně
 'Druhý den jsme ve škole kreslili Saturn s jeho bíl' + g('ými', 'bílými – 7. pád mn. č. (s mladými) → ými') + ' prstenci. Paní učitelka pověsila obrázky do chodby vedle velk' + e('é', 'velké mapy – rod ženský, 2. pád (vedle té mladé) → é') + ' mapy. Mal' + g('í', 'malí prvňáci – ' + MZ) + ' prvňáci si je prohlíželi s otevřenou pusou. Spolužák Honza prohlásil, že bude kosmonautem. Honzov' + g('i', 'Honzovi rodiče – ' + PM) + ' rodiče mu k narozeninám koupili dalekohled. Teď každý večer pozoruje oblohu a je úplně nadšen' + g('ý', 'nadšený – shoda s podmětem Honza → ý') + '. Jednou nám přinesl fotky Měsíce s hlubok' + g('ými', 'hlubokými – 7. pád mn. č. (s mladými) → ými') + ' krátery. Řekl nám, že ve vesmíru jsou i ciz' + g('í', 'cizí galaxie – ' + JA) + ' galaxie. Ptali jsme se ho, jestli tam žijí zelen' + g('í', 'zelení – podmět za slovesem: kdo žije? ti mladí mužíci → í', True) + ' mužíci. Honza se smál, že takov' + g('í', 'takoví mužíci – ' + MZ) + ' mužíci jsou jen ve filmech. Prý tam ale určitě jsou obrovsk' + e('é', 'obrovské díry – rod ženský → é') + ' černé díry.',
 # Sportovní den
 'Po vyhlášení výsledků jsme se vyfotili se všemi vítězn' + g('ými', 'vítěznými – 7. pád mn. č. (s mladými) → ými') + ' družstvy. Tělocvikář byl na nás pyšn' + g('ý', 'pyšný – shoda s podmětem tělocvikář → ý') + '. Řekl, že tak skvěl' + g('ý', 'skvělý den – 4. pád rodu mužského neživotného je stejný jako 1. pád → ý') + ' sportovní den ještě nezažil. Petrov' + g('i', 'Petrovi rodiče – ' + PM) + ' rodiče přinesli pro všechny domácí limonádu. Mal' + g('í', 'malí sourozenci – ' + MZ) + ' sourozenci spolužáků fandili z tribuny. Ondrov' + g('y', 'Ondrovy medaile – ' + PY) + ' medaile teď visí doma na zdi. Kluci z vedlejší třídy byli trochu smutn' + g('í', 'smutní – shoda s podmětem kluci → í') + ', ale gratulovali nám. Večer jsem byl tak unaven' + g('ý', 'unavený – shoda s podmětem já (kluk, ten mladý) → ý') + ', že jsem usnul hned po večeři. Ve snu jsem běžel se zlat' + g('ými', 'zlatými – 7. pád mn. č. (s mladými) → ými') + ' tretrami. Předběhl jsem i všechny rychl' + e('é', 'rychlé deváťáky – 4. pád mn. č. (předběhl ty mladé) → é', True) + ' deváťáky.',
 # Nový spolužák
 'Jednou nás Tomáš pozval k sobě domů. Jeho mamka nám uvařila polévku s ryb' + g('ím', 'rybím – druhové přídavné jméno se skloňuje jako jarní (s jarním) → ím') + ' masem. Tomášov' + g('i', 'Tomášovi bratranci – ' + PM) + ' bratranci nás naučili zajímavou hru s kostkami. Hráli jsme ji do večera a byli jsme úplně nadšen' + g('í', 'nadšení – shoda s podmětem my (rod mužský životný) → í') + '. Tomášův tatínek nám ukazoval fotky vysok' + g('ých', 'vysokých – 2. pád mn. č. (mladých) → ých') + ' hor. Ve škole jsme pak Tomášovi pomáhali s češtinou. Nejvíc ho trápily naše dlouh' + e('é', 'dlouhé věty – rod ženský → é') + ' věty. Teď už mluví skoro bez chyby a je na sebe pyšn' + g('ý', 'pyšný – shoda s podmětem Tomáš → ý') + '. Na konci roku dostal od paní učitelky mal' + g('ý', 'malý dárek – 4. pád rodu mužského neživotného je stejný jako 1. pád → ý') + ' dárek. Byla to kniha o česk' + g('ých', 'českých – 6. pád mn. č. (o mladých) → ých') + ' hradech. Tomáš slíbil, že nás jednou vezme do své země, kde na něj čekají věrn' + g('í', 'věrní kamarádi – podmět za slovesem (ti mladí) → í', True) + ' kamarádi. Už teď jsme na tu cestu zvědav' + g('í', 'zvědaví – shoda s podmětem my (rod mužský životný) → í') + '.',
]

assert len(ADD) == len(B0) == 10 and all(len(x) == 10 for x in ADD) and len(TADD) == len(A0) == 10
B = [(n, items + ADD[i]) for i, (n, items) in enumerate(B0)]
A = [(n, text + ' ' + TADD[i]) for i, (n, text) in enumerate(A0)]
