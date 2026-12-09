# 3. revize – dávka K1C (1-027v … 1-039v)

Rozsah: 25 stran, konec První knihy (vozová hradba, komisaři, válečná správa, zemský lid, Odpověď na žádost
válečníků, rozmluva Starého otce se Synem, Instrukce). Pracováno jen s `de` v YAML, skeny ani OCR neotevřeny, `de`
nezměněno, struktura bloků beze změny. Soused 1-027r přečten (návaznost sedí); 1-039v končí knihu.

Kontrola: `over_strany.py … --prisne` → **25 stran, 0 chyb, 0 varování**; `over_glosar_odkazy.py` → **0 nefunkčních**.
Pomocným skriptem ověřeno, že každý `{…}` stojí doslova v `de` téhož bloku a že žádné heslo není na stránce odkazováno dvakrát.

## Změny po stranách

| strana | věcné opravy / plynulost | odkazy `{}` |
|---|---|---|
| 1-027v | – | − `{Hauffen}` (houfy = oddíly, ne šik), − `{Rüstung}` (výzbroj vozů, ne zbroj); + `{Kriegßamptern}` |
| 1-028r | „úřad, který je velký a bere na sebe velkou správu“ → „velký úřad, který na sebe bere rozsáhlou správu“ | – |
| 1-028v | *mit rath jn selber … richten*: „sám to s radou uvést“ → „radou je sám přivést“ (*jn* = je, úředníky); závěr bloku 2 plynuleji | − duplicitní `{Feldherr}` (heslo už má `{oberst Feldherr}`) |
| 1-029r | *hören* „vyslýchat“ → „naslouchat“ | + `{Kriegßregirung}` |
| 1-029v | – | + `{Justitien}` |
| 1-030r | „přenechávají jim tu čest před sebou samými“ → „svěřují je místo sebe jiným…“ (*vor jhnen*); „strhává je pod sebe“ → „bere je pod svou moc“ | − duplicitní `{Obersten}` |
| 1-030v | – | − `{Kriegßuolck}`, `{Kriegßleuten}` (duplicity hesla válečný lid), − `{rüstung}` (výzbroj); + `{Landtschafft}`, `{landuolck}` |
| 1-031r | rozvěšené „…a podobné mrzutosti“ zapojeno do věty | − `{Kriegßleut}` (dupl.), − `{rüstung}`; + `{Lantßuolck}`, `{landtschafften}` |
| 1-031v | *Landtsassen vom Adell* „usedlí šlechtici“ → „zemští usedlíci ze šlechty“; pozn. 1 opravena (*nich* je uprostřed 4. odstavce, ne na konci) | − `{Kriegßleut}` (dupl.); + `{Landtsassen}`, `{Landtuolck}`, `{Kriegßregirung}`, `{Kriegßordnung}` |
| 1-032r | – | − `{Kriegßleut}` (dupl.); + `{Kriegßordnung}`, `{Kriegßregirung}` |
| 1-032v | – | − `{Kriegßleut}` (dupl.); + `{Obrigkeit}`, `{Kriegsampter}` |
| 1-033r | pozn. 2 „znalci války“ → „znalci válečnictví“ (podle hesla) | − `{Kriegßuolck}` (dupl.); + `{Kriegßordnung}`, `{Obrigkeit}` |
| 1-033v | oslovení *Lieben Herrn / Junckern vnd Kriegßleut*: „zemani“ → „junkři“ (heslo `junkr`, shodně s 1-011v „páni, junkři“) | − `{Musterung}` (v `de` je *Musterug*, tvar nestál v bloku; vysvětleno v pozn. 1), − `{Kriegßleut}` (dupl.); + `{Junckern}`, `{Kriegßordnung}` |
| 1-034r | – | + `{Kriegßregirung}`, `{Kriegßordnung}`, `{Instruction}` (nadpis) |
| 1-036r | *vngewarnter sachen vnnd vngefehrlich*: „záludně“ → „nečekaně“ (*ungefährlich* = nahodile, bez úmyslu, ne zlovolně) | + `{Instruction}` |
| 1-036v | – | + `{Instruction}` |
| 1-038r | *das erst treffen an die Feinde* → „vede … první střetnutí s nepřítelem“; *der erst … auß dem Leger vnd der letst darinn* (viz níže) | + `{treffen}`, `{streiffen}` |
| 1-038v | – | + `{Instruction}` (nadpis) |
| 1-039r | *gůt pferde vnd Rüstung* „výzbroj“ → „zbroj“ (u jezdce jde o zbroj, souvisí s *Harnisch*) | − `{Rüstung}` (dupl. hesla zbroj) |

Beze změny (věrné a plynulé po 2. revizi): 1-034v (popis dřevořezu), 1-035r, 1-035v, 1-037r, 1-037v, 1-039v.

