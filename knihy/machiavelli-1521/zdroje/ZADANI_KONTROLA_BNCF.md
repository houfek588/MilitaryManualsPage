# Zadání – kontrola přepisu a překladu podle exempláře BNCF (Machiavelli 1521)

Projekt `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu
`sys.stdout.reconfigure(encoding='utf-8')`, soubory zapisuj v UTF-8). Kniha `knihy/machiavelli-1521`, všech 246 stran
je přepsáno, přeloženo a revidováno (`stav: zkontrolovano`). Text byl přepsán z malých náhledů exempláře RAH
(asi 250 × 440 px); web teď ukazuje **ostřejší barevné snímky exempláře BNCF Firenze** téhož vydání. Úkolem je
projít svou dávku stran **slovo po slovu proti snímku BNCF** a pak zkontrolovat, že překlad odpovídá opravenému
originálu.

Nejdřív přečti: `PRAVIDLA_PREKLADU.md`, `knihy/machiavelli-1521/kniha.yaml` (`poznamky_k_prekladu`, `sken`),
`zdroje/ZADANI_AGENTUM.md` (pravidla přepisu, dialog, bloky – **oddíl o skenech RAH tímto neplatí**),
`zdroje/ZADANI_REVIZE.md` (závazná terminologie a sjednocení), `SPORNA_MISTA.md` a zprávy
`zdroje/kontrola/bncf-A.md` a `bncf-B.md` (už ověřená sporná místa – znovu je neotevírej, leda by byla zjevně
chybná). Glosář: `python -I nastroje/glosar_io.py knihy/machiavelli-1521`.

## Snímky
- Snímek strany: `knihy/machiavelli-1521/obrazky/bncf-NNNN.jpg`, NNNN = hodnota `sken` ve stránce (čtyřmístně).
  Asi 456 × 700 px, barevně; větší rozlišení BNCF nevydává. **Soubory `bncf-*.jpg` neměň a nemaž.**
- Čti po **4–5 vodorovných pruzích s přesahem, zvětšených ×2,5–3** (PIL `crop` + `resize(..., Image.LANCZOS)`),
  sporná slova ve výřezu ×5–8. Pracovní obrázky jen ve **vlastní podsložce scratchpadu** (název podle dávky), po
  použití je maž. Nikdy nespouštěj Python z té složky.
- Náhled RAH téže strany (pro porovnání exemplářů): `raw/machiavelli-1521/rah/sken-NNNN.jpg`, kde RAH sken =
  2N + 7 pro N r a 2N + 8 pro N v (titul = 9).

## 1. Přepis (`de`)
Porovnej celý text strany s BNCF: písmena (u/v, i/j, c/t, f/ſ→s, n/u, e/c), zdvojené souhlásky, h, et/&/Ɛ,
rozepsané zkratky (q̃, cõ, ꝑ, p̃ …), akcenty (à, è, ò, ù, ì) a apostrofy, interpunkci (. , ; : ?), dělení a spojení
slov, spojení slov rozdělených na konci řádku, **vynechaná nebo zdvojená slova a řádky**, jména mluvčích,
hranice stran (první a poslední slovo) a odstavců. Pravopis tisku zachovej, nic nemodernizuj.
- **Tiskové chyby zůstávají v `de`** a vysvětlí je poznámka (s Errata 123 v – 124 r, pokud místo opravují). Chyba
  přepisu (náš omyl) se prostě opraví.
- Liší-li se BNCF od `de` a náhled RAH čtení `de` jasně potvrzuje, jde o rozdíl exemplářů (oprava za tisku): **text
  edice se nově řídí BNCF** (to ukazuje web), čtení RAH uveď v poznámce („exemplář RAH má …“). Při pochybnosti
  (RAH je rozmazaný) ber, že rozdíl není, a jen oprav podle BNCF.
- Poznámky, které odkazují na „náhled“, „sken N“ (staré číslo RAH) nebo „nečitelné na náhledu“, uveď do souladu:
  místo, které jde na BNCF přečíst, prostě přečti a poznámku zkrať nebo vypusť; odkaz na RAH ponech jen tam, kde
  jde o rozdíl exemplářů.
- `[?]`, `[nečitelné]` a podobné značky v `de` dořeš podle BNCF.

## 2. Překlad (`cs`)
- Každá oprava v `de`, která mění smysl (jiné slovo, zápor, číslo, osoba, vynechaný úsek), se musí promítnout do
  `cs`. Pak čti celé `cs` proti `de`: nic nevynechané a nepřidané, správný smysl, čísla, jména, zápor, kdo mluví.
- Terminologie podle `ZADANI_REVIZE.md`, `kniha.yaml` a glosáře knihy (capitano = vojevůdce s výjimkami popsanými
  ve SPORNA_MISTA.md, battaglione = bataillon, veliti = velité, suono = hudba, alloggiamento = ležení …).
  Rozhodnutí autora projektu neměň. Odkazy `{Termín}` používají italský tvar z tisku.
- Neprováděj stylistické přepisování bez důvodu; opravuj chyby věrnosti, srozumitelnosti a češtiny.

## Pravidla úprav
- Upravuj **jen strany své dávky**; ostatní dávky běží souběžně. Neměň `kniha.yaml`, `glosar.yaml`,
  `SPORNA_MISTA.md`, obrázky ani `id/list/strana/sken`. Návrhy k nim dej do zprávy.
- `stav` zůstává `zkontrolovano`, `overeno_clovekem` nikdy neměň.
- Poznámky `poznamky: - n: / text:`, značky `[^n]` v textu; čísluj souvisle, YAML musí zůstat platné (dvojtečka
  v textu → hodnotu dej do uvozovek nebo blokového stylu, jak to dělají okolní strany).
- Na konci spusť `set PYTHONIOENCODING=utf-8` / `PYTHONIOENCODING=utf-8 python -I nastroje/over_strany.py
  knihy/machiavelli-1521 <id> <id> … --prisne` pro své strany a `python -I nastroje/over_glosar_odkazy.py
  machiavelli-1521`; chyby ve svých stranách oprav.

## Zpráva
Zapiš `knihy/machiavelli-1521/zdroje/kontrola/bncf-kontrola-<dávka>.md`:
1. **Opravy `de`** – tabulka: strana | řádek | původně | nově | chyba přepisu / tisková chyba / rozdíl exemplářů.
2. **Opravy `cs`** – strana, co a proč (stručně).
3. **Poznámky** – přidané, změněné, vypuštěné.
4. **Zůstává nejisté** – co nejde přečíst ani na BNCF (strana, řádek, varianty).
5. **Návrhy** ke glosáři, SPORNA_MISTA.md nebo kniha.yaml.
Závěrečná odpověď: 5–10 řádků shrnutí (počty oprav, nejdůležitější změny, nejistoty).
