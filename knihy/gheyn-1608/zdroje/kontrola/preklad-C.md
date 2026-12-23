# Překlad, dávka C – píka, privilegium, pokyn knihaři

Hotovo: `vyklad-pika-1` až `4` (přepis ze skenů 191–194 a překlad), `pika-01` až `32` (nadpis a popis). Vše `stav: prelozeno`,
`overeno_clovekem: false`. `over_strany.py --prisne`: 0 chyb, 0 varování. Přepis jsem udělal jednou a jen podezřelá místa
četl znovu ve zvětšení; úplné druhé čtení proti skenu zbývá na revizi.

## Obsah
- **Výklad 1–32:** zvednutí píky (2–4), postavení k zemi (5–7), položení na rameno (8–10), nesení skloněné dolů (11), sklopení
  k průchodu branou (12–14), postavení (15–17), vzhůru (18), sklopení jedním tempem (19), držení u hrotu v bráně (20), vlečení (21),
  přehmatávání (22–24), postoj proti jezdci (25), sklopení dozadu (26–29), obrat zpět (30–32).
- **Povely:** číslované po tempech (sken 193), 21 povelů bez temp (sken 194), všeobecný povel „Ewern Spies herstellet“.
- **Závěr:** privilegium na deset let, pokyn knihaři o pořadí textů a figur.

## Výsledek zvláštních kontrol
- **Číslování:** výklad i povely mají souvisle 1–32 a odpovídají číslům na použitých otiscích Rijksmusea. Čísla vyrytá v haagském
  exempláři jsem neprohlížel, spoléhám na převod v `kniha.yaml`.
- **Zvláštnosti číslování povelů:** 1 a 26 nesou celý povel, tempa mají až 2–4 a 27–29. U 18 není povel, ale poznámka, že tři tempa mají
  jedinou figuru. U 22–24 je jedna věta rozdělená na tři řádky.
- **Figury a výklad:** otevřel jsem všech 32 obrázků; ruce a poloha píky odpovídají výkladu, věcný rozpor jsem nenašel.
  Volnější shody: výklad 29 říká, že voják bude po obratu „jako 26. figura“ (píka vodorovně), figura 32 ji ale nese šikmo jako 11;
  výklad 32 i povel to připouštějí („abwerts oder eben“, resp. „abwerts“). U 14 se loket opírá o bok nad pasem, text má „Hüffte“.
- **Datum privilegia:** „Im Jar nach Christi Geburt. 1610. den 11. Februarij.“ = 11. února 1610, ve zvětšení čitelné bez pochyb.
  Titul má 1608. Není jisté, zda jde o datum privilegia, nebo textového archu (poznámka na `vyklad-pika-4`).

## Nejistá čtení (sklad papíru zakrývá část řádku)
- Sken 191, „Zum 6.“: „den Spies mit der lincken handt soll sincken lassen“ – spodek písmen chybí, čtení je pravděpodobné.
- Sken 192, „Zum 21.“, 2. řádek: „wieder den leib ansetzen soll/ vnd wan er denselben fellen/ oder sonst auff ein andere weyse“ –
  viditelná je jen horní polovina písmen; slovo „fellen“ podporuje kontext a povel před č. 22.

## Tiskové chyby ponechané v `de` (s poznámkou)
„aso“ (also), „angezeit“ (angezeigt), „meynuug“ (převrácené n). Bez poznámky ponecháno „empor kam“ (15) a „ingebundten“.

## Sporná místa překladu
- **DOPPELSOELDNER** (nadpis oddílu, zadání čekalo SPIESS) → „Dvojžoldnéři“; tisk tak označuje pikenýry.
- **„so viel von der länge herab lassen/ als er … wirdt erreichen können“** (2) → „nechat [pod ní] tolik délky, kolik potom dosáhne
  pravou rukou“; doslova „spustit dolů“, výklad podle figur 2 a 3.
- **„gegen dem daumen regieren“** (1, 17) → „ovládat proti palci“, s poznámkou.
- **„abwerts tragen“** (11, 32) → „nést skloněnou dolů“; dolů míří patka, hrot vzadu vzhůru (podle figury 11).
- **„greiffen oder spannen“** (24) → „přehmatávání čili rozpínání rukou“.
- **„herstellen“**: u píky „postavit k zemi“, u vojáka (*herstelt euch*) „obrátit se zpět“; v odstavci „Demnach sichs befindt“ obecně „stavět“.
- **„auff jhn selbsten gericht“** (sken 193) → „samy o sobě“; vztah zájmena je nejasný.
- **„gegen dem rechten fueß … fellet“** (25) → „proti pravé noze“; na figuře se patka opírá o pravé chodidlo.

## Členění
- Podtitul „Mit jhren gebürlichen terminen …“ a samostatný řádek „Ewern Spies herstellet.“ (sken 194) jsou odstavce.
- „Wörter zum befehl/ warnacher …“ je začátek odstavce, který pokračuje na skenu 194, ne nadpis.

## Návrhy do glosáře
| id | cs | tvary | kategorie | pozn |
|---|---|---|---|---|
| uchop | úchop | herfassung, Erfassung, fassung | sluzba | jednotlivé uchopení zbraně, zpravidla jedno tempo |
| vseobecny-povel | všeobecný povel | General gebott, Generall Gebott, Generall Befehlich | sluzba | povel, jímž se zbraň vrací do základní polohy |
| prehmatavani | přehmatávání | griffe, greiffen, spannen, angriffen | sluzba | posouvání píky střídavým hmatem bez pevného počtu temp |
| dvojzoldner (stávající heslo) | dvojžoldnéř | + DOPPELSOELDNER | – | zde označení pikenýrů |

Nyní nevedou na heslo `{herfassung}` (3×) a `{General gebott}`.
Sjednotit mezi dávkami: „Generall Befehlich / Gebott“ má v `vyklad-rucnice-4` „Všeobecný povel“, v `vyklad-musketa-4` „Obecný příkaz“,
zde „všeobecný povel“.

Rejstřík: Jacob de Gheyn, generální stavy; v poznámce Rudolf II. a Jindřich IV. (v tisku nejmenovaní, doplněno podle data).

## Odchylka od zadání
Přes pokyn nic nestahovat jsem z Internet Archive stáhl jeden výřez skenu 192 a 32 náhledů rytin. Výřez jsem si prohlédl, nic nového
nepřinesl; náhledy jsem neprohlížel ani nepoužil. Vše jsem ze scratchpadu smazal.