## Rozhodnutá stará sporná místa
- **1-038r** *er můß der erst wann mann zeucht auß dem Leger / vnd der letst darinn sein* – dosavadní „musí z ležení
  vytáhnout první a zůstat v něm poslední“ si odporovalo (kdo vytáhne první, nemůže zůstat poslední). Nově: „Musí být
  první, kdo z ležení vytáhne, když se táhne, a poslední, kdo do něj vejde.“ Odpovídá to úloze maršálka s jízdou
  (krytí pochodu i příchodu do ležení).
- **1-031r** *das ist einem Herren zurathen* – ponecháno „[nelze] radit“ s poznámkou (v textu chybí zápor, potvrzuje
  ho vpisek *wider)* i následující *nit zurathen*).
- **1-035r** *zu forderen* – ponecháno čtení *Förderung* („podporu“) s poznámkou; alternativa *zuvorderst* smysl nemění.
- **1-037v** *das wart bei disem* – ponecháno „a toho se pak drž“ (*warten* = setrvat, věnovat se).
- **1-038r** *Fundierungen* – ponecháno „průzkumy“ s poznámkou (bez skenu nerozhodnutelné jinak).
- **1-029v** *Dann wann die Regiment wol versehen vnd regiert werden* – ponecháno „pluky {Regiment}“: věta staví vedle
  sebe *Regiment* (útvary) a *Ampter* (úřady), význam „pluk“ je tu namístě.
- **1-032v / 1-033v / 1-036v *Oberster*** (revize2-D, bod 6) – vyřešeno rozhodnutím autora: všude „plukovník“.

## Sporná místa k rozhodnutí
1. **1-038r / 1-038v, *bei einem Obersten* / *des Obersten versehung*** – zpětně odkazuje na první úřad z 1-037v
   *Kriegs Oberster* = „nejvyšší polní hejtman“. Podle závazného pravidla je to „plukovník“, takže rozmluva jmenuje
   tentýž úřad dvěma tituly. Návrh: buď výjimka („u nejvyššího polního hejtmana {Obersten}“), nebo krátká poznámka
   „Míněn nejvyšší polní hejtman (*Kriegs Oberster*) z 1-037v.“ Text jsem neměnil.
2. **1-028v** *alßdan die Ampts person wider beuelch darin gebe vnd behilfflich sei* – podmětem může být úřední osoba
   („má pak opět vydávat rozkazy“, tak je to v překladu) i pán („pak ať úřední osobě dá rozkaz a pomůže jí“).
   Poznámka 1 obě čtení uvádí. Ponecháno.
3. **1-036r** *auff einen man odder schlechts zusamen lauffens* – „výprava jednoho muže“ je doslovné. Možná je míněna
   soukromá výprava jednotlivého pána (*auf einen Mann* = ve službě jediného člověka, bez řádného válečného pána).
   Návrh pro případ, že se má smysl zpřesnit: „ve službách jednotlivce“.

## Podezřelá místa přepisu (`de` neměněno)
- 1-038v *ich begern den gůten getrewen rath bei euch* – *begern* za *begere*; možná i vypadlé *bedanck mich*
  („děkuji za radu“). Smysl „hledám u vás radu“ text dává, překlad ponechán.
- Ostatní odchylky v dávce už mají poznámky (*soltwagen*, *gebe*, *ampspersonen*, *gehorsan*, *leichfertiger*, *grauch*,
  *Kriegßuerstenden*, *Musterug*, *sagt*, *mit leit*, *sein* za *bin*, *vnderrichs*, *verstehe*, *wirts/kömpts/tüglch*,
  *anrösten*, *nichs*, *kompts/sichts*, *dirtte*, *rösten*, *jhm warheit*, *nich*).

## Chyby struktury
Žádné nezjištěny (přechody `pokracovani` sedí, nadpisy rozmluvy `uroven: 3`, oddílové `uroven: 2`).

## Návrhy do glosáře
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| `sik` (pozn.) | – | Hauffen | – | *von allen Hauffen* (1-027v) = oddíly vojska / houfy, ne bojová sestava; zvážit `bez_odkazu` nebo samostatné heslo „houf (oddíl)“. |
| `zbroj` (pozn.) | – | Rüstung, rüstung | – | v 1. knize často „výzbroj, vystrojení“ (vozy, dělostřelectvo, válečné potřeby: 1-027v, 1-030v, 1-031r); jen u jezdce (1-039r) jde o zbroj. Navrhuji heslo „výzbroj“ (*rüstung, zurüstung*) nebo poznámku. |
| `prehlidka` (doplnit de) | – | Musterug | – | tiskový tvar 1-033v; doplnit do `tvary`, aby šel odkaz. |
| `valecny-lid` (pozn.) | – | Kriegßleut / Kriegßuolck | – | obě slova vedou na jedno heslo, ale cs se liší („válečníci“ × „válečný lid“); na stránce je proto odkazováno jen první z nich. Zvážit samostatné heslo `valecnik` (*Kriegßleut, Kriegßman*). |
| `stav` (pozn.) | – | standt | – | v 1. knize i „stav, postavení“ (*Herren standts*, *vor mein standt bestehn* 1-037r; *inn standt* 1-027v = bojové postavení); heslo „stav“ = vydržování podle hodnosti, tyto výskyty neodkazovat. |
