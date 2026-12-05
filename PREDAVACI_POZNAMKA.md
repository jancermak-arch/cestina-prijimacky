# Web „Čeština na přijímačky“ – předávací poznámka pro nové vlákno

## Kde co je
- Web (soukromý artefakt): https://claude.ai/artifact/3h5wQ59vmAcCYNn9tTqgVB  (slug 15cb123a-768c-40fa-9775-a7180d3e2a5e)
- PDF na Disku: složka „Pracovní listy pravopis (PDF)“ https://drive.google.com/drive/folders/1QQJBd2dCtflDSj4wM6UOb4KEccuxa2D7
  - PRA-01 (40 cvičení): https://drive.google.com/drive/folders/1K4LtnLUMDT5Oidj8FW4PTKygldMWIdei
  - Starší verze: https://drive.google.com/drive/folders/1YWkWp9SuvGfHC9wHBFj1fZ9dzBizM3xT
- Checklist CERMAT (Google Sheets) je hotový, není součástí tohoto vlákna.

## Stav
- Oblasti: Pravopis hotový (10 témat PRA-01–PRA-10), ostatní oblasti (Mluvnice, Sloh, Práce s textem, Literatura, Test CERMAT) zatím „Připravujeme“.
- PRA-01 Vyjmenovaná slova = NOVÝ FORMÁT (schválený vzor):
  - Úroveň 1: 10 cvičení × 10 vět (Po B, L, M, P, S, V, Z a F, příbuzná, stejně znějící, mix)
  - Úroveň 2: 10 souvislých textů × 10 mezer
  - Smíšená vyjmenovaná slova: 20 cvičení × 10 vět (+ dlaždice na stránce Pravopis)
  - každé cvičení = vlastní PDF (zadání + kontrola se zdůvodněním a chytáky)
- PRA-02 až PRA-10 = PŘEVEDENO DO NOVÉHO FORMÁTU (4. 12. 2026): úroveň 1 = 10 tematických cvičení × 10 vět, úroveň 2 = 10 textů × 10 mezer; PRA-10 v korekturním formátu (věty s 1 chybou / texty s 10 chybami).
  - PDF ve složkách „PRA-0X Název – 20 cvičení“ (ID složek: zdroje/folders.py, ID souborů: zdroje/pdfids_sets.py)
  - Původní 2 PDF na téma (starý formát) zatím leží v hlavní složce, web na ně už neodkazuje – lze přesunout do „Starší verze“.

## Pravidla, na kterých jsme se dohodli
- i/y doplňovat jen po obojetných souhláskách (b, f, l, m, p, s, v, z); nedávat lehké případy (mladí, jarní…).
- Každé cvičení 10 doplňovaných míst; každá sada/cvičení ve vlastním souboru; písmo 12 pt.
- Písmo OpenDyslexic (web i PDF), komiksový vzhled.
- Chytáky označovat vykřičníkem / „CHYTÁK“, ke každé odpovědi zdůvodnění.
- Zatím nic nesdílet (web ani složky), až bude vše hotové.
- Videa jsou jen u PRA-01; konkrétní odkazy Umíme česky jen u PRA-01.

## Zdrojové soubory (složka zdroje/)
- content.py – obsah všech témat (výklad, staré úrovně 1/2, odkazy); formát mezery {odpověď|možnosti/oddělené|zdůvodnění}, „!“ = chyták; korektura [[chybně>správně|proč]]
- sets_pra01.py, mix_pra01.py – nová cvičení PRA-01
- sets_pra02.py … sets_pra10.py – nová cvičení PRA-02 až PRA-10 (B = úroveň 1, A = úroveň 2); sets_all.py je načte
- make_sets_all.py – PDF pro PRA-02 až PRA-10 (python3 make_sets_all.py [PRA-0X]); check.py – kontrola počtu míst a odpovědí (python3 check.py 02 … 10)
- parse.py, make_pdf.py, make_sets_pdf.py – generování PDF (ReportLab, fonts/OD-400.ttf, OD-700.ttf)
- template.html + build_web.py – stavba webu (fonty fonts/od2-*.woff2 se vkládají do HTML); pdfids.py = ID PDF na Disku


