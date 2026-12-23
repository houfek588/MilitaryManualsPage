# Společné zadání pro agenty – <autor, titul (místo rok)>

Kniha `knihy/<kniha>`. Nejdřív přečti `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` § 2, `kniha.yaml` (`poznamky_k_prekladu`)
a přehled glosáře `python -I nastroje/glosar_io.py knihy/<kniha>`.
<Šablona: vyplň vše v ostrých závorkách, nehodící se body smaž. Obecná pravidla sem neopisuj, jen odchylky této knihy.>

## Předloha
- **Text:** <zdroje/ocr_…/NNNN.txt | zdroje/tcp | jen sken>; spolehlivost: <přesný přepis | OCR s chybami | nepoužitelné>.
- **Sken:** `<adresa pro stažení se {sken} a šířkou>`; výřez: `<adresa výřezu>`.
- **Převod:** <strana N = sken N + …; výjimky od str. …>. Pole `id`, `list`, `strana`, `sken` neměň.
- **Vady exempláře:** <chybějící, zdvojené, prázdné listy | žádné>.

## Přepis
- <znaky a zkratky typické pro tento tisk, příklady pravopisu, který zůstává>
- <co je záhlaví, marginálie a kustoda; marginálie → poznámka „Marginálie: *…* – …“ | jinak>

## Struktura
- Úroveň 1 = <…>, 2 = <…>, 3 = <…>. Jiné nadpisy nevymýšlej.
- <seznamy, tabulky, verše, vyobrazení a jejich soubory>

## Terminologie této knihy
- *<tvar>* = <česky> (<proč, na rozdíl od čeho>)

## Výstup
- `stav`: překladatel `prelozeno`, revizor `zkontrolovano`; `overeno_clovekem` zůstává `false`.
- Zpráva `zdroje/kontrola/<preklad|revize>-<dávka>.md`: opravy, nejistá čtení, sporná místa (originál + překlad + důvod),
  návrhy hesel (id, cs, tvary, kategorie, pozn).

| Dávka | Strany | Obsah |
|---|---|---|
| A | <…> | <…> |
