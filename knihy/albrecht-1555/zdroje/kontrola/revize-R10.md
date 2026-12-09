# Revize R10 – fol. 64 r – 72 v (skeny 173–190)

Všech 18 stran (064r–072v) jsem prošel proti skenu ve výřezech ×2 (text po pásech, tabulky celé). Stránky mají `stav: zkontrolovano` a `overeno_clovekem: false`.
`over_strany.py … --prisne`: 18 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních odkazů v celé knize.

## Opravy přepisu `de` (proti skenu)
| Strana | Bylo | Opraveno | Pozn. |
|---|---|---|---|
| 064r | angenar | **angeuar** | rozhodnuto podle skenu a smyslu, viz Nejistá čtení |
| 065r | 30 feldweibel … einen feldweibel | 30 **feldwebel** … einen **feldtwebel** | `{feldwebel}` v cs (odkaz funguje) |
| 065v | Thut in suma ein monat | … **eim** monat | |
| 065v | schanzpauren | **schanzpaurn** | |
| 067v | böss stuck treib | … **trib** | |
| 069r | ein trit hindersich | ein **tridt** hindersich | (o dvě slova dál opravdu stojí „trit fursich“) |
| 069r | so geisset es eine gevierte meil | so **heisset** … | h v této ruce má smyčku pod řádkem, je podobné g |
| 070r | die negst daruber … am negsten | die **nechst** … am **nechsten** | |
| 072v | 45640 / 326 / 140 / **7** / – | … / **6** / – | přepis tiše opravoval chybu rukopisu; teď stojí podle rukopisu, s poznámkou 3 |

## Tabulka 071r–072v (148 řádků)
- Proti skenu jsem ověřil každý 5. řádek a všech 8 míst s chybou rukopisu z překladové zprávy. Navíc jsem vizuálně prošel i všechny ostatní řádky na všech čtyřech stranách. Záhlaví sedí („Lenge des plan“ na 71 r, jinde „platz“; „Gantz summa“ na 71 r, jinde „Gantz Suma“).
- Všech 8 chyb rukopisu je ve skenu potvrzeno: 2431 (77 × 33), 4106 (98 × 42), 9546 (149 × 64), 22859 (231 × 99), 35756 (289 × 124), „208“ u 38144, „391“ u 38829 a 53807 (354 × 152).
- **Nová, 9. chyba rukopisu:** řádek 45640 / 326 / 140 má ve sloupci provazců **6** místo 7 (140 × 7 stop = 980 stop = 70 prutů = 7 provazců). Přepis B10 ji tiše opravil na 7 a zpráva B10 tvrdila, že „sloupce délky sedí ve všech 148 řádcích“. Vráceno na 6, v cs je značka `6[^3]` a poznámku 2 na 072v jsem upravil.
- Skriptem jsem znovu přepočítal všechny řádky (muži = v řadě × řady; délka = řady × 7 stop). Kromě 9 uvedených míst všechno sedí. Řádky `cs` jsou shodné s `de`.

## Věcné opravy překladu a terminologie
- **Provazec:** na stranách 065v–072v už byl správně. Doplnil jsem `{Sel}` / `{Rutten}` při prvním výskytu na stránce (065v, 066r, 069r, 069v, 070r, 070v a v záhlaví tabulek 071r–072v: „provazce {Sel}“, „pruty {Rutten}“). Poznámky jsem zkrátil o to, co už vykládá heslo glosáře (066r pozn. 1, 065v pozn. 4).
- **Spil = hra:** na 068r zůstává bez odkazu („na místě ke hře ani při hře“). `{Spilleuth}` = hudebníci je nově na 066r (heslo hudba).
- 066r „Was euch der Oberst heuptman / der andern heuptleuthen …“: přeloženo jako genitiv – „nejvyšší hejtman nad ostatními hejtmany, praporečníky, šikovateli, hudebníky a knechty“. Odpovídá tomu i následující „den“ (= jemu). Poznámka 3 je upravená.
- 066v: odstraněna zdvojená chyba „ať by se to mohlo nebo mohlo stát jakkoli“. Věta je přestavěná a „in kein weis“ přeloženo („a to nijakým způsobem, jak by se to jen mohlo stát“). „kein freyheit“ → „žádné útočiště“ (místo „svobodu“). „mit thäding auffgenomen“ → „získána úmluvou“ (místo „přijata [ke vzdání] na základě úmluvy“).
- 067v: `{peuth}` u kořisti, `{prandtschatzen}` u výpalného. Poznámku 2 jsem zrušil, protože ji pokrývá heslo glosáře.
- 068v: větu o čtení artikulního listu jsem opravil – „oder seinem schreiber“ = přečten [jím samým], nebo jeho písařem (dříve „[z rozkazu] jeho písaře“).
- 069r: „pracovní stopa“ (kalk) → „stopa“. Přidán blok `obrazek` s výřezem **`obrazky/obrazec-183.jpg`**: svislá čára s příčkami na pravém okraji, patrně vyznačená délka autorovy stopy. Poznámka 3 je upravená.
- 070v: přepsán toporný nadpis tabulek („v nichž [lze] o každém houfu … zavolat“ → „Podle nich lze pro každý houf … jedním slovem zavelet …“).
- 065v: „na řádném čtvercovém prostranství“ → „na pravém čtvercovém“ (sjednoceno s 069r–070v a s 055v).
- Výpočty (064r, 064v, 065r, 065v, 070r, 070v) jsem přepočítal a všechny poznámky souhlasí. Platí zjištění B10: 2468 zl. počítá hejtmana dvakrát (správně 2360); 836 zl. vyjde jen bez vozů komisařů; z 298124 zl. nelze doložit 871½ zl.