## Rozbor po kontrole (4. 12. 2026)
- Po kliknutí na Zkontrolovat se u všech témat zobrazí rozbor podle dovedností. Za dovednost se bere cvičení úrovně 1 daného tématu (např. „Po B“, „Vzor muž“).
- Zařazení každého místa / chyby určuje zdroje/cats.py (pravidla podle zdůvodnění; u PRA-01 podle písmene před mezerou). Kontrola zařazení: python3 testcats.py [-v].
- Doporučí 2 nejslabší dovednosti s tlačítkem na příslušné cvičení úrovně 1 a jeho PDF; u PRA-10 navíc odkaz na téma PRA-01 až PRA-09.
- Souhrn za všechna zkontrolovaná cvičení v tématu se drží jen v paměti stránky, nic se neukládá.

## Úvodní strana tématu (4. 12. 2026)
- #PRA-0X = úvodní strana tématu: hero + bubliny „Co tu najdeš“ (Výklad, Procvičování, Pracovní listy PDF, Online cvičení, Videa – videa jen pokud existují).
- Každá část má vlastní adresu a zobrazuje jen sebe: #PRA-0X-vyklad, -cviceni, -pdf, -online, -videa (#PRA-01-mix otevře smíšená cvičení). Nahoře i dole tlačítko „← Zpět na úvodní stránku“.
- Jediné prokliky mimo část jsou z rozboru v Procvičování: „Přečíst výklad“ (#…-vyklad) a u PRA-10 odkaz na procvičování příslušného tématu (#PRA-0X-cviceni).

## PRA-02 Výklad = infografika z Canvy (4. 12. 2026)
- Sekce Výklad u PRA-02 zobrazuje místo bublin infografiku (postup ve 3 krocích, tabulka rodů a vzorů, chytáky v lesích / s penězi / s Francouzi / se Španěly / s Italy).
- Canva design: https://www.canva.com/d/CJ2DBNvp1hVvdPx (strana 2; strana 1 je prázdná).
- Soubor: zdroje/img/pra02_vyklad.jpg (zatím jen náhled 424 × 600 px). Až bude export ve vyšším rozlišení, přepiš tento soubor a spusť build_web.py.
- build_web.py: d['vyklad_img'] (base64) pro PRA-02; template.html: větev t.vyklad_img v sekci Výklad, CSS .infog, alt text s celým obsahem.
- Původní textové bubliny PRA-02 zůstaly v content.py (nepoužívají se).
- Artefakt verze 1796411948-10cc.

## Nová struktura Procvičování PRA-02 a PRA-01 (4. 12. 2026, verze artefaktu 1796412749-f95c)
- Sady mají pole grp (skupina v nabídce), plain (štítek bez čísla, např. „Mix 3“) a volitelně task (vlastní zadání). Šablona: funkce groups() a setLabel(); úroveň 3 zrušena, #PRA-0X-mix otevře první smíšené cvičení úrovně 1.
- PRA-02 (sets_pra02v2.py, PDF ID v pdfids_pra02v2.py, PDF generuje make_pra02v2.py):
  - Úroveň 1: Podle rodů (4 cvičení: MŽ, MN, Ž, S) + Mix – lehčí slova (10).
  - Úroveň 2: Mix – těžší slova a chytáky (10): Francouzi, Španěly, Italy, Rusy, Araby, generály, admirály, penězi, v lesích, po polích, ve vsi, sůl, kosy (nástroj), podmět za slovesem.
  - Rozbor chyb (cats.pra02) třídí podle rodu → doporučí cvičení daného rodu.
  - 24 nových PDF ve složce PRA-02 na Disku. Původních 20 PDF PRA-02 je tam dál, ale web na ně už neodkazuje. sets_pra02.py se nepoužívá.
- PRA-01: z Pravopisu zmizela dlaždice MIX. Úroveň 1 = 10 cvičení podle řad + 10 smíšených (lehčí), úroveň 2 = 10 textů + 10 smíšených (víc chytáků). Rozdělení 20 smíšených podle počtu chytáků se počítá v build_web.py. PDF smíšených cvičení zůstala původní („Smíšená N“).

## 20 míst v každém cvičení – PRA-01 a PRA-02 hotovo (4. 12. 2026, verze 1796414145-d893)
- Každé doplňovací cvičení má 20 míst. PDF mají menší mezery mezi větami (písmo dál 12), zadání se vejde na 1. stranu.
- PRA-01: sets_pra01v2.py
  - Úroveň 1 „Podle písmen“ (7 sad: Po B … Po Z a F) + Mix 1–10.
  - Úroveň 2: 10 textů (prodloužené o 10 míst) + Mix 1–10.
  - Sady 8–10 (příbuzná, stejně znějící, mix) zrušené, jejich věty jsou v pokročilých mixech.
  - Funkce spread() zajišťuje, že dvě sousední věty nemají stejné písmeno.
  - Rozbor zná jen písmena (cats.pra01 bez kategorií 7 a 8).
- PRA-02: sets_pra02v3.py
  - Úroveň 1: Rod mužský (životný + neživotný), Rod ženský, Rod střední + Mix 1–10.
  - Úroveň 2: Mix 1–10, přidané do Břeclavi / ve Břeclavi / z Břeclavi, opravna obuvi, pánev, konev, ocel, mosaz, Litomyšl, Boleslav, pytel/kotel/cíl (vzor stroj), Srbové, Mongolové a další.
  - cats.pra02: 0 mužský, 1 ženský, 2 střední.
- Názvy PDF = názvy na webu: „PRA-0X Úroveň N – <název>.pdf“, v PDF „Úroveň … · <skupina> · <název>“.
  - PDF generuje make_v3.py.
  - ID souborů na Disku jsou ve v3_ids.json (60 souborů).
  - Starší PDF zůstala ve složkách PRA-01 a PRA-02, web na ně neodkazuje.
- ZBÝVÁ: PRA-03 až PRA-09 převést na 20 míst (stejný postup).

## Font webu: Lexend (4. 12. 2026, verze 1796414877-2c71)
- Web místo OpenDyslexic používá Lexend (Jan schválil podle ukázky). Soubory jsou v zdroje/fonts/lexend-latin(-ext)-400/700-normal.woff2 (z balíčku @fontsource/lexend) a vkládají se do stránky jako base64 (zástupné značky __LX_…__ v template.html).
- PDF zatím zůstávají v OpenDyslexic. Převod je na Janově rozhodnutí.

## Menší kódy témat (verze 1796415132-1a8b)
- Kód tématu v záhlaví (.hero .code) má 7 px, štítek na dlaždicích Pravopisu (.tile .num) 7 px. Dlaždice mají nahoře o 6 px větší odsazení, aby se štítek nepřekrýval s názvem.

## Chytáky vi- × vy- (verze 1796415881-d315)
- Cvičení Po V: přidané vyviklat, vinout se, vítězit; u vidět a viset nové zdůvodnění „kořen vi-, nejde o předponu“. Celkem 12 chytáků.
- Každý z 10 pokročilých mixů PRA-01 má jednu novou větu s vi- (viděli, visí, vinula, vyviklal, vítěz, vinula se, viklal, vítězí, viselo, uvidíš). Věty bez chytáku nahrazuje blok VI_NEW v sets_pra01v2.py.
- Výklad (rámeček „Předpona vy-/vý-“) uvádí chytáky vidět, viset, vinout, vítězit, víno, vítr a vyviklat.
- 11 PDF je nahraných znovu, předchozích 11 se stejnými názvy je v koši na Disku.

## Výklad Vyjmenovaných slov: komiksové obrázky z Canvy (5. 12. 2026, verze 1796490024-1d31)
- Chytáky vi- ve cvičeních jsou vrácené zpět (Jan je nechtěl). 11 PDF je nahraných znovu, ID jsou ve v3_ids.json.
- Karta „Předpona vy-/vý- × kořen vi-“ je obrázek (Canva DAHczBK9ve0, strana 2) se slovy vidět, viset, vinout, vítězit, víno, vítr a vyviklat.
- Tabulka „Stejně znějící dvojice“ je také obrázek (Canva DAHc4E5Gc7U, strana 2). Návrh DAHczApBV_E se nepovedl, nepoužívá se.
- Soubory: zdroje/img/pra01_vy.jpg a pra01_dvojice.jpg. Zatím jen náhledy v nízkém rozlišení, protože export z Canvy se odsud nedá stáhnout. Až Jan pošle PNG, přepiš tyto soubory a spusť build_web.py.
- V šabloně: figure.comic a .vyboxes (vše v jednom sloupci). Alt text obsahuje celý obsah obrázků. Když obrázek chybí, zobrazí se původní bublina a tabulka.

## Stejně znějící dvojice (PRA-01 Výklad) – HTML místo obrázku
- Obrázek z Canvy (DAHc4E5Gc7U) nahrazen nativní sekcí `.pairs` v template.html (kreslí se z pole PAIRS).
- Každý řádek: modré políčko s Y × růžové políčko s I, slovo 22 px (mobil 20 px), význam 15 px; bez komiksových prvků.
- Soubor img/pra01_dvojice.jpg se už nezobrazuje (zůstává jen jako přepínač `t.img_pairs`).
- Slova ve dvojicích jsou tlačítka: po kliknutí se pod slovem otevře okénko se 2 příklady vět (data PAIR_EX v template.html, klíč = slovo). Zavírá se křížkem, klávesou Esc, kliknutím mimo okénko nebo opětovným kliknutím na slovo.
- Pozor: celý skript v index.html je obalený blokem { … }, proto nový kód patří dovnitř bloku (ne až za něj).

## Štítek „Doporučujeme!“ u Procvičování
- Karta Procvičování (rozcestník tématu i boční panel) má šikmý červený komiksový štítek přes horní a pravou hranu: konstanta REC, třídy .has-rec a .rec v template.html. Platí pro všechna témata.

## Hodnocení výkonu a výraznější rozbor (všechna cvičení)
- Po kontrole se nahoře ukáže barevný pruh s procenty a slovním hodnocením (funkce evalBanner): 100 % / ≥85 % zelená, ≥70 % žlutá, ≥50 % oranžová, jinak červená + odkaz na výklad.
- V rozboru je nahoře žlutý rámeček „Na tohle se zaměř“ (třída .focus) s počtem chyb a tlačítky na procvičení; měřítka podle oblastí jsou až pod ním.

## Přijímací zkoušky – pravopis (#pravopis-prijimacky)
- Není to samostatná oblast na úvodní stránce: je to výrazná červená karta nahoře na stránce Pravopis (nad seznamem témat). Stará adresa #prijimacky přesměruje sem.
- Záměr: stejnou kartu „Přijímací zkoušky“ postupně přidat i do dalších oblastí (Mluvnice, Sloh…), každá s úlohami jen ze své oblasti.
- Data: zdroje/cermat.py (vkládá se do šablony jako __CER__ v build_web.py). Zápis chyby {chybně|správně}, každá chyba má kód tématu PRA-0X a vysvětlení.
- Typy úloh: vyber větu s chybou (16 úloh), vyber větu bez chyby (16), ANO/NE (8 × 4 věty), oprava textu (8 textů × 4 chyby).
- Sady: Podle typu úlohy (4 sady) + Cvičné testy 1–4 (každý 6 úloh = 12 bodů, jiné úlohy než v sadách podle typu).
- Rozbor sčítá chyby podle témat PRA-01…PRA-08 a odkazuje na jejich procvičování a výklad. Pořadí možností A–D je zamíchané pevným semínkem.

## 20 míst ve všech doplňovačkách – PRA-03 hotovo (5. 12. 2026)
- Nová cvičení: zdroje/sets_pra03_20.py (původních 10 + 10 nových vět; texty prodlouženy o 10 míst). sets_all.py načte `sets_praXX_20`, pokud existuje, jinak původní soubor.
- PDF: `python3 make_20.py PRA-03` → pdfsets/, seznam v jobs_20.json; ID na Disku v v3_ids.json pod klíči „PRA-03|u1|0“ … „PRA-03|u2|9“ (build_web je použije místo starých SETIDS).
- Názvy PDF = názvy na webu („PRA-03 Úroveň 1 – Ostatní pády.pdf“). Staré desetimístné PDF zůstávají ve složce na Disku, web na ně už neodkazuje.
- Zbývá: PRA-04 až PRA-09 stejným postupem.
