# Revize 2 – dávka R04 (029r–038v)

Strany: 029r 029v 030r 030v 031r 031v 032r 032v 033r 033v 034r 034v 035r 035v 036r 036v 037r 037v 038r 038v (20 stran, skeny 65–84).
Kontext jsem jen četl: 028v, 039r.
Všechny strany jsem prošel proti skenu BSB po pásech řádek po řádku. Výsledky kontrol:
- `over_strany.py … --prisne`: 20 stran, 0 chyb, 0 varování.
- `over_glosar_odkazy.py`: v dávce 0 nefunkčních odkazů. V celé knize zbývají 2, obě mimo dávku (010v).
- Každý `{…}` v dávce odpovídá tvaru, který se vyskytuje v `de`.

`stav: zkontrolovano`, `overeno_clovekem: false` (žádná strana dávky neměla `true`).

## Celková rozhodnutí
- **Homonymní odkazy jsem odstranil.** Šlo o tyto případy:

  | Tvar | Strana | Kam vedl (chybně) | Význam v textu |
  |---|---|---|---|
  | `{Rohr}` | 029v | hlaveň | ručnice |
  | `{zügen}` | 032v | tažení | kladkostroje |
  | `{Stäben}` | 033r | soudní hůl | tyče |
  | `{Böck}` | 033r | zvedací koza | podstavce hákovnic, srov. 013v |
  | `{befelch}` | 033v | povel | pověření |
  | `{standt}` | 036r | stav | stanoviště |
  | `{Regiment}` | 035r | pluk | správa |
  | `{Spieß}` | 038r | píka | ratiště korouhve |

  *Befelch* (= povel) a *gesellen* (= rotní druh) ve významu pověření/muži do závorek nedávám.
- **Duplicitní odkazy na totéž heslo na jedné stránce jsem zrušil**, pokud šlo jen o skloňovaný tvar, např. Zeugwart po Zeugwarts, Fürmann po Fürleuth, Leutenants, Reysigen po Reuttern. Ponechal jsem je tam, kde jde o jiné české slovo, např. kus × dělo, polní tažení × pochod.
- **Doplněné odkazy:**
  - `{Ampt}` v nadpisech „Ampt/Befelch …“ (při prvním výskytu na stránce),
  - `{Stath}`, `{Eyd/Eydt}` v nadpisech přísah,
  - `{Hauptmann(s)}`, `{wehr}`, `{tax}`, `{eisen}`, `{brücken}`, `{grossen geschütz}`, `{Zangen}`, `{zeugwagen}`, `{Schwäbel}`, `{schantzen}`, `{Wagenmeyster}`, `{Hauptleut}`, `{Wachten}`, `{lermen}`, `{wacht}`, `{Zelten}`, `{ämpter}`, `{Schiltwacht}`, `{Ritterschafft}`, `{Trommeten}`.
- **Terminologie sjednocená podle glosáře:**
  - *Tax* = sazba (dříve taxa).
  - *Ansetzkolben* = nabiják (dříve pěch).
  - *Schauflen* u děl = nabíjecí lopatky (dříve lžíce).
  - *gerüste Pferde* = zbrojné koně (035v měla „zbrojní“).
  - *Quartier* = kvartýr (034v měla „ubikace“).
  - *Schiltwacht* = hlídka (037r měla „stálá stráž“).
  - *gewaltiger Hauffen* = hlavní houf (032r měla „hlavní voj“).
  - *groß/grossen geschütz* = těžká děla (dříve „velká děla“).
- **Poznámky, které jen opakovaly heslo glosáře, jsem zrušil:**
  - 029v Vierling,
  - 033r Zilscheit,
  - 034v Geschwader a Rennfahne,
  - 035v stath a Kriegßpflicht.

  Ostatní jsem zkrátil nebo zpřesnil.
- **Doplněk koordinátora k „der Oberst“** (bez přívlastku = obvykle nejvyšší polní hejtman):
  - 035r „des Obersten“ = nejvyšší [polní hejtman] (ponecháno).
  - 034v „für ein Obersten … vber alle Reysigen“ = nejvyšší velitel jízdy (ponecháno).
  - 035v a 037r (pl.) „Obersten“ = nejvyšší [velitelé].
  - 037r „deß Obersten vnd Kriegßräth“ = nejvyšší [velitel] s novou poznámkou 1: patrně nejvyšší polní hejtman, u jízdy případně polní maršálek.

