# Úlohy ve stylu CERMAT pro kategorii „Přijímací zkoušky“.
# Zápis chyby: {chybný tvar|správný tvar}. Každá chyba nese kód tématu (PRA-0X) a vysvětlení.
import re, random

# --- Vyber variantu S chybou: 3 věty správně, 1 s chybou -------------------------
# (správná1, správná2, správná3, (chybná věta, kód, proč))
AD_CHYBA = [
 ("Psi štěkali na kolemjdoucí.", "Ve sklepě jsme našli staré mlýnské kameny.", "Kluci se brodili potokem.",
  ("Na poli se pásly krávy a {kobyli|kobyly}.", "PRA-02", "kobyla – rod ženský, vzor žena → ty kobyly")),
 ("Maminka zamykala dveře.", "Na stole ležel zbytek dortu.", "Tatínek se dlouho zdržel v práci.",
  ("{Výtr|Vítr} rozfoukal suché listí.", "PRA-01", "vítr není vyjmenované slovo, píšeme í")),
 ("Sestra si koupila nové šaty.", "Ptáci odletěli na jih.", "Holky se smály vtipu.",
  ("Děti si {hráli|hrály} na hřišti.", "PRA-04", "podmět děti se v množném čísle chová jako rod ženský → hrály")),
 ("Rozbil jsem si koleno.", "Večer jsme zhlédli zajímavý film.", "Musíme se s tím smířit.",
  ("{Se|Ze} stromu spadlo zralé jablko.", "PRA-05", "odkud? z čeho? → předložka ze + 2. pád")),
 ("Dostali jsme dopis od paní učitelky.", "V obchodě prodávají čerstvé pečivo.", "Ve městě otevřeli novou knihovnu.",
  ("Přijď zítra ke {mě|mně}, ukážu ti nové kolo.", "PRA-06", "ke komu? → ke mně (3. pád)")),
 ("Na Vánoce pojedeme k babičce do Brna.", "V úterý začínají jarní prázdniny.", "Na Štědrý den jsme zdobili stromeček.",
  ("Ve škole jsme se učili o řece {vltavě|Vltavě}.", "PRA-07", "Vltava je vlastní jméno řeky → velké V")),
 ("Rodiče chtěli, aby se děti vrátily brzy.", "Ve vitríně stály krásné vázy.", "Na louce kvetly kopretiny.",
  ("Malí chlapci {běhaly|běhali} po zahradě.", "PRA-04", "chlapci – rod mužský životný → běhali")),
 ("Kamarád mi půjčil zajímavou knihu.", "Bratr si koupil lyže a lyžařské hůlky.", "Na stole stál hrnek s horkým čajem.",
  ("Ráno jsem musel {umít|umýt} nádobí.", "PRA-01", "umýt = očistit vodou (od mýt), ne mít = vlastnit")),
 ("Bylo to nejlepší jablko, jaké jsem kdy jedl.", "V zoo jsme viděli dva lvy a tři opice.", "Zahrada byla plná krásných růží.",
  ("Na stromech se {zelenali|zelenaly} mladé lístky.", "PRA-04", "lístky – rod mužský neživotný → zelenaly")),
 ("Za domem stojí stará stodola.", "Výsledky testu nás všechny překvapily.", "Kluci se rozběhli k rybníku.",
  ("Na podzim jsme {sbýrali|sbírali} kaštany.", "PRA-01", "sbírat není příbuzné s vyjmenovanými slovy → í")),
 ("Vyprávěl nám o svých cestách po Evropě.", "Do třídy přišel nový spolužák.", "Tento obraz namaloval známý malíř.",
  ("Na hřišti jsme hráli s {Českými|českými} kamarády.", "PRA-07", "přídavné jméno český píšeme s malým č")),
 ("Celý den pršelo.", "Děda opravoval starý plot.", "Na obloze se objevila duha.",
  ("Zítra pojedeme na {vílet|výlet}.", "PRA-01", "výlet – předpona vý- → ý")),
 ("V sobotu jsme byli na koncertě.", "Psi vyli celou noc.", "Rybáři chytali kapry a štiky.",
  ("Před domem {stáli|stála} dvě auta.", "PRA-04", "auta – rod střední → stála")),
 ("Musíme zvážit všechny možnosti.", "Ozbrojení vojáci stáli u brány.", "Starý dům se s hlukem zřítil.",
  ("Na schůzce se {zešlo|sešlo} mnoho lidí.", "PRA-05", "sejít se = dohromady → předpona s-")),
 ("Bratr se v létě vrátil z ciziny.", "Teta nám poslala pohled z Itálie.", "Pes vyběhl ze dveří.",
  ("Na koncert přišlo asi sto {lidý|lidí}.", "PRA-02", "sto (koho?) lidí → í")),
 ("Vyzval nás, abychom mu pomohli.", "U vchodu stála plechová konev.", "Za vesnicí teče malá říčka.",
  ("Na zahradě rostou staré jabloně a {mladí|mladé} stromky.", "PRA-03", "stromky – rod mužský neživotný → mladé")),
]

