# Revize – dávka A (titul, erb, venovani-1–3, vojakum, verse, str. 1–12)

Kontrolovaná sada: 19 stran (sken 0–4, 6–19). Strana venovani-4 (sken 5, prázdná) už neexistuje. Ve `strany/` ani
v `predsadka` není, takže je to v pořádku.
Sken: PDF `raw/` přes `pdftoppm`, šířka 1600 px. Každou stranu jsem celou porovnal se skenem, včetně marginálií
a čísel. Všechny strany mají `stav: zkontrolovano`, `overeno_clovekem: false`.
`over_strany.py … --prisne`: 19 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: na stranách dávky nejsou
žádné nefunkční odkazy.

**Přepis `de`** odpovídá skenu na všech stranách. Nenašel jsem žádný chybějící ani přebytečný text a párování
bloků 1 : 1 sedí.

## Přehled oprav

| Strana | Změny |
|---|---|
| titul | popis znaku ANCHORA SPEI: ruka drží kotvu za horní konec dříku, ne za příčník |
| erb | popis: „kolčí helma“ → turnajská (mřížová) přilba; razítko a signatura jsou mimo výřez (upřesněno) |
| venovani-1 | nadpis: „zvláště dobrému lordu“ → „obzvláště laskavému lordu“ („my singular good Lord“) |
| venovani-3 | „jenž budíte čestná očekávání“ → „na něhož se upínají čestné naděje“; „dread Soueraigne“ = velebná (ne obávaná) panovnice; poznámka: „nesrovnatelná dvojice bratří“ (incomparable paire of brethren) |
| vojakum | „beare them off as I may“ = obráním se jich (ne „ponesu je“); velebná panovnice |
| verse | „Commaund the pelfe“ = nevládli mamonem (ne „neporučili mamonu“) |
| 001 | beze změn |
| 002 | „pestiferous Pope“ = zhoubný (ne morový) papež; doplněno {Pyke} (glosář tvar zná přes normalizaci) |
| 003 | Archer/archer důsledně **lučištník** (dosud se střídal s „lukostřelec“); srozumitelnější věta „one in fiue of a ready shot“; marginálie „Bow men haue most vse in open field, and in set battels; shot …“ nově vyložena (viz sporná místa); „fierie shot … to themselues“ = střelcům samým; v poznámce: Pistollier je ve slovníku na slovnik-5 a je obrněný jako Pietranell |
| 004 | doplněno {short weapon}, {Target}; konvoje = doprovod {Conuoyes} (heslo glosáře); odstraněny zdvojené {armed Pike}, {Battaile}, {Halbards} na téže straně |
| 005 | „selected bandes“ = vybrané **setniny** (ne houfy), též v marginálii; poznámka o knihách: Stratioticos je L. a T. Digges, The Arte of Warre W. Garrard a R. Hichcock |
| 006 | vaward/rereward uvnitř setniny = **čelo/týl** (ne předvoj/zadní voj), doplněno do poznámky; „a souldiers march“ = vojenský pochod; „je z kruhu rozpad“ → „pěkný kruh se rozpadl“; zdvojené {Companie} odstraněno; v poznámce: prapor uprostřed se sudlicemi (ne s halapartníky) |
| 007 | „zbavit … zkaženého plevele“ (pád) |
| 008 | „entreth into this action“ = vstupuje do této služby |
| 009 | Captaine generall = **generální kapitán** (ne nejvyšší kapitán) |
| 010 | zdvojené {campes} odstraněno; nový výklad marginálie „vnmeete“ (viz níže); marginálie „Aufidius“ označena jako nejisté čtení |
| 011 | beze změn (jen stav) |
| 012 | Camisada = **kamisáda** podle glosáře; „where men ioyne close“ = kde se muži střetnou zblízka; „small troupes and bands“ = malé oddíly a skupiny (bez {bands}); **na hranici 012/013 byla zdvojená předložka „za“** (012 končila „pokládán za“, 013 začíná „za vrtkavého druha“), proto je na 012 nově jen „bude pokládán“ |

Souhrn podle druhu: věcné nebo významové opravy překladu 12, terminologie 9, stylistika 6, `{…}` (doplněno 4,
odstraněno 6), poznámky a popisy obrázků 9, doplněný text v `de` 0, párování 0 (jen oprava hranice 012/013).

## Sporná místa k rozhodnutí člověkem

1. **003, marginálie** *Bow men haue most vse in open field, and in set battels shot are vsed in all seruices.*
   Překladatel četl „… v otevřeném poli, a [přece] se v řádných bitvách užívá střelců“. Já čtu členění
   „in open field, and in set battels; shot are vsed in all seruices“, tedy CS: „Lučištníci mají největší uplatnění
   v otevřeném poli a v řádných bitvách, střelci se užívají při všech službách.“ V tomto znění to je teď v poznámce.
