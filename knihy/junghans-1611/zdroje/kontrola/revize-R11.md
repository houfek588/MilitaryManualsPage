# Revize R11 – s. 151–163 (skeny 175–187)

Všech 13 stran je `zkontrolovano`. Každá strana byla přečtena ze skenu ve třech pruzích a porovnána s `de`. Zvětšeny byly zlomky a součty na s. 152,
římská čísla na s. 154–155, částky na s. 156, tabulka a abecední rejstřík na s. 159, sporná místa na s. 158, 161, 162 a 163; ostatní částky byly
čteny z pruhů v plném rozlišení. Potom byly součty a lhůty přepočteny skriptem. `over_strany.py --prisne`: 0 chyb, 3 varování (s. 153 dvakrát,
s. 162) – slovo „fein“ v tisku opravdu stojí. V dávce není žádný nefunkční odkaz do glosáře.

## Opravy

| Strana | Před → po | Důvod |
|---|---|---|
| 152–156 | přehlídková role → přehlídková rolle, `{Munster Rolla}` / `{Munster Rolle}` při prvním výskytu (na s. 152 stálo `{Munster}`) | zadání revize |
| 151 | „82 mužů zbroje a dlouhé píky, každá za 9 zl.“ → „vždy obojí za 9 zl.“; stejně halapartny a muškety; „mušket“ → „muškety“ | cena je za celou výstroj jednoho muže |
| 151 | `{Fendlein}` → `{Fendtlein}`; doplněno `{Mustermonat}` | tvar z téhož odstavce |
| 152 | `{Gefreyten}` → `{Gefreyeten}`, zrušeno `{ersten blat}`; přepsané poznámky 1–3 | první výskyt; na první list připadá 30 mužů |
| 154 | „na našem domě N. N.“ → „na našem zámku N. N.“ | *Hauß* v datování vrchnosti (úsudek) |
| 154 | „vyplnit jedno jméno“ → „obstát za jedno jméno“; „na druhé straně jsou“ → „na druhou stranu se píší“ | *einen Namen gut machen* |
| 154–156 | jména převedena do podoby tisku (George, Henrich, Clauß, Christoff…), poznámka je na s. 154 | shoda se s. 157–171; jde o tytéž osoby |
| 155 | „ztratí se“ → „je zabit“, nová poznámka | *verschlagen* patrně za *erschlagen*, souběžný výčet na s. 164 |
| 155 | obě poznámky k součtům přepsány | viz přeškrtnuté j |
| 156 | nadpis: „který jinak dostává za pár měsíců“ → „nebo když jinak dostává [žold] za pár měsíců“; „třetina za zbraň“ → „třetina [ceny] zbraně“ | *so* = když; výklad zůstává nejistý |
| 156 | poznámky 3 a 5: 4 zl. je chyba za 14; 17 patrně za 7 | přepočet podle s. 154 a 155 |
| 157, 158 | nové poznámky: Clauß má srážky 23 zl. z 18, Lambert 6½ zl. ze 6 | dosud neuvedené početní chyby |
| 158 | „uznán na 22 zl.“ → „s nárokem na 22 zl.“ (10×) | srozumitelnost |
| 159 | `de` i `cs` Actus → Acius; `de` „225.“ → „225“ | na skenu je i s tečkou; na s. 161 *Azius* |
| 159 | poznámka 1: číslo udává přeplatky, ne celý žold; poznámka 2 upravena | (n + 1) × 4 zl. sedí ve všech řádcích kromě č. 14 |
| 160 | měr → mázů `{maß}`; poznámka 3 | glosář; 21 mázů = 7 dní po 3 mázech, s. 133 |
| 161 | „Do jedné roty lze“ → „Tak lze do jedné roty“ | *so mag man nun* |
| 162 | „sázet do řádků … úhledně vést linky“ → „psát v řádcích … vést úhledné linky“ | čeština |
| 163 | „odejdou 2 měsíce“ → „odečtou se“ (4×); `de` „2. Monat.“ → „2. Monat“ (Christianus); poznámka 2 | *gehet abe*; sken |
| 153–163 | doplněny závorky u hesel přidaných po překladu | zadání revize |

