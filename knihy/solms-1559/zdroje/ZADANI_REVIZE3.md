# Zadání 3. revize – Solms 1559 (překlad proti hotovému přepisu)

Kniha prošla překladem, kontrolou a 2. revizí (zprávy `zdroje/kontrola/*.md`, souhrn `SPORNA_MISTA.md`); všech
652 stran má `stav: zkontrolovano`. **Třetí revize kontroluje překlad proti hotovému přepisu `de`, bez skenů.**
Přepis `de` je pro toto kolo konečný. Platí `PRAVIDLA_PREKLADU.md`, `zdroje/ZADANI_AGENTUM.md`,
`kniha.yaml → poznamky_k_prekladu` a rozhodnutí autora projektu v `zdroje/ZADANI_REVIZE2.md` (plynulost
„středně“, terminologie). Rozhodnutí v tomto zadání mají přednost.

## Zdroje a omezení
- **Skeny nestahuj a neotvírej, OCR ani `de` neporovnávej se skenem.** Pracuj jen s textem `de` v YAML.
- **`de` neměň.** Podezřelé čtení (zjevný překlep, vypadlé slovo, nesmyslný tvar) přelož podle smyslu, a je-li
  pro smysl podstatné, dej poznámku; vždy ho uveď ve zprávě v oddílu „Podezřelá místa přepisu“ (strana, citace,
  navrhované čtení).
- Sloučený glosář knihy (český termín ← tvary originálu): `C:\Users\houfe\AppData\Local\Temp\claude\8715394c39d65d7a\9fddb762-2bcc-4de7-8882-3687a60eb2f3\scratchpad\solms\glosar.txt`
  – hledej v něm grepem. Glosář needituj, návrhy dej do zprávy.
