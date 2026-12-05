# -*- coding: utf-8 -*-
# Obsah pro web i PDF. Mezera: {odpověď|možnosti oddělené /|zdůvodnění}; "!" na začátku odpovědi = chyták.
# Korektura (PRA-10): [[chybně>správně|zdůvodnění]]

UJC = ('https://prirucka.ujc.cas.cz/', 'Internetová jazyková příručka (ÚJČ AV ČR)', 'Když si nejsi jistý/á, jak se slovo píše – vyhledej ho')
UMIME = ('https://www.umimecesky.cz/', 'Umíme česky', 'V nabídce Pravopis najdi téma a procvičuj rozhodovačky')
CT = 'https://edu.ceskatelevize.cz/storage/worksheet/pravopisne_zari_dve/'

TOPICS = []

def T(**k):
    TOPICS.append(k)

# ---------------------------------------------------------------- PRA-01
T(code='PRA-01', title='Vyjmenovaná slova', sub='Vyjmenovaná a příbuzná slova, stejně znějící dvojice',
  lead='Po obojetných souhláskách <b>b, f, l, m, p, s, v, z</b> píšeme v kořeni slova <b>y/ý</b> jen ve vyjmenovaných slovech a ve slovech s nimi příbuzných. Všude jinde píšeme <b>i/í</b>.',
  pomucka='Po b, l, m, p, s, v, z: y/ý jen ve vyjmenovaných a příbuzných slovech. U stejně znějících slov rozhoduje význam.',
  task1='Doplň i/í nebo y/ý.', task2='Doplň i/í nebo y/ý do celého textu. Pozor na stejně znějící slova a slova, která mezi vyjmenovaná nepatří.',
  l1=[
    'Na louce se pásla kob{y|i/y|kobyla – vyjmenované slovo po B}la.',
    'Ml{y|i/y|mlynář – příbuzné s mlýn}nář ráno otevřel ml{ý|í/ý|mlýn – vyjmenované slovo po L}n.',
    'Babička nás učila poznávat léčivé b{y|i/y|bylinka – příbuzné s bylina}linky.',
    'Po dešti se na trávě třp{y|i/y|třpytit se – vyjmenované slovo po P}tily kapky rosy.',
    'Na m{ý|í/ý|mýtina – příbuzné s mýtit}tině jsme zahlédli srnku.',
    'V{y|i/y|vydra – vyjmenované slovo po V}dra lovila v řece ryby.',
    'Pes celou noc v{y|i/y|vyje – tvar slovesa výt}je na měsíc.',
    'Kovář b{!i|i/y|bil = tloukl (bít). Nejde o existenci, proto i.}l kladivem do železa.',
    'Před jídlem si m{!y|i/y|myj = umývej (mýt). Nejde o vlastnění (mít).}j ruce.',
    'Nezapomeň zam{y|i/y|zamykat – vyjmenované slovo po M}kat dveře.',
    'Na chlebu byl plátek s{ý|í/ý|sýr – vyjmenované slovo po S}ra.',
    'B{y|i/y|bydlíme – příbuzné s bydlit}dlíme v posledním patře.',
  ],
  l2title='Středověké město',
  l2='Ob{y|i/y|obyvatel – vyjmenované slovo po B}vatelé středověkého města b{y|i/y|bydlet / bydlit – vyjmenované slovo po B}dleli v úzkých domech za hradbami. Každé ráno se z tržiště ozýval pov{y|i/y|povyk – vyjmenované slovo po V}k obchodníků. Pekaři nabízeli chléb a s{ý|í/ý|sýr – vyjmenované slovo po S}ry, kořenáři sušené b{y|i/y|bylina – vyjmenované slovo po B}liny. Na okraji města stál ml{ý|í/ý|mlýn – vyjmenované slovo po L}n, jehož kolo poháněla rychle pl{y|i/y|plynout – vyjmenované slovo po L}noucí řeka. Strážní museli b{ý|í/ý|být – vyjmenované slovo po B}t stále ve střehu, protože nepřítel se mohl pokusit město dob{!ý|í/ý|dobýt = zmocnit se (od být). Dobít se píše u baterky nebo zvířete.}t. Kováři celý den b{!i|i/y|bili = tloukli (bít). Nejde o existenci, proto i.}li kladivy do rozžhaveného železa a jiskry létaly až k v{y|i/y|vysoký – vyjmenované slovo po V}sokým střechám. Řemeslníci dodržovali staré ob{y|i/y|obyčej – vyjmenované slovo po B}čeje a kdo porušil pravidla, musel za to p{!y|i/y|pykat = nést trest. Pikat se říká při schovávané.}kat. Na trhu se prodával i dob{y|i/y|dobytek – vyjmenované slovo po B}tek. Před jídlem si lidé m{!y|i/y|myli = umývali (mýt). Nejde o vlastnění.}li ruce v kašně. Večer se z hospod nesl v{ý|í/ý|výskat, výskot – vyjmenované slovo po V}skot a nad střechami poletovali netop{ý|í/ý|netopýr – vyjmenované slovo po P}ři. Brány se na noc zav{!í|í/ý|zavírat – nepatří k vyjmenovaným slovům (není příbuzné s výt ani vysoký).}raly a strážný je zam{y|i/y|zamykat – vyjmenované slovo po M}kal velkým klíčem. Ráno se ul{!i|i/y|ulice – nepatří k vyjmenovaným slovům, proto měkké i.}ce znovu zaplnily lidmi.',
  online=[
    ('https://www.umimecesky.cz/cviceni-i-y-vyjmenovana-slova', 'Umíme česky: vyjmenovaná slova (všechna písmena)', 'Rozhodovačky ve třech obtížnostech, mix všech písmen'),
    ('https://www.umimecesky.cz/cviceni-vyjmenovana-slova-b', 'Umíme česky: po B', 'Přehled slov, záludnosti a cvičení'),
    ('https://www.umimecesky.cz/cviceni-vyjmenovana-slova-l', 'Umíme česky: po L', 'Přehled slov, záludnosti a cvičení'),
    ('https://www.umimecesky.cz/cviceni-vyjmenovana-slova-m', 'Umíme česky: po M', 'Přehled slov, záludnosti a cvičení'),
    ('https://www.umimecesky.cz/cviceni-vyjmenovana-slova-p', 'Umíme česky: po P', 'Přehled slov, záludnosti a cvičení'),
    ('https://www.umimecesky.cz/cviceni-vyjmenovana-slova-s', 'Umíme česky: po S', 'Přehled slov, záludnosti a cvičení'),
    ('https://www.umimecesky.cz/cviceni-vyjmenovana-slova-v', 'Umíme česky: po V', 'Přehled slov, záludnosti a cvičení'),
    ('https://www.umimecesky.cz/cviceni-vyjmenovana-slova-z', 'Umíme česky: po Z', 'Přehled slov, záludnosti a cvičení'),
    (CT + 'CT_edu_PL_zarijova_doplnovacka.docx', 'ČT edu: Zářijová doplňovačka (pracovní list)', 'Stáhne se jako dokument Word'),
  ],
  videos=[
    ('https://www.youtube.com/watch?v=PRWy92pEbPM', 'Kompletní přehled vyjmenovaných slov + slova příbuzná', 'YouTube · celý přehled najednou'),
    ('https://www.youtube.com/watch?v=kq4x0jOvYOg', 'Vyjmenovaná slova po L', 'YouTube · Škola na YouTube'),
    ('https://www.youtube.com/watch?v=xFDb041JXRk', 'Vyjmenovaná slova po M', 'YouTube · Škola na YouTube'),
    ('https://www.youtube.com/watch?v=he25eOMd7Xc', 'Vyjmenovaná slova po P', 'YouTube · Škola na YouTube'),
    ('https://www.youtube.com/watch?v=p4YHqCzAAd4', 'Vyjmenovaná slova po Z', 'YouTube · Škola na YouTube'),
  ],
  vyklad='VS')  # PRA-01 má speciální výklad (písmena + dvojice) v šabloně webu

