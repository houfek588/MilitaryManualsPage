# Revize dávky RA – Smythe 1595: titul, venovani-1 … venovani-15 (sken 0, 2–16)

Všech 16 stran mám zkontrolovaných a mají `stav: zkontrolovano` (`overeno_clovekem: false`).
`over_strany.py --prisne` hlásí u 16 stran 0 chyb a 0 varování. Všechny odkazy `{…}` na stranách dávky jsem ověřil
vlastním skriptem se stejnou logikou jako `over_glosar_odkazy.py` a všechny jsou funkční. Celoknižní běh
`over_glosar_odkazy.py` teď padá na chybě YAML v cizí straně `156.yaml` (ř. 25, sl. 80). Tu stranu jsem neupravoval.

## Kontrola přepisu `de` proti skenu
Každou stranu jsem celou přečetl ze skenu (horní a dolní polovina v šířce 1600 px). Sporná místa jsem ověřil ve výřezech.
Přepis V1/V2 je velmi přesný. Navazování na hranicích stran (affirme, The Emperor / Alexander, instruction,
puissant, thereby, most, exercises) sedí v `de` i `cs`.

| strana | oprava `de` |
|---|---|
| venovani-4 | „to martch forward“ → **„to marrch forward“** (sken má zřetelně „marrch“, ověřeno výřezem). Tisková chyba je ponechaná a vysvětlená v poznámce. |
| venovani-5 | „incampe“ → **„iucampe“** (tisk má převrácené n). Překladatel chybu potichu opravil, vrátil jsem znění tisku a doplnil poznámku. |
| venovani-10 | Marginálie v poznámce opravena podle tisku: „throgh“, „vtterlie“, „conquaied“ (bylo „through“, „conquered“). |

Ostatní sporná čtení jsem ve výřezech potvrdil: „Tullius“ (v2), „Moises“ (v5), „invaded“ s v (v8), „Magistrares“ (v12)
a „Esa, cap 3. 5?“ (v7, viz níže).

## Přehled oprav (typ a počet)
- **Terminologie podle zadání (zhruba 25 míst):**
  - **Prince(s) = panovník**: v1–v10. Dřív tu bylo „kníže/knížata/vladař“ u Alexandra Severa, Justiniána, Murada,
    řeckých císařů a u obecných „princes and gouernours“. Knížata zůstávají jen u biblických náčelníků kmenů
    a u konkrétních knížat (řecká, balkánská, berberská), jak zadání připouští.
  - **common wealth = stát**: v3 („náš stát a obec“), v13 („obcí křesťanstva“).
  - **Policie = správa státu**: v1, dřív „správa obce“. „lawes politike“ = **státní zákony** (v6, dřív „zákony občanské“).
- **Sjednocení v celé dávce:**
  - „orders and exercises militarie“ = **vojenské řády a cvičení**: celkem 18 míst v v2–v12. V1 psal „válečné“,
    V2 „vojenské“. Rozhodl jsem podle titulu knihy („Orders Mylitarie“ = vojenské řády). „Martiall exercises“
    a „Martial orders“ zůstávají „válečné“.
  - „established Militia“ = **stálé vojenské zřízení**: v9 a v10, dřív „zavedené“.
  - „Barbarie“ = **Berberie**: v14 a v15. Dřív tu stálo „barbarská knížata“ a „v Barbarsku“, v9 už mělo Berberii.
- **Doplněné odkazy glosáře:** `{Standerdes}`/`{Standerds}` (heslo standarta, dřív „korouhve“ bez odkazu) v v4 a v5,
  `{squadrons}` = šiky (v4, dřív „oddílech“), `{alarums}` (v4), `{garison}` (v11, dřív jen v poznámce),
  „10 000 mužů turecké jízdy `{horsemen}`“ (v10).
- **Věcné a stylistické úpravy (asi 15):**
  - Titul: „Potřebné k tomu, aby je … chápali, znali a zachovávali“.
  - v1: nadpis „kteří nacházejí ušlechtilé zalíbení“ a „strážcem míru“.
  - v2: „dobyl velkou část světa“, „Alexandr Veliký“.
  - v3: věta „jakožto [Pánem] toho nejvyššího … čím Bůh trestá“ byla gramaticky nesouvislá, opravil jsem ji.
  - v5: doplněno „Ani je nezavedl proto“.
  - v9: „bojovní a válečně zdatní panovníci“.
  - v10: „propadl změkčilosti“.
  - v11: „Realme“ = království (dřív „říše“), „confounde“ = zanedbali (dřív „zmátli“).
  - v13: slovosled „nemusejí se nijak bát“.
  - v14: interpunkce „, –“ jsem nahradil „ –“.
  - v15: spojení „nedokážou snést ani vydržet nosit a nemají žádnou dovednost“.
  - Několikrát jsem přesunul značku poznámky za interpunkci.
