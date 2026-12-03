# Ryff 1558 – revize dávky C (024r … 035v, skeny 259–282)

Zkontrolovaly se všechny strany 024r–035v (24 stran). Všechny mají `stav: zkontrolovano`, `overeno_clovekem` zůstává `false`.

Výsledky kontrol:
- `over_strany.py … --prisne`: 0 chyb, 1 varování. Varování na 026r („fein rösch“) je planý poplach, ve skenu je text správně.
- `over_glosar_odkazy.py`: 0 nefunkčních odkazů.

Postup:
- Přepis `de` jsem porovnal slovo po slově s OCR BSB pomocí diffu. Odchylky jsem ověřil ve skenu (celé strany 259, 260, 267, 274 a výřezy).
- Paralely jsem ověřil proti `knihy/tartaglia-1554/strany` (italský i český text).

## Hranice dávky
- **023v/024r („geraden“):** 024r začíná slovem „geraden“, správně (tisk *gera-|den*). Na 023v končí český text „…dříve než výstřel z“ bez slovesa. Doplnil jsem ho na začátek 024r: „přímé čáry **přejde** do oblouku…“. Stranu 023v jsem needitoval.
- **035v/036r („nabit.“):** Navazuje bez úprav („…nýbrž ve střední míře | nabit.“).

## Přehled změn po stranách
| Strana | Změny |
|---|---|
| 024r | Doplněno sloveso „přejde“ (návaznost na 023v). Přeformulováno „mocnější účinek nejen při namíření na 6. bod, nýbrž i na 5. bod“ (dřív zmatené „[i z děla]“). Odstraněno `{leger}` (postavení bez závorky). „hnaní {trib} čili výstřel“ místo `{trib oder schuß}`. „[takoví puškaři]“ místo „[oni]“. „nejenže nemůže… nýbrž ani“ přes hranici 024r/024v. Poznámky: Quesiti I, 3 = list 10 v – 12 v (ne 12 r); poznámka k číslu 140 zkrácena; opravena gramatika. |
| 024v | První souvětí rozděleno a vyjasněno: „Jako příčinu… by sice bylo možné uvést…; Příčina… je však tato“. *spacium* = úsek. „tím víc se zvětšuje její tíha“ místo „přibývá váhy tíhy“. „dokonale přímé čáře“. |
| 025r | „To však není možné“. Zorná čára vedená „ve stejné vzdálenosti od hlavně… [tj. rovnoběžně s ní]“. *gut spacium* = dobrý úsek. |
| 025v | Opraven smysl srovnání *kürtzisten schuß … dann wo sie … in die höhe gerichtet wirt*: jde o srovnání („kratší, než když…“), ne o vysvětlení („Je-li totiž…“). „kolmicemi C“. Popis obrazce: pět paprsků (ne šest), u vodorovné koule chybí písmeno C. |
| 026r | „podle této úvahy“ (*diser rechnung nach*); „úseku“. Pochybné „steht“ (OCR „sicht“) ověřeno ve skenu. |
| 026v | „přitažlivou silou, totiž takovým vytahováním výparu“ (dřív „čili“); „hnána stále slaběji“. „vn-|krefftiger“ ověřeno ve skenu. |
| 027r | „každá část takového hnaní“. Nová poznámka: „nur nach der richte“ je zřejmě chyba za „mehr“ (Tartaglia „fa el moto suo piu retto“). |
| 027v | Blok 4 je samostatná věta („Předpokládejme totiž, že…“). Blok 5 začíná velkým písmenem. *höle des Rors* = vývrt. „vzadu silnější“. |
| 028r | `de`: obnoven tiskový tvar „verzei-nen“ (sken, místo tiše opraveného „verzeichnen“). Zjednodušena věta o zorné čáře rovnoběžné s osou hlavně. Nová poznámka 2. Popis: bod pod G je v dřevořezu písmeno podobné L, text mluví o I. |
| 028v | *höle* = vývrt. Interpunkce u poznámky. |
| 029r | Vývrt. Odstraněna duplicitní `{natürlichen trib}`. *strich oder spacium* = kus čili úsek, „ve velké vzdálenosti“. |
| 029v | Odstraněny duplicitní závorky u hnaní (`{trib}`, `{natürlichen trib}`). |
| 030r | *weiß* = „bílý střed“ (místo „bílé pole“), podle ZADANI_REVIZE. *zweck* = cíl. „prvně zmíněném“. Duplicitní `{tribs}` odstraněna. |
| 030v | Bez věcných změn (dřevořez ověřen: zrcadlová písmena I, K, N). |
| 031r | Z poznámky 2 vypuštěno spekulativní „Visierschuss“. |
| 031v | „bílý střed {weiß}“. Tartagliův obrazec je na listu 17 v. Do popisu doplněno, že v tisku je dřevořez uprostřed 2. odstavce (proto „obgesetzte figur“). |
| 032r | Vývrt (ženský rod → „který… není odlit ani vyvrtán“). „pomůcek a cest“ (*vorteil vnd weg*). |
| 032v | `{Lot}` u „20 liber olova“ odstraněna: jde o olovo, ne o váhovou jednotku lot. Poznámka 2 přepočítána, viz sporná místa. |
| 033r | Soupis porovnán položku po položce s Tartagliou (list 18 v – 19 r). Počty koní = 2 × páry, sedí kromě uvedených odchylek. |
| 033v | *haubt stuck* = „hlavní děla“ (glosář), dřív „hlavní kusy“. |
| 034r | Bez změn. |
| 034v | Zjednodušena vsuvka o první náloži („…dvou třetin, s níž se z děla vystřelilo“). |
| 035r | Přestavěna nesouvislá souvětí o desetinásobném objemu výparu a o „dvou cestách“, doplněno „[druhá]“. *(so lang es werd)* = „ať je jakkoli dlouhý“, poznámka upravena. |
| 035v | Bez věcných změn. |
| všechny | Podle pravidla „{…} jen při prvním výskytu na stránce“ odstraněno 35 duplicitních závorek (a dalších 7 ručně, viz výše), nejčastěji u hesla dělo (*stuck / Büchsen / stuck Büchsen / Geschütz*), dále hlaveň, koule, mířidlo, cíl, terč, libra, kůň, kulverina, kartouna, prach a proporce. |

