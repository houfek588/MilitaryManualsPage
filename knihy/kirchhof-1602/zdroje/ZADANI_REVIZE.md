# Zadání revize – Hans Wilhelm Kirchhof, Militaris disciplina (Frankfurt n. M. 1602)

Platí vše ze `zdroje/ZADANI_AGENTUM.md` (skeny, skript výřezů, pravidla přepisu a překladu, výstup) – přečti ho
celé. Přečti také zprávu překladu své dávky `zdroje/kontrola/preklad-<X>.md` a projdi sporná a nejistá místa.
Text je přepsán ze skenu bez OCR – **přepis `de` je stejně důležitý jako překlad**.

## Úkol
Strana po straně: (1) přepis `de` proti skenu (výřezy, řádek po řádku; čísla, letopočty, jména; vynechaná nebo
zdvojená slova; nejistá čtení ze zprávy rozhodni, nebo ponech s poznámkou), (2) věrnost a úplnost `cs`,
(3) plynulá čeština, (4) terminologie a odkazy `{}` podle tohoto zadání a glosáře, (5) poznámky – věcná správnost
(osoby, letopočty, biblické odkazy), stručnost, (6) nadpisy a jejich úrovně, (7) marginálie – všechny přepsané
v `poznamky` s `[^n]`. Opravy dělej přímo; po revizi nastav `stav: zkontrolovano` (`overeno_clovekem` zůstává
`false`). Ukládej stranu po straně (yaml_io.dump(obj, Path)).

**Hranice dávek:** zkontroluj navázání první strany své dávky na poslední stranu předchozí a poslední strany na
první stranu následující (slovo celé na straně, kde končí; česká věta plynule navazuje; `pokracovani: true`).
Cizí strany needituj – nesoulad uveď ve zprávě.

## Závazné sjednocení (rozhodnuto po překladu; knižní glosář byl doplněn – odkazy, které překladatelé odstranili, vrať)
- **Feldtherr / Feldtherrn = válečný pán** (`{Feldtherr}` nyní funguje), ne „vojevůdce“. Kriegsherr = válečný pán.
- **Kriegsleut(e) = válečníci**, Kriegsvolck = válečný lid; Kriegshandlungen (názvy dílů) = **válečné činy**.
- **Hauffen** podle významu: bojový útvar = **šik** (`{Hauffen}`); oddíl, skupina = **houf** (bez odkazu);
  celé vojsko v ležení či na pochodu = **vojsko** (bez odkazu; ne „voj“ – glosářový voj je část vojska).
  helle / gantze helle Hauffen = **celý houf** (`{hellen Hauffen}` funguje).
- **Wehr / Wehren** ve smyslu opevnění, úseku hradby = **hradby** / „na hradbách“ (bez odkazu); ve smyslu zbraně =
  zbraň (`{Wehr}`), kurtze Wehr = krátká zbraň (`{kurtze Wehr}` funguje).
- **Kundtschafft** ve smyslu zpráv o nepříteli = **vyzvědy** (bez odkazu); v soudním smyslu = svědectví (`{}` ok).
- **Quartier** jako úsek hradeb = **stanoviště** (bez odkazu); jako ubytování = kvartýr.
- **Brandtmeister = výpalný mistr** (`{Brandtmeister}` vede na výpalného mistra).
- **Hofleut(e) / Hoffleut = dvořané** (nové heslo), Häupt-/Hoffahn = **hlavní korouhev** (nové heslo),
  Absag / Feindsbrieffe = **odpovědní list** (nové heslo), Federspieß = **federšpís**, Blutfähnlein = **krvavý
  praporec**, Burß = **družina**, Bewerbsleut = **verbíř**, Feldtprediger = **polní kazatel**, Oberbesoldung =
  **příplatek k žoldu**, Stockhauß = **šatlava**, Feldtgeschrey = **polní pokřik**, blinde Lerman = **slepý poplach**.
- **Oberster Leutenampt** (všechny varianty) = **podplukovník**; Obrist / Oberster = plukovník (u pevnosti velitel).
- Nově fungují tvary mj.: Artalarey, Feldtmarschall, Schantzbauwern, Helnbarten, rheysige Knecht, Duppelsöldner,
  gemeiner Wäybel, Gliedt, Dolmetsch, Claudit, Fuhrknecht, Nohtpforte, Rundel, Garnisounen, Quartaunen,
  Puluermölen, Feuwerwerck, Bechkräntz, Schußgattern, Züchtiger, Ehrenholdt, Außspäher, Gardthauffen, Kommet,
  Zeltnern, losiret, Saulue guarde, Krohnen, Zeugwärter, Duppelhacken, General Wachtmeister, Verlohrn Hauffen,
  Nachtwacht. Ověř výpisem glosáře (`python -I nastroje/glosar_io.py knihy/kirchhof-1602`) a odkazy doplň
  (při prvním výskytu na stránce, tvar přesně podle `de`).
- **Lauffschantzen** = přibližovací zákopy (`{Lauffschantzen}` vede na aproše); **Katzen** ve smyslu zemního
  násypu pro děla = kavalír (bez `{}`), ve smyslu útočného krytu = kočka. Trommenschläger = bubeník (`{}` funguje).
- Tiskové chyby zůstávají v `de` podle tisku, vysvětlení v poznámce (neopravuj je tiše).
- Odkazy tisku na vyobrazení, která v exempláři HAB chybí (str. 027, 045, 125, 141 aj.), vysvětli jednotnou
  poznámkou: „Tisk zde odkazuje na vyobrazení, které v exempláři HAB (240.30 Quod. (2)) není.“

## Nadpisy
Úroveň 1 jen: titul, „Zum Christlichen Leser“, věnování, předmluva, začátky tří dílů (str. 1, 53, 217),
Beschluß (266), rejstřík. Úroveň 2 = číslované kapitoly (číslo + název v jednom nadpisu: „II. Vrsach deß Kriegs.“ →
„II. Příčina války“). Úroveň 3 = drobné mezinadpisy uvnitř kapitol.

## Odkazy do glosáře
Po revizi spusť `python -I nastroje/over_glosar_odkazy.py knihy/kirchhof-1602`; nefunkční odkazy ve své dávce
oprav nebo `{}` odstraň (glosář needituj; návrh do zprávy).

## Výstup
`python -I nastroje/over_strany.py knihy/kirchhof-1602 <id …> --prisne` – 0 chyb. Zpráva
`zdroje/kontrola/revize-<X>.md`: co bylo opraveno (s příklady; zvlášť opravy přepisu `de`), oddíl **„Sporná
místa (k rozhodnutí)“**, oddíl **„Nejistá čtení“**, problémy na hranicích dávek. Do odpovědi shrnutí do 10 řádků.
Pracovní soubory jen ve své podsložce scratchpadu (`…\scratchpad\kir\R<X>\`); výřezy po dokončení strany smaž.