# ---------------------------------------------------------------- PRA-02
T(code='PRA-02', title='Koncovky podstatných jmen', sub='i/y podle vzorů',
  lead='Koncovku podstatného jména určíš podle <b>vzoru</b>. Tvrdé vzory mají v koncovce <b>y</b>, měkké vzory <b>i</b>. Výjimkou je rod mužský životný: v 1. pádě množného čísla má i tvrdý vzor <b>i</b> (ti páni).',
  vyklad=[
    ('Tvrdé vzory → y', 'pán, hrad, žena, město: <i>ty hrady, ty ženy, s hrady, se stoly</i>. Rod mužský životný (pán) má <b>y</b> ve 4. a 7. pádě množného čísla: <i>vidím ty pány, s pány</i>.', 'blue'),
    ('Měkké vzory → i', 'muž, stroj, předseda, soudce, růže, píseň, kost: <i>muži, stroji, se stroji, učiteli</i>. Pozor na slova na <b>-tel</b>: jdou podle vzoru muž, proto <i>učiteli, příteli</i>.', 'blue'),
    ('Ti páni × ty pány – nejčastější chyták', '<b>1. pád mn. č.</b> rodu mužského životného: <i>ti psi, ti kosi, ti holubi, ti sousedi</i> → <b>i</b>.<br><b>4. a 7. pád mn. č.</b>: <i>vidím ty psy, jdu se psy</i> → <b>y</b>.<br>Zeptej se: <mark>ti… (kdo?), nebo ty… (koho?)</mark>', 'red'),
    ('Jak na to krok za krokem', '1. Urči rod (ten/ta/to). 2. Přiřaď vzor. 3. Urči pád a číslo. 4. Dosaď tvar vzoru: <i>(s) kamarád-? → (s) pány → s kamarády</i>.', 'yellow'),
  ],
  pomucka='ti páni → i (1. pád mn. č. životných) · ty pány, s pány → y · ty hrady, ty ženy → y · muž, stroj, učitel → i',
  task1='Doplň i, nebo y. Urči si vzor a pád.', task2='Doplň i, nebo y. Pozor na rod mužský životný – 1. pád × 4. pád.',
  l1=[
    'Na zahradě štěkali ps{!i|i/y|psi – 1. pád mn. č. rodu mužského životného (ti páni → ti psi)}.',
    'Venku jsme viděli ps{!y|i/y|psy – 4. pád mn. č. (vidím ty pány → ty psy)}.',
    'Šel jsem do kina s kamarád{y|i/y|s kamarády – 7. pád mn. č. (s pány)}.',
    'Na střeše vrkali holub{i|i/y|holubi – 1. pád mn. č. životné (ti páni → ti holubi)}.',
    'Babička sklidila brambor{y|i/y|brambory – vzor žena (ty ženy)}.',
    'Na kopcích stály staré hrad{y|i/y|hrady – vzor hrad (ty hrady)}.',
    'Dělníci pracovali se stroj{i|i/y|se stroji – vzor stroj, 7. pád mn. č.}.',
    'Děti poděkovaly učitel{!i|i/y|učiteli – slova na -tel jdou podle vzoru muž (komu? muži → učiteli)}.',
    'Na náměstí stály nové dom{y|i/y|domy – vzor hrad (ty hrady)}.',
    'Mladí lékař{i|i/y|lékaři – vzor muž (ti muži)} ošetřili zraněné.',
    'Kluci hráli fotbal se spolužák{y|i/y|se spolužáky – 7. pád mn. č. (s pány)}.',
    'Na zahradě zpívali kos{!i|i/y|kosi – 1. pád mn. č. životné (ti páni → ti kosi)}.',
  ],
  l2title='Stavba katedrály',
  l2='Ve středověku trvala stavba katedrály často celé desítky let. Mistr stavitel nejdřív svolal zkušené kameník{!y|i/y|kameníky – 4. pád mn. č. (svolal ty pány → ty kameníky)}. Ti pak celé měsíce opracovávali obrovské kamen{y|i/y|kameny – vzor hrad (ty hrady)}. Tesař{i|i/y|tesaři – vzor muž (ti muži)} mezitím stavěli lešení a dřevěné jeřáb{y|i/y|jeřáby – vzor hrad (ty hrady)}. Těžké trám{y|i/y|trámy – vzor hrad (ty hrady)} vytahovali pomocí kladek a pevných lan. Kováři vyráběli hřeb{y|i/y|hřeby – vzor hrad (ty hrady)} a kovové svorník{y|i/y|svorníky – vzor hrad (ty hrady)}. Stavitelé se řídili podrobnými plán{y|i/y|plány – 7. pád mn. č. vzor hrad (s hrady)}. Mistr často chválil své učedník{!y|i/y|učedníky – 4. pád mn. č. (chválil ty pány → ty učedníky)} a dával rady svému přítel{!i|i/y|příteli – slova na -tel jdou podle vzoru muž (komu? muži)}. Večer se dělníci scházeli se svými kamarád{y|i/y|s kamarády – 7. pád mn. č. (s pány)} v hospodě. Nad lešením kroužili holub{!i|i/y|holubi – 1. pád mn. č. životné (ti páni)} a havran{!i|i/y|havrani – 1. pád mn. č. životné (ti páni)}. Do věže později zavěsili velké zvon{y|i/y|zvony – vzor hrad (ty hrady)}. Dodnes obdivujeme vysoké sloup{y|i/y|sloupy – vzor hrad (ty hrady)} a kamenné oblouk{y|i/y|oblouky – vzor hrad (ty hrady)} této stavby.',
  online=[UMIME, UJC], videos=[])

# ---------------------------------------------------------------- PRA-03
T(code='PRA-03', title='Koncovky přídavných jmen', sub='Tvrdá, měkká a přivlastňovací',
  lead='U přídavných jmen nejdřív poznej <b>druh</b>: tvrdé (mladý), měkké (jarní), nebo přivlastňovací (otcův, matčin). Každý druh má svá pravidla.',
  vyklad=[
    ('Tvrdá – vzor mladý', 'Jednotné číslo rodu mužského: <i>mladý</i> → <b>ý</b>. Množné číslo rodu mužského životného: <i>mladí muži</i> → <b>í</b>. Ostatní rody: <i>mladé ženy, mladé hrady, mladá kuřata</i>. 7. pád mn. č.: <i>s mladými</i>.', 'blue'),
    ('Měkká – vzor jarní', 'Vždy <b>í</b>: <i>jarní den, jarní dny, starší sestra, cizí lidé, školní hřiště</i>.', 'blue'),
    ('Přivlastňovací – otcův, matčin', '1. pád mn. č. rodu mužského životného: <i>otcovi bratři, matčini synové</i> → <b>i</b>.<br>Ostatní rody: <i>otcovy knihy, matčiny šaty, otcovy hrady</i> → <b>y</b>.', 'red'),
    ('Chyták: otcovi bratři × dal to otcovi', '<i>Otcovi</i> může být i podstatné jméno ve 3. pádě: <i>dal dárek otcovi</i> (komu?). Tam je i vždy.', 'yellow'),
  ],
  pomucka='mladý muž · mladí muži · mladé ženy · s mladými · jarní (vždy í) · otcovi bratři × otcovy knihy',
  task1='Doplň správnou koncovku.', task2='Doplň koncovky přídavných jmen. Pozor na přivlastňovací přídavná jména.',
  l1=[
    'Na hřišti hráli mlad{í|í/ý|mladí – 1. pád mn. č., rod mužský životný (ti mladí muži)} fotbalisté.',
    'Nov{ý|í/ý|nový – 1. pád j. č., rod mužský (ten mladý)} učitel přišel včas.',
    'Odvážn{í|í/ý|odvážní – 1. pád mn. č., rod mužský životný (ti mladí)} hasiči zachránili kočku.',
    'Mluvili jsme se zkušen{ými|ími/ými|zkušenými – 7. pád mn. č. (s mladými)} horolezci.',
    'Jarn{í|í/ý|jarní – měkké přídavné jméno (vzor jarní) má vždy í} dny byly teplé.',
    'Otcov{!i|i/y|otcovi bratři – 1. pád mn. č. rodu mužského životného → i} bratři přijeli na návštěvu.',
    'Na stole ležely otcov{!y|i/y|otcovy knihy – rod ženský → y} knihy.',
    'Matčin{y|i/y|matčiny sestry – rod ženský → y} sestry nás pozvaly na oběd.',
    'Ztracen{í|í/ý|ztracení – 1. pád mn. č., rod mužský životný (ti mladí)} turisté se konečně vrátili.',
    'Dědečkov{y|i/y|dědečkovy hodinky – rod ženský → y} hodinky se zastavily.',
    'Dal jsem dárek otcov{!i|i/y|otcovi – podstatné jméno ve 3. pádě (komu? otcovi), ne přídavné jméno}.',
  ],
  l2title='Výlet na hrad',
  l2='V sobotu jsme vyrazili na starý hrad. U brány nás čekal vysok{ý|í/ý|vysoký – 1. pád j. č., rod mužský (ten mladý)} kamenný most. Na nádvoří nás přivítali přívětiv{í|í/ý|přívětiví – 1. pád mn. č., rod mužský životný (ti mladí)} průvodci v dobov{ých|ích/ých|dobových – 6. pád mn. č. (v mladých)} kostýmech. Mal{í|í/ý|malí – 1. pád mn. č., rod mužský životný} kluci hned obdivovali meče a starš{í|í/ý|starší – měkké přídavné jméno (jarní), vždy í} spolužáci si fotili brnění. Průvodce nám ukázal pánov{y|i/y|pánovy komnaty – rod ženský → y} komnaty a vyprávěl, že pánov{!i|i/y|pánovi synové – 1. pád mn. č. rodu mužského životného → i} synové se tu učili šermovat. V knihovně ležely králov{y|i/y|královy listiny – rod ženský → y} listiny se starými pečetěmi. Na hradbách kdysi stáli ozbrojen{í|í/ý|ozbrojení – 1. pád mn. č., rod mužský životný} strážci. Byli statečn{!í|í/ý|byli stateční – přídavné jméno v přísudku se shoduje s podmětem (strážci, rod mužský životný) → í}, ale proti dělům neměli šanci. Na konci prohlídky jsme poděkovali kastelánov{!i|i/y|kastelánovi – podstatné jméno ve 3. pádě (komu?)}. Unaven{í|í/ý|unavení – 1. pád mn. č., rod mužský životný (výletníci)}, ale spokojen{í|í/ý|spokojení – 1. pád mn. č., rod mužský životný (výletníci)} výletníci se pak vraceli domů s nov{ými|ími/ými|novými – 7. pád mn. č. (s mladými)} zážitky. Autobus na nás čekal na školn{í|í/ý|školní – měkké přídavné jméno (jarní), vždy í}m parkovišti.',
  online=[UMIME, UJC], videos=[])

