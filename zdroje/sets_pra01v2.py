# PRA-01 Vyjmenovaná slova – verze 2: 20 míst v každém cvičení
import re, random
from sets_pra01 import B as OB, A as OA
from mix_pra01 import MIX

def s(text, *reasons):
    """'Na louce se pásla kob[y]la.' → mezera s důvodem; [!x] = chyták."""
    it = iter(reasons)
    def rep(m):
        ch, a = m.group(1), m.group(2)
        o = 'í/ý' if a in 'íý' else 'i/y'
        return '{%s%s|%s|%s}' % (ch, a, o, next(it))
    out = re.sub(r'\[(!?)([iyíý])\]', rep, text)
    assert next(it, None) is None, text
    return out

VS = lambda w, l: '%s – vyjmenované slovo po %s' % (w, l)
PR = lambda w, z: '%s – příbuzné s %s' % (w, z)
NE = lambda w: '%s – nepatří mezi vyjmenovaná slova' % w
VY = lambda w: '%s – předpona vy-/vý-' % w

LETTERS = [
 ('Po B', [
  s('Babička b[y]la včera u lékaře.', VS('být (byla)', 'B')),
  s('V zoo jsme viděli b[ý]ka s velkými rohy.', VS('býk', 'B')),
  s('Na poli rostlo ob[!i]lí.', NE('obilí') + ', není příbuzné s být'),
  s('Starosta pozdravil všechny ob[y]vatele.', PR('obyvatel', 'bydlet')),
  s('Na stole ležel b[!í]lý ubrus.', NE('bílý')),
  s('V tom domě dřív b[y]dlel můj děda.', VS('bydlet', 'B')),
  s('Zahrada byla plná léčivých b[y]lin.', VS('bylina', 'B')),
  s('Celý večer jsme b[!i]li hřebíky do prkna.', 'bili = tloukli (bít), nejde o existenci (být)'),
  s('Pod střechou se zab[y]dlely vlaštovky.', PR('zabydlet se', 'bydlet')),
  s('Náš pes je velmi b[y]strý.', VS('bystrý', 'B'))]),
 ('Po L', [
  s('Ráno jsem sl[y]šel kohouta.', VS('slyšet', 'L')),
  s('V parku rostl vysoký l[!í]pový strom.', NE('lípa')),
  s('Mlynář nesl do ml[ý]na pytel obilí.', VS('mlýn', 'L')),
  s('V kuchyni byl cítit pl[y]n.', VS('plyn', 'L')),
  s('L[y]žaři sjížděli prudký svah.', VS('lyže', 'L')),
  s('Na stole stála sklenice l[!i]monády.', NE('limonáda')),
  s('Malý bratr často vzl[y]ká.', VS('vzlykat', 'L')),
  s('Kocour se pl[!í]žil k ptáčkovi.', NE('plížit se')),
  s('Nesmíš pl[ý]tvat vodou.', VS('plýtvat', 'L')),
  s('Na podzim zežloutlo l[!i]stí.', NE('listí'))]),
 ('Po M', [
  s('Babička m[y]la nádobí.', VS('mýt (myla)', 'M')),
  s('Náš soused je velmi m[!i]lý.', NE('milý')),
  s('Na lesní cestě jsme potkali m[y]slivce.', PR('myslivec', 'myslet')),
  s('Dobře si to prom[y]sli.', PR('promyslet', 'myslet')),
  s('Na louce bzučel hm[y]z.', VS('hmyz', 'M')),
  s('Kamarád se v počtech zm[ý]lil.', VS('mýlit se', 'M')),
  s('Na hřišti jsme kopali do m[!í]če.', NE('míč')),
  s('Po listu pomalu lezl hlem[ý]žď.', VS('hlemýžď', 'M')),
  s('Lidé si přejí m[!í]r a klid.', 'mír = opak války, nepatří mezi vyjmenovaná slova'),
  s('Na dálnici se platí m[ý]to.', VS('mýto', 'M'))]),
 ('Po P', [
  s('Kamarád se p[y]šně usmál.', VS('pyšný (pýcha)', 'P')),
  s('Děti si hrály v p[!í]sku.', NE('písek')),
  s('Kočka p[!i]la mléko z misky.', 'pila = od pít, nepatří mezi vyjmenovaná slova'),
  s('Na zahradě rostl plevel a p[ý]r.', VS('pýr', 'P')),
  s('Babička nám upekla p[!i]škoty.', NE('piškot')),
  s('Do p[y]tlíku jsme nasypali bonbony.', PR('pytlík', 'pytel')),
  s('Hladina rybníka se třp[y]tila.', VS('třpytit se', 'P')),
  s('Pod střechou visel netop[ý]r.', VS('netopýr', 'P')),
  s('Za lež bude muset p[y]kat.', VS('pykat', 'P')),
  s('Kluk si p[!í]skal písničku.', NE('pískat'))]),
 ('Po S', [
  s('S[!i]rotek žil u babičky.', NE('sirotek')),
  s('S[y]n pomáhal otci na poli.', VS('syn', 'S')),
  s('Po nemoci neměl dost s[!í]ly.', NE('síla')),
  s('Maminka koupila tvrdý s[ý]r.', VS('sýr', 'S')),
  s('Nejez s[y]rové maso.', VS('syrový', 'S')),
  s('Bratr se s[!i]lně rozkašlal.', NE('silně (síla)')),
  s('Louže na slunci rychle vys[y]chaly.', PR('vysychat', 'usychat')),
  s('Rybář opravoval s[!í]ť.', NE('síť')),
  s('Po obědě jsem byl s[y]tý.', VS('sytý', 'S')),
  s('Mezi kameny s[y]čela zmije.', VS('syčet', 'S'))]),
 ('Po V', [
  s('Nad lesem houkal v[ý]r.', VS('výr (sova)', 'V')),
  s('V řece se točil v[!í]r.', 'vír = točící se voda, nepatří mezi vyjmenovaná slova'),
  s('Dědeček v[y]právěl pohádku.', VY('vyprávět')),
  s('Dospělí pili v[!í]no.', NE('víno')),
  s('Na zahradě v[!i]sela houpačka.', NE('viset')),
  s('Po dlouhém běhu jsem byl v[y]čerpaný.', VY('vyčerpaný')),
  s('Babička peče v[ý]borné buchty.', VY('výborný')),
  s('Kráva pomalu žv[ý]kala trávu.', VS('žvýkat', 'V')),
  s('Na zahradě kvetla v[!i]šeň.', NE('višeň')),
  s('Všichni jsme v[!i]děli, kdo to udělal.', NE('vidět'))]),
 ('Po Z a F', [
  s('Ve škole se učíme cizí jaz[y]ky.', VS('jazyk', 'Z')),
  s('Ve škole nás baví f[y]zika.', 'fyzika – slovo cizího původu, píše se y'),
  s('Jak se naz[ý]vá tvůj pes?', VS('nazývat', 'Z')),
  s('Vlak přijede brz[y].', VS('brzy', 'Z')),
  s('Bratr celou hodinu z[!í]val.', NE('zívat')),
  s('Venku je z[!i]ma.', NE('zima')),
  s('Z[!í]tra pojedeme k moři.', NE('zítra')),
  s('Bydlíme kousek od Ruz[y]ně.', VS('Ruzyně', 'Z')),
  s('Večer jsme se dívali na f[!i]lm.', NE('film')),
  s('Na závodech jsem z[!í]skal medaili.', NE('získat'))]),
]
LETTERS = [(n, OB[i][1] + add) for i, (n, add) in enumerate(LETTERS)]

