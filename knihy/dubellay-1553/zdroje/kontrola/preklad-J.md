# Du Bellay 1553 – překlad dávky J (113 r – 125 v)

26 stran (sken 224–249), všechny `stav: prelozeno`, `overeno_clovekem: false`.
`over_strany.py … --prisne`: 0 chyb, 1 varování (120 r „Velký kapitán“, viz níže).
Strana 112 v (konec 1. knihy) a 126 r byly v době práce ještě prázdné kostry – návaznost je ověřena podle skenu.

## Přehled stran
- **113 r** – konec 1. knihy (signály trubkou; pokračování odstavce z 112 v od slova „trompette“, které je
  v tisku rozděleno „trom-|pette“ a patří tedy celé na 113 r), řádek „Fin du premier liure.“ (odstavec),
  nadpis úr. 1 „S'ensuit le second liure.“, nadpis úr. 2 kapitoly I („Comment un Chef general peult ranger ses
  batailles … Chapitre premier.“) a začátek textu (iniciála L).
- **113 v – 118 r** – úvod kapitoly I: shrnutí 1. knihy, autorovo přiznání, že „skoro všude jen překládá z latiny
  nebo italštiny slovo od slova“ (114 r), chvála konetábla Anne de Montmorency jako vzoru vojevůdce, výčet
  vlastností vojevůdce podle Onasandra (115 v – 116 v), rada králi nechat vojevůdci volnou ruku a výtka
  Benátčanům (podle Machiavelliho Discorsi II, 33).
- **118 r – 125 v** – vlastní výklad podle Machiavelliho Umění války IV: hloubka šiku vs. šíře fronty, volba
  místa podle síly, slunce a vítr (Kanny, Marius, Bouvines), vinice u Cerignoly, Xanthippos, lest se slabším
  středem (Ilipa, Kanny), útočiště v týlu, štítonoši s ohnivými hrnci (autorův přídavek; Cerignola, Ravenna),
  pěšáci mezi jízdou (Farsálos, Skanderbeg), Zama, Lautrecův šik u Troie 1528 (osobní vzpomínka autora),
  vozy s kosami a Sulla u Chairóneie. Odstavec na 125 v končí „une grand' plante“, pokračuje na 126 r „de pieux“.
- Celá dávka je v tisku jeden souvislý blok textu bez odsazených odstavců – každá strana je tedy jediný
  odstavec s `pokracovani: true` (kromě nadpisů na 113 r).

## Nejistá čtení a opravy OCR (ověřeno ve skenu)
- 113 r: OCR „trope de ueneur“ je na 112 v; „a celle de sonner“ – tisk bez akcentu.
- 114 r: „bons autheurs“ (u zakryto skvrnou); „troué escript“ – tisk tak (za „trouué“), ponecháno.
- 120 v: OCR „regionnaires“ → tisk „legionnaires“ (121 r); 121 v OCR „Annibel“ → „Annibal“.
- 122 r: OCR „refuse“ → „refuge“ (2×), „Annipal“ → „Annibal“, „flacs“ → „flancs“, „coster“ → „costez“.
- **122 v: tisk „rāches“ = „ranches“** (ověřeno výřezem) – zřejmě tisková chyba nebo vzácný tvar za „rangs“;
  v `de` ponecháno, přeloženo „řad“, poznámka.
- 123 r: OCR „Cesan“ → „Cesar“, „Escaderbeg“ → „Escanderbeg“ (tisk „Escāderbeg“).
- 124 v: „perduz.“ dole na stránce je kustoda; slovo patří na 125 r („enfans | perduz“).
- 125 v: OCR „la tience“ → „la tierce“, „plate“ → „plante“ (tisk „plāte“).
- ß → ss, rozepsané nosovky (hōme → homme, cōbatre → combatre atd.), `ſcauoir` ponecháno bez cedily podle tisku.

## Sporná místa
- **Velitel vojska**: chef general = „vrchní velitel“, capitaine general = „generální hejtman“, lieutenant general =
  „generální místodržitel“ (králův zástupce ve velení; poznámka 114 r a 114 v). Samotné „son lieutenant“ (117 r,
  117 v) = „jeho místodržitel“, bez `{lieutenant}`, aby se neodkazovalo na heslo „poručík“. `{lieutenant}` = poručík
  jen na 125 r (poručík kompanie kyrysníků). Prosím o rozhodnutí, zda ponechat (nebo např. „generální poručík“).
- **120 r „le grand capitaine des Espagnols“** → „Velký kapitán Španělů“ (ustálené české přízvisko Gonzala de
  Córdoba, el Gran Capitán). Varování over_strany (kapitán → hejtman) je vědomé – kniha.yaml kapitána u cizích
  vojsk připouští.