# --- Vyber variantu BEZ chyby: 1 správně, 3 s chybou ------------------------------
# (správná, (chybná, kód, proč) ×3)
AD_OK = [
 ("Ve škole jsme psali diktát z vyjmenovaných slov.",
  ("Na obloze se {ukázali|ukázaly} první hvězdy.", "PRA-04", "hvězdy – rod ženský → ukázaly"),
  ("Děda si koupil deštník s {modrímy|modrými} proužky.", "PRA-03", "s jakými? modrými – tvrdé přídavné jméno → ý"),
  ("Moje sestra byla na výstavě koček v {praze|Praze}.", "PRA-07", "Praha je vlastní jméno města → velké P")),
 ("Ke snídani jsme měli chléb s máslem.",
  ("Na zahradě {kvetli|kvetly} tulipány.", "PRA-04", "tulipány – rod mužský neživotný → kvetly"),
  ("Strýc pracuje jako dělník v šumavských {lesých|lesích}.", "PRA-02", "v lesích – výjimka, píšeme í"),
  ("Bratr si přivezl kastaněty ze {španělska|Španělska}.", "PRA-07", "Španělsko je vlastní jméno státu → velké Š")),
 ("Tento kamenný most je velmi starý.",
  ("{Zapoměl|Zapomněl} jsem si doma sešit.", "PRA-06", "zapomenout → zapomněl (mn)"),
  ("Ve stájích {stály|stáli} koně.", "PRA-04", "koně – rod mužský životný → stáli"),
  ("Babička má na zahradě tři jedle a dvě {břízi|břízy}.", "PRA-02", "bříza – vzor žena → ty břízy")),
 ("Rozhodčí ukázal hráči žlutou kartu.",
  ("Pes skočil do vody za {kachnamy|kachnami}.", "PRA-02", "za kým? kachnami – vzor žena → 7. pád -ami"),
  ("Ve třídě bylo slyšet jen tiché {vzdichání|vzdychání}.", "PRA-01", "vzdychat – příbuzné s vyjmenovaným slovem dýchat → y"),
  ("Na lavičce seděla paní s {malím|malým} pejskem.", "PRA-03", "s jakým? malým – tvrdé přídavné jméno → ý")),
 ("Ve škole jsme se učili o Karlu IV. a jeho době.",
  ("Bál se pavouků, kteří tam {žily|žili}.", "PRA-04", "kteří (pavouci) – rod mužský životný → žili"),
  ("Tatínek měl na sobě starou {kožennou|koženou} bundu.", "PRA-08", "kůže + -ený → kožený, jedno n"),
  ("Na obloze se objevilo několik {bílích|bílých} mráčků.", "PRA-03", "jakých? bílých – tvrdé přídavné jméno → ý")),
 ("Bratr si spletl cestu a zbloudil.",
  ("Výlet se nám vyvedl, i když {celí|celý} den pršelo.", "PRA-03", "jaký den? celý – tvrdé přídavné jméno → ý"),
  ("Ve vesnici stojí starý {mlín|mlýn}.", "PRA-01", "mlýn je vyjmenované slovo → ý"),
  ("Kamarádi se {zešli|sešli} před školou.", "PRA-05", "sejít se = dohromady → předpona s-")),
 ("Tatínek opravil rozbitou poličku.",
  ("Před obchodem {stáli|stála} dlouhá fronta.", "PRA-04", "fronta – rod ženský, jednotné číslo → stála"),
  ("Učitelka nás pochválila za pěkně {vipracovaný|vypracovaný} úkol.", "PRA-01", "předpona vy- → y"),
  ("Hokejisté vyhráli zápas s Kometou z {brna|Brna}.", "PRA-07", "Brno je vlastní jméno města → velké B")),
 ("Celá třída se těšila na prázdniny.",
  ("Ve sklepě jsme objevili mnoho {starích|starých} věcí.", "PRA-03", "jakých? starých – tvrdé přídavné jméno → ý"),
  ("Nemohl jsem si {zpomenout|vzpomenout} na její jméno.", "PRA-05", "vzpomenout – předpona vz-"),
  ("Strýc má sbírku mincí z {cizých|cizích} zemí.", "PRA-03", "jakých? cizích – měkké přídavné jméno → í")),
 ("Ve městě jsme navštívili muzeum a zámek.",
  ("Mořské vlny {naráželi|narážely} na skály.", "PRA-04", "vlny – rod ženský → narážely"),
  ("Vlaštovky odlétají do {teplích|teplých} krajin.", "PRA-03", "jakých? teplých – tvrdé přídavné jméno → ý"),
  ("Paní učitelka {mně|mě} poslala k tabuli.", "PRA-06", "koho? mě (4. pád)")),
 ("Na jaře se vrátili čápi a vlaštovky.",
  ("Vystoupila česká kapela z {Ostravi|Ostravy}.", "PRA-02", "z Ostravy – vzor žena → y"),
  ("Ty knihy jsem si {vipůjčil|vypůjčil} v knihovně.", "PRA-01", "předpona vy- → y"),
  ("Kamarádky se {smáli|smály} celou cestu domů.", "PRA-04", "kamarádky – rod ženský → smály")),
 ("Na zahradě se slunili dva kocouři.",
  ("Na pláži jsme stavěli hrady z písku a {mušlý|mušlí}.", "PRA-02", "z mušlí – vzor růže → í"),
  ("Strýc bydlí v Hradci {králové|Králové}.", "PRA-07", "Hradec Králové – víceslovný název města, obě slova velkým"),
  ("{Malý|Malí} hoši stavěli sněhuláka.", "PRA-03", "jací hoši? malí – rod mužský životný, 1. pád množného čísla → í")),
 ("Vzala si vlněný svetr a vyrazila ven.",
  ("Cestou jsme potkali stádo {ovcý|ovcí}.", "PRA-02", "stádo (koho?) ovcí – vzor kost/růže → í"),
  ("Ve sklepě stálo několik {dřevěnných|dřevěných} beden.", "PRA-08", "dřevo + -ěný → dřevěný, jedno n"),
  ("Rodiče odjeli na dovolenou k {jaderskému|Jaderskému} moři.", "PRA-07", "Jaderské moře – první slovo názvu velkým")),
 ("Na hradě Karlštejně jsme byli s celou třídou.",
  ("Ve vzduchu se {vznášeli|vznášelo} bílé chmýří.", "PRA-04", "chmýří – rod střední, jednotné číslo → vznášelo"),
  ("Pejsek spal na {měkkím|měkkém} polštáři.", "PRA-03", "na jakém? měkkém – tvrdé přídavné jméno"),
  ("Babička mi upletla šálu z ovčí {vlni|vlny}.", "PRA-02", "z vlny – vzor žena → y")),
 ("Na hřišti se honili kluci a holky.",
  ("Před zkouškou jsem byl nervózní a {zkleslý|skleslý}.", "PRA-05", "sklesnout = klesnout dolů → předpona s-"),
  ("Půjčil si knihu o {vesmýru|vesmíru}.", "PRA-01", "vesmír není příbuzné s vyjmenovanými slovy → í"),
  ("Na louce se pásly krávy a {ovcy|ovce}.", "PRA-02", "ty ovce – vzor růže → e")),
 ("Na Silvestra jsme zůstali doma.",
  ("Děti {dostali|dostaly} k Vánocům nové brusle.", "PRA-04", "děti – v množném čísle jako rod ženský → dostaly"),
  ("Na stole stála {mysa|mísa} s polévkou.", "PRA-01", "mísa není vyjmenované slovo → í"),
  ("Pod oknem rostly vysoké {trávi|trávy}.", "PRA-02", "ty trávy – vzor žena → y")),
 ("Zítra se vypravíme do Krkonoš.",
  ("V muzeu jsme si prohlédli {zbírku|sbírku} zbraní.", "PRA-05", "sbírka – sbírat dohromady → s-"),
  ("Mezi stromy se {proplétali|proplétaly} úzké cestičky.", "PRA-04", "cestičky – rod ženský → proplétaly"),
  ("Na podzim padá {listý|listí} ze stromů.", "PRA-02", "listí – vzor stavení → í")),
]

