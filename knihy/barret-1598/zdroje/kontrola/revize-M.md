# Revize – dávka M (str. 229–247, sken 238–256)

Všechny strany mají `stav: zkontrolovano`, `overeno_clovekem: false`.
`python -I nastroje/over_strany.py knihy/barret-1598 229 … 247 --prisne` → 19 stran, 0 chyb, 0 varování.
Každou stranu jsem porovnal se skenem (`archive.org/download/<id>/page/n<sken>_w1600.jpg`), včetně marginálií a čísel.
Zkontroloval jsem i všech 13 výřezů obrazců: všechny obsahují celý obrazec nebo celou tabulku bez okolního textu
a popisy odpovídají. Žádný výřez jsem nenahrazoval.

## Přehled oprav (typ a počet)
| Typ | Počet | Strany |
|---|---|---|
| Přepis `de` podle tisku | 1 | 238: „arme“ → „arine“ (v tisku jasně *arine*; tisková chyba je ponechaná a doplnil jsem k ní poznámku 6) |
| Úroveň nadpisu podle ZADANI_REVIZE (kurzivní mezititul = 3) | 2 | 244 „The guardes and order of watches … Millan“, 247 „The Conclusion“ (obojí z 2 na 3) |
| Věcné a významové opravy překladu | 12 | 233 (*considering* = neboť, ne „Uvažte“), 234–238 (*arme a peece of ground* = **obsadit** kus země, ne „obestavět“; „obestavět {arme}“ zůstává jen u obestavění šiku pikenýry v půlzbroji), 235 („5 [zástupů]“ → „5 řad [tj. zástupů]“ podle tisku), 239 (*to your great trauell* = s námahou z vaší strany), 241 (*falsified his faith*), 244 (*quarters* = směny stráže, ne „čtvrti [noci]“; *visitings* = prohlídky), 245 (*round about to view the same* = obejde hrad; *Gun-makers* = výrobci pušek, ne „puškaři“, protože ti jsou v témž odstavci *Gunner*; *Armourers* = platnéři) |
| Terminologie | 9 | 229/230 *euen Battallions* = rovné bataliony (podle sousedních stran 224–228, dříve „stejné“), 234 *squadron* = šik (ne „čtverec“, jde o obdélník), 239 *Diamant* = kosočtverec (podle glosáře), 245/246 *Artillery* = dělostřelectvo (ne „děla“), 246/247 *quarter* v hradu = **úsek** (podle ZADANI), 247 *Contra Mines* = **protiminy** (heslo protimina, ne „kontraminy“) |
| Značky `{…}` | 11 | odstraněny duplicitní značky téhož hesla na stránce (235 {pikes}, {armed pikes}; 237 {pikes}; 240 {Citadels}, {Fortresses}, {Captaines}), odstraněna {batteries} u *furious batteries* (241 – bořící palba, ne baterie jako postavení), doplněny {traine}/{trayne} (235, 236), {Saw battels} (239), {squadra} a {quarter} (246), {quarters} (247) |
| Stylistika | 8 | 233, 234 („Když je toto hotovo“), 239, 240, 242, 244 |
| Poznámky | 7 | 231 (doplněny chyby tabulky: 1804 místo 1805 u odmocniny 19; 8864 neodpovídá ani 739, ani 729), 235 (výklad *arme*: obestavět × obsadit), 237 (marginálie), 238 (nová pozn. *arine*), 239, 246 (marginálie *iuneo*, úsek), 247 (protiminy, zkráceno) |

Párování bloků, pokračování přes hranici stran (234→235, 238→239, 240→241, 244→245, 245→246), iniciály a slova
rozdělená přes hranici stran jsou v pořádku. Nic z textu nechybí.

## Sporná místa k rozhodnutí člověkem
1. **Str. 247 „The Conclusion“**: úroveň nadpisu. Je to velký kurzivní mezititul, který uzavírá celé dílo. Podle ZADANI
   (kurzivní mezititul = 3) jsem ho přeřadil z úrovně 2 na 3. Pokud má být v obsahu vidět jako samostatný oddíl, vraťte
   úroveň 2.
2. **Str. 244 „The guardes and order of watches obserued in the Castell of Millan.“**: totéž, přeřazeno z úrovně 2
   na 3. „The Election, charge, office and dutie of a Castellano …“ (str. 240) jsem ponechal na úrovni 2 jako obdobu
   „The election and office of a Sergeant Maior“.
3. **Str. 234–238, *arme***: v glosáři má heslo obestavění (šiku) jako tvar i samotné *arme*. Barret ale toto sloveso
   používá ve dvou významech:
   - „to arme or embattell a peece of ground“ = **obsadit čili sešikovat** kus země (zde jsem značku nedal),
   - „arme the front, flankes, and traine with armed pikes“ = **obestavět** (zde je {arme}).

   Navrhuji doplnit k heslu poznámku (viz níže).
