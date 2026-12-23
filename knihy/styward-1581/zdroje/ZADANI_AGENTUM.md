# Společné zadání pro agenty – Thomas Styward, The Pathwaie to Martiall Discipline (Londýn 1581)

Kniha `knihy/styward-1581`. Nejdřív přečti `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` § 2, `kniha.yaml`
(`poznamky_k_prekladu`), přehled glosáře `python -I nastroje/glosar_io.py knihy/styward-1581` a vzorové strany
`strany/venovani-2.yaml`, `verse.yaml` a `001.yaml`. Originál je ANGLICKY; pole `de` = anglický text (historický název
pole), `{Termín}` v `cs` = anglický tvar z `de`. Terminologickým vzorem jsou `knihy/smythe-1590` a `knihy/barret-1598`.

## Předloha: dvě vydání, platí sken prvního
- **Závazný je sken vydání 1581.** Text je švabachem/frakturou („black letter“), nadpisy a tabulky antikvou.
- `zdroje/tcp/NNNN.txt` (NNNN = sken na 4 číslice) je ruční přepis vydání **1582**, které první přetiskuje stranu po
  straně. Je to předloha k opravování: liší se skoro v každém řádku pravopisem (y/ie, maie/may, hee/he, &/and, Maister/
  Master, péeces/peeces), interpunkcí a místy slovem nebo číslem. **Každý řádek porovnej se skenem a `de` uprav podle něj.**
- **Hranice stran se liší až o několik řádků.** Kde strana 1581 začíná a končí, určuje sken; chybějící řádky najdeš na
  konci předchozího nebo začátku následujícího souboru TCP.
- Značky v TCP: `# ` nadpis, `⟦MARG: …⟧` marginálie, `[OBRAZEC]`, `[TABULKA]`, `[…]` nečitelné místo (dočti ze skenu).
  Strany 22 a 23 (sken 29, 30), předmluvy, tabule a závěrečný obsah v TCP nejsou: přepiš je ze skenu.
- Liší-li se vydání významem (jiné slovo, číslo, vynechaná věta), platí 1581 a rozdíl uveď v poznámce „Druhé vydání má …“.
  Zjevnou tiskovou chybu 1581 nech v `de` a vysvětli poznámkou. Rozdíly jen v pravopisu nikam nepiš.
- **Převod stran na skeny** je v `kniha.yaml` → `sken.poznamka`. Pole `id`, `list`, `strana`, `sken` neměň.
- **Skeny ke stažení:** hlavní exemplář
  `https://iiif.archive.org/iiif/bim_early-english-books-1641-1700_the-path-waie-to-martial_styward-thomas_1581%24<sken>/full/1600,/0/default.jpg`,
  druhý exemplář téhož vydání, mnohem čistší, ale jen do str. 122 (čísla snímků tamtéž v `sken.poznamka`)
  `https://iiif.archive.org/iiif/bim_early-english-books-1475-1640_the-pathwale-to-martiall_styward-thomas_1581%24<snímek>/full/1600,/0/default.jpg`.
  Pro čtení řež stranu na 2–3 vodorovné pruhy s překryvem. OCR archivu je nepoužitelné.

## Přepis `de`
- Pravopis tisku (u/v, i/j, koncová -e, -ie). `VV/vv` → w, `ſ` → s. Ligaturu „ee“ s čárkou (féeld, séeke) piš `ee`.
  Zkratky rozepiš: thẽ → them/then podle smyslu, cõmon → common, `y` s nadepsaným e → the, s nadepsaným t → that,
  `w` s nadepsaným t/c → with/which. `&` ponech. Kurzívu neznač. Iniciálu spoj se slovem („THe“ → „The“).
- Čísla přesně podle tisku: „iii.C.“, „.25.“, „12, or 14, score“.
- Vynech číslo strany, živé záhlaví („The first Booke of“ / „Martiall discipline.“), signaturu a kustodu. Slovo rozdělené
  přes hranici stran patří celé na stranu, kde končí. Pokračující odstavec má `pokracovani: true`.

## Struktura
- **Úroveň 1** jen: titul, věnování, předmluva, verše, str. 1 („Of the electing of the Generall“), začátek druhé knihy
  na str. 94, obsah (obsah-1 a začátek obsahu druhé knihy). **Úroveň 2** = nadpisy oddílů („Of the Generals office“, „The Corporals charge“, „How to
  imbattaile …“). **Úroveň 3** = nadpisy uvnitř oddílu (The Caleuers or Coriers, Archers, Silence, Obedience …) a nadpisy
  nad jednotlivými obrazci („The fift Battell“). Jiné nadpisy nevymýšlej.
