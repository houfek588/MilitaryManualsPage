# Revize – dávka N: str. 237–255 (skeny 249–267), Třetí díl (lancknechtský hrdelní soud)

Stav: všech 19 stran prošlo revizí (`stav: zkontrolovano`, `overeno_clovekem: false`).
`over_strany.py … --prisne`: 0 chyb, 1 varování (250, „fein vnderschiedlich“ – správné čtení, ne chyba OCR).
`over_glosar_odkazy.py`: 0 nefunkčních odkazů v celé knize.

## Přepis `de` proti skenu
Všech 19 stran jsem prošel řádek po řádku proti skenu HAB. **Přepis je spolehlivý, opravy nebyly nutné.**
Ověřeno zvětšeným výřezem: 238 „deß Feindtsgeschrey“ (ne Feldgeschrey jako na 237), 241 „Ludwig von Deben“,
„Anno 47. 48.“, 244 „worgen“ (tisková chyba, v poznámce), 246 „Beheiff“, 247 „(oder dir)“, 248 „Beysessz“,
250 „dz gröste“ (= das, rozepsáno), 251 „Erkändinuß“, 252 „Ehrvergessene“ (1. odst.) vs. „Ehrnvergessene“
(2. odst.) – obojí podle tisku. Odstavce odpovídají tisku 1 : 1 (251 „Oder was sonsten…“ i 248 „So wirdt…“
jsou v tisku odsazené, takže jde o nové odstavce; 253 „Auch soll allhie…“ odsazený není, proto `pokracovani: true`).

## Opravy `cs` (věrnost, plynulost, terminologie)
| Strana | Změna |
|---|---|
| 237 | „válečný křik“ → **polní pokřik {Feldgeschrey}** (glosář); otázka C. přeskládána (předání hole, aby soud mohl pokračovat). |
| 238 | doplněno {Gerichtsbanck}; „dá otázku“ → „položí otázku“. |
| 239 | doplněno {verbanne} a {Gerichtstab}; formule „jak chceme a máme [chtít], aby…“ → „tak, jak máme a chceme, aby…“ (shodně s 236). |
| 240 | {Goldgulten}, {Gerichtsbanck}, {verbannet}; „přečin se odpykává korunami“ → „za tento přečin se platí pokuta korunami…, podle toho, jakou mincí páni na kterém místě platí“; „jedním zlatým {Gülden} ve zlatě“ → „jedním zlatým goldenem“ (Gülden Goldt = golden, ne zlatý). |
| 243 | „celému voji“ → **„celému vojsku“** (dem gantzen hellen Hauffen). |
| 245 | {Rechtstag} přesunut na první výskyt; „zbožná vrchnost“ → „dobrá vrchnost“ (fromme Oberkeit); {Articul}. |
| 246 | {Beyseß}; Außweisung = **nález {Außweisung}** (místo „výrok“, poznámka 3 zrušena – vysvětluje glosář); přepsána nejasná vsuvka o počtu žalob („[po jedné z nich zazněly už] předtím, prvního a druhého soudního dne“). |
| 247 | {Beyseß}, {Trommenschläger}, {Gerichtsbanck}. |
| 248 | {Beysessz}; „konečný výrok“ → „konečný nález {Außweisung}“. |
| 249 | {Beyseß}, {Endtvrtheil}; „k jeho výroku“ → „k jeho nálezu {Außspruch}“. |
| 250 | rozsudková formule: chybná shoda „jsem já … nalezl … uznáváme“ → „jsme já, N., … a moji přidělení spolusoudci … nalezli … a tímto jej také uznáváme“. |
| 251 | „vyhoštěni z voje“ → **„z vojska“**; nadpis XXXI „Výrok…“ → „Nález, jímž se někdo uznává za osvobozeného“. |
| 252 | {Züchtiger} = kat (poznámka 2 zrušena, vysvětluje glosář). |
| 253 | „před celým shromážděným vojem“ → **„před celým veřejně shromážděným vojskem a plukem“** (offenen Hauffen). |
| 255 | 2. důvod převeden z kondicionálu do indikativu podle tisku („sami sebe zatěžujete … svádíte“); „zbožné nálezce“ → „řádné nálezce“ (Frommen). |
| 241, 242, 244, 254 | beze změn v textu (jen stav). |

