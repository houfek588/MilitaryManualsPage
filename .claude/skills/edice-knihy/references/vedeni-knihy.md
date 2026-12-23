# Vedení celé knihy

Podrobnosti kroků jsou v `PRIDANI_KNIHY.md` (odkazy § míří tam). Tady je pořadí, co má platit před dalším krokem, a místa,
kde se práce v minulých knihách kazila.

## Než začneš

- Podívej se do `KNIHY.md` a `git status`: kniha už může být založená nebo rozpracovaná. Stav ukáže
  `python -I .claude/skills/edice-knihy/scripts/stav_knihy.py knihy/<kniha>`; pokračuj od prvního nesplněného kroku.
- Na výchozí volby se neptej (§ 0): celá kniha, překlad i revize, „středně“ plynulý, prázdné strany vynechat. Český název
  navrhni a ohlas na konci. Zeptej se jen tehdy, když by špatná volba znamenala předělat velkou část práce, například
  dvě různá vydání téhož díla.
- **Část knihy může být vynechaná záměrně** (Tartaglia: knihy VII–IX). Prázdné strany proto nejdřív porovnej se zadáním,
  `strany_poznamka` a `KNIHY.md`. Nesedí-li s nimi žádost uživatele (chce „revizi zbytku“, ale zbytek není ani přeložený), řekni mu to
  a zeptej se na rozsah: je to jiná práce, než jakou čekal. Po rozhodnutí nejdřív oprav zadání, jinak dávky dostanou protichůdné pokyny.

## Kroky

| # | Krok | Hotovo, když | § |
|---|---|---|---|
| 1 | Zdroj a licence | sken je úplný, licence dovoluje zamýšlené použití, víš, odkud bude text | 1, 4 |
| 2 | Převod snímek → strana | ověřený na začátku, uprostřed a na konci, hlavně za skládanými listy | 4 |
| 3 | `kniha.yaml`, kostry stran | `zaloz_strany.py --zkouska` sedí se skenem, pak ostrý běh | 2, 3, 5 |
| 4 | Glosář a `ZADANI_AGENTUM.md` | knižní `glosar.yaml` jen se specifiky; zadání ze šablony `assets/` | 6, 8 |
| 5 | Zkušební strana | jednu hustou stranu uděláš sám podle zadání; co v něm chybělo, doplníš | – |
| 6 | Překlad po dávkách | všechny strany `prelozeno`, zprávy v `zdroje/kontrola/` | 8 |
| 7 | Mezi překladem a revizí | glosář doplněný z návrhů, výřezy obrázků, hranice dávek sedí, `ZADANI_REVIZE.md` | 8, 9 |
| 8 | Revize po dávkách | všechny strany `zkontrolovano`, nálezy namátkou ověřené na skenu | 8 |
| 9 | Dokončení | `SPORNA_MISTA.md`, `KNIHY.md` (katalog, zdroje, počet), kontroly a web v prohlížeči | 9, 10 |

Krok 5 nevynechávej. Chyba v zadání se při dvaceti dávkách opakuje dvacetkrát.

## Zdroj a sken

- **Hledej hotový text dřív než OCR.** U anglických tisků do roku 1700 EEBO-TCP (CC0, XML na GitHubu
  `textcreationpartnership/<ID>`), u německých Deutsches Textarchiv, u rukopisů kritická edice. Ověř, že jde o totéž vydání.
- **Licence obrázků je jiná věc než volné dílo.** Dovoluje-li knihovna jen osobní a studijní kopie (NDK), snímky do repozitáře
  neukládej a nech web načítat je z jejího serveru (`sken.id_snimku`, vzor `vlcek-1490`).
- **Knihovna blokuje automatický přístup** (SBB, BNE, Gallica, DTA, Google Books): ochranu neobcházej. Požádej uživatele
  o PDF, nebo najdi jiný exemplář.
- **PDF v `raw/`** může mít přes 100 MB a Read ho odmítne: vytáhni stránky (`pdfimages -j`). Nejdřív projdi náhledy celého
  souboru; hledané dílo bývá jen jeho částí a další svazky ho nemusí obsahovat vůbec.
- Před stahováním stovek snímků zkontroluj místo na disku.

