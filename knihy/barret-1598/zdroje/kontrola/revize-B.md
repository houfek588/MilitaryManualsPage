# Revize – dávka B (str. 013–032, sken 20–39)

Všech 20 stran prošlo kontrolou proti skenu (`archive.org/download/…/page/n<sken>_w1600.jpg`; IIIF nyní funguje,
pozor: rozměr IIIF snímku je 8204 × 12741 px, ne 11505 × 13969, jak uvádí ZADANI_AGENTUM). Přepis `de` odpovídá tisku
ve všech kontrolovaných odstavcích, marginálie a čísla sedí; žádný chybějící text, párování 1 : 1 bez změn.
`stav: zkontrolovano`, `overeno_clovekem: false`. `over_strany.py … --prisne` → 0 chyb, 0 varování;
`over_glosar_odkazy.py` → v dávce 0 nefunkčních odkazů.

## Přehled oprav
| typ | počet | kde |
|---|---|---|
| Nadpisy úřadů z úrovně 3 na **úroveň 2** (podle ZADANI_REVIZE) | 5 | 016, 018, 019, 022, 023 |
| Nadpis knihy sjednocen s 1. knihou („… válečných rozprav a vojenské kázně“) | 2 | 015, 031 |
| Campe-maister → **plukovník**, Campe-master generall → **polní maršálek**, Captaine generall of the Artillerie → **generál dělostřelectva**; poznámky přepsány | 5 míst | 015, 016 |
| Cabo de squadra → kaprál; Cabo de camara → **velitel světnice**; Camarada → **světnice** | 11 míst | 015, 016, 017, 018, 019, 020, 027 |
| Coutraround → **protiobchůzka** (ne „kontraobchůzka“) | 1 | 017 |
| Uvnitř šiku setniny rereward/foreward → **týl / čelo** (ne zadní/přední voj) | 7 míst | 018, 023, 029 (+ marginálie) |
| Alferes v textu → **praporečník**; Abanderado → **nosič praporu** (viz sporná místa) | 8 míst | 020, 021, 022, 027 |
| Castellano → kastelán | 1 | 019 |
| `{…}` odebrány tam, kde vedly na špatné heslo: {Troupe} (signál bubnu → oddíl), {Ordinances} (bitevní sestavy → dělostřelectvo), {baggage} (zavazadla → trén); nefunkční {Cabos de squadra}/{Cabos de camera} | 5 | 015, 018, 021, 022 |
| Věcné/významové opravy překladu | 7 | 013 (plot of the alodgement), 018 (armed Corslets/vnarmed pikes, podle světnic), 025 („buy … out of their liuings“ = připravit koupí o živnost), 028 (being equal = nést stejný díl; wheele about = obrat šikem), 029 (followers = družina), 032 (vložka „[vyřadily]“ zkreslovala smysl – opraveno) |
| Chybný český výraz | 2 | 032: „partyzány“ (= guerilla) → „muže s partyzánami“; „nátepníky“ → předloketnice (glosář); triarie → triáry |
| Stylistika (slovosled, zbytečné kalky) | ~8 | 013, 014, 017, 025, 030, 031 |
| Poznámky: zpřesnění, odkazy `[[id|str.]]` místo „str. N“ | 10 | 015, 016, 017, 018, 019, 020, 022, 025, 026, 027, 030 |
| Obrázek: `vineta-21.jpg` nahrazen ostrým výřezem z IIIF (1200 px místo 810 px), popis zpřesněn | 1 | 014 |

## Sporná místa k rozhodnutí člověkem
1. **Abanderado** (021): zadání stanoví Abanderado = praporečník, ale Barret abanderada výslovně odlišuje od praporečníka
   („if he deliuereth his vnto his *Abanderado*, and take the Halberd“; slovník: „a souldier which carrieth the Ensigne
   in steed of the Ensigne-bearer some times“). „Předá-li svůj prapor svému praporečníkovi“ by bylo nesmyslné, proto
   v textu **„nosič praporu {Abanderado}“** (odkaz dál vede na heslo praporečník). Návrh: samostatné heslo.
2. **„Campe-maister or Colonell“** (015): po sjednocení zní „plukovník {Campe-maister} neboli {Colonell}“ – dva
   tvary u jednoho českého slova; alternativa „maestre de campo čili plukovník“.
3. **„or if to run in array“** (020) – „nebo když se má v šiku vyrazit do útoku“; smysl nejistý (ponecháno s pozn.).
4. **„Lord Lewes Tearts“** (022) – identifikace s Luisem Icartem (Brescia 1516) nejistá; vzpouru vojáků proti němu
   jsem v pramenech neověřil.
5. **„a Call, a Troupe, a March“** (018) – „Troupe“ jako bubnový signál přeloženo „shromáždění k pochodu (troupe)“.
6. **„the rising of the Vlishingers“** (023) – výklad jako vzpoura Vlissingenu 1572 je pravděpodobný, ne jistý.
7. **„As good neuer a whit, as neuer the better“** (024) – přísloví přeloženo opisně, ponecháno.

## Nejistá čtení
- Str. 25: vybledlý vnitřní okraj (prvních 7 řádků) – čtení překladatele odpovídá stopám na skenu i smyslu, potvrzuji.
- Str. 13 marginálie „one mã“ (tilda) – rozepsáno „man“, v pořádku.

## Návrhy do glosáře
| id | cs | tvary (EN) | kategorie | pozn |
|---|---|---|---|---|
| kapral (doplnit tvary) | kaprál | Cabos de squadra, Cabo de esquadra | hodnost | množné číslo a varianta s e- se nenapojí |
| velitel-svetnice (doplnit) | velitel světnice | Cabos de camera, Cabos de Camera, Capos de Camara | hodnost | nefunkční i na str. 033 |
| nosic-praporu (nové) | nosič praporu | Abanderado, Abanderados | hodnost | voják nesoucí prapor místo praporečníka; nyní tvar u hesla praporečník |
| val | val | Rampier, Rampire, rampiere | opevnění | v ZADANI_AGENTUM je Rampire = val, ale glosář heslo nemá |
| ztraceny-houf | ztracený houf | forlorne hope, forelorne hope, Enfans Perdus | útvar | nefunkční odkaz i na str. 076 |
| burgoneta | burgoneta | Burgonet | zbroj | nyní pod heslem přilba; Barret ji výslovně odlišuje od morionu |
| partyzana | partyzána | Partizan, partizans | zbraň | |
| velitelska-hul | velitelská hůl | leading-staffe | odznak | |
| polovicni-pika | poloviční píka | halfe-pike | zbraň | |
| velitel-zvedu | velitel zvědů | Scout-maister | úřad | |
| ranhojic (doplnit tvar) | ranhojič | Chyrurgian | úřad | glosář má jen „Chirurgian“ |

## Osoby a místa (rejstřík)
Pyrrhos (13); Themistoklés, Alkibiadés, Alexandr Veliký, Caesar, Scipio (14, 30); Karel V., Juan de Vega, García
Álvarez de Toledo, kapitán Moreruela (20); Lewes Tearts / Luis Icart? (22); Cato Utický, Jiří Kastriota Skanderbeg,
Hannibal (30); Polybios (pozn. 32). Místa: Milán (19), Mahdía / „Aphrica in Barbarie“, Sicílie (20), Brescia (22),
Vlissingen (23), Nizozemí, Francie (24, 28), Španělsko (23).

## Obrázky
- `knihy/barret-1598/obrazky/vineta-21.jpg` – nový výřez z IIIF (region 3200,6300,3250,1620 → šířka 1200 px).
