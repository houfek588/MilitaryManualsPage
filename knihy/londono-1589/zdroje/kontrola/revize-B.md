# Revize – dávka B (012r – 022v)

Londoño, *Discurso sobre la forma de reduzir la disciplina militar* (Brusel 1589). 22 stran `prelozeno` →
`zkontrolovano`, `overeno_clovekem: false`. Přepis `de` byl ověřen proti skenu u všech stran (sken-0056 vpravo až
sken-0067 vlevo; celé strany zvětšené 2×, sporná místa ještě víc). Překlad jsem porovnal větu po větě.

- `python -I nastroje/over_strany.py knihy/londono-1589 012r … 022v --prisne` → 22 stran, 0 chyb, 0 varování
- `python -I nastroje/over_glosar_odkazy.py knihy/londono-1589` → 521 odkazů, 0 nefunkčních (mapování nových
  odkazů na hesla jsem ověřil: Atambores generales → hlavní bubeník, Capitanes de campaña / Barracheles → barachel,
  Furrieres (mayores) → furýr, moxqueteros / mosqueteros → mušketýr, cauallos legeros → lehká jízda, Sargentos majores
  → nejvyšší šikovatel, cabo desquadra → desátník, Tribuno(s) → tribun, presidio → posádka)
- Napojení: 011v „… pro déšť kamenů a jiných věcí,“ → 012r „které obránci obvykle shazují.“ sedí; 022v „Tak se má
  postupovat“ → 023r „vždy; neboť …“ sedí, „siempre“ je celé na 023r.

## Přehled změn po stranách

| Strana | Přepis (`de`) | Překlad / terminologie / poznámky |
|---|---|---|
| 012r | – | Souvětí o dutém šiku přestavěno podle „aunque“ (stačí dva rukávy, *i když* je šik dutý a čela se prodlouží); „impedimentos“ = ostatní náklad (ne „překážky“); „tardar mas encallentarse“ = *pomaleji* se zahřívá (bylo „déle se zahřívá“); `{morriones}` doplněn, `{baterias}` odstraněn (ZADANI: bez `{}`); pozn. 2 (výpočet 180 / 216 pikenýrů) zpřesněna, pozn. 3 zkrácena (heslo morion) |
| 012v | – | `{escaramuchas}` místo poznámky (pozn. 3 zrušena, přečíslováno); „despauila“ = [popel z doutnáku] se neotluče; „torcer el ojo“ = stáčet oko (bylo „šilháním“) |
| 013r | **doplněno „tribu“**: tisk má „de tribu tribuendo que jus“ (dittografie přes konec řádku), v přepisu vypadlo | `{Tribuno}`; Optiones „starat se o ty, kdo ochuravěli nebo umdlévali“ (adolecian); torques = zlatý náhrdelník (ne „obojek“); pozn. 2 doplněna o dittografii |
| 013v | – | primipilus: „koho povýšil a ustanovil velitel legie“ (dříve dvojznačné „jmenován hlavou legie“); drobné stylistické úpravy |
| 014r | – | `{presidio}`, `{Tribuno}`, `{Alphereses}`; pozn. 3 podle ZADANI (vydržovaní vojáci – entretenidos) |
| 014v | **„[espacificar?]“ → „espacificar“** (zvětšeno: tištěné „a“, čtenář perem přepsal na „e“) | ministros = činitelé (2×); věta o kapitánech jednotlivých setnin rozdělena čitelněji; pozn. 1 přepsána |
| 015r | – | `{Tribunos}`, `{Atambores generales}` = **hlavní bubeníci** (glosář; bylo „generální bubeníci“), `{Capitanes de campaña}` = polní kapitáni, `{Auditores}`, `{Furrieres mayores}`, `{Ciruzanos}`; ginetas = jinety; zrušeny pozn. 2–3 (kryje glosář barachel, auditor) |
| 015v | – | hlavní bubeník (3×) místo generálního, `{Atambores generales}` |
| 016r | – | `{Barracheles}`; pozn. o barachelovi zrušena (glosář); „por no los hauer entretenido“ = nebyli [v míru] vydržováni |
| 016v | – | „Para poder exercitar“ – doplněno [barachel]; `{Auditores}`; „con authoridad de notarios … que los Auditores deuen tener“ = s ověřením notářů, které mají auditoři mít [při sobě] (bylo „s pravomocí notářů“) |
| 017r | – | věta o rovnání se rytířům a hidalgům v řadách přestavěna (bylo „[ostatním]“), věta o žoldu „od pána, proti němuž se provinil“ zjednodušena; `{Furrieres}`, `{maestre de Campo general}`, `{Ciruzanos}` |
| 017v | – | officiales = důstojníci (ZADANI); „impedimentos“ = ostatní náklad |
| 018r | – | „los mas foranos de las hileras“ = v nejvnějších řadách (bylo „na krajích řad“ – smysl: nikdo nesmí stát před mušketýry); `{moxqueteros}`, `{mosquetes}`, `{horquilla}`, `{cauallos legeros}` |
| 018v | – | „8 žen na 100 vojáků“ (číslice) |
| 019r | – | arcabuzeria = arkebuzíři (podle Vegy, ne „arkebuzírstvo“); `{mosqueteros}`, `{morriones}` |
| 019v | – | sporná věta „no solo se les debria permitir tomarlos …“ přeložena se smyslem podmínky ([teprve] až nastoupí na místa s příplatkem) + nová pozn. 2; „[sami]“ v hranaté závorce |
| 020r | – | beze změn (věcně i výpočet 20 000 kroků ≈ 30 km v pořádku) |
| 020v | – | quixotes = stehenice; `{morriones}`; do pozn. 3 doplněno „debaxo de las offensiuas“ (snad za defensiuas) |
| 021r | – | beze změn |
| 021v | – | „legionářský a vydržovaný válečný lid“ (ZADANI); 50 dní číslicí |
| 022r | – | beze změn |
| 022v | **„[desquadro?]“ → „desquadro“** (zvětšeno: tištěné „o“, čtenář přepsal) | sus ministros = jejich činitelé; pozn. 6 přepsána |

