# Revize – dávka R6 (str. 094–113, skeny 104–123)

Všech 20 stran má `stav: zkontrolovano` a `overeno_clovekem: false`. Kontroly:
`over_strany.py … --prisne` hlásí 0 chyb a 0 varování, `over_glosar_odkazy.py` v dávce 0 nefunkčních odkazů.
Přepis `de` jsem porovnal se skenem, a to každou stranu: celý sken v šířce 900 px a k tomu znakový diff proti OCR BSB.
Text je úplný, iniciály i odstavce sedí s tiskem a slova na hranicích stran jsou na správné straně.
Žádný věcný zásah do `de` nebyl potřeba.

## Opravy podle stran
| str. | změny |
|---|---|
| 094 | Doplněny odkazy `{Feldtherrn}` a `{Capitan de Justicia}` (nadpis). Zrušena poznámka 4 o „Feldtherr“, protože to už vysvětluje knižní glosář. „přiváží domů loupež“ → „přiváží loupež … [do ležení]“. „zločinu“ → „činu“ (frischer Vnthat). „so grell“ → „počínají-li si … příliš nehorázně“. Zpřesněna poznámka 1 (pogača). |
| 095 | Doplněny odkazy `{Mercatanter}`, `{Feldtobersten}`, `{Capitan von der Justicia}`, `{Feldtherrn}` a v nadpisu `{General Reuteroberst}`. Odstraněn nepřesný odkaz `{Reutter Obersten}`. „Při odchodu [ležení]“ → „Při odchodu z ležení“. |
| 096 | Doplněny odkazy `{Feldtherrn}` a `{Lohsung}`. „nebyl poškozen“ → „nebyl zkracován“ (vernachtheilt). Přestavěna věta s „kein Gefahr / oder da man in einem Flecken ligt / kein Finantz“ – lest a finty jsou teď dvě samostatné výhrady. |
| 097 | Doplněn odkaz `{Feldtherrn}`. Drobné úpravy slovosledu („pod trestem“, „je uznán“). |
| 098 | Doplněny odkazy `{Junckern}` a `{Glied}` („v první řadě“). Nadpis „Korouhevník jízdy“ → „Jezdecký korouhevník {Fendrich}“. |
| 099 | Doplněny odkazy `{Lohsung}`, `{Feldtherrn}` a v nadpisu `{General Oberster vber die Fueßknecht}`. Zrušena poznámka 2, protože to už vysvětluje knižní heslo. Odstraněn zavádějící `{Fußvolck}`. Zkrácena poznámka ke směnám. „[v pořadí pochodu]“ → „na pochodu“. |
| 100 | `{Kriegsrath}` odstraněn: válečná rada jako sbor je podle zadání bez odkazu. Doplněny odkazy `{Feldherrn}` a `{Mercatantern}`. „když se s nepřítelem střetne“ (bez podmětu) → „když dojde na střetnutí s nepřítelem, je k nalezení u pluků“. |
| 101 | Doplněn odkaz `{Feldherrn}`. „půjčovali“ → „půjčovali [na žold]“. |
| 102 | Doplněny odkazy `{Spittalmeister}`, `{Feldtherrn}` a `{Mercatantern}`. Přeformulována věta o jazycích hovězího dobytka. Poznámka 2 (Eisengeld) je teď označená jako výklad („patrně“). |
| 103 | Doplněn odkaz `{Articulbrieffs}`. Stylisticky upravena poznámka 3. |
| 104 | Doplněny odkazy `{Feldtherrn}` a v nadpisu `{Weblen}`. Opraven čas sloves („dohadují se“, „Vyžádá si pokyny, když…“). |
| 105 | „[obecní] šikovatele[^1]“ → „obecní šikovatele {Webel}“ (termín z glosáře, ne doplněk). Zrušena poznámka, protože to vysvětluje knižní heslo. Nadpis „O válečném lidu {Kriegsleuten}“ → „O válečnících {Kriegsleuten}“ (Kriegsleute = válečníci). |
| 106 | V nadpisu `{Commissarien}` → `{Muster Commissarien}`. „žraní, chlastání“ → „obžerství, pitky“. |
| 107 | „Nato je otázka“ → „Otázka tedy zní“. Odstraněno zdvojení „pak potom“. |
| 108 | Doplněn odkaz `{Anrittgelt}`. Opravena vazba „aby byl zavázán, aby … nevyměřoval“ → „že … nevyměří … ani nepřijme“. |
| 109 | Doplněn odkaz `{Feldtherrn}` („válečného pána či vojevůdce“). Vypuštěn přidaný údaj „vypalováním“ (marcken = značkovat). „chatrné pacholky“ → „prosté pacholky“ (schlechte Knecht). „jejich mezery“ → „jejich uprázdněná místa“. |
| 110 | Doplněn odkaz `{Feldtherrn}`. „Knechtům tak nic neujde“ → „Knechti tak o nic nepřijdou“ (gehet nichts ab). |
| 111 | Odkazy `{Muster Commissarien}`, `{Wartgelt}` (nadpis) a `{Kriegszahlmeistern}` (nadpis). Zrušena poznámka 1 o čekacím platu, protože to už vysvětluje glosář. |
| 112 | „snadno nestěžuje“ → „jen tak nestěžuje“. U poznámky k Partida doplněna i italština. |
| 113 | Drobná stylistická úprava. `pokracovani: true` jsem podle skenu ponechal, řádek „Doch muß man“ není odsazen. |