# --- ANO/NE: 4 věty, u každé rozhodni -------------------------------------------
# (věta, kód, proč)  – věta s {x|y} je chybná
ANO_NE = [
 [("Ve sklepě jsme objevili zaprášené láhve.", "PRA-04", ""),
  ("Na nádraží {čekali|čekaly} dva vlaky.", "PRA-04", "vlaky – rod mužský neživotný → čekaly"),
  ("Bratr se zranil při jízdě na kole.", "PRA-05", ""),
  ("Z okna jsme viděli Pražský {Hrad|hrad}.", "PRA-07", "Pražský hrad – druhé slovo malým")],
 [("Kluci si vyprávěli strašidelné příběhy.", "PRA-01", ""),
  ("Hráli jsme fotbal s {Brněnskými|brněnskými} kamarády.", "PRA-07", "přídavné jméno brněnský píšeme s malým b"),
  ("Paní učitelka {mně|mě} pochválila za úkol.", "PRA-06", "koho? mě (4. pád)"),
  ("Psi a kočky spolu žili v míru.", "PRA-04", "")],
 [("Lyžaři sjížděli prudký svah.", "PRA-05", ""),
  ("Hosté se usadili v pohodlných křeslech.", "PRA-03", ""),
  ("Ve vodě {plavali|plavaly} malé rybky.", "PRA-04", "rybky – rod ženský → plavaly"),
  ("Starý {mlinář|mlynář} nás pozval dál.", "PRA-01", "mlynář – příbuzné s mlýn → y")],
 [("Na stole ležely rozházené papíry.", "PRA-04", ""),
  ("Strýc pracuje jako lesník na Vysočině.", "PRA-07", ""),
  ("Babička nám upekla {perníkové|perníková} srdíčka.", "PRA-03", "jaká srdíčka? perníková – rod střední, množné číslo → á"),
  ("Z hrnce se kouřilo po celé kuchyni.", "PRA-05", "")],
 [("Ve třídě visela mapa Evropy.", "PRA-01", ""),
  ("Sousedovi kluci rozbili míčem okno.", "PRA-03", ""),
  ("Šli jsme s {kamarádi|kamarády} do kina.", "PRA-02", "s kým? s kamarády – vzor pán → 7. pád -y"),
  ("Na obloze {zářili|zářily} hvězdy.", "PRA-04", "hvězdy – rod ženský → zářily")],
 [("Rodiče koupili nový stůl do obývacího pokoje.", "PRA-03", ""),
  ("Na podzim {zbíráme|sbíráme} v lese houby.", "PRA-05", "sbírat = dávat dohromady → s-"),
  ("Na zahradě rostou dva vysoké smrky.", "PRA-03", ""),
  ("Na stole stál cínový svícen.", "PRA-08", "")],
 [("Kamarád mi poslal pohled z Vídně.", "PRA-07", ""),
  ("V obchodě prodávali {kamené|kamenné} dlaždice.", "PRA-08", "kámen + -ný → kamenný, dvě n"),
  ("Nemohli jsme se dočkat vysvědčení.", "PRA-06", ""),
  ("Hráči se po zápase {vrátily|vrátili} do šatny.", "PRA-04", "hráči – rod mužský životný → vrátili")],
 [("Na louce se pásli koně a krávy.", "PRA-04", ""),
  ("Do {prahy|Prahy} jsme jeli rychlíkem.", "PRA-07", "Praha je vlastní jméno → velké P"),
  ("Na stromech {viseli|visely} zralé hrušky.", "PRA-04", "hrušky – rod ženský → visely"),
  ("Zahradník vysadil do záhonu mladé sazenice.", "PRA-01", "")],
]

