# Zadání revize – Stanislaus Hohenspach, Feldtschreiberey (Heidelberg 1577)

Platí vše ze `zdroje/ZADANI_AGENTUM.md` (zdroj, skeny, struktura, výstup) – přečti ho celé. Přečti také zprávu
překladu své dávky v `zdroje/kontrola/preklad-H<N>.md` a projdi sporná místa.

## Úkol
Strana po straně: (1) přepis `de` proti skenu (celé odstavce, seznamy a tabulky řádek po řádku, čísla, iniciály,
slova přes hranici stran), (2) věrnost a úplnost `cs`, (3) plynulá čeština, (4) terminologie a odkazy `{}` podle
tohoto zadání a glosáře, (5) poznámky – věcná správnost, stručnost; **přepočítej všechny součty a výpočty žoldu**,
(6) nadpisy a jejich úrovně. Opravy dělej přímo; po revizi nastav `stav: zkontrolovano` (`overeno_clovekem` zůstává
`false`). Ukládej stranu po straně (yaml_io.dump(obj, Path)).

**Hranice dávek:** zkontroluj navázání první strany své dávky na poslední stranu předchozí a poslední strany na
první stranu následující (slovo celé na straně, kde končí; česká věta plynule navazuje; `pokracovani: true`). Cizí
strany needituj – nesoulad uveď ve zprávě.

## Závazné sjednocení (rozhodnuto po překladu; glosář byl doplněn)
- **Značky přeplatků v rejstříkových vzorech:** polovinové znaménko tisku = v `de` **„ʒ“**, v `cs` **„½“**; římské
  číslice podle tisku malými písmeny (`j`, `ij`, `iʒ`, `iij` …; ne „J“). Čára před jménem „—“. Sjednoť v celé dávce.
- **Měna:** fl. = zlatý (zl.), kr. = **krejcar**, Cronen = koruny, Thaler = **tolar** (heslo; kurz 68 kr. jen
  odvozený z výpočtu – v poznámce „patrně“), batzen = bac. V `de` zkratky podle tisku.
- **Písaři:** Feldschreiber = **polní písař**, Hauptmans schreiber = **hejtmanský písař**, Musterschreiber =
  **přehlídkový písař**, Schreiber = písař – všechny odkazy nyní fungují, doplň je při prvním výskytu na stránce.
- **Rejstříky a listiny:** Muster Register = **přehlídkový rejstřík**, Rottregister = **rotní rejstřík**, Quittung =
  **kvitance**, Wachtzedel = **strážní lístek**, Paßport = **průvodní list**, Bestallung = služební list,
  Articulsbrieff = artikulní list.
- **Peníze ke žoldu:** Lauffgelt = **běžné** (nové heslo), Hackengelt = **hákovné** (nové heslo), Vbersöld =
  přeplatky (podle glosáře), Sold = žold.
- **Feldherr = vojevůdce** (knižní glosář), Kriegsfürst = válečný kníže, Oberster = plukovník.
- Trommenschlager / Pfeiffer jako jednotlivci = bubeník / pištec **bez odkazu** (heslo „hudba“ je pro celek).
- Führer = vůdce, Furier = furýr – kde tisk sám kolísá (023r/023v, 030r/031r), drž tisk a rozpor uveď v poznámce.
- Tiskař: **Jacob Müller z Güglingen** (ne Göppingen).

## Známé chyby tisku (ponechat v de, vysvětlit poznámkou, pokud ještě není)
- 025v: „Soll euch noch zalen fl. 61. kr. 27.“ – správně 61 zl. 2 kr. (potvrzuje součet na 026r); srážka 50 zl. 58 kr.
  podle přepočtu 51 zl. 28 kr. – ověř.
- 027r: „39 Cronen … thut 60. fl. 24. kr.“ – ověř přepočet (překladatel: 60 zl. 27 kr.).
- 017r „Hacken 7.“ × souhrn 020v (5); 018v „Anno 1560“ × jinde 1566; součty 010v, 011r, 012v, 013v (viz preklad-H2).

## Odkazy do glosáře
Po revizi spusť `python -I nastroje/over_glosar_odkazy.py knihy/hohenspach-1577`; nefunkční odkazy ve své dávce oprav
nebo `{}` odstraň (glosář needituj; návrh do zprávy). Tvar v `{}` musí přesně odpovídat textu `de`.

## Výstup
`python -I nastroje/over_strany.py knihy/hohenspach-1577 <id …> --prisne` – 0 chyb. Zpráva
`zdroje/kontrola/revize-R<N>.md`: co bylo opraveno (s příklady), oddíl **„Sporná místa (k rozhodnutí)“**, nejistá čtení,
problémy na hranicích dávek. Do odpovědi shrnutí do 10 řádků. Pracovní soubory jen ve své podsložce scratchpadu.