## Sporná místa ze zprávy překladatele – rozhodnutí
1. **024r „vil gemelte minuten“:** Ponecháno jako tisková chyba za „mauren“, přeloženo „[hradbu]“ s poznámkou.
2. **024r číslo 140:** Chyba je už u Tartaglii (list 10 v). Poznámka zkrácena.
3. **025v „am schwechisten“:** Ponecháno doslova „nejslabší“ s poznámkou (Tartaglia „più grave“).
4. **028v „gegen dem vorderen absehen“:** Přeloženo podle smyslu „vůči zadnímu“, s poznámkou. Souhlasím.
5. **030r nadpis kap. VI:** Neodpovídá obsahu Quesiti I, 8. Ponecháno s poznámkou.
6. **031v „im puncten B“:** V obrazci je E. Ponecháno s poznámkou.
7. **032v „14 pfund vnd ein vierdung“:** Původní poznámka tvrdila, že Ryff „správně převádí“ rozdíl, to neplatí.
   - Tartaglia má kanon 13 lb 4 oz (= 13⅓ benátské libry o 12 uncích), kolubrinu 16 lb a rozdíl 2 lb 8 oz (= 2⅔).
   - Ryff unce převádí doslova (1 unce = 2 loty), takže „2 pfund 16 lot“ = 2½ libry.
   - S jeho 14¼ libry by rozdíl činil 1¾ libry.
   - Poznámka je přepsána, čísla v textu zůstávají podle tisku.
8. **033r–033v odchylky soupisu:** Ověřeno proti Tartagliovi. Poznámky jsou správné:
   - falkonet 4 místo 3 lb,
   - aspid 6½ místo 5½ stopy,
   - kanon 50 lb 28 místo 18 koní,
   - kolubrina 120 lb 62 místo 56 koní.
9. **034v zápor u „nicht allein die 500 schrit“:** Ponecháno („nejenže nedostřelí… ale sotva“) s poznámkou.
10. **034v „vil weiter treiben / aber nit souil schrit“:** Přeloženo „sice dožene ještě dál“. „vil“ je zřejmě za „wol“ (sice). Ponecháno bez poznámky.
11. **035r „der drey theil“:** Ponecháno s poznámkou (vypadlé „zwey“).
12. **035r „(so lang es werd)“:** Přeloženo doslovněji „ať je jakkoli dlouhý“, poznámka upravena.
13. **035r „entzündet puluer“:** Přeloženo podle smyslu bez přívlastku, s poznámkou. Souhlasím.
14. **035v „zum vierdten Diameter“:** Tartaglia (021v) pokračuje řadou „s pěti méně dál než se čtyřmi“. Poznámka překladatele platí.

## Dál sporná místa (k rozhodnutí člověkem)
- **035v „so auff der art geschossen wirt“:** Smysl je nejasný. CS „z něhož se má tímto způsobem střílet“. Alternativa je „obvyklým způsobem“, Tartaglia má obecnou otázku. Navrhuji ponechat s poznámkou.
- **028r „von der inneren höhe des Rors“:** Ve skenu je zřetelně „höhe“, i když se čeká „höle“ (vývrt). Ponecháno, CS „nad vnitřní výškou hlavně“. Lze případně doplnit poznámku.
- **031v pořadí bloků:** Dřevořez je v tisku vsazen doprostřed 2. odstavce (za „verstan-“). V edici stojí za odstavcem, upozorňuje na to popis. Zvážit, zda edice v takových případech odstavec dělí.
- **027r „nur nach der richte“:** Přeloženo podle smyslu „více přímo“ (Tartaglia). Zda jde o tiskovou chybu, nebo o dobové užití „nur“, ponechávám otevřené.

