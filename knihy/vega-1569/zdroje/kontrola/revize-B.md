# Revize – dávka B (vega-1569, fol. 20 r – 38 v, sken 22–41)

38 stran `prelozeno` → `zkontrolovano`, `overeno_clovekem: false`. Všechny skeny 22–41 prohlédnuty celé, přepis `de`
proti skenu porovnán po odstavcích, čísla a nadpisy vždy. `over_strany.py … --prisne`: 0 chyb, 0 varování;
`over_glosar_odkazy.py knihy/vega-1569`: 0 nefunkčních odkazů (525). Strany 019v a 039r jen čteny.

## Opravy podle druhu
| Druh | Strany | Příklady |
|---|---|---|
| Přepis `de` (1) | 028v | „embolcarse“ → **„emboscarse“** – ve zvětšeném skenu (sken 31) je na konci řádku dlouhé ſ („emboſ-|carſe“), ne l; poznámka o tiskové chybě zrušena |
| Překlad – věcné (4) | 028r, 033v, 038r, 038v | 028r „En el exercito que vuiere“: vypuštěno přidané „v každém“ → „Ve vojsku, které bude [postaveno]“; 033v „yran las vanderas y atambores a tantas hileras“: místo „půjdou v tolika řadách“ → „se zařadí za tolik řad, kolik počtu odpovídá“ + poznámka; 038r „de vanguardia en vanguardia“: „napřed“ → „v čele“ (sjednoceno s revizí 039r); 038v „yran a las hileras“: „půjdou v řadách“ → „půjdou do řad“ |
| Plynulost (4) | 029v, 033r, 026r, 024v | 029v „Někteří muži války a lidé ve válce zběhlí“ → „Někteří válečníci, ve válce zběhlí“, „nejsou dobré“ → „neosvědčují se“; nadpis kap. 27 → „O obtížích tohoto způsobu šikování.“; 026r „jeho knížeti“ → „jeho panovníka“ (jako 019v); 024v „vyjde z ležení“ → „opustí místo ubytování“ |
| Terminologie (ZADANI_REVIZE) | 020r, 025r, 020v | camarada = kamarádstvo („každé kamarádě“ → „každému kamarádstvu“); vando = vyhláška („vyhlásit provolání“ → „vydat vyhláška“); bagajes 020v „soumaři a povozy na zavazadla“ → „soumaři a povozy“ |
| Doplněné odkazy `{}` (asi 40) | celá dávka | {posada} 020r, 021r, 025r; {bagajes} 020v; {guardia} 021v, 022r, 022v, 023r, 028v; {nombre} 022r; {cuerpo de guardia} 023r; {esquadra} 023v; {Furriel} 023v, {furrieles} 037r; {muestra general} 027r; {general} 027v; {tercio}/{tercios} 027v, 028r, 031v, 036r, 036v, 037r, 038r, 038v; {escaramuças}, {encamissadas} 028v; {hilera}/{hileras} 030v, 031r, 031v, 032v, 033r, 033v, 034r, 034v, 035r, 035v, 036v, 038r, 038v |
| Odstraněné odkazy | 036v | {cohortes} – heslo „kohorta“ vysvětluje římskou kohortu (počty Vegetia), zde latinismus pro tercia; ponechána jen poznámka |
| Poznámky | 022r, 023v, 027r, 027v, 028v, 029v, 035v, 036v, 037r, 038r, 033v | zrušeny poznámky, které jen opakují glosář: nombre (022r), furriel (023v), encamissadas a embolcarse (028v); zkráceny esquadra (023v – jen praxe stráže po desátkách), tercio (027v – odkaz na kap. 29), cuerpo de guardia (023r – význam „stráž setniny na noc“, glosář má posádkovou hlavní stráž), muestra general (027r); 029v přepsána („haber por bueno“ / „no van“); 035v zpřesněno (čtverec jen u 25 × 4ⁿ); 037r doplněno rozlišení tercio = třetina (kap. 29–38) × pluk (kap. 23, 28); 033v nová poznámka 3 (umístění praporů) |

