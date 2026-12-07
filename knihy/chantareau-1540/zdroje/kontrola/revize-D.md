# Revize – dávka D (Chantereau 1540): fol. 23 r – 30 v (sken 51–66)

Všech 16 stran jsem porovnal se snímky z PDF (strana PDF = sken + 2) a nastavil `stav: zkontrolovano`
(`overeno_clovekem: false`). `over_strany.py --prisne`: 16 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`:
v dávce už nejsou nefunkční odkazy.

## Přehled oprav
| typ | počet | strany |
|---|---|---|
| přepis `de` proti snímku | 0 | Přepis všech 8 výkladů a 8 nadpisů sedí. Ověřil jsem i sporná čtení překladatele: „faiz“, odkazové znaménko u „faisans rengs“, „au naturer“, „compenant“, „accompaignez“ (027v, 030v). |
| nové výřezy obrazců (ořezaný rám nebo ornament) | 8 | obrazec-51 (levý úponek), -53 (dolní ornament, pravý okraj), -55 (dolní ornament, pravý okraj), -57 (visutý ornament dole), -59 (levý i pravý rám, FLANC a visutý ornament), -61 (pravý úponek), -63 (doladěn okraj), -65 (visutý ornament dole) |
| věrnost a plynulost `cs` | 7 | 023v (chyběla vazba „que si…“ – „tak, že budou-li…“, „soubstenir vng gros faiz“ s poznámkou), 025v, 026v, 027v („en effect“ ≠ „totiž“, „rengez dixneuf en long“ = „v 19 řadách za sebou“), 028v („de front et teste“ = „v čele neboli v hlavě [šiku]“ místo zdvojeného „v čele a v čelní řadě“), 029v (nejasné „Ti pochodují“ – podmět jsou pikenýři), 030v (podmět „qui marchent par troys ordres d'enseignes“ jsou halapartníci) |
| nefunkční odkaz `{…}` | 1 | 028v `{rengées}` odstraněn (tvar v glosáři není) |
| nadpisy kartuší | 8 | „Šik o 500 pikenýrech“ → „Šik 500 pikenýrů“ podle už zkontrolovaných stran 015r–020r |
| popisy obrazců | 8 | Sjednocen tvar „FRONC – čelo (dole vzhůru nohama)“ a „kosočtverečky“ jako na zkontrolovaných stranách. Upřesněny údaje „jak uvádí výklad“, doplněny odkazy na protější stranu s výkladem. 024r: levá skupina má 2 sloupce vně rámu. 026r: rozpis 176 halapartníků. |
| poznámky | 9 | Doplněny odkazy na protější stranu s obrazcem a nová poznámka 023v/2; 025v/1 doplněna o 176 halapartníků z kresby. |

Počty mužů jsem nepočítal znovu celé. Namátkou jsem ověřil řádové schéma a krajní hodnoty u 024r (9 × 10 + křídla
po 27), 026r, 027r, 028r, 029r a 030r (řady, p na krajích, 5 × 67 + 69 + 10 = 414 halapartníků). Všechny počty
překladatele sedí.

## Sporná místa k rozhodnutí člověkem
1. **Tvar nadpisů kartuší napříč knihou.** Zkontrolované strany 015r–020r a 021r (dávka C) mají „Šik 300 pikenýrů“,
   dávka D měla „Šik o 500 pikenýrech“, dávka E (031r …) má „Šik o 3000 pikenýrech“. Dávku D jsem sjednotil na
   „Šik 500 pikenýrů“. Navrhuji upravit stejně i dávku E (nebo opačně celou knihu).
2. **024v „faisans rengs“** – odkazové znaménko bez vpisku, počet řad chybí. V `cs` je „tvoří […] řad“ s poznámkou,
   že podle kresby jde o 16 řad. Doplnit „[16]“ přímo do textu?
3. **030v „Reste vingt et quatre“** – 84 × 36 = 3024, tedy o 24 více než 3000. Text si odporuje. Rozhodnout musí
   kontrola tabule 031r (dávka E). Popis 031r uvádí 45 řad a 36 řad pikenýrů, tedy totéž.
4. **029v 436 halapartníků** – v kresbě je jich asi 414, s kosočtverečky na koncích řad 428. Obrazec je velmi hustý
   a počet je odhad. Ručně přepočítat jen v případě, že na tom záleží.
5. **023v „en bataille“** = „v bitevním šiku“. Hesla „voj“ (bataille) se záměrně nepoužívá, protože jde o bitevní
   sestavu, ne o hlavní voj. `{}` nemá.

## Nejistá čtení
- 023v „faiz“ (= faix, břemeno): koncové z jako ve „voyez“, čtení je jisté.
- 030v „accõpaignez“: nad „cõ“ je navíc drobný háček (snad oprava písaře). Rozepsáno jako „accompaignez“.

## Návrhy do glosáře (glosar/jazyky/fr.yaml)
- `rada`: přidat tvary `rengées`, `rengees`, `rengez` (028v, 026v, 029v, 030v). `{rengées}` na 028v bylo kvůli
  tomu nefunkční.
- `bok`: přidat `flans` (zatím funguje přes normalizaci – ověřeno, odkazy jsou funkční).
- nové heslo `pristup`: cs „přístup (průchod)“, fr `aduenue`, `aduenues`, `ADVENVE`, kategorie taktika. Pozn.:
  „volný průchod mezi oddíly zálohy, kudy vchází nepřítel nebo kudy se lze stáhnout (Chantereau fol. 23 v–24 r)“.
  Podle zadání se zatím píše bez `{}`.
- zvážit heslo „obrnění muži“ ← `gens armez` (◇ v obrazcích, legenda na 013r).

## Osoby a místa
V dávce nejsou.

## Obrázky
Nově vyříznuté z PDF (JPEG q90, šířka originálu 854–932 px, celý obrazec s rámem a ornamenty, bez nápisové
kartuše): obrazec-51, -53, -55, -57, -59, -61, -63, -65.jpg v `knihy/chantareau-1540/obrazky/`.