# ---------- doplňky k textům úrovně 2 (každý +10 míst) ----------
TEXT_ADD = [
 ' ' + s('Druhý den ráno b[y]lo na náměstí zase plno. Kupci nabízeli m[ý]dlo, tvrdý sýr a sušené b[y]linky. Jeden obchodník chválil své v[!í]no, ale nikdo ho nekupoval. Malý chlapec utekl mamince a sl[y]šel ji volat až z druhé strany trhu. Kovář zase b[!i]l do železa a z dílny se ozývalo s[y]čení páry. Večer se nad městem bl[ý]skalo, a tak prodavači rychle balili zboží. Kdo nestihl odejít, schoval se pod stříšku a p[!i]l horký čaj. Na prázdném náměstí zůstala jen m[y]š, která hledala drobky.',
   VS('být (bylo)', 'B'), VS('mýdlo', 'M'), VS('bylina', 'B'), NE('víno'), VS('slyšet', 'L'), 'bil = tloukl (bít), nejde o existenci', VS('syčet', 'S'), VS('blýskat se', 'L'), 'pil = od pít, nepatří mezi vyjmenovaná slova', VS('myš', 'M')),
 ' ' + s('Mlynář v[y]šel z ml[ý]na a prohlížel škody. Na hrázi ležely spadlé větve a l[!i]stí. Synovi poradil, ať si vezme p[y]tel a sbírá do něj klestí. Chlapec b[y]l rád, že je bouřka pryč. V dálce sl[y]šeli zvonit kostelní zvon. Na louce za mlýnem se znovu pásla kob[y]la. Večer mlynářka uvařila b[y]linkový čaj. Nad řekou kroužil netop[ý]r a mlynář se těšil, že bude mlýn zase m[!í]t dost práce.',
   VY('vyjít (vyšel)'), VS('mlýn', 'L'), NE('listí'), VS('pytel', 'P'), VS('být (byl)', 'B'), VS('slyšet', 'L'), VS('kobyla', 'B'), PR('bylinkový', 'bylina'), VS('netopýr', 'P'), 'mít = vlastnit, nejde o mytí (mýt)'),
 ' ' + s('Večer pastýř zahnal stádo dob[y]tka do ohrady. Pes v[y]l na měsíc a kob[y]ly neklidně frkaly. Pastýř se posadil k ohni a pozoroval, jak nad ním poletuje hm[y]z. Pak si vzpomněl na s[y]na, který odešel do města. Vytáhl z kapsy dřevěnou p[!í]šťalku a zahrál si. Kolem ohně se pl[!í]žila liška, ale pes ji hned v[y]čenichal. Pastýř se zasmál, že je jeho pes b[y]střejší než liška. Ráno se probudil zpocený, protože v noci b[y]lo dusno.',
   PR('dobytek', 'být'), VS('výt (vyl)', 'V'), VS('kobyla', 'B'), VS('hmyz', 'M'), VS('syn', 'S'), NE('píšťalka'), NE('plížit se'), VY('vyčenichat'), VS('bystrý', 'B'), VS('být (bylo)', 'B')),
 ' ' + s('Venku jsme se posadili na lavičku a poslouchali, jak s[y]čí pára z termosky. Průvodce nám v[y]právěl o netop[ý]rech, kteří v jeskyni zimují. Někteří prý visí hlavou dolů celé měs[!í]ce. Spolužák se ptal, jestli v jeskyni žijí i m[y]ši. Průvodce odpověděl, že m[y]ši tu nejsou, ale na stěnách se třp[y]tí krystaly. Cestou k autobusu jsme sl[y]šeli zpívat s[ý]kory. Domů jsme se vrátili b[y]stře a plní zážitků.',
   VS('syčet', 'S'), VY('vyprávět'), VS('netopýr', 'P'), NE('měsíc'), VS('myš', 'M'), VS('myš', 'M'), VS('třpytit se', 'P'), VS('slyšet', 'L'), VS('sýkora', 'S'), PR('bystře', 'bystrý')),
 ' ' + s('Na jaře babička seje mrkev a petržel a sází cibul[!i]. Z keřů sbírá b[y]linky a suší je na půdě. Dědeček jí pomáhá v[y]trhávat plevel a m[y]slí si, že je z ní skvělá zahradnice. Mezi záhony se občas objeví s[y]sel, ale rychle zmizí v noře. Na plotě sedává s[ý]kora a pozoruje hm[y]z. Večer babička m[y]je konve a nářadí. Vnoučata jí slíbila, že už nebudou pl[ý]tvat vodou, a b[y]la to pravda.',
   NE('cibule (cibuli)'), VS('bylina', 'B'), VY('vytrhávat'), VS('myslet', 'M'), VS('sysel', 'S'), VS('sýkora', 'S'), VS('hmyz', 'M'), VS('mýt (myje)', 'M'), VS('plýtvat', 'L'), VS('být (byla)', 'B')),
 ' ' + s('O víkendu b[y]l led už silný. Na rybníku jsme brusl[!i]li až do tmy. Někdo si přinesl hokejku a puk. Tatínek nás v[ý]slovně varoval, ať nejezdíme k místu, kde v[y]věrá pramen. Tam je led tenký a mohl by povolit. Malá sestra se bála a tiše vzl[y]kala, ale pak se rozjela. Na břehu jsme si dali horký čaj s medem a s[ý]rový chléb. Pozorovali jsme, jak se na ledě třp[y]tí slunce. Domů jsme se vrátili b[y]stře, protože začalo sněžit. Večer jsme sl[y]šeli, jak led na rybníce praská. Bratr se v[y]koupal v horké vaně a usnul.',
   VS('být (byl)', 'B'), NE('bruslit'), VY('výslovně'), VY('vyvěrat'), VS('vzlykat', 'L'), VS('sýrový (sýr)', 'S'), VS('třpytit se', 'P'), PR('bystře', 'bystrý'), VS('slyšet', 'L'), VY('vykoupat se')),
 ' ' + s('Obránci pak opravili hradby a v[y]čistili příkop. Kovář b[!i]l do železa a kul nové meče. Ženy s[y]paly do mlýnků obilí a mlely mouku. Kastelán m[y]slel na to, aby měl hrad dost zásob. Do sklepa nanosili p[y]tle s moukou a sudy s v[!í]nem. Na nádvoří se pásla kob[y]la a kolem poletoval hm[y]z. Večer se všichni obyvatelé sešli ve velké s[!í]ni. Král jim poděkoval, že b[y]li stateční.',
   VY('vyčistit'), 'bil = tloukl (bít), nejde o existenci', VS('sypat', 'S'), VS('myslet', 'M'), VS('pytel', 'P'), NE('víno'), VS('kobyla', 'B'), VS('hmyz', 'M'), NE('síň'), VS('být (byli)', 'B')),
 ' ' + s('Druhý den nás bolela l[ý]tka i stehna. Tatínek se smál, že jsme jako slep[ý]ši na slunci. Mamka nám dala mast a radila, ať pijeme hodně vody a nepl[ý]tváme silami. Odpoledne jsme si s bratrem um[y]li kola a namazali řetězy. Pak jsme v[y]mysleli novou trasu kolem Ruz[y]ně. Bratr tvrdil, že bude jezdit nejrychleji, ale pak se zm[ý]lil v cestě. Nakonec jsme b[y]li doma dřív než on a b[y]li jsme na sebe p[y]šní.',
   VS('lýtko', 'L'), VS('slepýš', 'P'), VS('plýtvat', 'L'), VS('mýt (umyli)', 'M'), VY('vymyslet'), VS('Ruzyně', 'Z'), VS('mýlit se', 'M'), VS('být (byli)', 'B'), VS('být (byli)', 'B'), VS('pyšný', 'P')),
 ' ' + s('Na konci hodiny nám učitelka ukázala v[y]cpaného v[ý]ra a s[ý]čka. Spolužačka si m[y]slela, že sovy jedí jen m[y]ši. Učitelka řekla, že ano, a že sovy b[y]vají v noci velmi tiché. Pak nám rozdala list s obrázky hm[y]zu. Měli jsme podle obrázků poznat čmeláka a l[!i]šaje. Já jsem si spletl motýla s můrou a zm[ý]lil jsem se. Na konci zazvonilo a všichni jsme b[y]li rádi, že je přestávka.',
   VY('vycpaný'), VS('výr (sova)', 'V'), VS('sýček', 'S'), VS('myslet', 'M'), VS('myš', 'M'), PR('bývat', 'být'), VS('hmyz', 'M'), NE('lišaj'), VS('mýlit se', 'M'), VS('být (byli)', 'B')),
 ' ' + s('Druhý den jsme v[y]balovali krabice. Babička nám přinesla koláč a s[ý]r. Brácha si v pokoji pověsil na zeď obraz v[ý]ra. Pak jsme šli prozkoumat okolí našeho nového b[y]tu. Kousek od domu je park s v[y]sokými stromy, kde s[y]čí kropicí hadice. Na lavičce tam sedává pan Novák, náš nový soused, a krmí s[ý]kory. Řekl nám, že v domě b[y]dlí přes čtyřicet let. Prý si tu b[y]stře zv[y]kneme.',
   VY('vybalovat'), VS('sýr', 'S'), VS('výr (sova)', 'V'), PR('byt', 'bydlet'), VS('vysoký', 'V'), VS('syčet', 'S'), VS('sýkora', 'S'), VS('bydlet', 'B'), PR('bystře', 'bystrý'), VS('zvykat', 'V')),
]