## Přehled změn podle stran

| Strana | Přepis `de` | Věcné a stylistické opravy `cs` | Odkazy a poznámky |
|---|---|---|---|
| 029r | sken souhlasí | věta o ostřelování měst přestavěna podle syntaxe originálu („[má vědět], kolik … když se ostřelovala … nebo když se svedla bitva“); „se vyzná a rozumí všemu“; „nedostávat“ | +Stath, Ampt, Hauptmanns; −dup. Zeugwart, Fürmann; pozn. 1 zkrácena (16 zl.) |
| 029v | sken souhlasí | „ten [zlatý] zadrží hejtman a peníze odevzdá“ (*den helt der Hauptmann inn*); taxa → sazba; „vozy se odlehčí“ | −{Rohr} (homonymum); +wehr, tax; zrušena pozn. Vierling, přečíslováno |
| 030r | sken souhlasí | „zjednali vozy“ (*bestellen*); těžká děla | +Ampt, brücken, grossen geschütz; −dup. Zeugmeyster |
| 030v | sken souhlasí | „snadno vyklidit“ (*wol*); „vyložit a stlouct“; těžká děla | nadpis +Ampt, Profoßen; −dup. Büchßen |
| 031r | nadpis „Besoldung“ bez tečky (podle tisku) | „je uzavřeno vozy jako vozovou hradbou“ | +eisen, Ampt; −dup. Puluerhüter |
| 031v | sken souhlasí (Feldzug ověřen) | **„von der Arckelley Profosen“ = profous (j. č.) dělostřelectva zatkl** (dříve mn. č.) | +Ampt, eisen; −dup. Zeug, geschütz |
| 032r | sken souhlasí | „bednář neboli kádař“ (*Küffer oder Binder*); hlavní houf; těžká děla | +grossen geschütz, geschütz; −dup. Besoldung |
| 032v | sken souhlasí | nabijáky, nabíjecí lopatky; „kovářský zbrojní vůz {zeugwagen}“ (dříve „vůz s kovářským nářadím“) | −{zügen}; +Zangen, zeug, zeugwagen, grossen geschütz; pozn. 1 zpřesněna, nová pozn. 3 (*beyd Schauflen*) |
| 033r | sken souhlasí | licí formy; „při šancování“ | −{Böck}, {Stäben}; +Zangen, Schwäbel, schantzen; pozn. 1 rozšířena (013v), pozn. 5 zrušena |
| 033v | sken souhlasí (Feldzeugmeyster ověřen) | – | −{befelch}; +Wagenmeyster; **nová pozn. 1 k *vngefährlicher weiß*** |
| 034r | sken souhlasí | – | +Ampt; −dup. Reysigen; **popis dřevořezu přepsán podle skenu** (rám s trofejemi a lvími maskami, bardy, hlavové plechy) |
| 034v | *hierzů* → *hierzu* (2. výskyt, podle tisku) | „ať se táhne proti nepříteli, nebo od nepřítele“; kvartýry | +Ampt, Hauptleut, geschütz, Wachten, lermen; pozn. 1–2 zrušeny |
| 035r | sken souhlasí (*geübteu* = tisková chyba, ponecháno) | „dobrou, poctivou a řádnou správu“ | −{Regiment}; +ämpter |
| 035v | sken souhlasí | zbrojné koně | +Zelten, Ampt, Eydt; −dup. Leutenants, Reysigen, Eyd; obě poznámky zrušeny (glosář) |
| 036r | sken souhlasí | **„čímž si je páni udržují v pohotovosti a dobré vůli“** (*die sie also auff … halten*; dříve to drželi hejtmani koně) | −{standt}; +wacht |
| 036v | sken souhlasí | – | nadpisy +Ampt, Reysigen Hauptleuth…, Eydt; −dup. |
| 037r | sken souhlasí | hlídka {Schiltwacht} | nadpis +Ampt, Eyd, Reysigen; +Ritterschafft; nová pozn. 1 (Oberst), přečíslováno |
| 037v | sken souhlasí | **„aby ho zatkl a držel profous lancknechtů a aby byl potrestán“** (pasivum, trestá se jinak než profousem); „v boji s nepřítelem“ | +Ampt, Eyd, Hauptmann; −dup. |
| 038r | **opraveno: *verlosiert* → *verloßiert*, *weiß* → *weist*, *voreytter* → *vorreytter*** (podle skenu) | „jednokoní jezdec“ | −{Spieß}; +Ampt; pozn. 1 upravena |
| 038v | sken souhlasí (*seineu*, *anzichen* = tiskové chyby, ponecháno) | – | +Trommeten; −dup. Reysigen; pozn. 1 zkrácena (bez spekulace o reformaci) |

