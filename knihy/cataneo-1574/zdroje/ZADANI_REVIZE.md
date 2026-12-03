# Zadání korektury – Girolamo Cataneo, Most briefe tables (Londýn 1574)

Platí `PRAVIDLA_PREKLADU.md`, `zdroje/ZADANI_AGENTUM.md` (hlavně **ORIGINÁL JE ANGLICKY** a přepis ze skenu) a
`kniha.yaml` → `poznamky_k_prekladu`. Strany jsou ve stavu `prelozeno` (přepis ze skenu + překlad čtyř dávek,
zprávy `zdroje/kontrola/preklad-A…D.md`). Cílem je **korektura překladu jako celku**: věrnost anglickému originálu,
plynulost („středně“), správnost výpočtů a jednotnost napříč knihou.

## Sjednocení napříč knihou (závazné)
- Šik: *battaile / battayle* = šik (jen ve smyslu boje „bitva“), *square battaile of people* = šik čtvercový co do
  mužstva, *square battaile of grounde* = šik čtvercový co do plochy, *twofolde battaile* = dvojnásobný šik,
  *aray / raye* = pochodový šik (řady za sebou při pochodu), *rancke* = řada (muži vedle sebe), *in length* =
  do hloubky (počet řad), *in breadth* = do šířky (mužů v řadě), *from shoulder to shoulder* = rameno vedle ramene,
  *from breast to backe* = od prsou k zádům (hloubka), *maniple* = manipul, *heade / taile* = čelo / týl,
  *flancke* = bok, *ouerplus* = přebytek, *exceede* = přebývat.
- Muži a zbraně: *footeman* = pěšák, *armed Pikes* = ozbrojení pikenýři (v půlzbroji), *vnarmed Pikes* =
  neozbrojení pikenýři, *Corslet* = půlzbroj, *harkabuzer* = arkebuzír, *sleeue of harkabuzers* = rukáv arkebuzírů,
  *horne* = roh, *men at armes* = kyrysníci, *light horsemen* = lehcí jezdci, *winge* = křídlo, *Ensigne* = prapor.
- Velitelé: *Captaine* = kapitán, *Generall* = generál, *Maister of the Campe* = polní maršálek, *Sargeant Maior* =
  nejvyšší šikovatel, *Sargeant* = šikovatel. Pochod: *Vantgarde* = předvoj, *Retroguarde* = zadní voj,
  *Scoutes* = zvědové, *spye* = vyzvědač, *Labourers* = zákopníci, *baggage* = trén, *Poste* = oddíl / vojsko na pochodu.
- Počty: *square roote* = odmocnina; čísla a výpočty přesně podle tisku, tiskové chyby jen v poznámce.
- Nadpisy: úroveň 1 = oddíl, 2 = příklad („První příklad“), 3 = obrazec („První obrazec“).

## Na co se zaměřit
- Porovnej každý blok `cs` s anglickým `de`; **anglický přepis ověř ve skenu** (hlavně čísla, ſ/f, zkratky).
  Hranice stran: slovo rozdělené přes stranu patří na stranu, kde končí; odstavec přes stranu `pokracovani: true`.
- Aritmetiku příkladů přepočítej (6 450 mužů, 56 řad × 115, odmocniny 129 a 125…).
- Plynulost: rozděl přetížená souvětí; zachovej tón praktické vojenské příručky.
- `{…}` jen u věcných termínů v anglické podobě z tisku, při prvním výskytu na stránce. Glosář je závazný.
- Obrázky: výřezy `obrazky/*.jpg` otevři a ověř, že `popis` odpovídá (počty řad a mužů, nápisy).
- Poznámky: zpřesnit, zbytečné vypustit, neopakovat glosář. Sporná místa ze zpráv překladatelů rozhodni, kde to jde.
- Neměň `overeno_clovekem` (zůstává `false`). Po kontrole `stav: zkontrolovano`. Ukládej stranu po straně.
- Na konci `python -I nastroje/over_strany.py knihy/cataneo-1574 <tvoje strany> --prisne` (0 chyb) a zpráva
  `zdroje/kontrola/revize-<dávka>.md` (co jsi změnil, rozhodnutá a dál sporná místa, návrhy do glosáře).