# ---------- smíšená cvičení: +10 míst ----------
EASY_ADD = [
 [s('Myslivec viděl b[y]strou v[y]dru.', VS('bystrý', 'B'), VS('vydra', 'V')),
  s('Babička m[y]la okna.', VS('mýt (myla)', 'M')),
  s('Na krmítko přiletěla s[ý]kora.', VS('sýkora', 'S')),
  s('Kůň si poranil kop[y]to.', VS('kopyto', 'P')),
  s('V zimě jezdíme na l[y]žích.', VS('lyže', 'L')),
  s('Vlak přijede brz[y].', VS('brzy', 'Z')),
  s('Naše rodina b[y]dlí na vsi.', VS('bydlet', 'B')),
  s('Na louce bzučel hm[y]z.', VS('hmyz', 'M')),
  s('V kuchyni s[y]čela pára.', VS('syčet', 'S'))],
 [s('Ve ml[ý]ně mleli obilí.', VS('mlýn', 'L')),
  s('Pes v[y]l na měsíc.', VS('výt (vyl)', 'V')),
  s('Na stole ležel kousek s[ý]ra.', VS('sýr', 'S')),
  s('Tatínek nesl p[y]tel brambor.', VS('pytel', 'P')),
  s('Učíme se cizí jaz[y]k.', VS('jazyk', 'Z')),
  s('B[y]lo to krásné odpoledne.', VS('být (bylo)', 'B')),
  s('Ve sklepě žila m[y]š.', VS('myš', 'M')),
  s('Na obloze se bl[ý]skalo.', VS('blýskat se', 'L')),
  s('Před domem stála v[y]soká bříza.', VS('vysoký', 'V')),
  s('Bratr se m[ý]lil.', VS('mýlit se', 'M'))],
 [s('Kočka s[y]čela na psa.', VS('syčet', 'S')),
  s('Netop[ý]r spal hlavou dolů.', VS('netopýr', 'P')),
  s('Dědeček m[y]slí na mládí.', VS('myslet', 'M')),
  s('Kluci v[ý]skali radostí.', VS('výskat', 'V')),
  s('Pastýř hlídal stádo dob[y]tka.', PR('dobytek', 'být')),
  s('Z kamen unikal pl[y]n.', VS('plyn', 'L')),
  s('Jak se naz[ý]vá tvůj pes?', VS('nazývat', 'Z')),
  s('Babička vaří čaj z b[y]lin.', VS('bylina', 'B')),
  s('S[y]n pomáhal tátovi.', VS('syn', 'S')),
  s('Na stromě houkal v[ý]r.', VS('výr (sova)', 'V'))],
 [s('V koupelně leží m[ý]dlo.', VS('mýdlo', 'M')),
  s('Na hory jedeme s l[y]žemi.', VS('lyže', 'L')),
  s('Na pastvě se pásla kob[y]la s hříbětem.', VS('kobyla', 'B')),
  s('Pes si na nový domov rychle zv[y]kl.', VS('zvykat', 'V')),
  s('Kluk p[y]šně ukázal vysvědčení.', VS('pyšný', 'P')),
  s('Ruz[y]ně je pražské letiště.', VS('Ruzyně', 'Z')),
  s('Po jídle jsem byl s[y]tý.', VS('sytý', 'S')),
  s('Na stráni rostl pel[y]něk.', VS('pelyněk', 'L')),
  s('Na řece se objevila v[y]dra.', VS('vydra', 'V')),
  s('Před obědem si m[y]jeme ruce.', VS('mýt (myjeme)', 'M'))],
 [s('Na poli zahvízdal s[y]sel.', VS('sysel', 'S')),
  s('Včely sbírají p[y]l.', VS('pyl', 'P')),
  s('Malý b[ý]k se pásl na louce.', VS('býk', 'B')),
  s('Holčička tiše vzl[y]kala.', VS('vzlykat', 'L')),
  s('Za průjezd se platilo m[ý]to.', VS('mýto', 'M')),
  s('Pes vyplázl jaz[y]k.', VS('jazyk', 'Z')),
  s('Mlynář s[y]pal obilí.', VS('sypat', 'S')),
  s('Kráva žv[ý]kala trávu.', VS('žvýkat', 'V')),
  s('M[y] jsme vyhráli!', VS('my', 'M')),
  s('V lese jsme sbírali b[y]linky.', VS('bylina', 'B'))],
 [s('Pod kamenem žil slep[ý]š.', VS('slepýš', 'P')),
  s('Po dešti b[y]lo venku mokro.', VS('být (bylo)', 'B')),
  s('Na stole stál talíř se s[ý]rem.', VS('sýr', 'S')),
  s('Myslivec zam[y]kal chatu.', VS('zamykat', 'M')),
  s('Nemocný těžko pol[y]kal.', VS('polykat', 'L')),
  s('Vstávej brz[y]!', VS('brzy', 'Z')),
  s('V[y]dra lovila ryby.', VS('vydra', 'V')),
  s('Hm[y]z se schoval pod listí.', VS('hmyz', 'M')),
  s('S[ý]kora klovala semínka.', VS('sýkora', 'S')),
  s('Kluci hlasitě v[ý]skali.', VS('výskat', 'V'))],
 [s('Kůň klop[ý]tal na kamenech.', VS('klopýtat', 'P')),
  s('Bratr b[y]dlí v Praze.', VS('bydlet', 'B')),
  s('Venku je s[y]chravo.', VS('sychravý', 'S')),
  s('Pes začal v[ý]t.', VS('výt', 'V')),
  s('Zahrada je plná hm[y]zu.', VS('hmyz', 'M')),
  s('Na kopci stál starý ml[ý]n.', VS('mlýn', 'L')),
  s('Jak se to naz[ý]vá?', VS('nazývat', 'Z')),
  s('Nepl[ý]tvej jídlem!', VS('plýtvat', 'L')),
  s('Na ořešáku seděl s[ý]ček.', VS('sýček', 'S')),
  s('Tatínek se m[ý]lil v cestě.', VS('mýlit se', 'M'))],
 [s('Myslivec chytil p[y]tláka.', PR('pytlák', 'pytel')),
  s('Lékař mi prohlédl l[ý]tko.', VS('lýtko', 'L')),
  s('B[y]l to hezký den.', VS('být (byl)', 'B')),
  s('Ráno jsme vstávali brz[y].', VS('brzy', 'Z')),
  s('Dítě se umylo m[ý]dlem.', VS('mýdlo', 'M')),
  s('Na krmítku se střídaly s[ý]kory.', VS('sýkora', 'S')),
  s('V[y]soký strom se kýval ve větru.', VS('vysoký', 'V')),
  s('Kráva dlouho žv[ý]kala.', VS('žvýkat', 'V')),
  s('M[y] jsme už hotovi.', VS('my', 'M')),
  s('Kůň měl na p[y]sku bílou skvrnu.', VS('pysk', 'P'))],
 [s('Na náb[y]tku ležel prach.', PR('nábytek', 'být')),
  s('S[y]n se vrátil domů.', VS('syn', 'S')),
  s('Netop[ý]ři létají v noci.', VS('netopýr', 'P')),
  s('Kočka chytila m[y]š.', VS('myš', 'M')),
  s('Kávu jsme semleli v ml[ý]nku.', PR('mlýnek', 'mlýn')),
  s('V[y]dra plavala proti proudu.', VS('vydra', 'V')),
  s('Letadlo přistálo v Ruz[y]ni.', VS('Ruzyně', 'Z')),
  s('Náš pes je b[y]strý.', VS('bystrý', 'B')),
  s('Pták čep[ý]řil peří.', VS('čepýřit se', 'P')),
  s('Kamarádi m[y]sleli, že vyhrají.', VS('myslet', 'M'))],
 [s('Kolem nás pl[y]nula řeka.', VS('plynout', 'L')),
  s('Na pastvě se pásl b[ý]k.', VS('býk', 'B')),
  s('Ve v[y]soké trávě se schoval zajíc.', VS('vysoký', 'V')),
  s('Na pečivu byl s[ý]r.', VS('sýr', 'S')),
  s('Dědeček byl p[y]šný na vnuka.', VS('pyšný', 'P')),
  s('Mluvíme českým jaz[y]kem.', VS('jazyk', 'Z')),
  s('Na zahradě s[y]čel had.', VS('syčet', 'S')),
  s('Maminka m[y]la nádobí.', VS('mýt (myla)', 'M')),
  s('Na louce se pásl dob[y]tek.', PR('dobytek', 'být')),
  s('Sl[y]šeli jsme hrom.', VS('slyšet', 'L'))],
]
HARD_NEW = [
 s('Kovář b[!i]l do železa a b[!y]l celý zpocený.', 'bil = tloukl (bít)', 'byl = existoval (být)'),
 s('Nad řekou houkal v[!ý]r a ve vodě se točil v[!í]r.', 'výr = sova, vyjmenované slovo po V', 'vír = točící se voda, nepatří mezi vyjmenovaná slova'),
 s('V laboratoři zapáchala s[!í]ra.', NE('síra')),
 s('Na stěně v[!i]sel obraz.', NE('viset')),
 s('Zab[y]dleli jsme se v novém b[y]tě.', PR('zabydlet se', 'bydlet'), PR('byt', 'bydlet')),
 s('Mobil se nab[!í]jí přes noc.', 'nabíjet = od bít (nabít baterii)'),
 s('Vojáci dob[!y]li hrad.', 'dobyli = zmocnili se (dobýt, příbuzné s být)'),
 s('Telefon se dob[!i]l.', 'dobil = nabil baterii (dobít, od bít)'),
 s('Po válce se lidé vrátili do svých ob[y]dlí.', PR('obydlí', 'bydlet')),
 s('Kouř ničí pl[!í]ce.', NE('plíce')),
 s('Malý bratr l[!í]zal l[!í]zátko.', NE('lízat'), NE('lízátko')),
 s('Ml[y]nář sypal obilí.', PR('mlynář', 'mlýn')),
 s('Král v[y]sl[y]šel prosbu poddaných.', VY('vyslyšet'), VS('slyšet', 'L')),
 s('Ten film nedává sm[y]sl.', PR('smysl', 'myslet')),
 s('Dívka měla červené l[!í]ce.', NE('líce')),
 s('Škola je bl[!í]zko.', NE('blízko')),
 s('Táta řezal dřevo p[!i]lou.', NE('pila')),
 s('Růže p[!í]chá.', NE('píchat')),
 s('Učitelka kop[!í]rovala testy.', NE('kopírovat')),
 s('Kluk zp[y]toval svědomí.', VS('zpytovat', 'P')),
 s('Nemocný s[!í]pavě dýchal.', NE('sípat')),
 s('Mouku jsme prosévali s[!í]tem.', NE('síto')),
 s('Hosté čekali ve vstupní s[!í]ni.', NE('síň')),
 s('Pavouk upletl s[!í]ť.', NE('síť')),
 s('V[y] to v[!í]te nejlépe.', VS('vy', 'V'), 'víte = od vědět, nepatří mezi vyjmenovaná slova'),
 s('Babička v[!i]la věnec.', 'vila = od vít (splétat), nejde o výt'),
 s('Kluk si v[y]vrtl kotník.', VY('vyvrtnout')),
 s('V[!í]tr ohýbal stromy.', NE('vítr')),
 s('Učitel nás v[y]z[ý]val k odpovědi.', VY('vyzývat'), PR('vyzývat', 'nazývat')),
 s('Na hodině jsem z[!í]val.', NE('zívat')),
 s('Teta bydlí v Přib[y]slavi.', VS('Přibyslav', 'B')),
 s('Smetana se narodil v Litom[y]šli.', VS('Litomyšl', 'M')),
 s('Pampeliška měla bílé chm[ý]ří.', VS('chmýří', 'M')),
 s('Vítr dm[ý]chal oheň.', VS('dmýchat', 'M')),
 s('Na místě se nachom[ý]tl svědek.', VS('nachomýtnout se', 'M')),
 s('Auto dostalo sm[y]k.', PR('smyk', 'smýkat')),
 s('Loď obeplula m[y]s.', VS('mys', 'M')),
 s('Dědeček je úplně l[y]sý.', VS('lysý', 'L')),
 s('Pod kůrou stromu je l[ý]ko.', VS('lýko', 'L')),
 s('Ten kraj sl[y]ne vínem.', VS('slynout', 'L')),
 s('Na posteli ležel pl[y]šový medvídek.', VS('plyš', 'L')),
 s('Na stepi rostl kav[y]l.', VS('kavyl', 'V')),
 s('Na chodbě byl velký pov[y]k.', VS('povyk', 'V')),
 s('Myslivec měl malé v[y]žle.', VS('vyžle', 'V')),
 s('Dívka se p[ý]řila studem.', VS('pýřit se', 'P')),
 s('Napiš do formuláře své b[y]dliště.', PR('bydliště', 'bydlet')),
 s('V trávě cvrlikala kob[y]lka.', PR('kobylka', 'kobyla')),
 s('Na Velikonoce máme starý ob[y]čej.', VS('obyčej', 'B')),
 s('Liška si našla nový příb[y]tek.', VS('příbytek', 'B')),
 s('Pes l[!í]že misku.', NE('lízat')),
 s('Než budeš m[!í]t večeři, m[!y]j si ruce.', 'mít = vlastnit, nejde o mytí', 'myj = od mýt (umývat)'),
 s('Nesmíš b[!í]t mladšího bratra, musíš b[!ý]t hodný.', 'bít = tlouct', 'být = existovat, chovat se'),
 s('Pes p[!i]l vodu a včela sbírala p[y]l.', 'pil = od pít', VS('pyl', 'P')),
 s('Pes sl[!í]dil po stopě.', NE('slídit')),
 s('Postupně nab[y]l sebevědomí.', 'nabýt = získat, příbuzné s být'),
 s('Hodiny odb[!i]ly poledne.', 'odbily = od bít (údery hodin)'),
 s('V Praze jsme pob[y]li tři dny.', 'pobýt = zůstat, příbuzné s být'),
 s('Květiny us[y]chaly.', VS('usychat', 'S')),
 s('Na dvoře se pásl dob[y]tek a kolem poletoval hm[y]z.', PR('dobytek', 'být'), VS('hmyz', 'M')),
 s('Strýc pracuje jako m[y]slivec a b[y]dlí v hájovně.', PR('myslivec', 'myslet'), VS('bydlet', 'B')),
]
# staré úroveň-1 sady 8–10 (příbuzná, stejně znějící, mix) se přesouvají do pokročilých mixů
HARD_OLD = [x for k in (7, 8, 9) for x in OB[k][1]]

