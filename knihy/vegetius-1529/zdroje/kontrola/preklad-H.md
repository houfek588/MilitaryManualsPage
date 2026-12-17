# Dávka H – Vegetius 1529, přídavek o puškařství (sken 179–190)

## Stav
- Přepsáno a přeloženo (`stav: prelozeno`, `overeno_clovekem: false`): 090r, 090v, 091r, 091v, 092r, 092v, 093r, 093v, 094r, 094v.
- **Nezpracováno:** 095r a 095v (sken 189–190). Zůstávají ve stavu `chybi_original`, `bloky: []`. O tom, jak s nimi naložit, musí rozhodnout koordinátor nebo člověk.
- `over_strany.py`: 10 stran, 0 chyb, 2 varování. Varování „drevorez-179.jpg zatím neexistuje“ je v pořádku. Varování u 092r se týká slova „fein“ (= jemný); je to správné čtení, ne chyba OCR.
- `over_glosar_odkazy.py`: na stranách dávky nejsou žádné nefunkční odkazy. Těch 16 nefunkčních odkazů v knize je z jiných dávek.

## Obsah stran
- **090r** (sken 179): nadpis přídavku (úroveň 1) „Dye nachuolget vonn Büchsen geschoß / Puluer / Fewerwerck …“. Je tu celostránkový dřevořez `drevorez-179.jpg`: puškař nabíjí dělo na kolové lafetě, je tu moždíř na loži, koule a sudy, v pozadí cihlová zeď s oblouky a výhled na město. Následuje úvod: obleženým pánům a městům doporučuje mít věrné služebníky, řemeslníky a dobré puškaře.
- **090v**: pokračuje úvod a začíná dvanáct „otázek puškaře“ (1–7): oheň, nebo pára; ledek, nebo síra; plnění komory; zátky z měkkého a tvrdého dřeva; podoba zátky (nadpis úrovně 3); jak pevně leží kámen; klíny.
- **091r**: otázky 8–12 (ucpávka, dva druhy prachu, zátka u kamene, hrudkový a sypký prach, poměr prachu ke kameni). Dál rubrika a legenda o vynálezci „Niger Berchtoldus“ a nakonec rubrika o vlastnostech puškaře.
- **091v**: ctnosti puškaře (zbožnost, střídmost, gramotnost, alchymistické pojmy), jak se chránit před výpary (dieta) a pěstování ledku na zdech a v děrovaném „řešetu“.
- **092r–093v**: čištění ledku – čerstvého, divokého i již čištěného, krystalizace, zkoušky na uhlí a stéblem, louhy, přísady (skalice, měděnka, salmiak). Na 092v je „povaha ledku“ podle nauky o kvalitách.
- **094r**: zkoušky čistoty a přimíšené soli, jak kupovat ledek „z Benátek“, rubrika o podvodech kupců.
- **094v**: nákup nevyčištěného ledku a jeho naleziště, domácí a divoký ledek. Dál „živá“ síra a její zušlechtění, výroba uhlí (končí na konci strany).

Rubriky „Also hastu … Nu stat hernach …“ (větší první řádek, text se sbíhá do trojúhelníku) jsem zpracoval jako nadpisy úrovně 3. Rubrika z 093v přechází na 094r, proto má blok nadpisu na 094r `pokracovani: true`.

## Místa ověřená ve skenu (OCR bylo velmi slabé, hlavně u skenů 181, 183, 185 a 187 – prosvítání a rozhozené sloupce)
- 090r: OCR vynechalo celý řádek „gůtte Bolwerck / vnnd Taras zůmachen /“; doplněno ze skenu. Iniciála nadpisu je textura „D“ („Dye“, ne „Hye“).
- 091r: v otázce 12 je „neün pfündigenn stain“ (devítiliberní). OCR mělo „netin“.
- 091v: „wie fornen inn disem bůch“ (OCR „formen“); tisková chyba „end qus“ je ponechána.
- 092r: „aceto distillato“; slovo „lederlachen“, rozdělené přes hranici stran, je celé na 092v.
- 093r, 093v: iniciály W na několika místech chybějí (je jen místo pro iniciálu); doplnil jsem je jako „WJlt“.
- 094r: „roher nultter Salbetter“ – tisk má zřetelně „nultter“.