Celkem: asi 35 doplněných nebo opravených odkazů `{}` (hlavně vojevůdce, markytáni, heslo, polní hejtman, nové knižní hesla), 4 zrušené nadbytečné poznámky, asi 20 věcných nebo stylistických oprav překladu, 0 oprav přepisu.

## Sporná místa (k rozhodnutí)
- **094** „Da sein sondere vnd ordentliche Justicia nicht vorhanden“: ponechávám „jeho zvláštní a řádná justice“. „sein“ chápu jako zájmeno vztažené k pachateli, tedy justice jeho pluku. Čtení „sein“ = „sind“ je méně pravděpodobné.
- **094** „Brey / oder Bogatz bey den Türcken … genant / vnd äscher Kuchen“: syntax je nejasná. Bogatz (pogača) může být jiný název pro kaši, nebo samostatná položka vedle placek. Překlad drží syntaxi tisku a poznámka to vysvětluje.
- **096** „vnd kein Gefahr / oder da man in einem Flecken ligt / kein Finantz gebraucht werde“: nově překládám „aby se neužívalo žádné lsti, a když se leží v nějakém městečku, neprovozovaly žádné finty“. Gefahr = Gefährde, podvod.
- **103** „Wer nicht erscheinet / ist gut preiß“: v textu je „je vydán na milost a nemilost“, doslovný význam vysvětluje poznámka. Alternativa by byla „propadá [profousovi]“.
- **108** „Staatgelt“ (štábní peníze) a **113** „auff ein genahmts für jhr Person vnd staht“ (pevná částka za osobu a „stát“): oba výklady jsou v poznámkách označené jako pravděpodobné, nejsou doložené.
- **108** „daß niemands kein Knecht / Pferd / Wägen … auff die Musterung leihe“: ponechán „pacholek“. Zákaz míří na obyvatele země, kteří by půjčovali čeleď, ne na knechty pěchoty.
- **110** „soll er dahin mit allem möglichem ernst vnnd fleiß handlen“: „dahin“ nemá jasné vztažení. Ponechán neurčitý překlad „má o to usilovat“.
- **113** `pokracovani: true`: první řádek strany není odsazen, ale předchozí strana končí tečkou na plném řádku. Pokud by se v tisku přece jen jednalo o nový odstavec, stačí příznak smazat.
- **099** Výklad směn 8–4, 4–12, 12–8 jako tří osmihodinových směn přes celý den je v poznámce označen „patrně“.

## Hranice dávky
- **093 → 094**: str. 093 (dávka T5/R5) končí „… den“ / „aby je“, str. 094 začíná „Knechten dieselben …“ / „knechtům rozdělit …“ s `pokracovani: true`. Navazuje to.
- **113 → 114**: str. 113 končí celým odstavcem, str. 114 (už ve stavu `zkontrolovano`) začíná nadpisem kapitoly. Navazuje to.

## Návrhy do glosáře (needitováno)
| id | cs | de (tvary) | kategorie | pozn |
|---|---|---|---|---|
| bezne | běžné | Lauffgelt, Laufgeld, Lauffgeld | žold | Peníze nově naverbovaným na cestu na přehlídkové místo (str. 103, 108). Teď bez odkazu, vysvětleno poznámkou. |
| generalni-plukovnik-jizdy | (doplnit tvar) | General Obersten vber die Reuter | velitele | Str. 100 má „Reuter“ s jedním t, glosář zná jen „Reutter“. Odkaz jsem proto vypustil. |
| obec | (doplnit tvar) | gemeine Mann, gemeinem Mann | | Tvar „gemeine Mann“ (str. 105) nefunguje, použil jsem `{gemeine}`. |
| podvachmistr | podvachmistr | Vnterwachtmeister, Vnterwachtmeistern | stráž | Str. 097 a 099. Teď bez odkazu, vysvětleno poznámkou na str. 097. |
| sarvatka | (doplnit tvar) | Scharmützen | boj | Tvar tisku (str. 105). |
| prehlidkovy-mistr | přehlídkový mistr / komisař | Mustermeister | správa | Str. 113. Zvážit sloučení s heslem „přehlídkový komisař“. |
| platebni-urad | platební úřad | Zahlampt | správa | Str. 110. |
| prisaha / revers | přísaha, protirevers | Eydspflicht, Gegenreuerß, Reuerß | právo | Str. 108. |

Osoby pro rejstřík: Karel V. („Keyser Carln“, str. 109), Filip II. Španělský („König von Spanien“, str. 109).
Národy: Turci, Uhři, Bulhaři (str. 094), Turci a Španělé (str. 113).