- **Marginálie:** v `de` je nepiš do textu. K místu, vedle něhož stojí, dej v `cs` `[^n]` a do `poznamky` text
  `Marginálie: *<anglicky>* – <česky>` (blok `|-`). Pouhá pořadová slova na okraji („The second.“, „The third.“), která
  číslují odstavce a obrazce, jsou naopak součást textu: dej je na začátek příslušného odstavce (`The second. Sometimes …`,
  „Druhý. Někdy …“).
- **Číslované artikule** (str. 48–64) a pravidla (str. 148–151): každý artikul je samostatný odstavec, číslo na začátku
  podle tisku („2 Item, if …“ → „2. Dále, je-li …“).
- **Tabulky** (43, 112, 152–155) jako `tabulka`: jeden řádek = jeden údaj, svorky nahraď opakováním nebo sloupcem; první řádek
  = záhlaví (doplněné v `[]`). Čísla ověř výpočtem; početní nebo tiskovou chybu předlohy nech a vypiš v poznámce.
- **Obrazce šiků:** blok `obrazek` na místě, kde stojí v tisku, `soubor: obrazec-<id>.jpg` (druhý na téže straně
  `obrazec-<id>b.jpg`), s `popis`. Popis: co obrazec znázorňuje, počty řad a mužů v jednotlivých částech (spočítej je),
  význam písmen a překlad všech nápisů v obrazci (Voward – předvoj …). Písmena: C kapitán, L poručík, S šikovatel, D buben,
  F píšťala, A praporečník, s kalivrník, a lučištník, b sudličník, p pikenýr, h jezdec (viz str. 43). Text sázený kolem
  obrazce (nadpis, vysvětlivka) přepiš jako samostatný blok, nápisy uvnitř rámu patří do popisu. Nesedí-li obrazec s textem
  nebo s udaným počtem mužů, řekni to v poznámce.
- **Výřez obrazce vytvoř sám** z čistšího exempláře (do str. 122), jinak z hlavního: ořízni celý obrazec i s nápisy těsně kolem
  něj, narovnej, je-li viditelně šikmo, ulož jako JPEG ve stupních šedi, kvalita 80, šířka nejvýš 1200 px, do `obrazky/`.
  Výsledek vždy otevři a zkontroluj, že nic nechybí. Ozdobné lišty, iniciály a viněty nevyřezávej.

## Překlad
- Věrný a přirozený, plynulost „středně“. Styward píše dlouhá, místy rozpadlá souvětí (podmět se mění, věta nemá
  sloveso, „which“ navazuje volně). Rozděl je na přehledné věty a nutné doplňky dej do `[ ]`. Kde je věta porušená
  tak, že smysl je jen odhad, přelož nejpravděpodobnější výklad a dej poznámku.
- Falešní přátelé a dobové významy: *presently, immediatly* = ihned; *policie* = lest, důvtip; *let* = překážka; *without* =
  mimo, bez; *entertaine* = vzít do služby; *prest* = závdavek; *quarter* = ubytování, úsek; *straight* = soutěska; *discouer* =
  objevit, prozkoumat; *painfull* = pilný, vytrvalý; *want* = chybět; *fact* = čin; *discrete* = rozvážný; *furniture* = výstroj; *traine* = cvičit;
  *score* = dvacet [kroků]; *plat* = plán, půdorys, místo; *approch* = přiblížení k nepříteli; *sute / suting* = řadit podle druhu;
  *vnarmed* = bez zbroje; *sarrie / serue close* = sevřít se; *couch* = sklonit [píku]; *traile* = vléci [píku]; *indifferent* = nestranný.
- Čísla v `cs` arabsky, tisíce s mezerou (10 000); „iii.C.“ = 300.

## Terminologie této knihy
- *Generall* = generál; *Prince* = kníže, u anglických poměrů vladař; *Maister of the Campe* = polní maršálek; *Coronell* = plukovník; *Lieuetenant or
  Generall of horsemen* = poručík čili generál jízdy; *Treasurer* = pokladník; *Maister of the ordinance* = zbrojmistr;
  *great Sergeant / Sergeant maior* = nejvyšší šikovatel; *Sergeant (of the band)* = šikovatel; *Corporals of the fields* =
  polní kaprálové; *Corporal* = kaprál; *Disner* = desátník; *Prouost Martiall* = profous; *Pretor* = prétor; *Maister of the watch* = mistr hlídky;
  *Purueiour of the victuals* = proviantmistr; *fire Maister* = požární mistr; *Clarke or Notarie of the Court* = soudní
  písař; *common crier* = soudní vyvolávač; *Clarke of a Band* = písař setniny; *Minister / Preacher* = kaplan / kazatel.