# ---------------------------------------------------------------- PRA-04
T(code='PRA-04', title='Shoda podmětu s přísudkem', sub='Koncovky příčestí minulého',
  lead='Koncovka slovesa v minulém čase (<i>hráli, hrály, hrála</i>) se řídí <b>rodem podmětu</b>. Nejdřív najdi podmět (kdo, co?), pak urči jeho rod.',
  vyklad=[
    ('Základní pravidlo', 'Rod mužský životný → <b>i</b>: <i>kluci hráli, psi štěkali, lidé věřili</i>.<br>Rod mužský neživotný → <b>y</b>: <i>stromy kvetly, vlaky odjely</i>.<br>Rod ženský → <b>y</b>: <i>dívky zpívaly</i>.<br>Rod střední → <b>a</b>: <i>kuřata pobíhala</i>.', 'blue'),
    ('Děti, lidé', '<i>Děti</i> mají v množném čísle rod ženský: <i>děti si hrály</i>. <i>Lidé</i> jsou rod mužský životný: <i>lidé věřili</i>.', 'red'),
    ('Několikanásobný podmět', 'Je-li v podmětu aspoň jedno slovo rodu mužského životného → <b>i</b>: <i>ženy a muži tančili</i>.<br>Jinak → <b>y</b>: <i>ženy a děvčata tančily, stoly a lavice stály</i>.<br>Jen rod střední v mn. č. → <b>a</b>.', 'red'),
    ('Nevyjádřený podmět a podmět za slovesem', 'Když podmět ve větě chybí, najdi ho v předchozí větě: <i>Holky přišly pozdě. Pak se omlouvaly.</i><br>Když stojí za slovesem, zeptej se: <i>Na obzoru se objevily (co?) hory.</i>', 'yellow'),
  ],
  pomucka='ti páni → i · ty hrady, ty ženy, ty děti → y · ta města → a · aspoň jeden mužský životný v podmětu → i',
  task1='Doplň i, y, nebo a. Najdi podmět a urči jeho rod.', task2='Doplň koncovky sloves. Pozor na podmět za slovesem a na podmět nevyjádřený.',
  l1=[
    'Kluci hrál{i|i/y|kluci – rod mužský životný → i} na hřišti fotbal.',
    'Dívky zpíval{y|i/y|dívky – rod ženský → y} ve sboru.',
    'Stromy na jaře kvetl{y|i/y|stromy – rod mužský neživotný → y}.',
    'Psi celou noc štěkal{i|i/y|psi – rod mužský životný → i}.',
    'Děti si na písku hrál{!y|i/y|děti – v množném čísle rod ženský → y}.',
    'Rodiče na nás čekal{i|i/y|rodiče – rod mužský životný → i} před školou.',
    'Autobusy odjel{y|i/y|autobusy – rod mužský neživotný → y} přesně podle jízdního řádu.',
    'Ženy a muži spolu tančil{!i|i/y|ženy a muži – v podmětu je rod mužský životný → i}.',
    'Ženy a děvčata spolu tančil{!y|i/y|ženy a děvčata – rod ženský + střední → y}.',
    'Kuřata pobíhal{a|a/i/y|kuřata – rod střední v množném čísle → a} po dvoře.',
    'Holky přišly pozdě. Pak se omlouval{!y|i/y|nevyjádřený podmět ony (holky) → y}.',
    'Lavice a stoly stál{y|i/y|lavice + stoly – rod ženský + mužský neživotný → y} u zdi.',
  ],
  l2title='Objevné plavby',
  l2='Na konci 15. století se evropští námořníci vydali na dalekou cestu. Lodě vyplul{y|i/y|lodě – rod ženský → y} z přístavu za zvuku zvonů. Námořníci na palubě napínal{i|i/y|námořníci – rod mužský životný → i} plachty a kapitáni sledoval{i|i/y|kapitáni – rod mužský životný → i} mapy. Silné vlny se přeléval{y|i/y|vlny – rod ženský → y} přes palubu a stěžně vrzal{y|i/y|stěžně – rod mužský neživotný → y}. Sudy s vodou se brzy vyprázdnil{y|i/y|sudy – rod mužský neživotný → y}. Krysy v podpalubí okusoval{y|i/y|krysy – rod ženský → y} zbytky zásob a mezi muži se šířil{y|i/y|podmět nemoci (stojí za slovesem) – rod ženský → y} nemoci. Mnozí námořníci se báli, že se domů nevrátí. Večer se proto modlil{!i|i/y|nevyjádřený podmět – oni (námořníci) → i}. Jednoho rána nad lodí zakroužil{i|i/y|racci – rod mužský životný → i} racci. Obloha a moře se zbarvil{!y|i/y|obloha (ž.) + moře (stř.) → y} do ruda a na obzoru se objevil{!y|i/y|podmět hory stojí za slovesem – rod ženský → y} hory. Na břeh vyběhl{!i|i/y|domorodci + děti – v podmětu je rod mužský životný → i} domorodci a jejich děti. Domorodé ženy přinesl{y|i/y|ženy – rod ženský → y} ovoce a nad hlavami poletoval{a|a/i/y|mláďata – rod střední → a} mláďata papoušků. Kapitán a jeho muži poklekl{i|i/y|kapitán a muži – rod mužský životný → i} na písek. Zprávy o nové zemi se brzy rozšířil{y|i/y|zprávy – rod ženský → y} po celé Evropě, i když jim mnozí lidé nevěřil{!i|i/y|lidé – rod mužský životný → i}.',
  online=[(CT + 'CT_edu_PL_zarijova_shoda_prisudku_s_podmetem.docx', 'ČT edu: Shoda přísudku s podmětem (pracovní list)', 'Stáhne se jako dokument Word'), UMIME, UJC], videos=[])

# ---------------------------------------------------------------- PRA-05
T(code='PRA-05', title='Předpony s-, z-, vz-', sub='Předpony a předložky s, z',
  lead='Předponu vybíráš podle <b>významu</b>. <b>s-</b> = shora dolů, dohromady, pryč z povrchu. <b>z-</b> = změna stavu, dokončení. <b>vz-</b> = vzhůru.',
  vyklad=[
    ('s-', 'shora dolů: <i>slézt, sejít, sklouznout, shlédnout do údolí</i><br>dohromady: <i>sbalit, sjet se, shromáždit</i><br>pryč z povrchu: <i>smýt, sloupnout</i>', 'blue'),
    ('z-', 'změna stavu: <i>zčervenat, zkysnout, ztichnout, zchladit</i><br>dokončení děje: <i>zvládnout, zdolat, zhlédnout film</i>', 'blue'),
    ('vz-', 'vzhůru: <i>vzlétnout, vztyčit, vzejít</i>, a také <i>vzplanout, vzchopit se, vzdorovat, vzpamatovat se</i>', 'blue'),
    ('Předložky s × z', '<b>s</b> + 7. pád (s kým, s čím?): <i>s bratrem, se svými kamarády</i><br><b>z</b> + 2. pád (odkud, z čeho?): <i>z výletu, z hor</i>', 'yellow'),
    ('Chytáky', '<i>zvednout</i> se píše se <b>z-</b>, i když jde o pohyb nahoru.<br><i>zhlédnout film</i> (podívat se) × <i>shlédnout z rozhledny</i> (dívat se dolů).', 'red'),
  ],
  pomucka='s- dolů, dohromady, pryč · z- změna stavu, dokončení · vz- vzhůru · s + 7. pád · z + 2. pád · zvednout · zhlédnout film × shlédnout dolů',
  task1='Doplň s, z, nebo vz.', task2='Doplň s, z, nebo vz. Ptej se, co předpona znamená.',
  l1=[
    'Kočka {s|s/z/vz|slézt – pohyb shora dolů → s-}lezla ze stromu.',
    'Hejno ptáků {vz|s/z/vz|vzlétnout – pohyb vzhůru → vz-}létlo k obloze.',
    'Mléko na slunci {z|s/z/vz|zkysnout – změna stavu → z-}kyslo.',
    'Děti {s|s/z/vz|seběhnout – pohyb shora dolů → s-}eběhly z kopce.',
    'Před cestou jsme {s|s/z/vz|sbalit – dát dohromady → s-}balili kufry.',
    'Nebe při západu slunce {z|s/z/vz|zčervenat – změna stavu → z-}červenalo.',
    'Oheň náhle {vz|s/z/vz|vzplanout → vz-}plál.',
    'Úkol jsme nakonec {z|s/z/vz|zvládnout – dokončení děje → z-}vládli.',
    'Vrátili jsme se {z|s/z|z výletu – odkud? předložka z + 2. pád} výletu.',
    'Šel jsem do kina {s|s/z|s bratrem – s kým? předložka s + 7. pád} bratrem.',
    'Po leknutí se rychle {vz|s/z/vz|vzpamatovat se → vz-}pamatoval.',
    'Večer jsme {!z|s/z/vz|zhlédnout film = podívat se na něj → z-}hlédli nový film.',
  ],
  l2title='Výstup na horu',
  l2='Ráno jsme {s|s/z/vz|sbalit – dát dohromady → s-}balili batohy a vyrazili. Cesta se brzy {z|s/z/vz|zúžit – změna stavu → z-}úžila v kamenitou stezku. Kamarád uklouzl a {s|s/z/vz|sklouznout – pohyb dolů → s-}klouzl kus dolů, ale hned se {vz|s/z/vz|vzchopit se → vz-}chopil a šel dál. Na obloze {vz|s/z/vz|vzejít – vzhůru → vz-}ešlo slunce a mlha se pomalu {!z|s/z/vz|zvednout – píše se z-, i když jde o pohyb nahoru}vedla. Stromy kolem cesty {vz|s/z/vz|vzdorovat → vz-}dorovaly silnému větru. Po třech hodinách jsme vrchol {z|s/z/vz|zdolat – dokončení děje → z-}dolali. Na vrcholu jsme {vz|s/z/vz|vztyčit – vzhůru → vz-}tyčili vlajku a {!s|s/z/vz|shlédnout = podívat se shora dolů → s-}hlédli do hlubokého údolí. Studený vítr nás rychle {z|s/z/vz|zchladit – změna stavu → z-}chladil, a tak jsme začali {s|s/z/vz|sestupovat – pohyb dolů → s-}estupovat. U chaty jsme se všichni {s|s/z/vz|shromáždit – dohromady → s-}hromáždili. Ptáci v lese už {z|s/z/vz|ztichnout – změna stavu → z-}tichli. Domů jsme se vrátili {z|s/z|z hor – odkud? z + 2. pád} hor unavení, ale šťastní, a fotky jsme hned sdíleli {s|s/z|se svými kamarády – s kým? s + 7. pád}e svými kamarády.',
  online=[UMIME, UJC], videos=[])