# --- Oprava textu: 4 chyby v textu ---------------------------------------------
KOR = [
 ("O letních prázdninách jsme s rodiči jeli k moři do {chorvatska|Chorvatska}. Celé dny jsme se koupali a stavěli hrady z písku. Večer jsme chodili po přístavu, kde kotvily lodě všech velikostí. Jednou jsme si {vipůjčili|vypůjčili} kola a projeli celé pobřeží. Moje sestry se {smáli|smály} pokaždé, když tatínek spadl do vody. Domů jsme se vrátili opálení, jen {mě|mně} bylo líto, že prázdniny tak rychle skončily.",
  ["PRA-07", "PRA-01", "PRA-04", "PRA-06"],
  ["Chorvatsko je vlastní jméno státu → velké Ch", "předpona vy- → y", "sestry – rod ženský → smály", "komu bylo líto? mně (3. pád)"]),
 ("Náš dědeček bydlí na samotě u lesa. Kolem chalupy pobíhají {kozi|kozy} a slepice. V zimě k chalupě chodí srnky, které hledají potravu. Loni nám dědeček ukázal starý {mlín|mlýn} na potoce, který kdysi patřil jeho otci. Kola se už netočí, ale dědeček o něm ví spoustu zajímavých {věcy|věcí}. Když jsme s bratrem odjížděli, {zamávaly|zamávali} jsme mu z okna auta.",
  ["PRA-02", "PRA-01", "PRA-02", "PRA-04"],
  ["ty kozy – vzor žena → y", "mlýn je vyjmenované slovo → ý", "spoustu (čeho?) věcí – vzor kost → í", "my s bratrem – je mezi námi rod mužský → zamávali"]),
 ("Ve čtvrtek jsme se třídou jeli na exkurzi do {národního|Národního} muzea. Nejvíc nás zaujala obrovská kostra velryby, která visí ve vstupní hale. Pak jsme si prohlédli {zbírku|sbírku} minerálů a drahých kamenů. Průvodkyně nám ukázala také {dřevěnné|dřevěné} modely lodí. Kluci obdivovali zkameněliny pravěkých živočichů a holky si fotily barevné motýly. Na zpáteční cestě jsme byli všichni unavení, ale {spokojený|spokojení}.",
  ["PRA-07", "PRA-05", "PRA-08", "PRA-03"],
  ["Národní muzeum – název instituce, první slovo velkým", "sbírka – sbírat dohromady → s-", "dřevo + -ěný → dřevěný, jedno n", "jací jsme byli? spokojení – rod mužský životný, množné číslo → í"]),
 ("Naše škola pořádala sběr starého papíru. Všechny třídy {soutěžili|soutěžily} o to, která nasbírá nejvíc. Žáci nosili balíky novin, které jim dali sousedé a {známý|známí}. Peníze za papír škola věnovala útulku pro opuštěné {psi|psy}. Paní ředitelka řekla, že je na nás {pišná|pyšná}.",
  ["PRA-04", "PRA-03", "PRA-02", "PRA-01"],
  ["třídy – rod ženský → soutěžily", "kdo? známí – rod mužský životný, množné číslo → í", "pro koho? psy – 4. pád množného čísla → y", "pyšný je vyjmenované slovo → y"]),
 ("Minulou sobotu jsme s tatínkem jeli na ryby. U rybníka už {seděli|sedělo} několik rybářů. Celé dopoledne jsme nic nechytili, ale pak mi zabral velký kapr. Táhl jsem ho {se|ze} vší síly a tatínek mi pomáhal s podběrákem. Rybáři kolem nás nám {gratulovaly|gratulovali}. Tatínek řekl, že jsem byl {bistrý|bystrý} a nenechal se zaskočit.",
  ["PRA-04", "PRA-05", "PRA-04", "PRA-01"],
  ["několik rybářů – po slově několik je přísudek v rodě středním → sedělo", "odkud? ze vší síly – 2. pád → ze", "rybáři – rod mužský životný → gratulovali", "bystrý je vyjmenované slovo → y"]),
 ("V naší ulici otevřeli novou cukrárnu. Ve vitríně jsou vystavené {čokoládový|čokoládové} dorty, věnečky a větrníky. Majitelka pochází z {itálie|Itálie} a peče podle receptů své babičky. Nejvíc mi chutnají {malinnové|malinové} řezy. Minulý týden jsem tam pozvala kamarádky a všechny {byli|byly} nadšené.",
  ["PRA-03", "PRA-07", "PRA-08", "PRA-04"],
  ["jaké dorty? čokoládové – rod mužský neživotný → é", "Itálie je vlastní jméno státu → velké I", "malina + -ový → malinový, jedno n", "kamarádky – rod ženský → byly"]),
 ("Ve čtvrtek ráno nás překvapil první sníh. Po vyučování jsme se rozběhli na kopec za školou. Kluci {stavěly|stavěli} sněhuláka a holky se koulovaly. Sněhulák dostal místo nosu mrkev a místo očí dva {kamínki|kamínky}. Domů jsme přišli {promočený|promočení} až na kost. Maminka nám uvařila čaj a {zapoměla|zapomněla} se zlobit.",
  ["PRA-04", "PRA-02", "PRA-03", "PRA-06"],
  ["kluci – rod mužský životný → stavěli", "ty kamínky – vzor hrad → y", "jací? promočení – rod mužský životný, množné číslo → í", "zapomenout → zapomněla (mn)"]),
 ("Naše třída nacvičuje divadelní představení na školní akademii. Kostýmy nám {ušili|ušily} maminky a babičky. Kulisy vyrobil pan učitel z {dřevěnných|dřevěných} desek. Petr hraje starého krále a musí se naučit {dlouhí|dlouhý} monolog. Doufáme, že se nám představení {sdaří|zdaří}.",
  ["PRA-04", "PRA-08", "PRA-03", "PRA-05"],
  ["maminky a babičky – rod ženský → ušily", "dřevo + -ěný → dřevěný, jedno n", "jaký monolog? dlouhý – tvrdé přídavné jméno → ý", "zdařit se – předpona z-"]),
]