## Sporná místa (DE → CS, důvod)
1. **Ritter, Knecht v úvodu (090r, 090v):** „Fürst / Graf / Herre / Rittere / Knechte“ → „knížata, hrabata, páni, rytíři, panoši“. Jde o ustálený stavovský výčet, ne o Vegetiova „Ritter = voják“. Proto jsem tu nepoužil `{}` (odkaz by vedl na heslo „voják“); vysvětluje to poznámka.
2. **090v, otázka 1:** „sämig weyn faß“ → „vinný sud o obsahu jednoho saumu“ (Saum jako dutá míra; výklad nejistý). „waydloch“ → „otvor“ (zapalovací otvor), tvar je ojedinělý.
3. **090v, otázka 3:** „den dritteil hyntz an den vierdten geteilten“ – v tisku chybí sloveso. Přeložil jsem „[naplněno] po třetí díl až ke čtvrtému dílu“ a v poznámce to vykládám jako tři čtvrtiny komory.
4. **090v, otázka 7:** „das dye bissen mit für den stein gangen“ – podle smyslu je „mit“ tisková chyba za „nit“. Přeloženo jako zápor.
5. **091r:** „wann es jm vormals thüren zerworffen hette“ – „thüren“ chápu jako švábské „teuer“ (nákladně), méně pravděpodobně jako „Türen“.
6. **091v:** „aggern“ (lat. agger) → „náspy“; „gezwang“ → „nucení“ (tenesmus).
7. **092r:** „auff einn hoßen“ → „na nohavici“ (nejisté).
8. **092v:** „Das ist yn vyerlay weyß genant“ – výčet čtyř druhů ledku je v textu porušený. „als Alant / als herdt vnnd als weyß“ je nejasné; přeloženo doslova a okomentováno poznámkou.
9. **093r:** „man gibt des selben Salniter ein centner pro florin“ – údaj o ceně je zřejmě neúplný.
10. **093v:** „Comula“ je neznámé slovo. Výklad o „přitahování podobného“ je nesouvislý, překlad se drží slovosledu.
11. **094v:** „Es ist wol dem krancken gůtt“ – „krancken“ je nejspíš zkomolenina za „Kramer“ (kupec). „der nitt gemain gůtt ist“ jsem vyložil jako „neobyčejně dobrý“: text ho dál doporučuje ke koupi. „kainen öscht haben“ → „neměla suky“ (nejisté).
12. **Terminologie:** „dunst“ → „pára“ (v poznámce jako „pára, výpar, dým“). „byssen / bissen / speidel“ → „klíny“, „verbissen“ → „zaklínovat“. „verschoppen“ → „ucpat“, „Schopeysen“ → „ucpávací železo“. „zapffen“ (krystaly ledku) → „čepy“. „knollet puluer“ → „hrudkový prach“, „geräden puluer“ → „sypký prach“. „Stein“ → „kámen“ (heslo glosáře „dělový kámen“).

## Návrhy do glosáře (knižní vrstva vegetius-1529, needitováno)
| id | cs | de (tvary) | kategorie | pozn |
|---|---|---|---|---|
| ledek (doplnit tvary) | ledek | Salbetter, salbetter, Salbetters, Salbeeter, Sallbetter | delostrelectvo | v tisku převažuje „Salbetter“, který glosář nezná |
| drevene-uhli (doplnit) | dřevěné uhlí | kol, kols | delostrelectvo | jednotné číslo „das kol“ |
| salmiak (doplnit) | salmiak | Salarmoniack | – | |
| puskar (doplnit) | puškař | püchsenmayster, püchsenmaister, püchsenn mayster | delostrelectvo | |
| delo (doplnit) | dělo | püchß, püchs, püchsen, bichs | delostrelectvo | |
| klin (nové) | klín | bissen, byssen, speidel, verbissen | delostrelectvo | dřevěný klín, kterým se zaklínovala kamenná koule v hlavni |
| pára (nové) | pára (výpar) | dunst, dampff | delostrelectvo | Feuerwerkbuch: plyny ze spáleného prachu, které vyhánějí střelu |
| merenka (nové) | měděnka | spongrün, Yspanicum | – | viride Hispanicum |
| taras (nové) | taras | Taras | opevneni | zemní a dřevěný val či předprseň |
| alant (nové, sporné) | alant | Alant, alant, allann, aland | – | nečistota oddělovaná od ledku spolu se solí |

## Osoby a místa pro rejstřík
- Niger Berchtoldus („Černý Bertold“, Berthold Schwarz) – 091r.
- Benátky (Venedig) – 094r, 094v.
- Řecko („kriechen landt“) – 091r.