## Sporná místa (k rozhodnutí)
1. **Gerichtsbanck: soudní lavice, nebo soudní ohrada?** Glosář má Gerichtsbanck pod heslem *soudní ohrada*
   (hledání přijímá i „soudní lavic…“). Ponechal jsem „soudní lavice {Gerichtsbanck}“ kvůli souladu se
   sousedními stranami 231–234 (kap. XI „Gerichtsbanck“ = soudní lavice) a protože v textu se na Gerichtsbanck
   „sedí“ a je „obsazena“ přísedícími. Pokud má platit „soudní ohrada“, je třeba sjednotit celou část 231–262.
   Nadpis XIX „Verbannen oder Spannen der Gerichtsbanck“ = „Zahájení soudu neboli napnutí soudní lavice“
   (při volbě „ohrada“ by znělo přirozeněji „napnutí soudní ohrady“).
2. **243 „dem gantzen hellen Hauffen“** – podle pokynu koordinátora „celému vojsku“; ZADANI_REVIZE zároveň říká
   helle Hauffen = „celý houf {hellen Hauffen}“. Smysl je celé vojsko (škoda pro knížete, jeho zemi a celé vojsko),
   proto „vojsko“ bez odkazu. Alternativa: „celému houfu {hellen Hauffen}“.
3. **237 „Feldgeschrey“** = „polní pokřik“ podle glosáře; v kontextu („ein Lerman vnnd Feldgeschrey sich erhübe“)
   jde spíš o pokřik, poplašný křik v ležení než o heslo. Pokud heslo *polní pokřik* v glosáři znamená heslo /
   bojový pokřik, zvážit zde „poplach a křik v poli“ bez odkazu. 238 má jiný tvar „Feindtsgeschrey“ =
   „nepřátelský křik“ (ponecháno).
4. **Heading XVIII „Schultheissen Vmbfrag an die Gerichtsleut“** = „Rychtářovo otazování přísedících“ (ne
   „hlasování“, jak by dal glosář pro Vmbfrag) – jde o procesní otázky A.–D., ne o hlasování; poznámka to
   vysvětluje.

## Nejistá čtení
- 238 „so offt hochermeltem … jhr geschwohren habt“ – tisk jednoznačně „so offt“ (na 237 „so viel“); poznámka ponechána.
- 241 „Ludwig von Deben“ – čtení jisté, osoba neurčena (snad zkomolené jméno; francouzský pluk lancknechtů u Boulogne 1547/48).
- 246 „doch sich niemandt Beklagter“ – „sich n-“ v tisku poškozené, čtení podle smyslu (ponecháno).
- 249 „Vnd hie über“ – v tisku „hie.über“ (tečka nebo zlomená litera, zřejmě „hierüber“); ponecháno bez poznámky.
- 252 „außgeschlossen“ – v tisku poškozené („auß gesc[h]lossen“), čtení podle smyslu.
- 254 marginálie u „Dann Gott im achten Gebott“ – špatně čitelná, podle navazujících 2.–4. na s. 255 je to „1.“.
- 255 „belüdet“ – tisk „belůdet“; v celé knize se v `de` ů převádí na ü, proto ponecháno.

## Hranice dávky
- 236/237: 236 končí celou větou, kustoda „Schultheis-“ = začátek nadpisu XVIII. V pořádku.
- 255/256: 255 končí celou větou („…abgehöret werden.“), 256 začíná novým odstavcem „Nach stattung deß Eydts…“. V pořádku.
- Uvnitř dávky slova přes hranici stran správně na straně, kde končí (247 „zugegen“, 250 „fürter“, 254 „Nahmen“).

## Návrhy do glosáře (knižní vrstva)
| id | cs | tvary (de) | kategorie | pozn |
|---|---|---|---|---|
| zlaty-golden (doplnit) | zlatý golden | Gülden Goldt | miry | 240 „vmb einen Gülden Goldt“ = tatáž pokuta jako Goldgulten. |
| predvolani (nové) | předvolání | Heischung, vorgebieten, vorgebotten | pravo | Obeslání nepřítomného obžalovaného nebo svědka (247, 254). |
| spolusoudce (nové) | spolusoudce | Mittrichter, Mittrichtern, Mitrichtern | pravo | Přísedící jako soudci po boku rychtáře; dnes bez odkazu. |
| soudni-ohrada (rozhodnout) | soudní ohrada / soudní lavice | Gerichtsbanck | pravo | Viz sporné místo 1 – sjednotit cs pro 231–262. |
| hlasovani (pozn.) | hlasování | Vmbfrag | pravo | Doplnit do pozn., že Vmbfrag je i formální otazování přísedících (kap. XVIII). |

## Osoby a místa pro rejstřík
- Ludwig von Deben, plukovník německých lancknechtů ve francouzských službách – s. 241.
- Boulogne-sur-Mer (Bolonien) v Pikardii, francouzské obléhání 1547–1548 – s. 241.