- **Poznámky:**
  - Doplněny 2 (tiskové chyby „marrch“ a „iucampe“).
  - v13: odstraněna redakční poznámka o rozděleném slově „there-|by“, která byla navíc u nesprávného místa. Poznámky
    jsem přečísloval.
  - v7: zpřesněno nejisté čtení marginálie. v1: „Policie“ ≠ policie v dnešním smyslu. v4: Standerdes = korouhve kmenů (Nu 2,2).
- **Párování:** beze změn. Bloky odpovídají odstavcům tisku a `pokracovani` sedí.

## Sporná místa k rozhodnutí člověkem
1. **venovani-4, „they were after gone into the deserts“:** tištěné slovo je přetřené inkoustem a nad ním je rukou
   připsáno „comne“. V `de` je „gone“ podle zbytků písmen. Překlad „přišli“ platí pro obě čtení. Doporučuji ověřit
   v jiném exempláři.
2. **venovani-7, marginálie „Esa, cap 3. 5?“:** za „3.“ stojí nezřetelná číslice („5“, nebo „59“?). V `de`/poznámce
   je teď „[…]“ s komentářem. Pokud jde o verš, Iz 3,1–5 odpovídá citaci.
3. **„Coronels of thousands“ / „Generall“ u Mojžíše (v4):** odkazy na plukovníka a generála jsou v biblickém kontextu
   anachronické, ale odpovídají Smythovu dobovému slovníku. Ponechal jsem je s poznámkou. Alternativa bez `{}` by byla
   „velitelé nad tisíci“.
4. **Rejstřík „Prince“ u biblických a balkánských postav:** „Princes and Chieftaines“ izraelských kmenů, „Cettaine
   Princes of Greece“ a „Princes … Christians“ (v10) zůstaly jako *knížata*. Jinde je Prince = panovník. Prosím
   potvrdit, že tahle výjimka (konkrétní knížata) odpovídá zadání.
5. **„vojenské řády a cvičení“ × „válečné umění a věda“:** v celém věnování (v1–v15 a podle V2 i v16–v25) je teď
   „Arte and Science Militarie“ = válečné umění a věda, ale „orders and exercises militarie“ = vojenské řády a cvičení.
   Na v17 zbývá jedno „válečn… řád/cvičení“ (strana jiné dávky). Doporučuji, aby to revizor RB sjednotil stejně.
6. **Věcné omyly Smytha** (ponechány v textu a vysvětleny v poznámkách): „Leo the fift“ (Lev VI.), Gótové „více než
   500 let“ (asi 300), Trapezunt „za méně než tři léta“ (8 let, 1461), „Cola Iani“ (záměna Jana IV. a Davida
   Komnena), pobití císařovny a dětí 1453 (legenda) a role Jana V. při povolání Turků (spíš Jan VI. Kantakuzenos).

## Nejistá čtení
- v4 „gone“ (přetřeno inkoustem) a v7 číslo za „cap 3.“, viz výše.
- v8: inkoustová skvrna na „of the same“. Čtení je jisté.

## Návrhy do glosáře (needitováno)
| id | cs | anglické tvary | kategorie | pozn |
|---|---|---|---|---|
| vojenske-zrizeni | vojenské zřízení | Militia, Militias, Milicia, Mylitia | organizace | Smythovo klíčové slovo: stálá soustava vojenských řádů, cvičení a útvarů (vojsko); „established Militia“ = stálé vojenské zřízení. V textu zatím bez `{}`. |
| setnik | setník | Centinier, Centiniers | hodnosti | velitel stovky odvedenců (centener), u Smytha pro biblické hodnosti |
| desatnik | desátník | Desynier, Desyniers | hodnosti | velitel desítky (dizener). Pozor na zákaz „desátník“ u hesla rotmistr, tady jde o jiný význam. |
| zoldner | žoldnéř | Mercenaries, Mercenarie, mercenaries | vojsko | na v10 a v15 bez odkazu |
| poplach | (rozšířit tvary) | alarum, alarums | – | funguje přes normalizaci (Larum), tvary doplnit pro jistotu |
| standarta | (rozšířit tvary) | Standerdes, Standerds | – | funguje přes normalizaci |

## Osoby a místa pro rejstřík
Platí seznamy ve zprávách `preklad-V1.md` a `preklad-V2.md` (pro v13–v15). K tomu doplňuji Táriqa ibn Zijáda (jen
v poznámce), Giovanniho Giustinianiho (poznámka) a Hugha O’Neilla, hraběte z Tyronu (poznámka v6).
