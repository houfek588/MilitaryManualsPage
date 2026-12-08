# Zadání revize – Hans Lhor, Kriegs Feldbüchlin (Dillingen 1569)

Platí vše ze `zdroje/ZADANI_AGENTUM.md` (zdroj, skeny, foliace, část A pro text, část B pro tabulky) – přečti ho celé.
Navíc přečti zprávy `zdroje/kontrola/preklad-A.md`, `preklad-B.md` a pro tabulky `tabulky-C1.md`, `tabulky-C2.md`,
`tabulky-D.md` (sporná čtení, ověřené příklady, tiskové chyby tabulek).

## Úkol
Strana po straně: (1) přepis `de` proti skenu BSB (celé odstavce, čísla, iniciály, sporná místa ze zpráv),
(2) věrnost a úplnost `cs` proti `de`, (3) plynulost češtiny, (4) terminologie a odkazy podle tohoto zadání,
(5) poznámky (věcná správnost, stručnost, výpočty – přepočítej je), (6) u obrázků popis proti obrázku. U prvních
stran tabulek knížek ověř, že popis sloupců odpovídá výkladu knížky v překladu (a naopak). Opravy dělej přímo;
po revizi strany nastav `stav: zkontrolovano` (`overeno_clovekem` zůstává `false`). Ukládej stranu po straně.

## Závazné sjednocení (rozhodnuto po překladu)
- **Feldoberster = polní hejtman** (podle glosáře; 070v má dosud „nejvyšší polní hejtman“ – oprav).
  **General Oberster = nejvyšší polní hejtman**, **Hauptgeneral = vrchní generál**, General = generál.
- **Schlacht** = u Lhora vždy **šik** (bitevní sestava), ne bitva – odkaz `{Schlacht}` / `{Schlachten}` vede na heslo
  šik (knižní glosář). quatrirte / geuirte / geuierte Schlachtordnung, quatrierte Schlacht = **čtvercový šik**
  (odkaz na „šik“); Quatrat / Quadrat = **čtverec** (heslo čtverec).
- **Driangel / Triangel / drieckete Schlacht** = **trojúhelník / trojúhelníkový šik** (heslo trojúhelník).
- **abbrechen = odlomit** (nové heslo „odlomit (pochodový šik)“, tvary abbrechen, abzubrechen, abbricht) – doplň
  odkaz `{abbrechen}` při prvním výskytu na stránce, kde v `de` stojí.
- **langen zug / zůg = dlouhý pochodový šik** (odkaz `{langen zug}` / `{langen zůg}` → pochodový šik); samotné
  „zug“ podle smyslu pochod / pochodový šik.
- **linie / linien (herab)** v tabulkách = **sloupec**, bez odkazu. **Mal** (4. sloupec knížek 5–10) = kolikrát.
- **Hauff / hauffen** = houf (odkaz na „šik“ jen kde jde o bitevní sestavu, jinak bez `{}`).
- **Beuelchshaber = velitel** (odkaz → velitelé), **Kriegspersonen = válečníci** (odkaz → válečný lid),
  **Kriegsman = válečník**, **Feind / Feindt = nepřítel bez odkazu**, **fortel = výhoda (fígl) bez odkazu**.
- **Autorova chyba 072r:** 8281 mužů po 7 → v 91. řadě **13krát** (tisk „21“); tabulka na 110r má 13 – poznámka
  na 072r to má uvádět stručně.
- **Číslování knížek:** „první knížka“ … „čtvrtá knížka“, knížky 5–10 = „knížka o dlouhém šiku po dvou / třech …
  sedmi vedle sebe“ – v nadpisech překládej věrně („První knížka, když jdou dva vedle sebe …“).

## Odkazy do glosáře
Po revizi spusť `python -I nastroje/over_glosar_odkazy.py knihy/lhor-1569`; nefunkční odkazy **ve své dávce**
oprav na známý tvar, nebo `{}` odstraň (glosář needituj; chybějící pojem navrhni ve zprávě). Tvar v `{}` musí
přesně odpovídat textu `de` dané strany.

## Výstup
`python -I nastroje/over_strany.py knihy/lhor-1569 <id …> --prisne` – 0 chyb, žádná „poznámka bez odkazu“.
Zpráva `zdroje/kontrola/revize-<dávka>.md`: co bylo opraveno (přepis / překlad / terminologie / poznámky, s příklady),
co zůstává sporné (DE + CS + důvod), nejistá čtení. Do odpovědi shrnutí do 10 řádků. Pracovní soubory jen ve své
podsložce scratchpadu; stažené snímky po použití mazat.