M = re.compile(r'\{([^|{}]*)\|([^|{}]*)\}')
def wrong(s): return M.sub(lambda m: m.group(1), s)
def right(s): return M.sub(lambda m: m.group(2), s)
def errword(s): m = M.search(s); return (m.group(1), m.group(2)) if m else None

Q_CH = 'Ve které z následujících možností je pravopisná chyba?'
Q_OK = 'Která z následujících možností je zapsána pravopisně správně?'
Q_AN = 'Rozhodni o každé z následujících vět, zda je zapsána pravopisně správně (ANO), či nikoli (NE).'
Q_KO = 'V textu jsou čtyři pravopisné chyby. Klikni na slova, která jsou napsána chybně.'

def ad_chyba(i, k):
    a, b, c, (e, code, why) = AD_CHYBA[i]
    opts = [dict(t=a), dict(t=b), dict(t=c), dict(t=wrong(e), fix=right(e), w=errword(e), code=code, why=why)]
    random.Random(k).shuffle(opts)
    return dict(type='ch', q=Q_CH, o=opts, a=next(j for j, o in enumerate(opts) if 'fix' in o))

def ad_ok(i, k):
    ok, *errs = AD_OK[i]
    opts = [dict(t=ok)] + [dict(t=wrong(e), fix=right(e), w=errword(e), code=c, why=w) for e, c, w in errs]
    random.Random(k).shuffle(opts)
    return dict(type='ok', q=Q_OK, o=opts, a=next(j for j, o in enumerate(opts) if 'fix' not in o))