- Na disku je málo místa: nevytvářej velké pracovní soubory, scratchpad jen pro drobné poznámky
  (`...\scratchpad\solms\<dávka>\`).

## Úkol (strana po straně)
1. **Věrnost `cs`**: každou větu porovnej s `de`. Hledej vynechaný nebo přidaný text, posunutý smysl, chybně
   pochopené zápory (*nit* = ne), podměty a slovesné vazby, dobové výrazy (*fromm* = zbožný/řádný, *gebürt* =
   náleží, *billich* = náležitý, *ungefärlich* = přibližně, *vorhin* = předtím, *ob* = nad, *erleiden* = snést,
   *verwahren* = zajistit, *Item* = Dále …). **Čísla, míry, mince, součty a výpočty přepočítej**; chybu tisku nech
   a správnou hodnotu uveď v poznámce.
2. **Plynulost** podle 2. revize: dlouhá řetězená souvětí děl na věty, přirozený slovosled, méně „a / také / tak /
   týž“, zachovej dobový tón listin a přísah a autorovu 1. osobu. Toporné kalky přepiš. Neuhlazuj tam, kde je text
   dobrý – měň jen to, co je chybné, nejasné nebo nečeské.
3. **Terminologie a odkazy `{}`** podle glosáře a `ZADANI_REVIZE2.md`:
   - tvar v `{}` musí přesně stát v `de` téhož bloku a vést na heslo, které odpovídá **smyslu v textu**. Odkazy na
     špatné heslo (homonymum: např. *Regiment* jako správa ≠ pluk, *Zeug* jako náčiní ≠ výzbroj/dělostřelectvo,
     *Recht* ≠ soud, *Eisen* jako okovy …) odstraň nebo nahraď správným;
   - odkaz na totéž heslo jen při prvním výskytu na stránce;
   - termín, který glosář zná, a dosud nemá odkaz, doplň při prvním výskytu na stránce;
   - české slovo v textu musí odpovídat heslu (nebo jeho dovolenému tvaru); varianty z `nepouzivat` (✗) nahraď.
   Termíny, které glosář nezná nebo vede jinam, navrhni do zprávy.
4. **Poznámky**: oprav věcně chybné, zkrať rozvleklé, zruš ty, které jen opakují heslo glosáře. Odkazy
   `[[id|text]]` musí vést na existující stranu (v textu odkazu nepoužívej hranaté závorky). Nová poznámka jen
   tam, kde čtenář bez ní nepochopí reálii, termín nebo nejasné místo.
5. **Sjednocení v dávce**: stejný pojem = stejné slovo; stejné formule (oslovení, tituly, přísahy) stejně.
6. **Stará sporná místa**: v `SPORNA_MISTA.md` a ve zprávách k tvým stranám (`zdroje/kontrola/`, hlavně
   `revize2-*.md`) najdi nerozhodnutá místa svých stran. Co lze rozhodnout z textu a kontextu (bez skenu),
   rozhodni a oprav; ostatní **přenes** do zprávy.
7. **Struktura**: bloky, `id`, `sken`, `typ`, `uroven`, `pokracovani` a `overeno_clovekem` neměň (strany s
   `overeno_clovekem: true` vůbec needituj). Zjevnou chybu struktury (nadpis na špatné úrovni, chybný
   `pokracovani`) uveď ve zprávě, neopravuj. `stav` zůstává `zkontrolovano`.
8. Ukládej stranu po straně (Edit se zachováním formátu, nebo `yaml_io.dump(obj, Path)` z `nastroje/yaml_io.py`);
   po každém zápisu ověř, že se soubor načte.

**Hranice dávky:** stranu před první a za poslední stranou dávky si jen přečti (návaznost vět); cizí strany needituj.

## Závazná terminologie (výběr, úplně v `ZADANI_REVIZE2.md` a glosáři)
- *Oberst / Oberster / Obersten* samostatně = vždy **plukovník** (výjimka jen v Deváté knize u vrchního velitele
  celého vojska = „vrchní velitel“: 9-004v, 9-005v, 9-007v, 9-011r, 9-018v). V knihách 1–8 zůstává „plukovník“
  i tam, kde jde zjevně o nejvyššího polního hejtmana; takové místo dostane poznámku (rozhodnutí 2026-12-09). Složeniny podle glosáře
  (*Oberster Feldhauptman* = nejvyšší polní hejtman, *Oberster Zeugmeister* = nejvyšší zbrojmistr).
- *Fendlin* u jízdy = korouhev, u pěchoty = praporec; *Fendrich* u jízdy = korouhevník, u pěchoty praporečník
  – **v celé knize** (rozhodnutí autora projektu 2026-12-09).
- *Rüstung / Röstung / Kriegsrüstung* = vždy **výzbroj** (heslo `vyzbroj`, rozhodnutí 2026-12-09); *Harnisch* = zbroj; *Zurüstung* = vždy **vystrojení** (heslo `vystrojeni`).
- *Item* = „Dále“ **bez dvojtečky** (rozhodnutí 2026-12-09).
- *Büchsen / Feurbüchsen / Rohr* jako ruční palná zbraň (u jezdců a pěšáků) = **bez odkazu**; heslo „puška“ se nezřizuje (rozhodnutí 2026-12-09). *Handtbüchsen / Handror* = ručnice (s odkazem).
- *Kriegßleut* = válečníci; *Justitien* = justice; *Veldoberster* = polní hejtman; *Drosser / Droß* = trénní kůň;
  *Gerüster pferd* = zbrojný kůň; *Büchsenpulver* = střelný prach; *Durchleuchtig* = osvícený.

## Výstup
- `python -I nastroje/over_strany.py knihy/solms-1559 <id …> --prisne` – 0 chyb;
  `python -I nastroje/over_glosar_odkazy.py knihy/solms-1559` – 0 nefunkčních odkazů ve tvých stranách.
  (Konzole je cp1250: v Pythonu používej `sys.stdout.reconfigure(encoding='utf-8')`.)
- Zpráva `knihy/solms-1559/zdroje/kontrola/revize3-<dávka>.md`:
  přehled změn podle stran (věcné opravy překladu, plynulost jen souhrnně, odkazy přidané/odebrané/přesměrované,
  poznámky), **Rozhodnutá stará sporná místa**, **Sporná místa k rozhodnutí** (DE + CS + návrh), **Podezřelá místa
  přepisu**, chyby struktury, **návrhy do glosáře** (id, cs, de, kategorie, pozn).
- Do odpovědi shrnutí do 12 řádků. Nic necommituj.

## Dávky
Seznam stran každé dávky je v zadání agenta (dávky K1A … K9C, řazeno podle skenu, bez přesahu přes hranici knihy).
