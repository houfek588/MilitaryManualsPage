# Kontrola tabulkových stran – dávka A

Strany: `006v`–`011r` (sken 16–25, První knížka, praporce 1–250) a `012v`–`015r` (sken 28–33, Druhá knížka,
100–16 200 knechtů). Každá buňka porovnána se skenem BSB (výřezy horní a dolní poloviny tabulky v nativním
rozlišení, sporné buňky zvětšeny 3–5×). Ověřen počet řádků (27 na stranu, na 011r 7), první a poslední řádek
a čísla praporců v 1. sloupci Druhé knížky (jen u násobků 400: 1–6, 7–13, 14–20, 21–27, 28–33, 34–40).
Všech 16 stran: `stav: zkontrolovano`, `overeno_clovekem: false`. `over_strany.py --prisne`: 16 stran, 0 chyb, 0 varování.

## Odchylky tisku od výpočtu (přepsáno do de i cs, poznámka [^1])

| Strana | Řádek | Sloupec | Tisk | Výpočet | Poznámka |
|---|---|---|---|---|---|
| 008r | 97 praporců | knechti | 28800 | 38800 | tisková chyba; řada 196 a zbytek 384 počítány ze správných 38 800 |
| 008v | 112 praporců (44 800) | do křídel | 179 | 279 | 44 800 − 211² = 279 |
| 009r | 147 praporců (58 800) | do křídel | 226 | 236 | **nejisté čtení**: prostřední číslice slabě otištěná, tvar spíš 2 (nesestupuje pod linku jako 3); OCR čte také 226 |
| 010v | 222 praporců (88 800) | v řadě | 267 | 297 | zřejmě obráceně vsazená 9; zbytek 591 odpovídá 297 |
| 014r | 8 900 knechtů | knechti | 9900 | 8900 | tisková chyba; řada 94 a zbytek 64 počítány ze správných 8 900 |

Ostatní neshody v `ocr_rozdily.txt` pro skeny 16–25 a 28–33 jsou chyby OCR (6 ↔ 0, 3 ↔ 2, slepená čísla), tisk
odpovídá výpočtu.

## Text vsazený do tabulky (blok `odstavec`)

Šablona se lišila od tisku na většině stran. Podle tisku jsou dva typy sazby:

- **typ „gemacht“** (006v, 009v, 010v, 015r): „Auß solchen **Knechten** ein geuierdte schlachtordnung **gemacht** /
  kommen inn ein gliedt.“ + „**Vnnd inn** die flügel.“ → cs „Udělá-li se z tolika knechtů čtvercový šik, …“ (beze změny),
- **typ „geschlossen“** (007r, 007v, 008r, 008v, 009r, 010r, 011r, 012v, 013r, 013v, 014r, 014v): „Auß solchen
  **knechten** ein geuierdte schlachtordnung **geschlossen** / kommen inn ein gliedt.“ + „**Vnd in** die flügel.“
  → cs „**Sestaví-li** se z tolika knechtů čtvercový šik, …“.

„Hat.“ jen na 006v (řádek 1) a 012v (řádek 400). „Haben“ bez tečky (tisk „Ha= ben“ bez tečky, ověřeno zvětšením):
008r, 008v, 010r, 013v, 014v. Na 012v a 014r stojí „Haben“ v jednom řádku se slabou stopou tečky – ponecháno
„Haben.“ (nejisté). cs „Mají.“ ponecháno všude.

011r: nadpis „Ende des ersten Buchs.“ (úroveň 2) ve skenu ověřen, znění i umístění pod tabulkou souhlasí.
cs „Konec první knihy.“ – sjednotit s tím, jak překladatel textových stran přeloží „Das Erste Buch“ (kniha / knížka).

## Nejistá čtení (bez dopadu na data)

- 009r, ř. 147, zbytek 226 / 236 – viz tabulka výše.
- 007v, ř. 74, 29600 – slabě otištěná 9, čtení jisté podle tvaru.
- 009v, ř. 188/189, zbytky 124 a 524 – slabý otisk, čitelné, shodné s výpočtem.
- 010r, 1. sloupec ř. 209, 215, 216 – poškozené/useknuté číslice praporců, pořadí jednoznačné.
- 013r, ř. 2800, řada „52“ – poškozená dvojka, shodné s výpočtem.
- 014r, poslední řádek (27 praporců) – číslo praporce v 1. sloupci téměř nečitelné, pořadí jednoznačné.

## Sporná místa k rozhodnutí

1. 009r: tisk „226“ × výpočet 236 – čtení prostřední číslice není jisté; navrhuji ponechat 226 s poznámkou (stav nyní).
2. Tečka za „Haben“ na 012v a 014r (slabá stopa) – nyní „Haben.“; případně sjednotit na „Haben“.
3. 011r: cs nadpisu „Konec první knihy.“ vs. případné „Konec první knížky.“ podle překladu textových stran.

## Návrhy do glosáře

Žádné nové termíny (text v tabulkách používá jen Fendlein, Knecht, geuierdte Schlachtordnung, Glied, Flügel –
vše v `kniha.yaml`). Případně doplnit tvar „geschlossen“ (Schlachtordnung schließen = sestavit šik) k heslu šik.