- **117 v „les Camps de la Sancte“** – přezdívka benátských vojsk, smysl nejasný (u Machiavelliho chybí); přeloženo
  doslovně „ležení Svaté“ s poznámkou (snad „svaté [ligy]“ / procesí, které nedojde k cíli).
- **124 v „gens de pieces“** → „vojsko sesbírané z různých kusů“ (smíšené, najaté oddíly) – výklad v poznámce.
- **124 v** „il ne se fioit de rien moins en la foy des estrangers, qu'en celle des Francois mesme“ → „věrnosti
  cizinců důvěřuje stejně jako věrnosti samotných Francouzů“.
- **118 r** „s'il prend sa uisee aux bonnes conditions susdictes. Et a ce qui sera dict cy en apres …“ – druhou
  část chápu jako pokračování předmětu (řídit se vlastnostmi výše i tím, co bude řečeno dále).
- **bataille** jako útvar = „voj“ (ranger ses batailles = šikovat své voje), jako událost = „bitva“; na 125 r
  „auantgarde, bataille & rieregarde“ = „předvoj, hlavní voj a zadní voj“. **bataillon** = šik.
- **rondelliers** = „štítonoši“ (rodeleros), bez `{}` – v glosáři chybí (viz návrh).
- **compagnie** (125 r) = „kompanie“ (ordonanční setnina kyrysníků) – odlišeno od „rota“ (bande).
- **capitaines anciens** = „staří vojevůdci“ (bez `{capitaine}`, aby se neodkazovalo na hejtmana).
- Atribuce v poznámkách (Onasandros, Discorsi II, 33, Umění války IV, Barletius) jsou moje určení předlohy, ne
  údaje tisku.

## Návrhy do glosáře (glosar/jazyky/fr.yaml, příp. zaklad.yaml)
| id | cs | fr tvary | kategorie | pozn |
|---|---|---|---|---|
| ztraceny-houf (existuje) | ztracený houf | enfans perduz, enfants perdus | jednotky | doplnit fr tvar |
| princeps (existuje) | princeps / principové | prince, princes | jednotky | doplnit fr tvar (pozor na kolizi s „prince“ = kníže) |
| velites (nové) | velité | uelite, velite | jednotky | Velites – lehkooděnci římské legie s oštěpy, zahajovali boj |
| stitonos (nové) | štítonoš | rondellier | jednotky | Rodelero – pěšák s mečem a kulatým štítem, proniká pod píky |
| generalni-mistodrzitel (nové) | generální místodržitel | lieutenant general | velitele | Lieutenant général du roi – králův zástupce s vrchním velením vojska |
| vrchni-velitel (nové, jen fr) | vrchní velitel | chef general, capitaine general | velitele | Velitel celého vojska; capitaine general lze překládat „generální hejtman“ |
| konetabl (existuje) | konetábl | connestable | velitele | heslo má pozn. jen o italském conestabile – doplnit význam „konetábl Francie“ (nejvyšší vojenský hodnostář koruny) nebo samostatné heslo |
| lancknecht (existuje) | lancknecht | lansquenet | jednotky | doplnit fr tvar |
| zadni-voj (existuje) | zadní voj | rieregarde | jednotky | doplnit tvar |
| arkebuzir (existuje) | arkebuzír | harquebuzier | jednotky | doplnit tvar se „z“ (ověřit normalizaci) |
| granat (existuje) | granát | grenade | delostrelectvo | doplnit fr tvar |

## Osoby a místa (rejstřík)
Osoby: Anne de Montmorency (konetábl), Jindřich II. (implicitně „král“), Onasandros (pramen, v poznámce),
Machiavelli, Gaius Marius, Filip II. August, Gonzalo Fernández de Córdoba (Velký kapitán), Marcus Atilius Regulus,
Xanthippos, Publius Cornelius Scipio (Africanus), Hasdrubal (syn Gisgonův), Hannibal, Marcus Claudius Marcellus,
Caesar, Skanderbeg (Jiří Kastriota), Odet de Foix vikomt de Lautrec, pán z Artiguelouve, Louis de Carmain pán
z Nègrepelisse, Sulla, Archeláos, Marin Barletius (v poznámce).
Místa / bitvy: Benátky, Canusium / Kanny, Vercelly (Kimbrové), Bouvines (Vlámové), Cerignola, Tunetum (v pozn.),
Ilipa / Španělsko, Farsálos, Épeiros, Ravenna, Zama / Afrika, Troia (Apulie), Neapolsko, Asie, Chairóneia (v pozn.).
