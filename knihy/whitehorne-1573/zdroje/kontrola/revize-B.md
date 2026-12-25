# Revize 1. kolo – dávka B (008r–015v)

Stav: 16 stran `zkontrolovano`. `over_strany.py --prisne` 0 chyb, 0 varování; `over_glosar_odkazy.py` 0 nefunkčních.
`de` je přečtené řádek po řádku ve verzi `iiif` (u 008r, 011r, 012v, 013r, 014r–015v ze snímku celé strany, jinde z pruhů). Verze z PDF je použita jen u slova „selerecie“.
Výřezy obrazců: okraje deseti obrázků zkontrolovány, nic není uříznuté, vše pod 200 kB; beze změny.

## Počty oprav
| Druh | Počet |
|---|---|
| `de` | 1 (012r) |
| význam a termín řada × zástup | 5 míst (011v 3×, 012r, 012v) |
| ostatní věcné opravy a stavba věty v `cs` | 5 (008v, 011v, 012r 2×, 015v) |
| čeština | 6 (008r, 008v, 011v, 013r, 015r 2×) |
| poznámky | 4 upravené (008r, 011v 2×, 013r), 1 nová (012r) |
| popisy obrázků | 0 (všechny souhlasí) |

Beze změny textu: 009r, 009v, 010r, 010v, 011r, 013v, 014r, 014v.

## Důležité opravy
- **012r `de`** „seleretie“ → „selerecie“. Předposlední souhláska má tvar *c* jako v „companion“ a „accustomed“ na téže straně; *t* má v tomto písmu vždy příčku vlevo a špičku nahoře. Smysl (celerity, rychle) se nemění.
- **011v** „nezničí žádnou řadu mužů po délce“ → „žádný zástup mužů“; „některé řady zůstanou s větším počtem řad mužů (po délce) v týlu než v čele“ → „v některých řadách zůstane v týlu větší počet zástupů než v čele“; „řadám, které jsou po délce neúplné“ → „zástupům, které jsou neúplné“.
  Důvod: závazné pravidlo „rancke in length“ = zástup. Větu objasňuje Tartaglia 51 r („disconciar le file acconcie, per integrar le disconcie“); obě poznámky přepsány.
- **012r, 012v** „v téže řadě za mužem“, „v takové řadě“ → „v témž zástupu“, „v takovém zástupu“. Míní se muži za sebou; Tartaglia má „fila … per longo“ (51 r, 51 v). Na 012r nová poznámka.
- **011v/012r** přechod strany: „velitel, který poučí …; totiž aby / každého upozornil“ → „…, a to tak, že / každého z nich upozorní“ (věta nenavazovala).
- **012r** nedokončené souvětí „Pravím, že když jsem každého muže poučil …“ → „Pravím tedy: každý muž je poučen, aby …“.
- **008v** „může postupně proniknout“ → „může bez ustání pronikat“ (*continually penetrate*).
- **015v** „podivuhodný význam“ → „nesmírný význam“ (*wonderfull importaunce*).
- **008r pozn. 1** „čelo je dvakrát delší než hloubka“ nebylo správně: dvojnásobný je počet mužů v řadě proti počtu řad, plocha je zhruba čtvercová, protože rozestupy za sebou jsou větší. Doplněn počet 91 u Tartaglii.
- **013r pozn. 1** doplněno, že Tartaglia má druhý obrazec jiný, s mezerami jen v posledních třech řadách.

## Obrazce spočítané nezávisle (program nad verzí `iiif` a kontrola okem)
| Strana | Výsledek | Proti textu |
|---|---|---|
| 008r | nůžky 26 + 2 × (11, 9, 7, 5, 3, 1) = 98, 2 mimo šik; klín 1–19 = 100 | souhlasí |
| 008v | čtverec 7 × 14 = 98; klín 100 | text 100 a 100; překladatel měl pravdu |
| 009v | 4, 12, 20, 28, 36 = 100 | souhlasí |
| 010r | 4, 12, 20, 28 a 5 × 36 = 244 | souhlasí |
| 011r | 1–25 = 169 a 23–1 = 144, celkem 313; přebytek 3 + 3 = 6 | text 7; překladatel měl pravdu |
| 012v | 8, 9, 9, 9, 11 a 7 × 12 = 130, tj. 14 mezer | text 12; překladatel měl pravdu |
| 013r | 7 × 12 a 11, 9, 9, 9, 8 = 130, tj. 14 mezer; otočený obrazec 012v | text 12; překladatel měl pravdu |
| 014r, 014v | 25 znaků | souhlasí |
| 015r | řady 1, 3, 5, 7, 9 = 25; 10 malých teček | souhlasí |

Výpočty v textu 010v (320, 160, 16, 9, 169, 151, 25, 7) vycházejí; chybné je jen „19“ místo 9.

## Poznámky srovnávající s Tartagliou
Porovnány s přepisem a obrázky `tartaglia-1554` 048r–053r. Souhlasí: 009v, 010r, 010v (chyba 19 na 50 r), 012v (první obrazec 51 v má stejné mezery, tedy 14), 014v (dvojnásobná vzdálenost, 52 v), 015r (vynechaná dvojice T–P a Z–T, 52 v). Upraveny: 008r, 011v, 013r.

## Sporná místa k rozhodnutí člověkem
1. **011v** „the whole rancke doo disorder in lengthing those that lacke, so that some of the ranckes shall remaine withe a greater number of ranckes of menne (in length) in the Rerewarde, then in the Forewarde“ – „že se při doplňování těch neúplných naruší i celé, takže v některých řadách zůstane v týlu větší počet zástupů než v čele“. „The whole rancke“ může být i „celá řada“; výklad „neporušené“ se opírá o Tartagliu. „Some of the ranckes“ Tartaglia nemá, mluví o celém šiku.
2. **012r** „selerecie“ – *c*, nebo poškozené *t* („seleretie“). Na překlad nemá vliv.
3. **009v** „behinde those 5 there“ – číslice 5 je na snímku zřetelná; překlad ji vynechává a vysvětluje poznámkou. Tartaglia (49 r) má jen „drieto à quelli“, číslo tedy předloha nemá.
4. **014r–015r** poslední znak abecedy: ztotožnění se zkratkou pro con zůstává úsudkem podle Tartaglii („patrně“ je v popisu 014r a poznámka není potřeba).

## Chyby tisku ponechané v `de`
008r „Shreeres“; 008v „in in the poincte“; 009r „of euery of one those parts“; 009v „those 5 there“; 010v „those. 19. men“; 013r „Cap. xix.“, „they same battales“, „reward“; 014r „accustome distance“; 014v „further of them the ordinarye“; 015r „go neere“. Všechny ověřeny na snímku.

## Neověřená fakta
Poznámka 013r „patrně místo ix“ je úsudek z pořadí kapitol; jiné vydání nebylo k dispozici.

## Mimo dávku
- Nadpis na 013r a položka obsahu 050v mají „v čtvercovém bitevním šiku“; plynulejší je „ve čtvercovém“. Neměněno, aby se nadpis a obsah nerozešly.
- `tartaglia-1554` 051v: popisy obou obrázků uvádějí 12 prázdných míst. První obrazec jich má 14; ve druhém je v posledních třech řadách 10, 9 a 4 muži, tedy 13 mezer.

## Návrhy hesel
Žádné; všechny `{…}` v dávce vedou na heslo.