## Rozhodnutá stará sporná místa
- **034r / 040r – nadpisy knih:** podtitul zůstává sloučený s „Das Dritt Bůch“ do jednoho nadpisu úrovně 1. Stejně je to i na 017v, 040r a 079r a v celé knize je to konzistentní.
- **034r – dřevořez:** soubor `drevorez-75.jpg` už existuje, popis je opraven podle skenu. Na 033v je i vinětka (`drevorez-74.jpg`), popis sedí.
- **034v / 035r – zdvojený překlad na hranici stran:** vyřešeno, navázání („má spolu s jinými | schopnými …“) je v pořádku.
- **033v – *vngefährlicher weiß*:** jde o listinnou formuli „ohne Gefährde“ (bez lsti a zlého úmyslu), nikoli o „přibližně“. Text „bez úskoku“ jsem ponechal a doplnil poznámku.
- **033r – Zilscheytter:** = vahadla (heslo `vahadlo` je v glosáři), poznámku jsem zrušil.
- **032v – *zügen*:** = kladkostroje (glosář má `kladkostroj`). Odkaz vedl na „tažení“, proto jsem ho zrušil. Poznámka uvádí alternativu „spřežení“.
- **033r – *Böck*:** podle 013v („auff einem Bock … absehen vnd schiessen“, „auff Böcken“) jde o podstavce hákovnic, ne o zvedací kozy. Odkaz jsem zrušil a poznámku rozšířil.
- **035r – *gespitzt / geuierdt*:** klín / čtverec, souhlasím s 1. kolem.
- **037r – *Stard*:** = Stand (tisková chyba), poznámka zůstává.
- **037r – neúplné „nit allein …“:** překlad ponechán.
- **031v – *Wagenleuth*:** = vozky (doloženo, glosář), ponecháno.
- **Nadpisy „Befelch“:** všude „pověření“, sjednoceno.
- **038v B – „dem tod die haut nachtregt“:** překlad i poznámka 2 z 1. kola ponechány.
- **038v – Barfüsser Münch:** poznámka zkrácena.
- **Fänderich/Fändlin u jízdy (rozhodnutí koordinátora podle PRAVIDLA § 3):** na 034v, 037v a 038r je nyní korouhevník / [střelecká] korouhev (odkazy {Fänderich}/{Schützen Fändlin} ponechány), u pěchoty a šancířů (029r, 029v) zůstává praporečník / praporec.
- **038v – tiskové chyby *seineu* a *anzichen*:** ponechány.
- **033v / 039v D – {F. G.}:** na 033v už v závorce není.

## Sporná místa (k rozhodnutí)
1. **036r – „wie es mit dem dienen der besoldung/… den Wagen/Troßpferden/Küriß/plätzen/schaden … gehalten werden soll“** (přeneseno).
   - Nyní: „kyrysy {Küriß}, místy[^2]“.
   - Návrh: „kyrysy, [placenými] místy“, kde *Platz* = placené místo (kůň), na které se vyplácí žold. Možné je i „místy v ležení“.
   - Varianta, že jde o jedno slovo „Kürißplätzen“ (místa kyrysníků), není doložená.
2. **032v – „Darnach den Wagen mit den Wischern/Ansetzkolben/beyd Schauflen zu dem grossen geschütz“** (přeneseno).
   - Nyní: „a také s nabíjecími lopatkami[^3]“, poznámka „obojí lopatky“ (srov. 015v „zu kleynem vnd grossen Geschütz“).
   - Návrh: ponechat. Na téže straně je „beyd Fewrbüchsen“ = „oba ohnivé moždíře“.