- *company / band* = setnina; *Regiment* = pluk; *battell / battaile* = šik (vojska v poli), bitva, nebo hlavní voj (střední
  ze tří: *voward* předvoj – *battell* – *rereward* zadní voj) podle smyslu; *to imbattaile* = sešikovat; *aray* = pořadí, šik na pochodu;
  *ranke* = řada (vedle sebe), *file* = zástup (za sebou), *front* = čelo, *flanke* = bok; *wing* = křídlo; *sleeue* = rukáv.
- *quadrant (proportion), iust square* = čtverec, čtvercový šik; *hearse* = široký šik; *two-fold battell* = dvojnásobný šik;
  *Ring* = kruh, *Esse* = esíčko, *Snaile* = šnek; *Crosse* = křížový šik; *Moone* = půlměsíc; *Coronels charge* = velení plukovníka.
- *shot* = střelci (nebo výstřel); *Caliuer / Caleeuer* = kalivr nebo kalivrník; *Courrier / Corier* = currier (nesklonné v závorce, jinak
  „curriery“); *hargubusier* = arkebuzír; *Hargulater* = argoletýr; *Archer* = lučištník; *Bill / billman* = sudlice / sudličník;
  *Pike* = píka nebo pikenýr podle smyslu, *armed / vnarmed pikes* = pikenýři ve zbroji / bez zbroje; *Holbard* = halapartna; *Lance, launce* = kopí, kopiník;
  *men at armes* = kyrysníci; *murrion, burganet* = přilba; *Corslet* = půlzbroj; *Iacke* = kabátec.
- *campe* = ležení, tábor nebo vojsko podle smyslu; *watch word* = heslo; *watch and warde* = stráž a hlídka; *scoute* = zvěd; *ambush* = léčka.
- `{Termín}` jen u hesel glosáře, tvar přesně podle `de`, při prvním výskytu na straně. Chybějící tvar nebo heslo navrhni ve
  zprávě; glosář needituj.

## Poznámky
Stručné a jen tam, kde pomohou: osoby, bitvy, antické příklady, dobové reálie, sporná místa a významové rozdíly vydání.
Fakt si nevymýšlej; nejisté ztotožnění označ „snad“ nebo „patrně“ a uveď ve zprávě. Styward podle vlastních slov sbíral
z italských, německých a dalších autorů; shodu s jinou knihou edice (např. Machiavelli, Cataneo, Fronsberger) smíš uvést,
jen když konkrétní místo v jejích stranách najdeš, a to textem (autor, rok, list), ne `[[…]]`. Odkaz uvnitř této knihy: `[[080|str. 80]]`.
Poznámky s „: “ piš jako blok `|-`.

## Výstup
- Překladatel nastaví `stav: prelozeno`, revizor `zkontrolovano`; `overeno_clovekem` zůstává `false`.
- Pomocné soubory jen ve vlastní podsložce scratchpadu. Ukládej stranu po straně. Cizí strany jen čti. Necommituj.
- Na konci `python -I nastroje/over_strany.py knihy/styward-1581 <id …> --prisne` (0 chyb) a
  `python -I nastroje/over_glosar_odkazy.py knihy/styward-1581` (ve tvé dávce jen tvary, které navrhuješ doplnit).
- Zpráva `zdroje/kontrola/<preklad|revize>-<dávka>.md`: významové rozdíly vydání, nejistá čtení, sporná místa (EN + CS +
  důvod), nejistá fakta v poznámkách, chyby předlohy v počtech, návrhy hesel a tvarů (id, cs, anglické tvary, kategorie, pozn).

| Dávka | Strany | Obsah |
|---|---|---|
| A | 002–020 | generál, polní maršálek, pokladník, zbrojmistr, generál jízdy, plukovník, nejvyšší šikovatel (začátek) |
| B | 021–038 | nejvyšší šikovatel, polní kaprálové, rada, přísahy, úřady setniny |
| C | 039–056 | nižší úřady, výzbroj, body pro vojáky, artikule 1–35 |
| D | 057–073 | artikule 36–83, výcvik setniny, kruh, esíčko, šnek |
| E | 074–093 | šiky setniny až pěti set mužů |
| F | 094–112 | druhá kniha: střelci, lučištníci, šiky 600–1500 mužů, tabulka |
| G | 113–129 | šiky 2000 mužů, kříž, pochod, ležení |
| H | 130–147 | řeč generála, uspořádání bitvy, kořist, zajatci, příměří |
| I | 148–167 | pravidla války, tabulky kroků, závěrečná rozprava |
| J | tab-01 – tab-09, obsah-1 – obsah-4 | skládané tabule a závěrečný obsah |