## Nový jazyk originálu

Založ `glosar/jazyky/<jazyk>.yaml`, přidej kód do `jazykove_vrstvy` v `glosar/kontroly.yaml` a krátký oddíl do
`PROFIL_OBORU.md` § 2. Registr `JAZYKY` v `nastroje/build.py` řekne, zda jazyk má normalizaci a koncovky. Bez koncovek (čeština)
se v `tvary` vypisuje každý pádový tvar použitý v `{}`.

## Dávky agentů

- 15–25 stran podle kapitol, na hustém nebo špatně čitelném tisku méně. Nejvýš asi 8 souběžně, další vlna až po nich.
- Každému agentovi dej jen to, co je v [../assets/prompt-davky.md](../assets/prompt-davky.md). Co platí pro všechny, patří do
  `ZADANI_AGENTUM.md`, jinak se to mezi dávkami rozejde.
- V `ZADANI_*.md` neodkazuj na skripty a soubory ze scratchpadu: zadání zůstává v repozitáři a při pozdější revizi už neexistují.
  Napiš adresu skenu nebo příkaz `curl`, který funguje sám.
- Revizi dělá jiný agent, než který překládal. Neříkej mu, co je podle tebe správně; pojmenuj místa, která má prověřit.
- **Dokud běží dávky, neměň glosář ani jejich strany.** Změna pod rukama rozbije kontrolu odkazů a přepisy se přetlačí.
- Dávka spadlá na limit: pokračuj zprávou témuž agentovi. Ukončené strany pozná podle stavu.
- Shrnutí agenta je tvrzení, ne důkaz. Přečti jeho zprávu a nejzávažnější opravy ověř na skenu sám.

## Mezi překladem a revizí

1. Návrhy hesel: obecné pojmy do `glosar/zaklad.yaml` a `glosar/jazyky/`, místní osoby a místa do knihy. V knižním
   `glosar.yaml` smí být každé `id` jen jednou; dávky často navrhnou totéž dvakrát.
2. Zakázané varianty (`nepouzivat`) oprav v textu, neobcházej je v knižním glosáři.
3. Vyobrazení: ke každému bloku `obrazek` doplň výřez (`vyrez_drevorezy.py`, bez hOCR ručně `--region`) a zkontroluj ho okem;
   bez souboru hlásí `--prisne` chybu.
4. Hranice dávek projdi podle výpisu `stav_knihy.py`: chybějící `pokracovani`, zdvojená kustoda.
5. Rozdílné překlady téhož slova rozhodni a zapiš do `ZADANI_REVIZE.md`.

## Závěrečné kontroly

Pořadí je důležité: `test_data_invarianty` porovnává čas `docs/` se zdroji a po pozdější úpravě YAML se **tiše přeskočí**.
Nejdřív tedy build, pak testy, a „OK (skipped=1)“ nepovažuj za úspěch.

```bash
python -I .claude/skills/edice-knihy/scripts/stav_knihy.py knihy/<kniha>
python -I nastroje/over_strany.py knihy/<kniha> --prisne
python -I nastroje/over_glosar_odkazy.py knihy/<kniha>
python -I nastroje/build.py --prisne
VYZADOVAT_DOCS=1 VYZADOVAT_NODE=1 python -I -m unittest discover -s testy -t .
```

Po změně společného glosáře spusť `over_strany.py --prisne` nad všemi knihami, stejně jako CI: nové heslo může začít hlásit
zákaz jinde.

V prohlížeči (launch konfigurace `edice`) projdi rozcestník, obsah, jednu stranu s poznámkou a termínem, obrázek skenu, odkaz do
prohlížeče knihovny a rejstřík. Ve skrytém panelu se náhledy skenů nenačtou, protože mají odložené načítání; není to chyba.

## Závěrečná zpráva uživateli

Česky a stručně: co je hotové, co jsi rozhodl sám (název, datace, terminologie, licence), co zůstává sporné, že nic není
commitnuté a že strany neověřil člověk. Zvýšení verze webu (nová kniha = MAJOR) náleží autorovi; navrhni číslo.
`docs/` je generované a mimo git. Najdeš-li v něm ruční úpravu, přenes ji do `nastroje/web/` dřív, než spustíš build.