## Rozhodnutá místa
- **152, zlomky:** v obou tabulkách je u 36, 64 i 16 střelců vytištěno 1½. U 36 střelců je jmenovatel slabě vytištěný, čitatel je ale
  zřetelná 1, takže nejde o ¾. Součty chtějí 1¾, 1½ a 1¼. Tisk ponechán, vysvětlení v poznámce.
- **154–155, přeškrtnuté j:** na skenu není přeškrtnuté žádné j (tmavší spojka u prvního *ij* vpravo na s. 155 je slitá barva).
  Čísla proto zůstávají 3, 2, 1. Že v předloze šlo o poloviny, dokládají tři nezávislé výpočty:
  1. s. 155 dvojžoldnéři: 5 × 2½ + 2 + 2 + 5 × 1½ + ½ = 24½ jako v tisku;
  2. s. 156: na křestní jméno šikovatele připadá 14 zl. = 3½ žoldu, tedy 2½ přeplatku, ne 3;
  3. s. 155 střelci: s j = ½ vycházejí sazby 1¾, 1½ a 1¼ ze s. 152.
- **159:** zápis *iii½* tam je normální zlomek; jen č. 14 (*iij.*, 14 zl.) prozrazuje ztracenou polovinu.
- **163, Clauß:** výsledek 2 měsíce 25½ dne odpovídá přesně 2¼ vyplaceného měsíce, v tisku je zřetelně 2½. Stejná záměna zlomku jako na s. 152.

## Přepočet
| Strana | Výsledek |
|---|---|
| 151 | 2572 zl. sedí |
| 152 | 696½ žoldu a 2786 zl. sedí, 3 × 2786 = 8358 sedí; mužů 270 bez prvního listu |
| 154 | první list 25 sedí; druhý 47, tisk 46 |
| 155 | 30, tisk 24½; mušketýři 12 sedí; střelci 10¾ (s polovinami 6¼), tisk 6½ |
| 156 | poručík 42 proti 32; šikovatel 48 proti 38; George 22 proti 20; Gödert 20 sedí |
| 157–158 | Christoff 22 proti 20; Clauß 23 z 18; Valten zbývá 2½, ne 1½; Lambert 6½ ze 6; Daniel a Hans sedí |
| 160–161 | na muže 9 liber masa, 2 řady chleba, 21 mázů piva; nesedí Ewaldt (100 liber, 18 řad) a sukno u Dietricha (39 loktů na 5 mužů) |
| 163 | čtyři výpočty 7 − 2 měsíce sedí; lhůty s odchylkou nejvýš den kromě Clauße a Caspara |

## Dál sporná místa
- **152/154:** první list má mít 69 žoldů a 30 mužů, vzor má 47 žoldů a 22 osob; vysvětlení v textu není.
- **154, součet 46:** které z čísel mělo mít polovinu, nelze určit.
- **155, *verschlagen*:** „je zabit“ je úsudek podle s. 164; doslova „zatoulal se“.
- **156, *so er sonst ein par Monat bekommen*:** stavba věty porušená.
- **157, *Königs örter*, *Regalen*, 156 *Hörnichsgülden*:** určení mincí je z obecné znalosti.
- **158, *Zyrwuß*:** u/n nejisté. **161, *gewesen*:** konec řádku je poškozený, doplněno podle smyslu.
- **162, Junghans 19 zl.:** číslo je zřetelné, ale není násobkem půlžoldu (2 zl.) jako ostatní; možná 18.

## Pro sousední dávku
- **164, poznámka 2** říká, že číslo udává počet žoldů „podobně jako ve sloupci na s. 159“. Na s. 159 jde o přeplatky; poznámku je třeba sladit.

## Návrhy do glosáře
- `prehlidkovy-rejstrik`: tvar *Munsterregeister*; `mezera-v-rejstriku`: *Lückenregeister* (oba s. 155).
- `pokladnik`: tvar *Pfennigstmeister* (s. 151); `jizdni-pacholek`: *Seysiger Knecht* (tisková chyba, s. 154).
- prachovnice ← *Puluerflaschen* (s. 158); výplatní list ← *Zalblat* (s. 154).
