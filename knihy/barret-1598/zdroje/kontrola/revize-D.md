# Revize – dávka D (str. 053–072, sken 60–79)

Kniha III, výklad kapitána o výpočtu a rychlém sestavení šiků pikenýrů (rovnost 70 × 71, nerovnost 7 : 3 = 46 × 108),
tři způsoby, jak postavit šik z pochodu (s. 60–69), a rozmístění střelců (s. 69–72). Všech 20 stran má teď
`stav: zkontrolovano`, `overeno_clovekem: false`. `over_strany.py --prisne`: 0 chyb, 0 varování. `over_glosar_odkazy.py`:
v dávce žádný nefunkční odkaz.

Sken: `archive.org/download/<id>/page/n<sken>_w1600.jpg`. Všechny strany jsem prošel celé, marginálie výpočtů
na s. 53 a 54 jsem si zvětšil. Text `de` souhlasí se skenem a žádné doplnění nebylo potřeba. Párování bloků
je v pořádku a hranice stran (re-/mained, placed in/the, the/inner, then/shall, enemy/sometimes, the/horse) odpovídají pravidlům.

## Přehled oprav
| typ | počet | strany |
|---|---|---|
| terminologie: předek/zadek → **čelo/týl** (uvnitř šiku, podle ZADANI_REVIZE) | 14 | 053, 055, 057, 058, 059, 060, 063, 065, 067, 068 (popis) |
| odstraněn `{Vanguarde}`/`{Reregard}` (vedl na předvoj/zadní voj, ačkoli jde o čelo/týl šiku) | 2 | 063 |
| glosář: „nárameník“ → **náramenice** (`{pouldron}` ← heslo náramenice) | 1 | 067 |
| věcná / významová oprava překladu | 7 | 054 (71 mužů v řadě), 056 a 059 („širší, než je dlouhý“ místo „širší než delší“), 059 (⅓ ze 46), 060 (podle kterého ze tří způsobů se pochoduje), 062 („from hand to hand“ = postupně), 070 (ucpávka za kulku) |
| stylistika (toporné nebo kalkované obraty, slovosled) | 15 | 053, 054 (4×), 055, 056, 057, 058, 064, 069 (3×), 070, 071 (3×) |
| poznámky: oprava / zpřesnění | 6 | 053 n1, 054 n4 (passus, ne „pes geometricus“), 063 n1 a 065 n1 (počty obrněných na bocích vycházejí v součtu přesně, 285+285+28 = 598 = 322+276), 065 n2 (gramatika, odkaz na s. 69), 072 popis („Hargulatier[s]“) |
| odkazy `[[id|str]]` v poznámkách | 7 | 055, 061, 062, 063, 065, 072 |
| obrázky: oříznut cizí text | 2 | obrazec-60.jpg (descendery „shall appeare“ nahoře, −20 px), obrazec-68.jpg (zbytek záhlaví vpravo nahoře, −9 px) |

Ostatní obrázky (60b, 62, 64, 65, 65b, 67, 69, 70, 70b, 71, 71b, 73, 75, 77, 77b, 79) jsem zkontroloval Readem.
Obsahují celý obrazec bez okolního textu a popisy odpovídají (čísla 7/6/8, 95, 32, 108, 46, 52, nápisy).

## Sporná místa k rozhodnutí člověkem
1. **053/054 – živé záhlaví**: na s. 53 má tisk v záhlaví „Booke 2.“, na s. 55 a dalších „Booke 3.“. Je to tisková
   chyba v záhlaví, které se nepřepisuje. Jen pro informaci (struktura knih podle `kniha.yaml`).
2. **054** „multiplie the 71 rankes of men in front by 3 foote“: Barret píše „rankes“, ale myslí 71 mužů v řadě
   (marginálie: „Multip. 71 men by 3 foot“). CS teď zní „vynásobte 71 mužů v řadě v čele 3 stopami“.
   Navrhuji ponechat. Doslovné „71 řad“ by bylo matoucí.
