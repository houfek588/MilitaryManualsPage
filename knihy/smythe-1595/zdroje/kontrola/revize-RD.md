# Revize dávky RD – Smythe 1595, str. 036–070 (sken 71–105)

Všech 35 stran má `stav: zkontrolovano` a `overeno_clovekem: false`. Žádná strana dávky neměla `overeno_clovekem: true`.
`over_strany.py … 036–070 --prisne`: 35 stran, 0 chyb, 0 varování.
`over_glosar_odkazy.py knihy/smythe-1595` **spadne** na `strany/156.yaml` (cizí dávka: neplatný YAML, ř. 25, sl. 80 –
nejspíš dvojtečka v neblokové poznámce „OED: …“). Proto jsem odkazy na stranách 036–070 ověřil stejnou mapou tvarů
(`build.mapa_tvaru` + `glosar_io.heslo_znacky`): 0 nefunkčních odkazů.

## Přehled oprav (typ a počet)
| typ | počet | strany |
|---|---|---|
| compertiment „oddíl“ → **oddělení** (s tvaroslovím: rod, shoda) | asi 110 výskytů | 044–064 (hlavně 044–052, 057, 060–063) |
| doplněno `{compertiment(s/es)}` (první výskyt na straně) | 24 | 036–041, 044–053, 055–057, 060–064 |
| doplněno `{piques}` u zbraně | 6 | 037–041, 049 |
| další doplněné odkazy (`{drummer}`, `{trompettor}`, `{Coronels}`, `{paces}`, `{phifers}`, `{drummes}`, `{vauntguard}`, `{vaungard}`, `{vauntguarde}`, `{short weapons}`, `{Dimilaunces}`, `{dimilaunces}`, `{standards}`, `{footmen}`) | 19 | 037, 038, 041, 045, 046, 049, 051, 055, 061, 066, 068–070 |
| terminologie podle ZADANI_REVIZE | 7 | 047, 052, 057–059: „zbrojnoši“ → „obrnění muži“ (armed men, jako jinde v knize); 066: „lord generálporučík“ → „generálporučík“ + upravená poznámka (vysvětlení jednou v dávce) |
| věcné opravy překladu | 4 | 054: chybělo číslo „8“ (*all these 8. field peeces*); 048: překlad nesledoval errata (*forpart and corner* → „přední části a rohu“); 062: „šiku či šiku“ → „šiku čili voje“; 064: zdvojené „aby … aby“ na hranici 063/064 |
| stylistika a gramatika | 10 | 036 (*professe armes* → „hlásí k vojenskému řemeslu“; přeformulováno „jejichž setnin pikenýři“), 039 („Tímto udělání“), 040, 043 („dal se s ním do křížku“), 044 (neúplná vazba *ought himselfe … or else to command*), 051, 053, 060, 067 („rozmístil bych oněch 4 vojů“), 069 (vazba „maje … bych“), 070 (anakolut) |
| poznámky | 8 | 036 n. 2 a 044 n. 5 (compertiment přepsáno na „oddělení“, zkráceno), 044 n. 2 a 4, 050 n. 1, 052 n. 1, 057 n. 6, 060 n. 2, 063 n. 1 a 3, 037 n. 4 (*cōpanie* → *companie*), 066 n. 4 |

Přepis `de` jsem porovnal s TCP strojově na všech stranách (rozdíly jsou jen rozepsané zkratky, doplněná nečitelná
místa a čtení podle skenu, uvedená ve zprávách A2–A4). Na skenu jsem ověřil: 045 (*so the rest* – na skenu poškozené
písmeno, čte se „tho“; ponecháno *the*), 062 (*145.* s rukopisnou opravou na 143) a 063 (*.5o in* – nula dopsaná
inkoustem, *piquiers*). Errata 36/31, 39/18, 43/3, 48/9, 48/16, 56/26, 62/11, 63/18 a 63/33 mají poznámku na správné
straně, žádná položka errat nechybí.

Návaznost: 035 → 036, 042 → 043 (*which* | *performed* / „když je to“ | „vykonáno“), 063 → 064 (*of .150.* | *marching
.5. in a ranke* / „každé z nich o 150 [mužích],“ | „pochodující po 5 v řadě, přitáhla“) a 070 → 071 souvisle v `de`
i `cs`. Na 064 jsem upravil začátek, aby větu ze 063 dokončoval bez zdvojeného „aby“.

## Sporná místa k rozhodnutí člověkem
1. **044 – „goe athwart 25. ranks“**: EN *presently to goe athwart 25. ranks: not from flanke to flank, but from frunt to
   backe … betwixt the fiue and thirtith soldior of his right hand, & the fiue & twentith souldior of his left hand*,
   CS „napříč 25 řadami, ne od boku k boku, nýbrž od čela k týlu“. Šik má 35 řad, číslo 25 odpovídá spíš počtu zástupů
   pravé části (25). Může jít o tiskovou chybu nebo o nepřesné vyjádření. Ponecháno a vysvětleno v poznámce.