# ---------------------------------------------------------------- PRA-06
T(code='PRA-06', title='bě/bje, vě/vje, pě, mě/mně', sub='Souhláskové skupiny',
  lead='<b>bje</b> a <b>vje</b> píšeme jen tam, kde se potká předpona <b>ob-</b> nebo <b>v-</b> s kořenem na <b>j</b>. <b>mně</b> píšeme tam, kde je v kořeni <b>n</b>, a v zájmenu <i>mně</i> (komu, o kom?).',
  vyklad=[
    ('bje, vje', 'předpona + kořen s j: <i>ob-jem, ob-jet, ob-jevit, v-jet, v-jezd</i><br>jinde <b>bě, vě</b>: <i>oběd, běžet, věc, květ, svět</i>', 'blue'),
    ('pě', 'Po <b>p</b> píšeme vždy <b>pě</b>: <i>pěkný, pět, zpěv, pěst</i>.', 'blue'),
    ('mě × mně ve slovech', '<b>mně</b> tam, kde je v příbuzném slově <b>n</b>: <i>zapomenout → zapomněl, vzpomenout → vzpomněl</i>.<br>Jinak <b>mě</b>: <i>město, měsíc, změna, náměstí</i>.', 'blue'),
    ('mě × mně v zájmenu já', '<b>mně</b> = 3. a 6. pád: <i>dej to mně (komu?), mluvili o mně (o kom?)</i><br><b>mě</b> = 2. a 4. pád: <i>pozvali mě (koho?), zeptal se mě (koho?)</i><br>Pomůcka: kde můžeš říct <mark>mi</mark>, píšeš mně. Kde <mark>mne</mark>, píšeš mě.', 'red'),
  ],
  pomucka='ob-jem, v-jet → je · oběd, věc → ě · vždy pě · zapomenout → zapomněl · mně = komu? o kom? · mě = koho?',
  task1='Vyber správnou možnost.', task2='Doplň ě/je nebo mě/mně do celého textu.',
  l1=[
    'K ob{ě|ě/je|oběd – v kořeni není j, nejde o předponu ob-}du jsme měli polévku.',
    'Nádoba měla velký ob{je|ě/je|objem – předpona ob- + kořen jem → bje}m.',
    'Auto v{je|ě/je|vjet – předpona v- + jet → vje}lo do garáže.',
    'Na stole leželo plno v{ě|ě/je|věc – v kořeni j není → vě}cí.',
    'Byl to p{ě|ě/je|pěkný – po p píšeme vždy pě}kný den.',
    'Sestra zapo{mně|mě/mně|zapomněla – od zapomenout, v kořeni je n → mně}la klíče.',
    'Ve {mě|mě/mně|město – v kořeni není n → mě}stě bylo rušno.',
    'Dej to {!mně|mě/mně|komu? mně – 3. pád zájmena já}.',
    'Pozvali {!mě|mě/mně|koho? mě – 4. pád zájmena já}.',
    'Vědci ob{je|ě/je|objevit – předpona ob- + jevit → bje}vili nový druh.',
    'Mluvili o {!mně|mě/mně|o kom? o mně – 6. pád zájmena já}.',
    'Na zahradě rozkvetly kv{ě|ě/je|květ – v kořeni j není → vě}tiny.',
  ],
  l2title='Návštěva muzea',
  l2='V pondělí jsme s celou třídou vyrazili do muzea. Autobus ob{je|ě/je|objet – předpona ob- + jet → bje}l náměstí a zastavil u vchodu. Paní průvodkyně nám nejdřív ukázala {mě|mě/mně|městský – v kořeni není n → mě}stské hradby na starém plánu. Pak nás zavedla do sálu, kde byly vystaveny v{ě|ě/je|věc – v kořeni j není → vě}ci z doby kamenné. Nejvíc nás zaujal ob{je|ě/je|objev – předpona ob- + jev → bje}v pravěkého ohniště. Lidé tehdy jedli k ob{ě|ě/je|oběd – v kořeni j není → bě}du maso a lesní plody. V dalším sále stála kostra mamuta, jejíž ob{je|ě/je|objem – předpona ob- + jem → bje}m nás ohromil. Spolužák si vzpo{mně|mě/mně|vzpomněl – od vzpomenout, v kořeni je n → mně}l, že o mamutech četl. Průvodkyně se zeptala {!mě|mě/mně|zeptat se koho? mě – 2. pád zájmena já}, kolik let ta kostra má. Řekl jsem, že nevím, a ona {!mně|mě/mně|komu? mně – 3. pád zájmena já} všechno vysvětlila. P{ě|ě/je|pět – vždy pě}t minut jsme pak stáli u modelu sopky. Před muzeem kvetly krásné kv{ě|ě/je|květina – v kořeni j není → vě}tiny. V{je|ě/je|vjezd – předpona v- + jezd → vje}zd na parkoviště byl zavřený, a tak autobus musel ob{je|ě/je|objet – předpona ob- + jet → bje}t celý blok. Nikdo z nás na tu návštěvu nezapo{mně|mě/mně|zapomenout → nezapomněl, v kořeni je n → mně}l. Paní učitelka nás pochválila, že jsme byli p{ě|ě/je|pěkně – vždy pě}kně potichu.',
  online=[UMIME, UJC], videos=[])

# ---------------------------------------------------------------- PRA-07
T(code='PRA-07', title='Velká písmena', sub='Jména, názvy, instituce, díla',
  lead='Velké písmeno patří <b>vlastním jménům</b>: lidem, místům, institucím a dílům. U víceslovných názvů je velké hlavně <b>první slovo</b>, obecná slova (hora, most, náměstí) zůstávají malá.',
  vyklad=[
    ('Vždy velké', 'jména lidí a zvířat: <i>Karel, Alík</i> · obyvatelé a národy: <i>Pražané, Němci</i> · města, státy, řeky, hory: <i>Praha, Vltava, Sněžka</i> · svátky: <i>Vánoce, Velikonoce</i>', 'blue'),
    ('Víceslovné názvy', 'místní názvy: <i>Lysá hora, Karlův most, Václavské náměstí, Pražský hrad</i> – první slovo velké, obecné slovo malé<br>instituce: <i>Národní muzeum, Národní divadlo</i><br>díla: <i>Babička, Staré pověsti české</i> – velké jen první slovo', 'blue'),
    ('Malé písmeno', 'měsíce a dny: <i>červen, pondělí</i> · přídavná jména a příslovce od národů: <i>český, anglicky</i> · historické události: <i>třicetiletá válka</i> · <i>svatý</i> u jména: <i>svatý Václav, katedrála svatého Víta</i>', 'red'),
    ('Pomůcka', 'Zeptej se: <mark>Je to jméno jednoho konkrétního místa, člověka nebo instituce?</mark> Pak velké. Je to jen popis? Pak malé.', 'yellow'),
  ],
  pomucka='vlastní jména velké · víceslovný název: velké první slovo, obecné slovo malé · měsíce, „česky“, svatý, události malé',
  task1='Rozhodni: velké, nebo malé písmeno?', task2='Doplň velké, nebo malé písmeno na začátek slov.',
  l1=[
    'Bydlím v {P|P/p|Praha – vlastní jméno města}raze.',
    'Doma mluvíme {č|Č/č|česky – příslovce, ne vlastní jméno → malé}esky.',
    'Na {L|L/l|Lysá hora – první slovo názvu velké}ysé {!h|H/h|hora – obecné slovo v názvu → malé}oře ležel sníh.',
    'O {V|V/v|Vánoce – svátek → velké}ánocích jsme byli doma.',
    'Čteme knihu {B|B/b|Babička – název díla → velké}abička.',
    '{P|P/p|Pražané – obyvatelé města → velké}ražané se těšili na ohňostroj.',
    'Přešli jsme přes {K|K/k|Karlův most – první slovo velké}arlův {m|M/m|most – obecné slovo → malé}ost.',
    'Sešli jsme se před {N|N/n|Národní muzeum – název instituce, první slovo velké}árodním {m|M/m|muzeum – druhé slovo názvu → malé}uzeem.',
    'V roce 1648 skončila {!t|T/t|třicetiletá válka – historická událost → malé}řicetiletá válka.',
    'Na návštěvu přijeli {N|N/n|Němci – příslušníci národa → velké}ěmci.',
    'Na {V|V/v|Václavské náměstí – první slovo velké}áclavském {n|N/n|náměstí – obecné slovo → malé}áměstí stojí socha {!s|S/s|svatý – obecné slovo → malé}vatého Václava.',
  ],
  l2title='Výlet do Prahy',
  l2='V {!č|Č/č|červen – názvy měsíců → malé}ervnu jsme se s třídou vydali do {P|P/p|Praha – vlastní jméno města}rahy. Nejdřív jsme zamířili na {S|S/s|Staroměstské náměstí – první slovo velké}taroměstské {n|N/n|náměstí – obecné slovo → malé}áměstí, kde jsme čekali, až odbije orloj. Pak jsme přešli {K|K/k|Karlův most – první slovo velké}arlův {m|M/m|most – obecné slovo → malé}ost a vystoupali na {P|P/p|Pražský hrad – první slovo velké}ražský {h|H/h|hrad – obecné slovo → malé}rad. V {!k|K/k|katedrála – obecné slovo → malé}atedrále {!s|S/s|svatý – obecné slovo → malé}vatého {V|V/v|Vít – jméno → velké}íta jsme obdivovali barevná okna. Odpoledne jsme se projeli lodí po {V|V/v|Vltava – jméno řeky → velké}ltavě. Před {N|N/n|Národní divadlo – název instituce, první slovo velké}árodním {d|D/d|divadlo – druhé slovo názvu → malé}ivadlem jsme potkali skupinu {A|A/a|Angličané – příslušníci národa → velké}ngličanů, se kterými jsme si chvíli povídali {!a|A/a|anglicky – příslovce → malé}nglicky.',
  online=[(CT + 'CT_edu_PL_zarijove_psani_velkych_pismen.docx', 'ČT edu: Psaní velkých písmen (pracovní list)', 'Stáhne se jako dokument Word'), UMIME, UJC], videos=[])

