# Překlad dávky F3 (045v–047v)

Přeloženo všech 5 přidělených stran (`045v`, `046r`, `046v`, `047r`, `047v`), nastaveno `stav: prelozeno` a `overeno_clovekem: false`.
Snímky z PDF (`<SCR>/p/`) byly u nejistých písmen ověřeny proti IIIF skenům 97–100 (`<SCR>/tmp/F3/iiif_*.jpg`).

## Struktura a návaznosti
- **045v** (sken 96): celý text kapitoly 40 (nadpis *Cap. xl.* stojí dole na `045r` v dávce F2) + dřevořez `drevorez-045v.jpg` (ověřeno přímo na souboru `knihy/whitehorne-1573/obrazky/drevorez-045v.jpg`).
- **046r** (sken 97): nadpis kapitoly 41 (*Howe to make diuers compositions of fireworkes. Cap. xli.* = „Kapitola 41. Jak zhotovit rozličné směsi ohňových děl“, sjednoceno s obsahem na `051v.yaml`) a dva odstavce (druhý přechází na `046v`, slovo *Brim-|stone* přeneseno celé na `046v`).
- **046v** (sken 98): pokračování odstavce + nový odstavec (přechází na `047r`, slovo *lea-|ded* přeneseno celé na `047r`).
- **047r** (sken 99): pokračování odstavce + druhý odstavec (výčet přísad) + třetí odstavec začínající *Which thing...* (v tisku po `altogether.` následuje tvrdé zalomení řádku s volným místem na konci, i když *Which* není odsazeno; ponecháno jako samostatný odstavec přecházející na `047v`).
- **047v** (sken 100): pokračování odstavce + závěrečný odstavec kapitoly 41. Kustoda *Howe* navazuje na kapitolu 42 na `048r`.
- Žádný list nechybí, kustody mezi stranami souhlasí.

## Chyby tisku v originálu (ponechány v `de`)
- **046r**: `speciallly` (tři `l`, ověřeno na `iiif_97.jpg`).
- **046v**: `oyle of stones, or of the same stonye Oyle of Iuniper` – chybí čárka mezi `stonye` a `Oyle of Iuniper` (velké `O` naznačuje novou položku seznamu); vysvětleno v poznámce 1.
- **046v**: `aspallto` (zdvojené `l`, ověřeno na `iiif_98.jpg`), `olium saxum` (zkomoleně za *oleum saxum*, vysvětleno v poznámce 6).

## Nejistá čtení a sporná místa
- **045v**:
  - EN: `arsinic, cristall beaten to peeces` · CS: `arsenik, rozbitý křišťál` · Důvod: dobové *arsinic* může značit jakýkoli arsenový nerost/sloučeninu (auripigment, realgar, oxid arsenitý) a *cristall* křišťál nebo křišťálové sklo; vysvětleno v poznámce 2.
  - EN: `with there owne formes or mouldes` · CS: `jejich vlastními formami neboli tvořítky` · Důvod: dobově pravděpodobně dřevěný kolík/forma, na níž se papírová trubice svinula a jíž se směs pěchuje.
- **046r**:
  - EN: `of euery one some parte` · CS: `od každého určitý díl` · Důvod: předloha neuvádí přesnou váhu, jen poměr dvojnásobku nehašeného vápna vůči jednotlivým dílům.
  - EN: `Alchitrean`, `sarcocolla` · CS: `alkitran`, `sarkokola` · Důvod: archaické názvy látek ponechány v počeštěné podobě a vysvětleny v poznámkách 1 a 2.
- **046v**:
  - EN: `whiche tiring, when it is well kendled, maye then be throwen` · CS: `tento obal, když se dobře rozhoří, pak lze vrhnout` · Důvod: na `iiif_98.jpg` je zřetelně vytištěno `tiring` (dobově obal/výstroj od *tire/attire*), nelze však vyloučit tiskovou chybu za *tying* („úvazek“) nebo *firing* („zapálení“); uvedeno v poznámce 4.
  - EN: `vernis`, `vernice liquide`, `pouder of bayes` · CS: `fermež`, `tekutá fermež`, `prášek z vavřínových bobulí` · Důvod: dobové významy (u *vernis* i pryskyřice sandarak, u *bayes* vavřínové bobule či listy) přiznány v poznámkách 3, 5 a 7.
- **047r**:
  - Rozdělení odstavce před `Which thing muste bee put...`: v tisku je předchozí řádek (`...eighte parte of altogether.`) zřetelně zkrácen, ale `Which` stojí bez levého odsazení. K posouzení revizorem, zda nechat jako samostatný blok, nebo sloučit s předchozím odstavcem.
  - EN: `chooked vp` – ověřeno na `iiif_99.jpg`, jasná ligatura `oo` (`chooked`).
- **047v**:
  - EN: `remoouing` – ověřeno na `iiif_100.jpg`, jasná ligatura `oo` (na rozdíl od `remouing` na `047r`).
  - EN: `new whitelime made of flinte`, `calamite made to pouder by fyre`, `vitrioll grosse beaten the twoo and thirteth parte` · CS: `čerstvé nehašené vápno pálené z pazourku`, `magnetovec rozpráškovaný ohněm`, `nahrubo tlučený vitriol – dvaatřicátý díl` · Důvod: archaické ztotožnění látek (*flinte* = pazourek/křemen, zřejmě italský termín pro tvrdý kámen; *calamite* = it. *calamita*, magnetovec, méně pravděpodobně záměna s kalamínem; zlomek 1/32 bez výslovného základu v předloze); vše přiznáno v poznámkách 1–3.

## Návrhy do glosáře
### Doplnění tvarů ke stávajícím heslům (`glosar/jazyky/en.yaml`)
- `ledek` (`Saltpeter`): doplnit `Saltepeter` (výskyt na `045v`, `046r`, `046v`, `047v`)
- `střelný prach` (`Gunpouder, pouder, gunpowder`): doplnit `Gunnepouder` (výskyt na `045v`, `047r`)

### Návrhy nových hesel (k úvaze pro celou knihu)
- `serpentinovy_prach` | cs: `serpentinový prach` | tvary: `serpentine pouder` (výskyt na `045v`, v `ZADANI_AGENTUM.md` uvedeno jako závazný termín knihy)
- `ohnove_dilo` | cs: `ohňové dílo` | tvary: `fireworke`, `fireworkes` (výskyt na `045r`, `046r` aj.)

## Výsledky validace
- `python -I nastroje/over_strany.py knihy/whitehorne-1573 045v 046r 046v 047r 047v --prisne`: **5 stran, 0 chyb, 0 varování**.
- `python -I nastroje/over_glosar_odkazy.py knihy/whitehorne-1573`: v dávce F3 hlášeny pouze navrhované pravopisné tvary `{Saltepeter}` / `{saltepeter}` (4×) a `{Gunnepouder}` / `{gunnepouder}` (2×).