2. **„Rereregardrereward“ (066–071)**: CS „druhý zadní voj“ s poznámkou na 066. Alternativy: „zazadní voj“ nebo
   ponechat anglický tvar kurzívou.
3. **Battleaxes jako metonymie pro vojáky**: 063 má „[muži s] válečnými sekerami“, 064–066 „válečné sekery
   {battleaxes} čili halapartníci“ (metonymie jako v tisku). Obojí je srozumitelné, ale v dávce to není jednotné.
   Návrh: na 063 ponechat výklad (první výskyt) a dál zachovat metonymii, nebo vše převést na „halapartníci (válečné
   sekery)“.
4. **„Weapons of volee“** = „střelné zbraně“ nebo „střelci“ podle smyslu, bez `{}` (tvar *volee* vede na heslo
   „salva“). Vysvětleno na 046 a 065. Návrh hesla viz níže.
5. **042/044 – „deputie Sergeant Maior“, „Lieutenant Sergeant“, „sergeant Maiors Lieutenant“**: jde o téhož
   zástupce nejvyššího šikovatele. Přeloženo „zástupce / poručík nejvyššího šikovatele“, „pěší poručík“ s poznámkami.
6. **069 n. 2**: rozestavení vojů (předvoj vpravo, zadní voj vlevo, hlavní voj a druhý zadní voj ve druhém sledu)
   je odvozeno z toho, kam Smythe staví kyrysníky. Výslovně to neříká.
7. **Glosář – poznámka hesla `oddeleni`** („úsek … tvořený jedním druhem zbraně …, který v pochodovém útvaru
   následuje za ostatními“) u Smytha 1595 nesedí. Compertiment je sloupec o stálé šíři (4–10 zástupů) na celou
   hloubku šiku, ze kterého se šik skládá přimknutím boků nebo zad. Návrh pozn. viz níže.

## Nejistá čtení
- 045: *so the rest to strike a march* – na skenu poškozené *e* („tho“), ponecháno *the*.
- 063: *.5. in frunt* – v exempláři je nula dopsaná inkoustem (*.5o*), TCP má *.50*. `de` podle tisku, překlad podle
  errat 50.

## Návrhy do glosáře
| id | cs | tvary (en) | kategorie | pozn |
|---|---|---|---|---|
| oddeleni (upravit pozn) | oddělení | + compertimentes, Compertiment, conpertiment | jednotky | Compertiment – u Smytha sloupec pikenýrů (či jiné zbraně) jedné nebo dvou setnin o stálé šíři (4–10 zástupů) na celou hloubku šiku; šik se z oddělení skládá přimknutím boků nebo zad a znovu se na ně dělí (soutěska, pochod). Tvar *compertimentes* teď funguje jen přes koncovku -es. |
| hlavni-bubenik (doplnit tvar) | hlavní bubeník | drummer Maior, drommer Maior | hodnosti | *drummer Maior* teď vede jen na „bubeník“ (037) |
| trubac (doplnit tvary) | trubač | trompetter, trumpettor | hodnosti | 037–040: tyto tvary nevedou na heslo |
| poplach (doplnit tvar) | poplach | Alarum | – | 052 |
| ztraceny-houf (doplnit tvar) | ztracený houf | forlorn hopes, forlorn hope | jednotky | 065, normalizace *forlorne* × *forlorn* se liší |
| delostrelec (doplnit tvar) | dělostřelec | gonners, gunners | dělostřelectvo | 054, 055 |
| strelne-zbrane (nové) | střelné zbraně | weapons of volee, weapons of fire | zbraně | souhrnně všechny zbraně na dálku (luk, kuše, arkebuza, mušketa) a metonymicky i jejich nositelé; nesmí vést na „salva“ |
| sik-ctvercovy-co-do-mustva (doplnit tvar) | šik čtvercový co do mužstva | iust squadron, iust square, iust squadrons | taktika | 057–059 |
| velitelska-hul (nové) | velitelská hůl | warder | výstroj | 037–040 |
| druzina (nové) | družina | societie, societies | jednotky | 067, 070 |
| guidon / praporec (nové) | guidon; praporec | Guydon(s); pennon(s) | prapory | 066 |
| vudce (doplnit tvar) | vůdce | Conductor, Conductors | hodnosti | 066, velitel menšího jízdního oddílu |
| soutěska (nové) | soutěska, průsmyk | straight, straights, passage | terén | 047–055 |

## Osoby, národy a místa pro rejstřík
- Švýcaři (*Suissers*), jejich nejvyšší šikovatelé ve Francii (037, 063); Italové a Španělé (062); Francie (063);
  anglický národ (065).
- Smythův nevydaný spis *Certen military discourses, and Arithmetical tables …* (1580/1585), str. 41.
- Robert Dudley, hrabě z Leicesteru (jen v poznámce na 066 jako příklad generálporučíka).