## Sporná místa (k rozhodnutí)
1. **066r „so euch von gemeinem man … gesezt werden“.** Sken jasně ukazuje „gemeinem man“. Obvyklá formule artikulních listů je ale „von gemeltem [Obersten] nach laut seiner bestallung“ a poslední článek (068v) dává obci volbu jen obecních šikovatelů a furýrů. Praporečníky a šikovatele tedy nemohla „ustanovit obec“. Překlad drží rukopis („od obce“) a poznámka 2 uvádí, že jde patrně o písařskou chybu za „gemeltem“. Návrh pro případ, že by se mělo překládat podle smyslu: „…kteří vám budou podle jeho služebního listu ustanoveni [jím]“.
2. **066r „der andern heuptleuthen …“:** genitiv (přijato), nebo dativ (dosavadní překlad B10)? Viz poznámka 3.
3. **069r – čára na okraji jako míra stopy.** Výřez je doplněn. Pokud by edice chtěla skutečnou délku stopy, bylo by třeba změřit originál (rozměr listu ve skenu chybí).
4. **063v (dávka B09, mimo mou dávku):** poznámka 2 tam zní „srov. „angenar“, správně patrně „angeuar“, na fol. 64 r“. Na 064r je teď přepis „angeuar“, takže poznámku na 063v je dobré upravit na „srov. „angeuar“ na fol. 64 r“. Stránku jsem neměnil.

## Nejistá čtení
- **064r „angeuar“** (rozhodnuto): písmeno za „ange-“ nemá obloučkové znaménko u a tvarem je shodné s n. Na 063v má „geuar“ nad písmenem nadepsané znaménko. Čtení „angenar“ nedává slovo, „angeuar“ (= ane geväre, ungefähr) je jisté podle smyslu i podle 063v. Uvedeno v poznámce 1 na 064r.
- 064v „vngeweigerts“ – sken má „vngewei-|gerts“, ponecháno.
- 070v „oberbreit“ (o vedle „vberlengt“) – ve skenu skutečně o, ponecháno podle rukopisu.
- 066v „darvber“ / „abtrieg“, 067r „vberierig / minderierig“ (v rukopisu „vber Jerig“) – ponecháno podle B10.

## Hranice dávek
- 063v → 064r: 064r začíná novým odstavcem („Thun die vbersoldt …“), přechod je čistý.
- 072v → 073r: tabulka končí řádkem „Ende der fußknecht Tafel“, 073r otevírá nový oddíl (nadpis úrovně 1).
- Vnitřní přechody (064v→065r, 065v→066r, 067v→068r, 069r→069v, 069v→070r, 070r→070v) jsem zkontroloval: slova jsou celá a věty navazují.

## Návrhy do glosáře
- `thäding` (Teiding) → **úmluva / smlouva o vzdání** (kategorie právo; pozn.: dohoda, kterou se místo vzdá bez útoku – pak nevzniká nárok na útočný žold ani kořist).
- `gemeinem man` → přidat jako tvar k heslu **obec** (zatím bez odkazu).
- `gerichts personen` → **přísedící** (soudní osoby plukovního soudu; ponecháno „soudní osoby“ bez odkazu).
- `vberlengt / vberbreit / oberbreit` → **podélný / příčný (šik)** – případně nové heslo (kategorie šik).
- `Rotts vnd viertheilmeister` – tvar „viertheilmeister“ odkaz má; „Rotts“ (zkrácené Rottmeister) bez odkazu.
- Osoby a místa: žádné (jen zástupná „N.“).
