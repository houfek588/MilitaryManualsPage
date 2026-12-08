# Zadání revize – Lazarus von Schwendi, Kriegs Discurs (Frankfurt 1593)

Platí vše ze `zdroje/ZADANI_AGENTUM.md` (zdroj, skeny, struktura, výstup) – přečti ho celé. Přečti také zprávu
překladu své dávky v `zdroje/kontrola/preklad-T<N>.md` (sporná čtení, rozhodnutí) a projdi sporná místa.

## Úkol
Strana po straně: (1) přepis `de` proti skenu (celé odstavce, iniciály, slova přes hranici stran, vynechané
řádky), (2) věrnost a úplnost `cs` proti `de`, (3) plynulá čeština (střední míra úprav: dlouhá souvětí lze
rozdělit, zachovej autorovu 1. osobu a argumentaci), (4) terminologie a odkazy `{}` podle tohoto zadání a glosáře,
(5) poznámky – věcná správnost, stručnost, žádné spekulace vydávané za jistotu; přepočítej výpočty,
(6) nadpisy a jejich úrovně. Opravy dělej přímo; po revizi nastav `stav: zkontrolovano` (`overeno_clovekem`
zůstává `false`). Ukládej stranu po straně (yaml_io.dump(obj, Path)).

**Hranice dávek:** zkontroluj i navázání první strany své dávky na poslední stranu předchozí a poslední strany na
první stranu následující (věta / slovo přes hranici stran: slovo celé na straně, kde končí; česká věta musí
plynule navázat; odstavec pokračující z předchozí strany má `pokracovani: true`, pokud ho tak má zbytek knihy –
viz venovani-2). Cizí strany needituj – nesoulad uveď ve zprávě.

## Závazné sjednocení (rozhodnuto po překladu, glosář byl podle toho doplněn)
- **Feldtherr / Feldherr = vojevůdce** – nově odkaz `{Feldtherr}` funguje (knižní glosář); doplň ho při prvním
  výskytu na stránce. Kriegsherr = válečný pán. „Kriegs oder / vnd Feldtherr“ = „válečný pán nebo vojevůdce“.
- **Feldtoberster / Feldtobersten / Feldtoberst = polní hejtman**, Feldthauptleut = polní hejtmani – odkazy nyní
  fungují, doplň je.
- **General Leutenant = generálporučík** (odkaz funguje). Deß Feldtherrn Leutenant = poručík vojevůdce.
- **General Oberster vber die Fußknecht = nejvyšší plukovník nad pěchotou**, **General Reutter Oberst = generální
  plukovník jízdy** (knižní hesla, odkazy fungují). Landsknecht Oberster = plukovník lancknechtů.
- **Articulsbrieff = artikulní list** (nikdy „artikulový“), Articul = artikul(y).
- **Reutterrecht = jezdecký soud** (nové heslo, odkaz `{Reutterrecht}` funguje); Reutter bestallung = služební list
  jízdy; Bestallung ve smyslu výše žoldu = služné / plat (bez odkazu).
- **Wartgelt / Wartgeldt = čekací plat** (nové heslo), **Spittalmeister = špitálmistr** (nové heslo).
- **Wachtmeister = vachmistr** (nikdy strážmistr), Oberster Wachtmeister = nejvyšší vachmistr, Vnterwachtmeister =
  podvachmistr (bez odkazu).
- **Feldtwebel = šikovatel**, Webel / Weblen (volení obcí) = obecní šikovatelé (knižní glosář).
- **Katzen = kavalíry** (knižní glosář → kavalír).
- **Knecht v řádu jízdy** (sluha jezdce) = pacholek bez odkazu; reisiger Knecht = jízdní pacholek. Knecht u pěchoty =
  knecht.
- **Regiment**: jednotka = pluk (`{Regiment}`); vláda / správa / stát = podle smyslu bez odkazu.
- **Kriegsraht** jako sbor = válečná rada (bez odkazu); jako osoba = válečný rada.
- Büchsen u jezdců = ručnice (bez odkazu); Hakenschützen = střelci z hákovnic (nikdy „hákovníci“).
- Mercatanter = markytáni, Lohsung = heslo, Brennfahnen = paličský praporec, Entsatzung = vyproštění – odkazy fungují.
- Oslovení v předmluvě/věnování: E. G. = Vaše Milost.

## Odkazy do glosáře
Po revizi spusť `python -I nastroje/over_glosar_odkazy.py knihy/schwendi-1593`; nefunkční odkazy ve své dávce oprav na
známý tvar nebo `{}` odstraň (glosář needituj; návrh do zprávy). Tvar v `{}` musí přesně odpovídat textu `de`.

## Výstup
`python -I nastroje/over_strany.py knihy/schwendi-1593 <id …> --prisne` – 0 chyb. Zpráva
`zdroje/kontrola/revize-R<N>.md`: co bylo opraveno (přepis / překlad / terminologie / poznámky, s příklady), co zůstává
sporné (DE + CS + důvod) – oddíl **„Sporná místa (k rozhodnutí)“**, nejistá čtení, problémy na hranicích dávek. Do
odpovědi shrnutí do 10 řádků. Pracovní soubory jen ve své podsložce scratchpadu; stažené skeny po použití mazat.