from parse import parse as _p
def _n(items): return sum(1 for x in items for k, v in _p(x) if k == 'g')
def _ch(items): return sum(bool(v.get('ch')) for x in items for k, v in _p(x) if k == 'g')
order = sorted(range(len(MIX)), key=lambda i: (_ch(MIX[i][1]), sum(len(x) for x in MIX[i][1]), i))
EASY_IDX, HARD_IDX = sorted(order[:10]), sorted(order[10:])

def letter(sent):
    m = re.search(r'(.)\{', sent)
    return m.group(1).lower() if m else ''
def spread(items, seed):
    """Promíchá věty tak, aby dvě sousední neměly stejné písmeno."""
    rnd = random.Random(seed); items = items[:]; rnd.shuffle(items)
    out = []
    while items:
        for i, x in enumerate(items):
            if not out or letter(x) != letter(out[-1]):
                out.append(items.pop(i)); break
        else:
            out.append(items.pop(0))
    return out

MIXE = []
for j, i in enumerate(EASY_IDX):
    it = list(MIX[i][1]) + EASY_ADD[j]
    assert _n(it) == 20, (j, _n(it))
    MIXE.append(('Mix %d' % (j + 1), spread(it, j), i))

pool = sorted(HARD_NEW + HARD_OLD, key=lambda x: -_ch([x]))
sets = [list(MIX[i][1]) for i in HARD_IDX]
for x in pool[:]:
    open_ = [k for k in range(10) if _n(sets[k]) + _n([x]) <= 20]
    if not open_: continue
    k = min(open_, key=lambda k: (_ch(sets[k]) if _ch([x]) else 0, _n(sets[k])))
    sets[k].append(x); pool.remove(x)
MIXH = []
for j, i in enumerate(HARD_IDX):
    assert _n(sets[j]) == 20, (j, _n(sets[j]))
    MIXH.append(('Mix %d' % (j + 1), spread(sets[j], 50 + j), i))
LEFT = pool


TEXTS = [(n, x + TEXT_ADD[i], i) for i, (n, x) in enumerate(OA)]
LETTERS = [(n, spread(it, 200 + i)) for i, (n, it) in enumerate(LETTERS)]