3. **060** „he shall cause them to turne their faces from that part whither the Ordinances or Arrayes do looke“ –
   CS „dá jim obrátit tváře od té strany, kam hledí pochodové útvary“. Doslovné, smysl pohybu (čelem vzad, nebo
   čelem k nepříteli po zatočení?) z textu ani z 11. obrazce jednoznačně neplyne.
4. **065 / 069** „as I sayd in the last of the third order, at the beginning“ / „in the last maner of the third order“ –
   nejasný odkaz. Text ponechán doslovně, s poznámkou. Mohlo by jít o chybu za „first order“.
5. **069** „there remaines 32 armed pikes“ – podle výpočtu má zbýt 8 obrněných, 32 je přebytek mužů mimo tělo
   šiku. Ponecháno s poznámkou (Barretova chyba).
6. **070** „ouer-curiously carrying … their peece with the nose downeward“ – nově „příliš strojeně“ (dříve
   „úzkostlivě“). „Curiously“ tu znamená přehnaně, okázale. Případně „příliš okázale“.
7. **Překladatelova sporná místa (preklad-D.md)**: body 1–5, 8, 9 a 11–14 potvrzuji, poznámky jsou věcně správné.
   Bod 6 (s. 63/65) jsem opravil: v součtu počty sedí, nesedí jen rozdělení mezi oba boky.
   Bod 13 jsem sjednotil podle ZADANI_REVIZE na čelo/týl místo předek/zadek.

## Nejistá čtení
Žádná. Marginálie „vnto 0020“ (s. 53) a dílčí součin „470“ (s. 54) jsem ve zvětšeném výřezu ověřil, „470“ je
v tisku skutečně (správně 490).

## Návrhy do glosáře (glosar/jazyky/en.yaml)
| id | cs | anglické tvary | kategorie | pozn |
|---|---|---|---|---|
| pikenyr (doplnit) | pikenýr bez zbroje | vnarmed pikes (už ve hesle pikenýr) | útvary | případně samostatné heslo vedle „pikenýr v půlzbroji“, viz preklad-D |
| polni-kapral | polní kaprál | Caporals of the field, Caporall of the field | hodnosti | pomocník nejvyššího šikovatele při šikování (s. 60, 65). Teď bez `{}` |
| pochodovy-sik (doplnit) | pochodový šik / pochodový útvar | Arrayes, arraies, array, Ordenances, Ordinances, ordinance | šikování | „Ordinances or Arrayes“ (it. ordinanza). Pozor na kolizi „Ordinance“ = dělostřelectvo |
| ctverec-musket | čtverec mušketýrů | squadron of Muskets | útvary | rohový oddíl 50 mušket (s. 71) |
| velky-ctverec | velký čtverec | graund square | šikování | hlavní šik pikenýrů (s. 70) |
| opasat | opásat (střelci) | girdle, girdling shot, girdlinge shott | šikování | obestavění šiku řadou střelců (s. 70–72) |
| obestaveni (doplnit) | obestavění (šiku) | impale, empale, impalement, empalement | šikování | k tvarům arme / arming |
| sik-ctvercovy-plocha (doplnit) | šik čtvercový co do plochy | battell Quadrate of ground, perfect battell of ground | šikování | |
| dvojnasobny-sik (doplnit) | dvojnásobný šik | Bastard square, Brode square, Base square | šikování | anglické lidové názvy (s. 56, 60) |
| ztraceny-houf | ztracený houf | forlorne hope, forelorne hope; forlorne skirmishers | útvary | v glosáři chybí, objevuje se v dávkách D/E (s. 72, 74, 76) |
| salva | salva | vollie, volly | střelba | |
| houf-pikeniru | houf pikenýrů | stand of pikes | útvary | |
| argoletyr (doplnit) | argoletýr | Hargulatier, Hargulatiers, hargulutiers | jízda | tvary z nápisů s. 72 |

## Osoby a místa
Španělé („Spanyardes“, s. 69 – převaha mušket). Jiná vlastní jména se v dávce nevyskytují.
