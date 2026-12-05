# PRA-05 Předpony s-, z-, vz- a předložky s, z
def p(a, r, ch=False):  # předpona
    o = 'S/Z/Vz' if a[0].isupper() else 's/z/vz'
    return '{%s%s|%s|%s}' % ('!' if ch else '', a, o, r)
def q(a, r, ch=False):  # předložka
    o = 'S/Z' if a in ('S', 'Z') else 's/z'
    return '{%s%s|%s|%s}' % ('!' if ch else '', a, o, r)
DOL = 'pohyb shora dolů → s-'
DOH = 'spojení dohromady → s-'
POV = 'odstranění z povrchu → s-'
ZM = 'změna stavu → z-'
DOK = 'dokončení děje → z-'
VZ = 'pohyb vzhůru → vz-'
S7 = 'předložka s + 7. pád (s kým? s čím?)'
Z2 = 'předložka z + 2. pád (odkud? z čeho?)'
B = [
('Předpona s- (shora dolů)', [
 'Kočka opatrně ' + p('s', 'slézt – ' + DOL) + 'lezla ze stromu.',
 'Lyžaři ' + p('s', 'sjet – ' + DOL) + 'jeli z kopce.',
 'Turisté ' + p('s', 'sestoupit – ' + DOL) + 'estoupili do údolí.',
 'Vítr ' + p('s', 'shodit – ' + DOL) + 'hodil květináč z balkonu.',
 'Kapka deště ' + p('s', 'sklouznout – ' + DOL) + 'klouzla po okně.',
 'Z rozhledny jsme ' + p('s', 'shlédnout = podívat se shora dolů → s-. Zhlédnout = podívat se na film.', True) + 'hlédli do údolí.',
 'Dělníci ' + p('s', 'shrnout – dolů ze střechy → s-') + 'hrnuli sníh ze střechy.',
 'Kluk ' + p('s', 'seskočit – ' + DOL) + 'eskočil z lavičky.',
 'Lavina ' + p('s', 'smést – ' + DOL) + 'metla chatu do údolí.',
 'Ptáci najednou ' + p('vz', 'vzlétnout – ' + VZ) + 'létli ze střechy.']),
('Předpona s- (dohromady, z povrchu)', [
 'Ráno jsme ' + p('s', 'sbalit – ' + DOH) + 'balili batohy.',
 'Žáci se ' + p('s', 'shromáždit se – ' + DOH) + 'hromáždili v tělocvičně.',
 'Babička ' + p('s', 'sešít – ' + DOH) + 'ešila roztrhané kalhoty.',
 'Na sraz se ' + p('s', 'sjet se – ' + DOH) + 'jeli bývalí spolužáci.',
 'Kamarád ' + p('s', 'slepit – ' + DOH) + 'lepil rozbitý hrnek.',
 'Po malování jsme ' + p('s', 'smýt – ' + POV) + 'myli barvu z rukou.',
 'Kluk ' + p('s', 'sloupnout – ' + POV) + 'loupl z pomeranče slupku.',
 'Ředitel ' + p('s', 'svolat – ' + DOH) + 'volal všechny žáky do auly.',
 'Dědeček ' + p('s', 'sfouknout – ' + POV) + 'foukl prach z knihy.',
 'Les se na podzim ' + p('z', 'zbarvit se – ' + ZM, True) + 'barvil do žluta.']),
('Předpona z- (změna stavu)', [
 'Při té zprávě celý ' + p('z', 'zčervenat – ' + ZM) + 'červenal.',
 'Mléko na slunci ' + p('z', 'zkysnout – ' + ZM) + 'kyslo.',
 'Ve třídě to náhle ' + p('z', 'ztichnout – ' + ZM) + 'tichlo.',
 'Polévka už úplně ' + p('z', 'zchladnout – ' + ZM) + 'chladla.',
 'Brambory letos ' + p('z', 'zdražit – ' + ZM) + 'dražily.',
 'Vítr k večeru ' + p('z', 'zeslábnout – ' + ZM) + 'eslábl.',
 'Voda v kaluži přes noc ' + p('z', 'zmrznout – ' + ZM) + 'mrzla.',
 'Starý plot úplně ' + p('z', 'zrezivět – ' + ZM) + 'rezivěl.',
 'Dědeček už hodně ' + p('z', 'zestárnout – ' + ZM) + 'estárl.',
 'Cena chleba se ' + p('s', 'snížit – posunout dolů → s-, i když jde o změnu', True) + 'nížila.']),
('Předpona z- (dokončení děje)', [
 'Horolezci ' + p('z', 'zdolat – ' + DOK) + 'dolali nejvyšší horu.',
 'Test jsem nakonec ' + p('z', 'zvládnout – ' + DOK) + 'vládl.',
 'Večer jsme ' + p('z', 'zhlédnout = podívat se (na film) → z-. Shlédnout = podívat se dolů.', True) + 'hlédli nový film.',
 'Bouře ' + p('z', 'zničit – ' + DOK) + 'ničila půlku lesa.',
 'Dělníci ' + p('z', 'zbourat – ' + DOK) + 'bourali starou továrnu.',
 'Učitel ' + p('z', 'zkontrolovat – ' + DOK) + 'kontroloval domácí úkoly.',
 'Policie ' + p('z', 'zjistit – ' + DOK) + 'jistila, kdo to udělal.',
 'Hlídač ' + p('z', 'zpozorovat – ' + DOK) + 'pozoroval podezřelého muže.',
 'Musím se ' + p('z', 'zeptat se – ' + DOK) + 'eptat maminky.',
 'Rodina se o Vánocích ' + p('s', 'sjet se – ' + DOH, True) + 'jela u babičky.']),
('Předpona vz-', [
 'Letadlo ' + p('vz', 'vzlétnout – ' + VZ) + 'létlo k obloze.',
 'Na stožáru ' + p('vz', 'vztyčit – ' + VZ) + 'tyčili vlajku.',
 'Ze semínek brzy ' + p('vz', 'vzejít – ' + VZ) + 'ešly rostlinky.',
 'Suché seno rychle ' + p('vz', 'vzplanout → vz-') + 'planulo.',
 'Po prohraném poločase se hráči ' + p('vz', 'vzchopit se → vz-') + 'chopili.',
 'Vesničané se ' + p('vz', 'vzbouřit se → vz-') + 'bouřili proti pánovi.',
 'Když se probudil, chvíli se ' + p('vz', 'vzpamatovat se → vz-') + 'pamatoval.',
 'Strom za pár let ' + p('vz', 'vzrůst – ' + VZ) + 'rostl do výšky.',
 'Ráno mě ' + p('vz', 'vzbudit → vz-') + 'budil budík.',
 'Kluk ' + p('z', 'zvednout → z-, i když jde o pohyb vzhůru', True) + 'vedl ruku.']),
('Předložka s', [
 'Šel jsem do kina ' + q('s', 'bratrem – ' + S7) + ' bratrem.',
 'Babička přišla ' + q('s', 'taškou – ' + S7) + ' taškou plnou jablek.',
 'Na výlet si vezmi svačinu ' + q('s', 's sebou = vzít si ji k sobě (s kým?) → s', True) + ' sebou.',
 'Kluci si hráli ' + q('s', 'míčem – ' + S7) + ' míčem.',
 'Pes běžel ' + q('z', 'parku – ' + Z2) + ' parku domů.',
 'Mluvila jsem ' + q('s', 'paní učitelkou – ' + S7) + ' paní učitelkou.',
 'Kávu piju ' + q('s', 'mlékem – ' + S7) + ' mlékem.',
 'Tatínek se vrátil ' + q('z', 'práce – ' + Z2) + ' práce.',
 'Po škole jsem se sešel ' + q('s', 'kamarády – ' + S7) + ' kamarády.',
 q('S', 'radostí – ' + S7 + ' (jak? s radostí)') + ' radostí jsme přijali pozvání.']),
('Předložka z', [
 'Vrátili jsme se ' + q('z', 'výletu – ' + Z2) + ' výletu.',
 'Ptáček vypadl ' + q('z', 'hnízda – ' + Z2) + ' hnízda.',
 'Vítr foukal ' + q('z', 'hor – ' + Z2) + ' hor.',
 'Mamka vytáhla koláč ' + q('z', 'trouby – ' + Z2) + ' trouby.',
 'Kocour seskočil ' + q('z', 'gauče – ' + Z2 + '. Předpona v seskočil je s-, předložka je z.', True) + ' gauče.',
 q('Z', 'okna – ' + Z2) + ' okna byl krásný výhled.',
 'Sestra přišla ' + q('s', 'kamarádkou – ' + S7) + ' kamarádkou.',
 'Pohár byl ' + q('z', 'zlata – ' + Z2) + ' čistého zlata.',
 'Mamka vyndala nákup ' + q('z', 'tašky – ' + Z2) + ' tašky.',
 'Po zápase jsme odcházeli ' + q('s', 'úsměvem – ' + S7 + ' (jak? s úsměvem)', True) + ' úsměvem.']),
('Zhlédnout × shlédnout a další dvojice', [
 'Večer jsme ' + p('z', 'zhlédnout = podívat se na film → z-', True) + 'hlédli pohádku.',
 'Z věže jsme ' + p('s', 'shlédnout = podívat se dolů → s-', True) + 'hlédli na náměstí.',
 'Žák ' + p('z', 'zhodnotit = posoudit → z-') + 'hodnotil svou práci.',
 'Kocour ' + p('s', 'shodit – ' + DOL) + 'hodil vázu z poličky.',
 'Farmáři ' + p('s', 'sklidit úrodu – dát dohromady → s-') + 'klidili obilí.',
 'Na mapě jsme ' + p('z', 'změřit – ' + DOK) + 'měřili vzdálenost.',
 'Na schůzce jsme se ' + p('s', 'shodnout se = dojít ke stejnému názoru (dohromady) → s-', True) + 'hodli na plánu.',
 'Firma ' + p('s', 'sloučit – ' + DOH) + 'loučila dvě oddělení.',
 'Babička za zimu ' + p('z', 'zhubnout – ' + ZM) + 'hubla.',
 p('S', 'spoléhat se → s-') + 'poléhám se na tebe.']),
('Chytáky', [
 'Pes ' + p('z', 'zvednout → z-, i když jde o pohyb nahoru', True) + 'vedl hlavu.',
 'Had ' + p('s', 'spolknout → s-', True) + 'polkl myš.',
 'Kluk ' + p('s', 'sníst → s-', True) + 'nědl celou pizzu.',
 'Tatínek ' + p('s', 'slíbit → s-', True) + 'líbil, že přijde.',
 'Stará stodola ' + p('s', 'shořet → s-', True) + 'hořela do základů.',
 'Naše třída se ' + p('z', 'zúčastnit se → z-', True) + 'účastnila soutěže.',
 'Silnice se za mostem ' + p('z', 'zúžit – ' + ZM) + 'úžila.',
 'Ve škole nám přišla ' + p('z', 'zpráva → z-', True) + 'práva o výletě.',
 'Rodiče ' + p('s', 'svolit = dát souhlas → s-', True) + 'volili, abych jel na tábor.',
 p('Vz', 'vzpomenout si → vz-', True) + 'pomněl jsem si na babičku.']),
('Mix', [
 'Turisté ' + p('s', 'sejít – ' + DOL) + 'ešli z kopce.',
 'Orel ' + p('vz', 'vzlétnout – ' + VZ) + 'létl nad skálu.',
 'Listí na podzim ' + p('z', 'zhnědnout – ' + ZM) + 'hnědlo.',
 'Děda se vrátil ' + q('z', 'nemocnice – ' + Z2) + ' nemocnice.',
 'Kluci ' + p('s', 'složit – ' + DOH) + 'ložili stan.',
 'Řeka po dešti ' + p('z', 'zdivočet – ' + ZM) + 'divočela.',
 'Teta přišla ' + q('s', 'kytkou – ' + S7) + ' kytkou.',
 'Hory jsme ' + p('z', 'zdolat – ' + DOK) + 'dolali za dva dny.',
 'Napětí a ' + p('vz', 'vzrušení → vz-') + 'rušení rostlo.',
 'Nezapomeň si vzít deštník ' + q('s', 's sebou → s', True) + ' sebou.']),
]
A = [
('Výprava do jeskyně', 'V sobotu ráno jsme se ' + p('s', 'sejít se – ' + DOH) + 'ešli na nádraží. Vzali jsme si ' + q('s', 's sebou → s', True) + ' sebou baterky a teplé oblečení. Vlakem jsme dojeli do malé vesnice a pak jsme ' + p('s', 'sestoupit – ' + DOL) + 'estoupili do rokle. Vchod do jeskyně byl schovaný za skálou. Průvodce ' + p('z', 'zkontrolovat – ' + DOK) + 'kontroloval, jestli máme helmy. Ze stropu visely krápníky, které ' + p('vz', 'vznikat → vz-', True) + 'nikaly tisíce let. Jeden kluk se lekl netopýra a ' + p('z', 'zblednout – ' + ZM) + 'bledl. Průvodce ' + p('z', 'zhasnout – ' + DOK) + 'hasil světla a my jsme stáli v úplné tmě. Pak jsme pomalu vyšli ' + q('z', 'jeskyně – ' + Z2) + ' jeskyně ven. Venku jsme ' + p('s', 'složit (batohy) – dolů ze zad → s-') + 'ložili batohy a odpočívali. Večer jsem o výpravě vyprávěl babičce a ta se ' + p('vz', 'vzrušeně → vz-') + 'rušeně ptala na každý detail.'),
('Ptačí budky', 'Na pracovních činnostech jsme stavěli budky pro ptáky. Nejdřív jsme si ' + p('z', 'změřit – ' + DOK) + 'měřili prkna. Pak jsme je pilkou ' + p('z', 'zkrátit – ' + ZM) + 'krátili na správnou délku. Jednotlivé díly jsme ' + p('s', 'slepit – ' + DOH) + 'lepili a ' + p('s', 'stlouct – ' + DOH) + 'tloukli hřebíky. Kamarád se bouchl kladivem do prstu a prst mu hned ' + p('z', 'zmodrat – ' + ZM) + 'modral. Učitel ho ' + q('s', 'úsměvem – ' + S7) + ' úsměvem utěšil. Barva na budkách do druhého dne ' + p('z', 'ztvrdnout – ' + ZM) + 'tvrdla. Pak jsme budky ' + p('vz', 'vzít → vz-', True) + 'ali a šli je pověsit na školní zahradu. Školník nám přinesl žebřík ' + q('z', 'dílny – ' + Z2) + ' dílny. Za týden se do první budky nastěhovala sýkorka a my jsme ji ' + q('z', 'okna – ' + Z2) + ' okna pozorovali.'),
('Pověst o zlém pánovi', 'Kdysi dávno se rytíři z okolních hradů ' + p('s', 'spojit se – ' + DOH) + 'pojili proti zlému pánovi. Vojsko se ' + p('s', 'shromáždit se – ' + DOH) + 'hromáždilo pod hradbami. Obránci ' + p('vz', 'vztyčit – ' + VZ) + 'tyčili na věži vlajku a celé týdny ' + p('vz', 'vzdorovat → vz-') + 'dorovali. Nakonec útočníci ' + p('z', 'zbourat – ' + DOK) + 'bourali část hradby. Obránci na ně ' + p('s', 'shazovat – ' + DOL) + 'hazovali kameny. Zlý pán se nakonec ' + p('vz', 'vzdát se → vz-', True) + 'dal. Rytíři ho vyhnali ' + q('z', 'hradu – ' + Z2) + ' hradu. Lidé se pak ' + p('s', 'sběhnout se – ' + DOH) + 'běhli na nádvoří a slavili. Celou noc tančili ' + q('s', 'rytíři – ' + S7) + ' rytíři.'),
('Podzim na zahradě', 'Na podzim se listí na stromech ' + p('z', 'zbarvit se – ' + ZM) + 'barvilo do žluta a do červena. Jablka už ' + p('z', 'změknout – ' + ZM) + 'měkla. Tatínek je ' + p('s', 'střást – ' + DOL) + 'třásl ze stromu a my jsme je sbírali do košů. Dědeček ' + p('s', 'shrabat – ' + DOH) + 'hrabal listí na hromadu. Pak jsme větve ' + p('s', 'spálit → s-', True) + 'pálili. Oheň ' + p('vz', 'vzplanout → vz-') + 'planul a praskal. Zelenina už byla ' + p('s', 'sklidit – ' + DOH) + 'klizená. Babička ' + p('z', 'zpracovat – ' + DOK) + 'pracovala jablka na mošt. Večer se vzduch ' + p('z', 'zchladit se – ' + ZM) + 'chladil a my jsme šli dovnitř. Babička přinesla horký čaj ' + q('s', 'medem – ' + S7) + ' medem.'),
('Horolezci', 'Dva horolezci se rozhodli ' + p('z', 'zdolat – ' + DOK) + 'dolat strmou skálu. Ráno si ' + p('s', 'sbalit – ' + DOH) + 'balili lana a jištění. Pod skálou se k sobě ' + p('s', 'svázat se – ' + DOH) + 'vázali lanem. Kameny jim občas ' + p('s', 'sklouznout – ' + DOL) + 'klouzly pod nohama. Jeden z nich se zachytil a ' + p('vz', 'vzhlédnout – ' + VZ) + 'hlédl vzhůru. Na vrcholu ' + p('vz', 'vztyčit – ' + VZ) + 'tyčili malou vlajku. ' + q('Z', 'vrcholu – ' + Z2) + ' vrcholu byl nádherný výhled. Pak se pomalu ' + p('s', 'spustit se – ' + DOL) + 'pustili po laně dolů. Dole se jich kamarádi hned ' + p('z', 'zeptat se – ' + DOK) + 'eptali, jaké to bylo. Horolezci ' + q('s', 'úsměvem – ' + S7) + ' úsměvem odpověděli, že náročné, ale krásné.'),
('V divadle', 'V pátek jsme ' + q('s', 'třídou – ' + S7) + ' třídou jeli do divadla. V šatně jsme si ' + p('s', 'svléknout – ' + POV) + 'vlékli bundy. V sále pomalu ' + p('z', 'zhasnout – ' + DOK) + 'hasla světla a všichni ' + p('z', 'ztichnout – ' + ZM) + 'tichli. Opona se ' + p('vz', 'vznést se – ' + VZ) + 'nesla. Herec v kostýmu krále mluvil ' + p('z', 'zvučný (od zvuk) → z-', True) + 'vučným hlasem. Ve druhém dějství se jeden herec ' + p('z', 'zřítit se → z-, i když jde o pád dolů', True) + 'řítil ze schodů, ale byl to jen trik. O přestávce jsme ' + p('s', 'sníst → s-') + 'nědli bagetu. Představení jsme ' + p('z', 'zhlédnout = podívat se → z-', True) + 'hlédli až do konce. Na konci se herci ' + p('s', 'sejít se – ' + DOH) + 'ešli na jevišti a poklonili se.'),
('Ranní zmatky', 'Ráno mě ' + p('vz', 'vzbudit → vz-') + 'budil budík. Rychle jsem ' + p('s', 'seskočit – ' + DOL) + 'eskočil z postele. Do tašky jsem ' + p('s', 'sbírat – ' + DOH) + 'bíral sešity a učebnice. Pak jsem ' + p('z', 'zjistit – ' + DOK) + 'jistil, že nemám domácí úkol. Úplně jsem se ' + p('z', 'zděsit – ' + ZM) + 'děsil. Mamka mi připomněla, že jsem ho večer psal ' + q('s', 'bratrem – ' + S7) + ' bratrem. Sešit ležel pod hromadou novin, a tak jsem z něj nejdřív ' + p('s', 'smést – ' + POV) + 'metl drobky. Rychle jsem ho ' + p('vz', 'vzít → vz-', True) + 'al a utíkal ven. Ve dveřích školy jsem se ' + p('s', 'srazit se – ' + DOH) + 'razil se spolužákem. Paní učitelka pak ' + p('z', 'zkontrolovat – ' + DOK) + 'kontrolovala úkoly a já jsem si oddechl.'),
('Sběr kaštanů', 'Na podzim pořádala naše škola ' + p('s', 'sběr – ' + DOH) + 'běr kaštanů pro lesní zvěř. Celá třída se ' + p('s', 'sejít se – ' + DOH) + 'ešla v parku. Kaštany jsme ' + p('s', 'sbírat – ' + DOH) + 'bírali do pytlů. Kluci ' + p('s', 'střásat – ' + DOL) + 'třásali kaštany ze stromů. Jeden kaštan spadl ' + q('z', 'větve – ' + Z2) + ' větve přímo Honzovi na hlavu. Honza se lekl, ale hned se ' + p('vz', 'vzpamatovat se → vz-') + 'pamatoval. Pytle jsme pak ' + p('s', 'snést – ' + DOH) + 'nesli na jedno místo. Paní učitelka je ' + p('z', 'zvážit – ' + DOK) + 'vážila. Myslivec si pro kaštany přijel ' + q('s', 'traktorem – ' + S7) + ' traktorem. Za odměnu nás vzal do lesa, kde jsme ' + p('z', 'zpozorovat – ' + DOK) + 'pozorovali srnky.'),
('Výlet na rozhlednu', 'V neděli jsme vyrazili ' + q('z', 'domova – ' + Z2) + ' domova už brzy ráno. Nad lesem se ' + p('vz', 'vznášet se – ' + VZ) + 'nášel dravec. Na vrchol rozhledny vedlo dvě stě schodů. Bratr je ' + p('z', 'zdolat – ' + DOK) + 'dolal první. Mně se točila hlava, ale ' + p('vz', 'vzchopit se → vz-') + 'chopil jsem se a vylezl nahoru. Z vyhlídky jsme ' + p('s', 'shlédnout = podívat se dolů → s-', True) + 'hlédli do údolí. Vesnice dole vypadaly jako ' + p('z', 'zmenšit – ' + ZM) + 'menšené hračky. Tatínek ' + q('s', 'dalekohledem – ' + S7) + ' dalekohledem hledal náš dům. Pak jsme ' + p('s', 'sestoupit – ' + DOL) + 'estoupili dolů a na lavičce jsme ' + p('s', 'spořádat → s-', True) + 'pořádali svačinu. Domů jsme se vrátili úplně ' + p('z', 'zpotit se – ' + ZM) + 'pocení.'),
('Školní akademie', 'Na konci roku jsme pořádali školní akademii. Rodiče se ' + p('s', 'sjet se – ' + DOH) + 'jeli i z okolních vesnic. Tělocvična se během odpoledne ' + p('z', 'změnit – ' + ZM) + 'měnila v divadelní sál. Nejdřív vystoupili prvňáci ' + q('s', 'písničkou – ' + S7) + ' písničkou o jaru. Pak jsme předvedli scénku, kterou jsme ' + p('s', 'složit – ' + DOH) + 'ložili sami. Při scénce jsem trochu ' + p('z', 'znervóznět – ' + ZM) + 'nervózněl. Když ale diváci začali tleskat, nervozita ' + p('z', 'zmizet – ' + DOK) + 'mizela. Na závěr jsme ' + p('s', 'spolu (dohromady) → s-', True) + 'polu zazpívali školní hymnu. Paní ředitelka nám ' + p('s', 'sdělit → s-', True) + 'dělila, že jsme byli skvělí. Po akademii jsme ' + p('s', 'sklidit – ' + DOH) + 'klidili židle. Domů jsme odcházeli ' + q('s', 'pocitem – ' + S7) + ' pocitem, že se akademie povedla.'),
]