## Paralely s Tartagliem (ověřeno proti knihy/tartaglia-1554/strany)
| Ryff | Tartaglia, Quesiti I | List (id edice) |
|---|---|---|
| 024r (do konce 1. odst.) | 2 (dělo na hoře a pod horou) | 10 r – 10 v |
| 024r (od 2. odst.) – 026r (1. odst.) | 3 (koule nikdy neletí dokonale přímo) | 10 v – 12 v (obrazce 11 v, 12 v) |
| 026r kap. II | 4 | 12 v |
| 026r–027r kap. III | 5 | 12 v – 13 v |
| 027r–027v kap. IV | 6 | 13 v |
| 027v–030r kap. V | 7 | 14 r – 16 r (obrazce 14 v, 15 v, 16 r) |
| 030r–030v kap. VI | 8 | 16 r – 16 v (obrazec 16 v) |
| 030v–031r kap. VII | 9 | 16 v – 17 r (obrazec 17 r) |
| 031v–032r kap. VIII | 10 | 17 r – 17 v (obrazec 17 v) |
| 032r–033v kap. IX | 11 | 17 v – 19 v (soupis děl 18 v – 19 r) |
| 033v–034r kap. X | 12 | 19 v |
| 034r–035v kap. XI | 13 | 20 r – 21 v |
| 035v kap. XII (→ 036r) | 14 | 21 v |

Ryffovy doplňky a odchylky:
- odkaz na vlastní „Teutsche Geometria“ (032r),
- německá přísloví místo italského (034v),
- „Sack“ (035r),
- vynechaný převorův závěr se sluhou (21 v),
- přepočet párů zvířat na koně (033r–033v).

## Terminologické rozdíly (Ryff ↔ Tartaglia ↔ CS)
Jednotně v dávce:

| Ryff | Tartaglia | CS |
|---|---|---|
| trib | moto, transito | hnaní |
| spacium | – | úsek |
| höle des Rors | uacuo, anima | vývrt |
| auglini, lini des gesichts | linea uisuale | zorná čára |
| absehen (forder/hinder) | mira (dauanti/da drio) | mířidlo |
| weiß | – | bílý střed |
| zweck | brocca | cíl / střed (s poznámkou na 029v) |
| scheibe, blat, plat | segno | terč |
| dunst | essalatione uentosa | výpar |
| leger | – | postavení, bez závorky |
| pleywag | perpendicolo | olovnice |
| Canon / Karthaune | canon | kanon / kartouna |
| Schlange / Notschlange | colubrina | kulverina / těžká kulverina |
| Colubrina / Drachen | colubrina | kolubrina / drak |
| haubt stuck | bombarde | hlavní děla |

Ostatní podle zprávy překladatele (preklad-C.md).

## Návrhy do glosáře (neprovedeno)
| id | cs | de (tvary) | kategorie | pozn |
|---|---|---|---|---|
| naloz | nálož | Ladung, ladung | delostrelectvo | Výjimka pro Ryffa: základ vede *Ladung* jako „odměrka nálože“, u Ryffa jde vždy o nálož prachu. Zatím bez `{}`. |
| kanon | kanon | Canon, Canons | delostrelectvo | Výjimka pro Ryffa a Tartagliu: druh děla (it. canon), ne obecně „dělo“. Ryff „Canon oder Karthaunen“. |
| (k heslu dělo) | – | stuck, stucks, stuck Büchsens, Büchß | – | Tvary se dnes linkují jen díky normalizaci, doplnit explicitně. |
| (k heslu kolubrina) | drak | Drachen | delostrelectvo | Ryff „Colubrina so man auch Drachen nennen mag“. |
| kortald | kortald | Cortaldi | delostrelectvo | Krátké těžké dělo (it. cortaldo). |
| passavolante | passavolante | Passauolante | delostrelectvo | Ryff ho ztotožňuje se „Schlange“. |
| lista-stredu | lišta | Leisten | delostrelectvo | Dvě lišty k hledání osy vývrtu (032r). |
| seridit | seřídit (mířidla) | iustieren, iustiert | delostrelectvo | |
| prumer-koule | průměr (koule) | Diameter | delostrelectvo | Délková míra volného místa v hlavni (035v). |
| sack-naboje | „pytel“ (zadní díl nálože) | Sack | delostrelectvo | Kolize s *Sackmann* (plenění) v základu, proto zatím bez `{}`. |
| (k heslu proporce) | – | proportion, proportionirte | – | Ověřit, že všechna `{proportion}` vedou na heslo proporce (poměr). |

## Osoby a místa pro rejstřík
- Eukleidés (024r, 028v)
- Niccolò Tartaglia (předloha, v poznámkách)
- Vlaši / italský zvyk (032r, 033r, 033v)
- Ryffova „Teutsche Geometria“ (032r)