3. **033r – „Darnach die Büchsen/Mödel/Zangen vnd Kolwegen“** a **„Stäben vnd Stimeysen“** (přeneseno).
   - Nyní: „pušky, licí formy, kleště a vozy s uhlím“ / „tyčemi a dláty“, s poznámkami.
   - Nejisté zůstává „Büchsenmödel“ (formy na koule) a „Kohlwägen“.
4. **030r – „was die lange züg an den rencken vermögen“** (přeneseno). Nyní „co dlouhá spřežení v zatáčkách zmohou“, *Rank* = zákrut. Ponechat.
5. **037r – „deß Obersten vnd Kriegßräth“:** přeloženo „nejvyššího [velitele]“ s poznámkou. U jízdy může jít i o polního maršálka (034v ho nazývá „Oberst vber den Reysigen Zeug“).

## Nejistá čtení
- 038r *verloßiert*, *weist*, *vorreytter*: ověřeno ve výřezu skenu (ꝛ = r). *vorreytter* je tedy „předjezdci“, ne tisková chyba.
- 031v *Feldzug*, 033v *Feldzeugmeyster*: ve výřezu potvrzeno bez -t-.
- 029v *taxiert*: v tisku slabé „t“, ponecháno (stejně jako v 1. kole).

## Hranice dávky
- 028v → 029r: „… a nikomu více; | praporečník a bubeník nemají …“, navazuje.
- 038v → 039r: 038v končí celým odstavcem, kustoda „Ein“ = začátek 039r, v pořádku.
- Uvnitř dávky jsou slova přes hranici stran (hin-|den, wei-|ter, er-|laube, orten, geschickten) celá na následující straně, v pořádku.
- Mimo dávku:
  - 010r „profous rytířstva“ × 037r „profous jízdy {Ritterschafft}“, doporučuji sjednotit na „profous jízdy“.
  - 010v má 2 nefunkční odkazy (`{Oberst Feldprofoß}` aj.).
  - 039r a 039v jsou v pracovním stromu změněné, ale ne mnou.

## Návrhy do glosáře
| id | cs | de (doplnit) | kategorie | pozn |
|---|---|---|---|---|
| skrabka | škrabka | Raumer, raumer | delostrelectvo | Nástroj na dlouhé násadě k vyškrabování zbytků z hlavně děla (u ručnic i k čištění); patří k nářadí s vytěrákem a nabijákem (015v, 020v, 032r). |
| jednokoni-jezdec (existuje) | – | einspännigen, einspänniger, einspännigen knecht | – | Tvar 038r „Reysigen einspännigen knecht“ glosář nezná (má jen Einspenig…). |
| kladkostroj (existuje) | – | zügen (jen jako výjimka/bez_odkazu) | – | „zügen“ nyní vede na tažení; na 032v a 019v znamená kladkostroje. Navrhuji tvar „zügen“ z hesla tažení nevyřazovat, ale počítat s ním jako s homonymem. |
| tezka-dela (existuje) | – | groß geschütz, das groß geschütz | – | Tvar 032r nemá odkaz. |
| pika (existuje) | – | – | – | Do `pozn` doplnit, že *Spieß* znamená u korouhve ratiště (038r), tedy homonymum. |
| zvedaci-koza (existuje) | – | – | – | Do `pozn` doplnit, že *Böck* u hákovnic jsou podstavce (013v, 033r). |
| soudni-hul (existuje) | – | – | – | Tvar „Stäben“ (033r = tyče) je homonymum; zvážit, zda jej v hesle ponechat. |
| povel (existuje) | – | – | – | Tvary *Befelch/befelch* v nadpisech znamenají „pověření“; zvážit `bez_odkazu` nebo samostatné heslo „pověření“. |
| hlavne-Rohr | – | – | – | *Rohr* u knechta = ručnice (029v); heslo hlaveň → doplnit pozn. o homonymu. |
| sira (existuje) | – | Schwäbel | – | Odkaz z 033r funguje přes stávající tvar. |

Osoby a místa pro rejstřík: v dávce žádná vlastní jména (jen tituly „Jeho knížecí Milost“, „pán N.“).