4. **Str. 245 *Cabo de squadra***: ponecháno „cabo de squadra {Cabo de squadra} čili kaprál“. Tisk dává obě
   jména vedle sebe („a Cabo de squadra or Caporal“), proto první je ponecháno jako cizí slovo. Kdyby se mělo psát
   „kaprál {Cabo de squadra} čili caporal“, je to stylistické rozhodnutí.
5. **Str. 244 „ten or twelue times euery houre a peece“**: přeloženo doslova „za hodinu“, s pochybností v poznámce
   (snad „za noc“).
6. **Str. 230 „and so vpwards vnto 1000“**: tabulky končí odmocninou 50, tj. u přibližně 10 000 mužů. Překlad drží
   tisk („do 1000“) a nesoulad vysvětluje poznámka.
7. **Str. 235 „whereof 100 make noe account“**: tisk má „100“, snad jde o chybu za „I do“. Ponecháno s poznámkou.

## Nejistá čtení (ověřená ve skenu)
- 238 „arine“: v tisku zřetelně, opraveno v `de` zpět podle tisku.
- 242 „Baskeruile“: písmena *ui* jsou v textu slitá, na okraji je „Baskeruile“. Ponecháno.
- 245 „Aluarado“: druhé *a* je zalité (lze číst i „Aluzrado“). Ponecháno „Aluarado“ s poznámkou.
- 246 marginálie „At the iuneo gate“: v tisku „iuneo“ (porušené „inner“). Doplněno do poznámky.
- 229 tabulka: u odmocniny 14 je ve sl. 4 porušené číslo (1372/1373), poznámku jsem nedoplňoval.

## Návrhy do glosáře
| id | cs | tvary (EN) | kategorie | pozn |
|---|---|---|---|---|
| obestaveni-siku (úprava pozn) | obestavění (šiku) | + empale, empalement | jednotky | U Barreta *arme a peece of ground* = obsadit kus země (ne obestavět); jen *arme the front/flankes* = obestavět. |
| kastelan (úprava pozn) | kastelán | Castellane, Castellano | velitele | Pozn. je bernská (Tschachtlan). Doplnit: u Barreta velitel hradu či citadely (Milán, Antverpy, Metz). |
| kvartyr (úprava pozn) | kvartýr | quarter | opevneni | Doplnit: v pevnosti „quarter“ = úsek hradeb (překládá se „úsek“), v nočních strážích = směna. |
| tenaza | tenaza | Tenaza | opevneni | Barret: malá tvrz (*hold or Keepe*); v Miláně vně těla hradu. |
| tvrz | tvrz | Keepe | opevneni | donjon, poslední útočiště posádky |
| ravelin (tvary) | ravelin | + Rauellin, Rauellyne | opevneni | normalizace je už pokrývá, jen pro úplnost |
| puskar | puškař | Gunner, Gunners | delostrelectvo | dělostřelec (obsluha děla); tak v celé knize |
| modorra | modorra | Modorra | sluzba | šp., druhá (půlnoční) noční hlídka |
| alborada | alborada | Aluarado, Alvarado | sluzba | šp. *alborada*, ranní signál bubnem k propuštění noční stráže |
| krok (pozn) | krok | geometricall pase, going pase | míra | geometrický krok = 5 stop = 2 kroky chůze |
| sik-hlemyzd | šik ve tvaru hlemýždě | Snayle forme | jednotky | spíš cvičební obrat (spirála) |
| nejvyssi-sikovatel | – | (tvar Sergeant Maior už v glosáři je) | – | – |

## Osoby a místa pro rejstřík (beze změny proti překladu)
Cincinnatus, L. Minucius, Gracchus Cloelius, Aequové a Volskové (242), sir Roger Williams, sir Thomas Baskerville,
Alessandro Farnese, vévoda parmský, Sluis 1587 (242), Louis de Bueil, hrabě de Sancerre, Saint-Dizier 1544,
František I., Karel V. (243), Alfonso d'Avalos, markýz del Vasto, „Carolus Drusio“ (neověřen), Mondovì (243),
Berwick-upon-Tweed, milánský hrad, antverpská citadela (244), královna Alžběta I. (247).

## Obrázky (zkontrolované, beze změny)
obrazec-238, 239, 240, 241, 242, 243, 244, 245, 245b, 246, 246b, 247, 247b – výřez i popis v pořádku.
U obrazce 240 je číslo 1804 (odmocnina 19) – chyba je doplněná do poznámky str. 231.