2. **010, marginálie** *Yet places and times vnmeete to be respected.* Ve skenu stojí zřetelně „vnmeete“.
   Navrhuji ho nečíst jako chybu za „meete“. CS: „Přesto je třeba brát ohled na místa a časy, které [pro válečnou
   prostotu] nejsou vhodné“, tedy na dvůr a místa mimo válku, o nichž mluví sousední text.
3. **012** „to be deuided into many small troupes and bands“: podle zadání je band = setnina, tady ale jde
   o malé skupiny střelců. Použil jsem „malých oddílů {troupes} a skupin“ bez odkazu {bands}. Je potřeba
   rozhodnout, zda vynechat odkaz i jinde, kde „band“ neznamená setninu.
4. **012** „reknowledge batteries“ – „průzkum průlomů po dělostřelbě {batteries}“. Odkaz vede na heslo
   *baterie*, smysl je tu ale průlom. Poznámka to vysvětluje.
5. **004** „Corslelts“ (tisková chyba, ponecháno) – odkaz {…} chybí, protože tvar glosář nezná. Navrhuji
   doplnit do glosáře tvar „Corslelts“, nebo ponechat bez odkazu.
6. **002** „the next naturall weapon for the Englishman“ – CS „nejvlastnější zbraň Angličana [hned po luku]“
   (stránka 004). Doplněk v hranatých závorkách je výklad. Šlo by i „druhou nejpřirozenější zbraň“, bez
   doplňku „nejpřirozenější“.
7. **010** – v cs jsou jména opravená („Aurelianus“, „Avidius Cassius“) a Barretovo znění („Aurelius“,
   „Aufidius Cassius“) je v poznámce. Jestli má cs držet Barretovy tvary („Aurelius“, „Aufidius Cassius“, „Genutius Metius“,
   „Posthumius Tiburtus“), sjednoťte prosím pro celou knihu. Na 011 cs zatím Barretovy tvary drží („Genutiem
   Metiem“, „Postumius Tiburtus“), takže kniha je v tom nejednotná.
8. **venovani-1** „the Dutch“ = „Němci a Nizozemci“ (jeden národ v tisku, dva v cs; vysvětleno poznámkou 4).
   Alternativa: „Nizozemci“ (Barret sloužil v Nizozemí).

## Nejistá čtení
- 010 marginálie „Aufidius.“ / OCR „Ansidius.“ – mikrofilm je rozmazaný.
- 011 „Put if“ (poškozené B), vojakum „b:“, „neithe“ – čteno podle smyslu, ponecháno s poznámkou.

## Návrhy do glosáře (glosář jsem needitoval)
| id | cs | EN tvary | kategorie | pozn |
|---|---|---|---|---|
| luk | luk | bow, bowes, Bowes | zbraň | glosář má jen lučištník ← bowman, Archer |
| sudlice | sudlice | Bill, Billes, Bills, blacke Billes, browne Billes | zbraň | anglická sudlice s černěným nebo hnědě lakovaným železem |
| prosivanice | prošívaný kabátec | Iacke, Iackes, Iacks | zbroj | |
| partyzana | partyzána | Partizan | zbraň | |
| arkebuza | arkebuza | Harquebuze, hargubuze, Hargubuze | zbraň | glosář má jen arkebuzír ← Harkabuzer…; chybí i tvary hargubuziers |
| pistole | pistole | Pistoll | zbraň | |
| pelmel | pelmel | Pell-Mell | taktika | boj zblízka v tlačenici (Barret, slovnik-4) |
| — | (tvar) | Corslelts → půlzbroj | | tisková chyba 004 |
| — | (tvar) | hargubuziers → arkebuzír | | 003 |
| — | (tvar) | Camaradas → světnice | | v kontextu „kamarádi“; zvážit samostatné heslo *kamaráda* (skupina 11–12 mužů, Barret slovnik-2) |

## Osoby a místa pro rejstřík
Stejné jako ve zprávě `preklad-A.md`. Doplněk: William Garrard a Robert Hichcock (The Arte of Warre, 1591), Leonard
a Thomas Digges (Stratioticos, 1579), Peter Whitehorne (překlad Machiavelliho, 1560).

## Obrázky
- `knihy/barret-1598/obrazky/znak-0.jpg`: výřez je v pořádku (celý znak, žádný text); popis jsem opravil.
- `knihy/barret-1598/obrazky/erb-1.jpg`: výřez je v pořádku (celý rámovaný erb); popis jsem opravil.