## Sporná místa (k rozhodnutí)

- **012v** „Las serpentinas de golpe … desponen menos al disparar“ – CS „při výstřelu méně strhávají [zbraň z cíle]“.
  Význam „desponer“ nejistý (snad „desapuntar“); ponecháno s poznámkou překladatele.
- **013r** „Campigenos, o Antesignanos, los por cuya obra y virtud cresçian los generos de los exercitos“ – CS
  „rozmáhaly druhy vojsk“ podle tisku (Vegetius: výcvik na cvičišti); poznámka vysvětluje.
- **013v** „Soqueros“ – CS „ševci“ (snad zoqueros), nejisté.
- **014r** „quando se enuian de vna compañia arriuan“ – čteno „de vna compañia arriba“ = víc než jedna setnina.
- **016r** „y en fin que quien passa punto“ – CS „kdo vyklouzne, má vyhráno“; rčení nejasné, v poznámce.
- **017r** „el capitulo que trata de los Reguladores“ – kapitola v rozpravě není; poznámka ponechána.
- **017v / 018r** „otros tantos“ (rukávy po 371) aritmeticky nesedí (z 658 arkebuzírů vychází 2 × 329) – v poznámce.
- **018r** „debria serlo en la caualleria“ – CS „by [tercio] mělo být [úplné] i co do jízdy“ – eliptické.
- **019v** „assi que no solo se les debria permitir tomarlos, sino que los capitanes se los diessen, quando se
  huuiessen de subrogar en plaças de los arcabuzeros auentajados“ – CS nově „Proto by se jim, [teprve] až budou
  nastupovat na místa arkebuzírů s příplatkem, mělo nejen dovolit [arkebuzy] vzít, ale kapitáni by jim je měli sami
  dát.“ Časovou větu chápu jako podmínku (navazuje na předchozí „vojákovi za 3 escudy arkebuzu nesvěřovat“);
  alternativa: v tisku chybí zápor. Doslovné znění je v pozn. 2.
- **020v** „debaxo de las offensiuas se rreparauan“ – ponecháno doslova „pod jejich útočnými [zbraněmi]“, snad
  tisková chyba za defensiuas (poznámka).
- **022v** „Sancho de Mardones“, „Virrey de Sicilia“ – osoby neověřeny; poznámka opatrně (Ferrante Gonzaga jen jako
  možnost).
- **Čísla slovy:** malé počty v souvislém textu (dva rukávy, deset kohort, tři plukovníci) jsem ponechal slovy podle
  běžné české praxe; ZADANI_AGENTUM žádá „čísla arabsky“ – pokud se má sjednotit striktně, týká se to celé knihy.

## Nejistá čtení (ověřena ve skenu)

- 014v „espacificar“ – tištěné „a“ (čtenář opravil na „e“): rozhodnuto, `[?]` odstraněno.
- 022v „desquadro“ – tištěné „o“ (čtenář písmeno přepsal): rozhodnuto, `[?]` odstraněno.
- 013r „de tribu tribuendo“ – zdvojení v tisku, v přepisu chybělo „tribu“: doplněno.
- Ostatní místa ze zprávy přepisovače (sel en canon, crezcan, reforcado, ceindas, majores, espadaz, desparar,
  Oerano, do, peligros, inquitar) odpovídají tisku.
- Místa `[nečitelné]`: žádná.

## Návrhy do glosáře

| id | cs | tvary (es) | kategorie | pozn |
|---|---|---|---|---|
| hlavni-bubenik (pozn.) | hlavní bubeník | atambor general, atambores generales | velitele | doplnit do pozn. španělský význam: „atambor general – bubeník u mistra ležení, učí ostatní bubeníky signály tercia“ (dnes jen tambour-major) |
| furyr (pozn.) | furýr | furrier mayor, furrieres mayores | sluzba | doplnit: „furrier mayor – vrchní furýr tercia, zabírá okrsek pro všechny prapory a rozděluje ho furýrům setnin“ |
| alguacil (nové) | biřic | alguacil, alguaciles | pravo | soudní sluha, zatýká provinilce (016v) |
| pazba (nové) | pažba | caxa, caxas, curuena | zbrane | dřevo arkebuzy (012v, 017v „caxas de arcabuzes“) – pozor, caxa je u Londoña i buben (015v „con las caxas“), tvar caxa(s) tedy jen s knižní výjimkou nebo vůbec |
| serpentina (bez_odkazu / výjimka) | kohout (zámku) | serpentina de golpe | zbrane | heslo serpentina (dělo) neodpovídá; u Londoña 012v bez `{}` |
| stehenice (tvar) | stehenice | quixotes | zbrane | 020v |
| bienes castrenses (nové) | táborové statky | bienes castrenses | pravo | peculium castrense – majetek nabytý vojenskou službou, volně odkazatelný (022v) |
| jineta (tvar) | jineta | ginetas | zbrane | plurál chybí (015r „con las ginetas o bastones“) |

## Osoby a místa (rejstřík)

Vegetius (pramen 012v – 021v), Alexandr Veliký, Babylón, Hannibal, Herkulovy sloupy, Capua, druhá punská válka,
Xenofón (Kynégetikos), Filón Alexandrijský (O životě Mojžíšově), Mojžíš, císař Karel V., Luis Pérez de Vargas,
Sancho de Mardones, místokrál sicilský (nejmenován), Cambrésis, Špýr (Espira), Valenza na Pádu, Itálie, Španělsko.