# ---------------------------------------------------------------- PRA-08
T(code='PRA-08', title='n × nn', sub='Zdvojené souhlásky',
  lead='Dvě <b>n</b> píšeme, když se potká <b>n</b> na konci kořene s příponou, která začíná na <b>n</b>: <i>cen-a + -ný → cenný</i>. Když přípona n nemá, zůstane jedno: <i>vin-a + -ík → viník</i>.',
  vyklad=[
    ('nn – kořen na n + přípona -ný, -ní', '<i>cena → cenný, kámen → kamenný, den → denní, ráno → ranní, víno → vinný, vůně → vonný, stín → stinný, zákon → zákonný</i><br>Odvozená slova si nn nechávají: <i>cennost, denně, povinnost</i>.', 'blue'),
    ('n – jen jedno n', 'přípona bez n: <i>viník, kamenitý, zákoník</i><br>kořen bez n: <i>slaný, pozorný → pozornost</i><br>přípona -ěný: <i>zraněný, skleněný</i>', 'blue'),
    ('Chytáky', '<i>ranní</i> (z rána) × <i>raný</i> (časný: raná brambora)<br><i>kamenný</i> (z kamene) × <i>kamenitý</i> (plný kamení)<br><i>skleněný</i> – jen jedno n!', 'red'),
    ('Pomůcka', 'Rozlož slovo: <mark>kořen + přípona</mark>. Končí kořen na n a začíná přípona na n? Pak nn.', 'yellow'),
  ],
  pomucka='kořen na n + přípona -ný/-ní → nn (cenný, ranní) · přípona bez n → n (viník, kamenitý) · raný × ranní · skleněný',
  task1='Doplň n, nebo nn.', task2='Doplň n, nebo nn. Rozlož si slovo na kořen a příponu.',
  l1=[
    'Ten obraz je velmi ce{nn|n/nn|cenný – cena + -ný → nn}ý.',
    'Přes potok vedl kame{nn|n/nn|kamenný – kámen + -ný → nn}ý most.',
    'Ra{nn|n/nn|ranní – ráno + -ní → nn}í vlak jel načas.',
    'Na zahradě rostly ra{!n|n/nn|raný = časný; kořen ran- + -é, přípona -n- tu není → n}é brambory.',
    'Tatínek čte de{nn|n/nn|denní – den + -ní → nn}í tisk.',
    'Sklep byl plný vi{nn|n/nn|vinný – víno + -ný → nn}ých sudů.',
    'Policie hledala vi{!n|n/nn|viník – vina + přípona -ík (ne -ný) → n}íka.',
    'Ta socha je velkou ce{nn|n/nn|cennost – od cenný, nn zůstává}ostí.',
    'Cvičím de{nn|n/nn|denně – od denní, nn zůstává}ě.',
    'Zra{!n|n/nn|zraněný – zranit + -ěný, jen jedno n}ěný turista čekal na pomoc.',
    'Cesta byla kame{!n|n/nn|kamenitý – přípona -itý, ne -ný → n}itá a strmá.',
    'Mám spoustu povi{nn|n/nn|povinnost – od povinný, nn zůstává}ostí.',
  ],
  l2title='Poklad na hradě',
  l2='Na starém hradě se podle pověsti skrýval ce{nn|n/nn|cenný – cena + -ný → nn}ý poklad. Brzy ráno, ještě za ra{nn|n/nn|ranní – ráno + -ní → nn}ího šera, se tam vydala skupina odvážných kluků. Byl slu{!n|n/nn|sluneční – slunce + -eční, jen jedno n}ečný den. Nejdřív šli po kame{!n|n/nn|kamenitý – přípona -itý → n}ité cestě, pak vystoupali po kame{nn|n/nn|kamenný – kámen + -ný → nn}ých schodech až do věže. Ve sklepení našli staré vi{nn|n/nn|vinný – víno + -ný → nn}é sudy, ale byly prázdné. Za nimi stála truhla plná ce{nn|n/nn|cennost – od cenný → nn}ostí. Jeden z kluků se přitom lehce zra{!n|n/nn|zranit – jen jedno n}il o rezavý hřebík. Ostatní ho ošetřili a chvíli odpočívali na sti{nn|n/nn|stinný – stín + -ný → nn}ém nádvoří, kde voněly vo{nn|n/nn|vonný – vůně + -ný → nn}é růže. Kastelán kluky pochválil za jejich pozor{!n|n/nn|pozornost – od pozorný (pozor + -ný), jen jedno n}ost. Řekl, že poklad patří záko{nn|n/nn|zákonný – zákon + -ný → nn}ému majiteli, tedy městu, a vystaví ho ve skle{!n|n/nn|skleněný – sklo + -ěný, jen jedno n}ěné vitríně. Za odměnu dostali kluci dvoude{nn|n/nn|dvoudenní – den + -ní → nn}í výlet a od té doby chodí na hrad skoro de{nn|n/nn|denně – od denní → nn}ě.',
  online=[UMIME, UJC], videos=[])

# ---------------------------------------------------------------- PRA-09
T(code='PRA-09', title='Interpunkce', sub='Čárky ve větě a souvětí',
  lead='Čárka odděluje <b>věty v souvětí</b>, <b>výčet</b>, <b>oslovení</b>, <b>přístavek</b> a <b>vloženou větu</b>. Před <b>a</b> čárka většinou není – ale jsou výjimky.',
  vyklad=[
    ('Čárka ano', 'před vedlejší větou: <i>Myslím, že… · Přišel, když… · Kluk, který…, se jmenuje Tom.</i><br>výčet: <i>jablka, hrušky a švestky</i><br>oslovení: <i>Petře, pojď sem.</i><br>přístavek: <i>Karel IV., český král, založil univerzitu.</i><br>před <b>ale, avšak, nebo</b> v poměru odporovacím: <i>malý, ale šikovný</i>', 'blue'),
    ('Před „a“', 'Většinou <b>bez čárky</b>: <i>Šli jsme ven a hráli fotbal.</i><br>Čárka je, když <b>a</b> znamená důsledek: <i>a proto, a tak, a tudíž</i>: <i>Byl unavený, a proto šel spát.</i>', 'red'),
    ('Než, jako', 'Srovnání dvou členů – <b>bez čárky</b>: <i>Je vyšší než já.</i><br>Než uvozuje větu (má sloveso) – <b>čárka</b>: <i>Je vyšší, než jsem čekal.</i>', 'red'),
    ('Pomůcka', 'Najdi slovesa. <mark>Kolik sloves, tolik vět.</mark> Mezi větami bývá čárka, kromě prostého a, i, ani, nebo.', 'yellow'),
  ],
  pomucka='čárka: vedlejší věta, výčet, oslovení, přístavek, ale · a proto → čárka · prosté a → bez čárky · vyšší než já → bez čárky',
  task1='Rozhodni u každého místa: čárka, nebo bez čárky?', task2='Doplň čárky do dopisu. U každého místa rozhodni: čárka, nebo bez čárky?',
  l1=[
    'Myslím{,|,/bez|před spojkou že začíná vedlejší věta → čárka} že zítra bude pršet.',
    'Petře{,|,/bez|oslovení se odděluje čárkou} pojď sem.',
    'Koupili jsme jablka{,|,/bez|výčet → čárka} hrušky{bez|,/bez|v prostém výčtu před a čárka není} a švestky.',
    'Byl unavený{,|,/bez|a proto – důsledek → čárka i před a} a proto šel brzy spát.',
    'Je vyšší{!bez|,/bez|než ve srovnání dvou členů (ne vět) → bez čárky} než já.',
    'Je vyšší{,|,/bez|než uvozuje vedlejší větu (než jsem čekal) → čárka} než jsem čekal.',
    'Karel IV.{,|,/bez|přístavek se odděluje čárkami z obou stran} český král{,|,/bez|konec přístavku → čárka} založil univerzitu.',
    'Kluk{,|,/bez|vložená vedlejší věta který… → čárka} který sedí vedle mě{,|,/bez|konec vložené věty → čárka} se jmenuje Tom.',
    'Šli jsme ven{!bez|,/bez|prosté a mezi větami → bez čárky} a hráli fotbal.',
    'Přišel{,|,/bez|když – vedlejší věta → čárka} když jsme odcházeli.',
    'Byl to malý{,|,/bez|před ale vždy čárka} ale šikovný pes.',
  ],
  l2title='Dopis z tábora',
  l2='Ahoj mami{,|,/bez|oslovení → čárka} na táboře je to skvělé. Každý den se koupeme{,|,/bez|výčet → čárka} hrajeme hry{bez|,/bez|prosté a ve výčtu → bez čárky} a chodíme na výlety. Včera jsme byli na hradě{,|,/bez|vedlejší věta který… → čárka} který stojí na vysoké skále. Vedoucí Honza{,|,/bez|přístavek → čárka} náš nejoblíbenější instruktor{,|,/bez|konec přístavku → čárka} nám vyprávěl pověst o bílé paní. Nevěděl jsem{,|,/bez|vedlejší věta jestli… → čárka} jestli je pravdivá. Večer začalo pršet{,|,/bez|a proto – důsledek → čárka} a proto jsme zůstali ve stanu. Je tu i Petr{,|,/bez|vedlejší věta kterého… → čárka} kterého znáš ze školy. Je o hlavu vyšší{!bez|,/bez|než já – srovnání členů, ne vět → bez čárky} než já{!bez|,/bez|prosté a spojuje dva přísudky → bez čárky} a běhá rychleji{,|,/bez|než bych čekal – vedlejší věta → čárka} než bych čekal. Jídlo je dobré{,|,/bez|před ale vždy čárka} ale porce jsou malé. Těším se{,|,/bez|vedlejší věta až… → čárka} až se vrátím domů. Pozdravuj tátu{bez|,/bez|prosté a → bez čárky} a babičku. Tvůj Kuba',
  online=[(CT + 'CT_edu_PL_zarijove_psani_carek.docx', 'ČT edu: Psaní čárek (pracovní list)', 'Stáhne se jako dokument Word'), UMIME, UJC], videos=[])

# ---------------------------------------------------------------- PRA-10
T(code='PRA-10', title='Oprava textu', sub='Korekturní úlohy jako v testu',
  lead='V testu CERMAT často dostaneš text s chybami a máš je najít. Čti <b>pomalu, slovo po slově</b>, a u každého podezřelého místa si v duchu řekni pravidlo.',
  vyklad=[
    ('Postup', '1. Přečti text celý, ať víš, o čem je.<br>2. Čti znovu a hledej: <b>i/y</b> (vyjmenovaná slova, koncovky, shoda), <b>velká písmena</b>, <b>čárky</b>, <b>mě/mně, n/nn, s/z</b>.<br>3. U každé opravy si řekni pravidlo. Když ho neumíš říct, možná to chyba není.', 'blue'),
    ('Kde se chyby schovávají', 'shoda podmětu s přísudkem, hlavně když je podmět daleko nebo za slovesem · přivlastňovací přídavná jména (otcovy × otcovi) · ji × jí · chybějící čárka před že, který, když', 'red'),
    ('Pomůcka', 'Opravené slovo napiš celé. Ve skutečném testu se počítá jen to, co je v záznamovém archu.', 'yellow'),
  ],
  pomucka='Shoda · koncovky · vyjmenovaná slova · velká písmena · čárky · ji × jí',
  task1='V textu je 6 chyb. Klikni na chybná slova a pak dej Zkontrolovat.', task2='V textu je 7 chyb. Klikni na chybná slova a pak dej Zkontrolovat.',
  task1pdf='V textu je 6 chyb. Chybná slova podtrhni a oprav nad nimi.', task2pdf='V textu je 7 chyb. Chybná slova podtrhni a oprav nad nimi.',
  korektura=True,
  l1text='[[Minulí>Minulý|minulý týden – 1. pád j. č., rod mužský (ten mladý) → ý]] týden jsme jeli s [[kamarádi>kamarády|s kamarády – 7. pád mn. č. (s pány) → y]] na hory. Děti si celý den [[hráli>hrály|děti – v mn. č. rod ženský → y]] na sněhu. K večeři jsme měli chleba se [[sírem>sýrem|sýr – vyjmenované slovo po S]]. Rodiče si večer dlouho [[povídaly>povídali|rodiče – rod mužský životný → i]] u krbu. Druhý den jsme vystoupali až na [[sněžku>Sněžku|Sněžka – jméno hory → velké písmeno]].',
  l2title='Elektřina',
  l2text='Na konci 19. století se ve velkých městech objevilo elektrické osvětlení. Nové lampy [[osvětlovali>osvětlovaly|lampy – rod ženský → y]] ulice mnohem lépe než plynové lucerny. Brzy se [[objevili>objevily|podmět elektrárny stojí za slovesem – rod ženský → y]] i první elektrárny. Lidé obdivovali [[Edisonovi>Edisonovy|Edisonovy vynálezy – přivlastňovací přídavné jméno, rod mužský neživotný → y]] vynálezy, například žárovku a fonograf. Návštěvníci výstav [[obdivovaly>obdivovali|návštěvníci – rod mužský životný → i]] svítící fontány a elektrické tramvaje. Mnozí se ale báli [[že>, že|před spojkou že začíná vedlejší věta – chybí čárka]] elektřina je nebezpečná. Jedna paní napsala do novin, že elektřinu nechce, protože [[jí>ji|ji = 4. pád (nevidí koho, co?)]] nevidí. Dnes je elektřina naším [[stálím>stálým|stálým pomocníkem – 7. pád j. č. (s mladým) → ý]] pomocníkem.',
  online=[(CT + 'CT_edu_PL_zarijove_hledani_chyb.docx', 'ČT edu: Hledání chyb (pracovní list)', 'Stáhne se jako dokument Word'), UMIME, UJC], videos=[])