def ano_ne(i):
    return dict(type='an', q=Q_AN, s=[dict(t=wrong(s), ok=errword(s) is None, fix=right(s), w=errword(s), code=c, why=w) for s, c, w in ANO_NE[i]])

def kor(i):
    text, codes, whys = KOR[i]
    toks = []; n = 0
    for part in re.split(r'(\{[^}]*\})', text):
        if not part: continue
        m = M.fullmatch(part)
        if m:
            toks.append(dict(t=m.group(1), e=n)); n += 1
        else:
            for wtok in re.findall(r'\S+|\s+', part):
                toks.append(dict(t=wtok) if not wtok.isspace() else ' ')
    # připoj interpunkci za chybné slovo k následujícímu tokenu je v pořádku
    errs = [dict(w=w, fix=f, code=codes[j], why=whys[j]) for j, (w, f) in enumerate(M.findall(text))]
    assert n == 4 == len(errs), text[:40]
    return dict(type='ko', q=Q_KO, toks=toks, errs=errs)

def build():
    assert len(AD_CHYBA) == 16 and len(AD_OK) == 16 and len(ANO_NE) == 8 and len(KOR) == 8
    for e in AD_CHYBA: assert errword(e[3][0]) and not any(errword(x) for x in e[:3])
    for e in AD_OK: assert not errword(e[0]) and all(errword(x[0]) for x in e[1:])
    sets = [
      dict(grp='Podle typu úlohy', name='Vyber větu s chybou', items=[ad_chyba(i, 10+i) for i in range(8)]),
      dict(grp='Podle typu úlohy', name='Vyber větu bez chyby', items=[ad_ok(i, 30+i) for i in range(8)]),
      dict(grp='Podle typu úlohy', name='ANO, nebo NE?', items=[ano_ne(i) for i in range(4)]),
      dict(grp='Podle typu úlohy', name='Oprava textu', items=[kor(i) for i in range(4)]),
    ]
    for t in range(4):
        sets.append(dict(grp='Cvičné testy', name='Cvičný test %d' % (t+1), items=[
            ad_chyba(8+2*t, 50+t), ad_ok(8+2*t, 60+t), ano_ne(4+t), ad_chyba(9+2*t, 70+t), ad_ok(9+2*t, 80+t), kor(4+t)]))
    return sets

if __name__ == '__main__':
    import json
    s = build()
    print(len(s), sum(len(x['items']) for x in s))