Nadpis „PARTE segunda.“ / „Část druhá.“ (úroveň 1) na 027v ověřen ve skenu 30 (mezi fleurony pod koncem kap. 22) – v pořádku.
Párování bloků odpovídá tisku 1 : 1 na všech stranách (beze změn); slova dělená přes hranici stran správně přesunuta.

## Výpočty kap. 27 (033r–035v) – ověřeno
- Výchozí pochod po 5 v řadě, zdvojování řad (2. do 1., 4. do „té, která zůstala druhou“ = původní 3. atd. – výklad poznámky 033v sedí).
- 400: 80 řad po 5 → 40 po 10 („quedan diez por hilera“) → 20 po 20 = čtverec 400 ✓.
- 300: 60 po 5 → 30 po 10 (čelo 10, hloubka 30 = „de poca frente y muy largo por costados“) → 15 po 20 (čelo 20 > hloubka 15 = „mayor de frente que largo“) ✓.
- 600: 120 po 5 → 60 po 10 → 30 po 20 – ani jednou čtverec ✓. Čtverec vyjde jen u 25 × 4ⁿ (25, 100, 400, 1600 …). Chyba předlohy není.

## Sporná místa (k rozhodnutí)
1. **028v „embolcarse“ → „emboscarse“** (sken 31, konec 10. řádku levé strany). Písmeno před dělením má levý výběžek jako
   ſ v sousedním „encamiſſadas“; čtení ſ považuji za téměř jisté. Kdyby šlo přece o l, vrátit `de` a poznámku o tiskové chybě.
2. **029v „no hã por buen estilo“** – CS „Ty se však neosvědčují [ani při šikování …]“; poznámka uvádí obě čtení
   („haber por bueno“ = pokládat za dobré / tisková chyba za „no van“).
3. **033v „yran las vanderas y atambores a tantas hileras, como al numero conuengan“** – CS „se prapory a bubny zařadí za
   tolik řad, kolik počtu odpovídá“ (= stojí tolik řad od čela, obvykle doprostřed šiku); předchozí „půjdou v tolika
   řadách“ dávalo nesprávný smysl. Alternativa doslovněji: „půjdou prapory a bubny k tolikáté řadě, jaká počtu náleží“.
4. **036v „al juntar los cohortes“** – ponecháno „kohort“ bez odkazu (viz výše); pokud má být odkaz zachován, doplnit do
   glosáře k heslu kohorta poznámku o přeneseném užití u Vegy.
5. Ponecháno z překladu (souhlasím s výkladem překladatele): 022r „o alferez en su ausencia“ (praporečník zastupuje
   kapitána), 028v „sin la que esta dicha, por tercia parte“, 031r „de cada termino“ (snad za tercio), 037v „por: tanto“.

## Mimo dávku (needitováno)
- **019v** (dávka A): „desátek arkebuzírů {arcabuzeros}“ – podle ZADANI_REVIZE má být „desátka arkebuzírů“
  („esquadra de arcabuzeros“); doplnit {esquadra}. Navrhuji opravu revizorovi dávky A.

## Návrhy do glosáře
| id | cs | es tvary | kategorie | pozn |
|---|---|---|---|---|
| hlavni-straz (pozn) | hlavní stráž | cuerpo de guardia | služba | u Vegy stráž setniny na jednu noc jako celek; ráno se za bubnu odvádí (dosavadní pozn. míří na posádkovou Hauptwacht) |
| kamaradstvo (nové) | kamarádstvo | camarada, camaradas | ležení | skupinka 4–8 vojáků sdílející kvartýr a stravu; dnes jen poznámkou na 020r |
| vyhlaska (nové) | vyhláška | vando, vandos | správa | provolání kapitána pod trestem (025r) |
| hole-piky (nové) | holé píky | picas secas | zbraň | pikenýři bez zbroje (038v, 039r) |
| hlavni-voj (nové) | hlavní voj | batalla | šik | v dávce 031r, 031v, 038r bez odkazu |
| zaloha (zvážit) | léčka ze zálohy | emboscada, emboscarse | boj | 028v |
| kohorta (pozn) | kohorta | cohortes | útvar | u Vegy (036v) přeneseně = tercio, díl šiku |

## Osoby a místa
Kastilie (026r); tudescos = Němci / lancknechti (032r). Jiné nejsou.