for t in TOPICS:
    if t['code'] == 'PRA-01':
        t['online'] = t['online'] + [UJC]

# ================= rozšíření na min. 20 položek v každé úrovni =================
ADD_L1 = {
'PRA-01': [
 'Na poli se pásl b{ý|í/ý|býk – vyjmenované slovo po B}k.',
 'Ve škole jsme se učili o netop{ý|í/ý|netopýr – vyjmenované slovo po P}rech.',
 'Na podzim bývá s{y|i/y|sychravý – vyjmenované slovo po S}chravé počasí.',
 'V zimě jezdíme na l{y|i/y|lyže – vyjmenované slovo po L}žích.',
 'Na stromě zpívala s{ý|í/ý|sýkora – vyjmenované slovo po S}korka.',
 'Vítěz se nemá p{y|i/y|pyšný – příbuzné s pýcha}šně vychloubat.',
 'Dědeček má l{y|i/y|lysý – vyjmenované slovo po L}sou hlavu.',
 'Babička umí ml{!í|í/ý|mlít – nepatří mezi vyjmenovaná ani příbuzná slova, i když mlýn má ý}t kávu ručně.',
 'Z okna jsme v{!i|i/y|viděli – kořen vid-, nejde o předponu vy-}děli hory.',
],
'PRA-02': [
 'Učitel pochválil žák{!y|i/y|žáky – 4. pád mn. č. (pochválil ty pány)}.',
 'Na stromech dozrály švestk{y|i/y|švestky – vzor žena (ty ženy)}.',
 'Soused{!i|i/y|sousedi – 1. pád mn. č. životné (ti páni)} nám pomohli s nábytkem.',
 'Na nebi se honily mrak{y|i/y|mraky – vzor hrad (ty hrady)}.',
 'Na poli jezdily traktor{y|i/y|traktory – vzor hrad (ty hrady)}.',
 'Babička peče koláče s ořech{y|i/y|s ořechy – 7. pád mn. č., vzor hrad (s hrady)}.',
 'Hasiči hasili požár s dobrovolník{y|i/y|s dobrovolníky – 7. pád mn. č. (s pány)}.',
 'Na zahradě kvetou tulipán{y|i/y|tulipány – vzor hrad (ty hrady)}.',
 'Napsal jsem dopis přítel{!i|i/y|příteli – slova na -tel jdou podle vzoru muž (komu? muži)}.',
],
'PRA-03': [
 'Chytr{ý|í/ý|chytrý – 1. pád j. č., rod mužský (ten mladý)} pes našel cestu domů.',
 'Piln{í|í/ý|pilní – 1. pád mn. č., rod mužský životný (ti mladí)} žáci dostali jedničku.',
 'Ciz{í|í/ý|cizí – měkké přídavné jméno (jarní), vždy í} lidé se nás ptali na cestu.',
 'Sestřin{y|i/y|sestřiny boty – rod ženský → y} boty stály u dveří.',
 'Bratrov{!i|i/y|bratrovi kamarádi – 1. pád mn. č. rodu mužského životného → i} kamarádi přišli na oslavu.',
 'Šli jsme na procházku s mal{ými|ími/ými|malými – 7. pád mn. č. (s mladými)} dětmi.',
 'Hrál jsem si s Petrov{ým|ím/ým|Petrovým – 7. pád j. č. (s otcovým)} psem.',
 'Babiččin{y|i/y|babiččiny knedlíky – rod mužský neživotný → y} knedlíky jsou nejlepší.',
 'Rozzloben{í|í/ý|rozzlobení – 1. pád mn. č., rod mužský životný (ti mladí)} fanoušci pískali.',
],
'PRA-04': [
 'Ptáci odletěl{i|i/y|ptáci – rod mužský životný → i} na jih.',
 'Husy odletěl{y|i/y|husy – rod ženský → y} na jih.',
 'Okna se rozbil{a|a/i/y|okna – rod střední → a}.',
 'Učitelé pochválil{i|i/y|učitelé – rod mužský životný → i} celou třídu.',
 'Listy na podzim opadal{y|i/y|listy – rod mužský neživotný → y}.',
 'Kočky a psi spolu vycházel{!i|i/y|kočky + psi – v podmětu je rod mužský životný → i} dobře.',
 'V lese rostl{!y|i/y|podmět houby stojí za slovesem – rod ženský → y} houby.',
 'Kluci přišli domů pozdě. Rodiče se na ně zlobil{i|i/y|rodiče – rod mužský životný → i}.',
 'Města a vesnice ožil{y|i/y|města (stř.) + vesnice (ž.) → y}.',
],
'PRA-05': [
 'Voda {s|s/z/vz|smýt – pryč z povrchu → s-}myla všechnu špínu.',
 'Máslo na slunci {z|s/z/vz|změknout – změna stavu → z-}měklo.',
 'Orel se {vz|s/z/vz|vznést se – vzhůru → vz-}nesl nad údolí.',
 'Na podzim {s|s/z/vz|sklidit – dát dohromady → s-}klidíme úrodu.',
 'Kluk strachy {z|s/z/vz|zblednout – změna stavu → z-}bledl.',
 'Celá rodina se {s|s/z/vz|sjet se – dohromady → s-}jela na oslavu.',
 'Přišel jsem domů {z|s/z|z tréninku – odkud? z + 2. pád} tréninku.',
 'Kočka {s|s/z/vz|shodit – shora dolů → s-}hodila ze stolu hrnek.',
],
'PRA-06': [
 'Psi b{ě|ě/je|běhat – v kořeni j není → bě}hali po louce.',
 'Zítra si ob{je|ě/je|objednat – předpona ob- + jednat → bje}dnáme pizzu.',
 'Žák v{ě|ě/je|vědět – v kořeni j není → vě}děl všechno.',
 'Na obloze svítil {mě|mě/mně|měsíc – v kořeni není n → mě}síc.',
 'Dědeček si vzpo{mně|mě/mně|vzpomněl – od vzpomenout, v kořeni je n → mně}l na mládí.',
 'Půjč {!mně|mě/mně|komu? mně – 3. pád zájmena já} prosím tužku.',
 'Nikam bez {!mě|mě/mně|bez koho? bez mě – 2. pád zájmena já} nechoď.',
 'Sbor měl krásný zp{ě|ě/je|zpěv – vždy pě}v.',
],
'PRA-07': [
 'V {p|P/p|pondělí – dny v týdnu → malé}ondělí píšeme test.',
 'Náš pes {A|A/a|Alík – jméno zvířete → velké}lík rád běhá.',
 'Řeka {L|L/l|Labe – jméno řeky → velké}abe teče do Německa.',
 'O {!v|V/v|velikonoční – přídavné jméno od svátku → malé}elikonočních prázdninách jsme jeli k babičce.',
 'Babička peče {!č|Č/č|český – přídavné jméno → malé}eské buchty.',
],
'PRA-08': [
 'Na stole stála vo{nn|n/nn|vonný – vůně + -ný → nn}á svíčka.',
 'Polévka byla moc sla{!n|n/nn|slaný – od sůl, kořen bez n → n}á.',
 'Seděli jsme ve sti{nn|n/nn|stinný – stín + -ný → nn}é zahradě.',
 'Na rohu stála telefo{nn|n/nn|telefonní – telefon + -ní → nn}í budka.',
 'Je to záko{nn|n/nn|zákonný – zákon + -ný → nn}ý předpis.',
 'Kluk byl ve škole velmi pozor{!n|n/nn|pozorný – pozor + -ný, kořen bez n → n}ý.',
 'Vypili jsme skle{!n|n/nn|sklenice – jen jedno n}ici vody.',
 'Byl to jedi{!n|n/nn|jediný – jen jedno n}ý svědek.',
],
'PRA-09': [
 'Nevím{,|,/bez|vedlejší věta kdy… → čárka} kdy přijde.',
 'Mám rád jablka{bez|,/bez|prosté nebo → bez čárky} nebo hrušky.',
 'Pavle{,|,/bez|oslovení → čárka} podej mi sešit.',
 'Zavolej mi{,|,/bez|až – vedlejší věta → čárka} až dorazíš.',
 'Pršelo{,|,/bez|a tak – důsledek → čárka} a tak jsme zůstali doma.',
 'Praha{,|,/bez|přístavek → čárka} hlavní město Česka{,|,/bez|konec přístavku → čárka} leží na Vltavě.',
],
}
ADD_L2 = {
'PRA-02': ' Dnes katedrálu obdivují turisté z celého světa. Fotografují sochy, barevné obraz{y|i/y|obrazy – vzor hrad (ty hrady)} i vitráže. Průvodci mluví s turist{y|i/y|s turisty – 7. pád mn. č. (s pány)} v mnoha jazycích. Na střeše hnízdí čáp{!i|i/y|čápi – 1. pád mn. č. životné (ti páni)} a na schodech si dávají sraz kamarád{!i|i/y|kamarádi – 1. pád mn. č. životné (ti páni)} ze školy.',
'PRA-03': ' Doma jsme fotky ukázali rodičům. Maminčin{y|i/y|maminčiny oči – rod ženský → y} oči se rozzářily. Tatínkov{!i|i/y|tatínkovi kamarádi – 1. pád mn. č. rodu mužského životného → i} kamarádi, kteří zrovna přišli na návštěvu, si fotky taky prohlíželi. Všichni byli nadšen{!í|í/ý|nadšení – přídavné jméno v přísudku, podmět všichni (rod mužský životný) → í}. Příští rok chceme jet na další hrad s naším třídn{ím|ím/ým|třídním – měkké přídavné jméno (jarní), vždy í} učitelem a se svými nejlepš{ími|ími/ými|nejlepšími – měkké přídavné jméno (jarní), vždy í} kamarády.',
'PRA-04': ' Králové a královny pak posílal{!i|i/y|králové + královny – v podmětu je rod mužský životný → i} na moře další lodě. Nové kolonie rychle rostl{y|i/y|kolonie – rod ženský → y}.',
'PRA-05': ' Večer jsme si v chatě {!z|s/z/vz|zhlédnout fotky = podívat se na ně → z-}hlédli fotky z celého dne. Kamarádka {z|s/z/vz|zčervenat – změna stavu → z-}červenala, když uviděla, jak legračně na jedné vypadá. Pak jsme {s|s/z/vz|sníst – úplně spotřebovat → s-}nědli zbytek buchet. Ráno jsme byli {vz|s/z/vz|vzhůru – nahoru → vz-}hůru už v šest.',
'PRA-06': ' Doma jsem o výletě vyprávěl. Sestra {!mně|mě/mně|komu? mně – 3. pád zájmena já} záviděla, že jsem viděl mamuta. Tatínek se {!mě|mě/mně|koho? mě – 2. pád zájmena já} ptal na podrobnosti. Večer jsem si v knihovně našel knihu o pravěkém sv{ě|ě/je|svět – v kořeni j není → vě}tě. Druhý den jsem o ní u ob{ě|ě/je|oběd – v kořeni j není → bě}da vyprávěl dál. V noci se mi zdálo, že jsem ob{je|ě/je|objevit – předpona ob- + jevit → bje}vil vlastní mamutí kostru.',
'PRA-07': ' Domů jsme se vraceli vlakem přes {K|K/k|Kolín – jméno města → velké}olín. Ve vlaku jsme si četli {S|S/s|Staré pověsti české – název díla, první slovo velké}taré {p|P/p|pověsti – další slovo názvu díla → malé}ověsti {!č|Č/č|české – další slovo názvu díla → malé}eské.',
'PRA-08': ' O jejich dobrodružství napsaly i ra{nn|n/nn|ranní – ráno + -ní → nn}í noviny. Článek začínal větou: Odvážní kluci našli jedi{!n|n/nn|jedinečný – jen jedno n}ečný poklad. Starosta jim předal ce{nn|n/nn|cenný – cena + -ný → nn}é ceny a fotograf je vyfotil v kame{nn|n/nn|kamenný – kámen + -ný → nn}é bráně. Kluci teď plní své školní povi{nn|n/nn|povinnost – od povinný → nn}osti s ještě větší chutí.',
}
for t in TOPICS:
    c=t['code']
    if c in ADD_L1: t['l1']=t['l1']+ADD_L1[c]
    if c in ADD_L2: t['l2']=t['l2']+ADD_L2[c]
    if c=='PRA-09':
        t['l2']=t['l2'].replace(' Pozdravuj tátu',' Zítra jdeme na noční hru{,|,/bez|vedlejší věta na kterou… → čárka} na kterou se všichni těšíme. Vedoucí říkali{,|,/bez|že – vedlejší věta → čárka} že máme vzít baterku{,|,/bez|výčet → čárka} teplou mikinu{bez|,/bez|prosté a → bez čárky} a pevné boty. Mami{,|,/bez|oslovení → čárka} nezapomeň mi napsat. Pozdravuj tátu')
    if c=='PRA-10':
        t['task1']='Každá věta má jednu chybu. Klikni na chybné slovo a pak dej Zkontrolovat.'
        t['task1pdf']='Každá věta má jednu chybu. Chybné slovo podtrhni a oprav nad ním.'
        t['task2']='Ve třech textech je dohromady 20 chyb. Klikni na chybná slova a pak dej Zkontrolovat.'
        t['task2pdf']='Ve třech textech je dohromady 20 chyb. Chybná slova podtrhni a oprav nad nimi.'
        t['l1sent']=[
 'Psi celou noc [[štěkaly>štěkali|psi – rod mužský životný → i]].',
 'Na louce se pásla [[kobila>kobyla|kobyla – vyjmenované slovo po B]].',
 'Bydlíme v [[brně>Brně|Brno – jméno města → velké písmeno]].',
 'Myslím [[že>, že|před že začíná vedlejší věta – chybí čárka]] máš pravdu.',
 'Dej to [[mě>mně|komu? mně – 3. pád zájmena já]].',
 'Přes řeku vedl [[kamený>kamenný|kamenný – kámen + -ný → nn]] most.',
 'Děti si [[hráli>hrály|děti – v mn. č. rod ženský → y]] na zahradě.',
 'Ptáci [[vzlétly>vzlétli|ptáci – rod mužský životný → i]] ze stromu.',
 'Na stole ležely [[otcovi>otcovy|otcovy knihy – rod ženský → y]] knihy.',
 'Mléko na slunci [[skyslo>zkyslo|zkysnout – změna stavu → z-]].',
 'K [[objedu>obědu|oběd – v kořeni není j → bě]] byla polévka.',
 'Na zahradě štěkali [[psy>psi|psi – 1. pád mn. č. (ti páni) → i]].',
 'O [[vánocích>Vánocích|Vánoce – svátek → velké písmeno]] sněžilo.',
 'Šli jsme do kina s [[kamarádi>kamarády|s kamarády – 7. pád mn. č. (s pány) → y]].',
 'Na [[mítině>mýtině|mýtina – příbuzné s mýtit]] stála srnka.',
 '[[Mladý>Mladí|mladí hasiči – 1. pád mn. č., rod mužský životný → í]] hasiči pomohli při povodni.',
 'Sestra [[zapoměla>zapomněla|zapomenout → zapomněla, v kořeni je n → mně]] klíče.',
 'Byl to malý [[ale>, ale|před ale vždy čárka]] šikovný pes.',
 'Ženy a muži spolu [[tančily>tančili|v podmětu je rod mužský životný → i]].',
 'Chytili jsme [[raní>ranní|ranní – ráno + -ní → nn]] autobus.',
        ]
        t['l2parts']=[('Elektřina', t['l2text']),
 ('Školní výlet','V úterý jsme s třídou jeli na výlet do [[kutné hory>Kutné Hory|Kutná Hora – jméno města: obě slova velká]]. Autobusy [[odjížděli>odjížděly|autobusy – rod mužský neživotný → y]] přesně v sedm. Cestou jsem se [[spolužáci>spolužáky|se spolužáky – 7. pád mn. č. (s pány) → y]] hrál karty. V muzeu nám průvodce ukázal [[královi>královy|královy mince – rod ženský → y]] mince. Ve štole byla tma a holky se trochu [[báli>bály|holky – rod ženský → y]]. Průvodce nám řekl [[že>, že|před že začíná vedlejší věta – chybí čárka]] horníci tu pracovali celé dny. Na zpáteční cestě jsme v autobuse [[shlédli>zhlédli|zhlédnout film = podívat se na něj → z-]] film.'),
 ('Večer na táboře','Večer jsme seděli u ohně. Kluci [[nosily>nosili|kluci – rod mužský životný → i]] dřevo a holky [[chystali>chystaly|holky – rod ženský → y]] buřty. Nad ohněm létali [[netopíři>netopýři|netopýr – vyjmenované slovo po P]]. Kamarádka se [[mně>mě|zeptat se koho? mě – 2. pád zájmena já]] zeptala, jestli se bojím tmy. U stanu kvetly [[voné>vonné|vonný – vůně + -ný → nn]] květiny. Kdo prohraje ranní soutěž [[musí>, musí|konec vedlejší věty kdo prohraje… → čárka]] umýt nádobí.'),
        ]

# ================= přepis PRA-02 a PRA-03: doplňuje se jen po obojetných souhláskách =================
OVR = {
'PRA-02': dict(
 l1=[
  'Na zahradě štěkali ps{!i|i/y|psi – 1. pád mn. č. rodu mužského životného (ti páni → ti psi)}.',
  'Venku jsme potkali ps{!y|i/y|psy – 4. pád mn. č. (potkali ty pány → ty psy)}.',
  'Na střeše vrkali holub{i|i/y|holubi – 1. pád mn. č. (ti páni → ti holubi)}.',
  'Děti v parku krmily holub{!y|i/y|holuby – 4. pád mn. č. (krmily ty pány → ty holuby)}.',
  'Nad loukou kroužili sokol{i|i/y|sokoli – 1. pád mn. č. (ti páni → ti sokoli)}.',
  'Myslivec dalekohledem pozoroval sokol{!y|i/y|sokoly – 4. pád mn. č. (pozoroval ty pány)}.',
  'Na pastvině se pásli osl{i|i/y|osli – 1. pád mn. č. (ti páni → ti osli)}.',
  'Hospodář šel na trh se svými osl{!y|i/y|osly – 7. pád mn. č. (s pány → s osly)}.',
  'V savaně lovili lv{i|i/y|lvi – 1. pád mn. č. (ti páni → ti lvi)}.',
  'V zoo jsme fotili lv{!y|i/y|lvy – 4. pád mn. č. (fotili ty pány → ty lvy)}.',
  'Na zahradě zpívali kos{i|i/y|kosi – 1. pád mn. č. (ti páni → ti kosi)}.',
  'V lese rostly mohutné dub{y|i/y|duby – rod mužský neživotný, vzor hrad (ty hrady)}.',
  'Malíř namaloval krásné obraz{y|i/y|obrazy – vzor hrad (ty hrady)}.',
  'Na dvoře stály staré dřevěné voz{y|i/y|vozy – vzor hrad (ty hrady)}.',
  'Na trhu se prodávaly čerstvé ryb{y|i/y|ryby – vzor žena (ty ženy)}.',
  'Děti poděkovaly učitel{!i|i/y|učiteli – slova na -tel jdou podle vzoru muž (komu? muži → učiteli)}.',
  'Napsal jsem dlouhý dopis přítel{!i|i/y|příteli – vzor muž (komu? muži → příteli)}.',
  'Posel spěchal se zprávou ke král{i|i/y|králi – vzor muž (ke muži → ke králi)}.',
  'Do polévky chybělo trochu sol{!i|i/y|soli – sůl jde podle vzoru kost (bez kosti → bez soli)}.',
  'Vyprávěl to jednoduchými slov{!y|i/y|slovy – 7. pád mn. č. vzoru město (s městy → se slovy)}.',
 ],
 l2='Ve středověku trvala stavba katedrály často desítky let. Nejdřív dřevorubci pokáceli v lese mohutné dub{y|i/y|duby – vzor hrad (ty hrady)}. Těžké kmeny táhli na stavbu osl{!i|i/y|osli – 1. pád mn. č. životné (ti páni → ti osli)} a koně. Tesaři z nich vyráběli trám{y|i/y|trámy – vzor hrad (ty hrady)} a dřevěné jeřáb{y|i/y|jeřáby – vzor hrad (ty hrady)}. Kameníci tesali vysoké sloup{y|i/y|sloupy – vzor hrad (ty hrady)} a kováři kovali hřeb{y|i/y|hřeby – vzor hrad (ty hrady)}. Kameny se dovážely těžkými voz{y|i/y|vozy – 7. pád mn. č. vzoru hrad (s hrady)}. Mistr stavitel často dával rady svému přítel{!i|i/y|příteli – slova na -tel jdou podle vzoru muž (komu? muži)}. Nad lešením kroužili holub{i|i/y|holubi – 1. pád mn. č. (ti páni)} a čáp{i|i/y|čápi – 1. pád mn. č. (ti páni)}. Dělníci o polední přestávce krmili holub{!y|i/y|holuby – 4. pád mn. č. (krmili ty pány)} drobky chleba. Na průčelí sochaři vytesali kamenné lv{!y|i/y|lvy – 4. pád mn. č. (vytesali ty pány → ty lvy)} a sov{y|i/y|sovy – vzor žena (ty ženy)}. Okna zdobily barevné obraz{y|i/y|obrazy – vzor hrad (ty hrady)} ze svatých příběhů. Když byla stavba hotová, stavitel se poklonil král{i|i/y|králi – vzor muž, 3. pád (komu? muži)}. Biskup pak katedrálu požehnal slavnostními slov{!y|i/y|slovy – 7. pád mn. č. vzoru město (s městy)}. Na tržišti před ní se ten den prodávaly ryb{y|i/y|ryby – vzor žena (ty ženy)} a koláče. Dnes kolem katedrály rostou vysoké strom{y|i/y|stromy – vzor hrad (ty hrady)}, ve věžích hnízdí kos{i|i/y|kosi – 1. pád mn. č. (ti páni)} a na náměstí si hrají ps{!i|i/y|psi – 1. pád mn. č. (ti páni)}.',
),
'PRA-03': dict(
 l1=[
  'Na hřišti hráli mal{í|í/ý|malí – 1. pád mn. č. rodu mužského životného (ti mladí)} kluci.',
  'Mal{ý|í/ý|malý – 1. pád j. č. rodu mužského (ten mladý)} kluk se rozplakal.',
  'Ti hloup{í|í/ý|hloupí – 1. pád mn. č. rodu mužského životného} lupiči se nechali chytit.',
  'Hloup{ý|í/ý|hloupý – 1. pád j. č. rodu mužského} vtip nikoho nepobavil.',
  'Slab{í|í/ý|slabí – 1. pád mn. č. rodu mužského životného} hráči vypadli v prvním kole.',
  'Vesel{í|í/ý|veselí – 1. pád mn. č. rodu mužského životného} kamarádi zpívali u ohně.',
  'Bos{í|í/ý|bosí – 1. pád mn. č. rodu mužského životného} kluci běhali po trávě.',
  'Zl{í|í/ý|zlí – 1. pád mn. č. rodu mužského životného} draci v pohádce prohráli.',
  'Sousedův pes byl zl{ý|í/ý|zlý – rod mužský, jednotné číslo (ten mladý)}.',
  'Po bitvě zůstali všichni vojáci živ{!í|í/ý|živí – přídavné jméno v přísudku se shoduje s podmětem vojáci (rod mužský životný) → í}.',
  'K domu přiběhl ciz{!í|í/ý|cizí – měkké přídavné jméno (jarní) má vždy í, i v jednotném čísle} pes.',
  'Mluvili jsme s nov{ými|ími/ými|novými – 7. pád mn. č. (s mladými)} spolužáky.',
  'Šli jsme na procházku s mal{ými|ími/ými|malými – 7. pád mn. č. (s mladými)} dětmi.',
  'Otcov{!i|i/y|otcovi bratři – 1. pád mn. č. rodu mužského životného → i} bratři přijeli na návštěvu.',
  'Na stole ležely otcov{!y|i/y|otcovy knihy – rod ženský → y} knihy.',
  'Dal jsem dárek otcov{!i|i/y|otcovi – podstatné jméno ve 3. pádě (komu? otcovi), ne přídavné jméno}.',
  'Petrov{i|i/y|Petrovi spolužáci – 1. pád mn. č. rodu mužského životného → i} spolužáci přišli na oslavu.',
  'Petrov{y|i/y|Petrovy boty – rod ženský → y} boty stály u dveří.',
  'Hrál jsem si s Petrov{ým|ím/ým|Petrovým – 7. pád j. č. (s otcovým)} psem.',
  'Dědečkov{y|i/y|dědečkovy hodinky – rod ženský → y} hodinky se zastavily.',
  'Sousedov{!y|i/y|sousedovy slepice – rod ženský → y} slepice utekly na silnici.',
 ],
 l2='V sobotu jsme jeli na starý hrad. U brány nás vítali vesel{í|í/ý|veselí – 1. pád mn. č. rodu mužského životného (ti mladí)} průvodci v dobov{ých|ích/ých|dobových – 6. pád mn. č. (v mladých)} kostýmech. Mal{í|í/ý|malí – 1. pád mn. č. rodu mužského životného} kluci hned obdivovali meče. Průvodce nám ukázal pánov{y|i/y|pánovy komnaty – rod ženský → y} komnaty a vyprávěl, že pánov{!i|i/y|pánovi synové – 1. pád mn. č. rodu mužského životného → i} synové se tu učili šermovat. Ve zbrojnici visely rytířov{y|i/y|rytířovy zbraně – rod ženský → y} zbraně a v knihovně ležely králov{y|i/y|královy listiny – rod ženský → y} listiny. Na hradbách kdysi stávali hrub{í|í/ý|hrubí – 1. pád mn. č. rodu mužského životného} vojáci se sekerami. Prý byli velmi zl{!í|í/ý|zlí – přídavné jméno v přísudku se shoduje s podmětem vojáci → í}, ale svého pána bránili věrně. Ve sklepení nás vyděsil ciz{!í|í/ý|cizí – měkké přídavné jméno, vždy í} hlas. Za vším ale byly jen průvodcov{!y|i/y|průvodcovy vtipy – rod mužský neživotný → y} vtipy. Na nádvoří stál hrub{ý|í/ý|hrubý – 1. pád j. č. rodu mužského} dřevěný stůl a pod ním spali kastelánov{!i|i/y|kastelánovi psi – 1. pád mn. č. rodu mužského životného → i} psi. Kluci si chtěli kastelánov{!y|i/y|kastelánovy psy – 4. pád mn. č. (vidím ty pány) → y; i je jen v 1. pádě} psy pohladit, ale nesměli. Na konci prohlídky jsme poděkovali kastelánov{!i|i/y|kastelánovi – podstatné jméno ve 3. pádě (komu?)}. Domů jsme se vraceli s nov{ými|ími/ými|novými – 7. pád mn. č. (s mladými)} zážitky a s cel{ými|ími/ými|celými – 7. pád mn. č. (s mladými)} batohy suvenýrů. Řidič autobusu byl vesel{ý|í/ý|veselý – 1. pád j. č. rodu mužského} a celou cestu zpíval. Doma jsme fotky ukázali tatínkov{!i|i/y|tatínkovi – podstatné jméno ve 3. pádě (komu?)}. Tatínkov{y|i/y|tatínkovy oči – oči jsou v množném čísle rodu ženského (ty oči) → y} oči se rozzářily, když uviděl brnění.',
),
}
for t in TOPICS:
    if t['code'] in OVR: t.update(OVR[t['code']])
    if t['code']=='PRA-02':
        t['vyklad'][3]=('Jak na to krok za krokem','1. Urči rod (ten/ta/to). 2. Přiřaď vzor. 3. Urči pád a číslo. 4. Dosaď tvar vzoru: <i>(s) holub-? → (s) pány → s holuby</i>.','yellow')
        t['pomucka']='ti páni → i (1. pád mn. č. životných) · ty pány, s pány → y · ty hrady, ty ženy → y · muž, učitel, král → i · sůl → soli (kost)'
    if t['code']=='PRA-03':
        t['pomucka']='malý muž · malí muži · malé ženy · s malými · cizí (vždy í) · otcovi bratři × otcovy knihy × otcovy syny (4. pád)'
        t['vyklad'][2]=('Přivlastňovací – otcův, matčin','Jen 1. pád mn. č. rodu mužského životného má <b>i</b>: <i>otcovi bratři, kastelánovi psi</i>.<br>Všechno ostatní má <b>y</b>: <i>otcovy knihy, otcovy hrady</i> – i 4. pád životných: <i>vidím otcovy syny</i>.','red')
    if t['code']=='PRA-10':
        t['l1sent']=[s.replace('Šli jsme do kina s [[kamarádi>kamarády|s kamarády – 7. pád mn. č. (s pány) → y]].','V parku jsme krmili [[holubi>holuby|holuby – 4. pád mn. č. (krmili ty pány) → y]].')
                       .replace('[[Mladý>Mladí|mladí hasiči – 1. pád mn. č., rod mužský životný → í]] hasiči pomohli při povodni.','[[Bosý>Bosí|bosí kluci – 1. pád mn. č., rod mužský životný → í]] kluci běhali po trávě.') for s in t['l1sent']]
        t['l1text']=t['l1text'].replace('s [[kamarádi>kamarády|s kamarády – 7. pád mn. č. (s pány) → y]]','se [[psi>psy|se psy – 7. pád mn. č. (s pány) → y]]')
        t['l2parts'][1]=(t['l2parts'][1][0],t['l2parts'][1][1].replace('Cestou jsem se [[spolužáci>spolužáky|se spolužáky – 7. pád mn. č. (s pány) → y]] hrál karty.','Cestou jsme z okna viděli [[čápi>čápy|čápy – 4. pád mn. č. (viděli ty pány) → y]] na loukách.'))
