# Revize – dávka D (036r–048r), Du Bellay, Instructions sur le faict de la guerre

Strany 036r–048r (25 stran, skeny 79–103). Všechny mají nyní `stav: zkontrolovano`, `overeno_clovekem: false`.
Kontrola: `over_strany.py … --prisne` – 25 stran, 0 chyb, 0 varování; `over_glosar_odkazy.py` – 0 nefunkčních odkazů.
Strany 035v a 048v jsem jen četl (návaznost sedí: 035v „La picque, la hallebarde,“ → 036r „& parmy…“; 048r „… caps d'esquadre“
→ 048v „comprins, reuiennent a XLII“).

## Úplnost a přepis
Pole `de` jsem porovnal slovo po slově s OCR e-rara (skript difflib). Žádná věta ani odstavec nechybí a rozdíly jsou jen opravené
chyby OCR. Skeny jsem ověřil u 041v (všechny římské číslice souhlasí: XCIII, CLXXXVI, DCCCCLXXVIII, XXII, III mil XXIIII, DCXII,
CCLXXXII ×2, CCCLVIII, mil CXVI, III mil DC, CCXL, DC, CCCCXX), 042v (iniciála P, nadpis kap. VI) a 048r („surce“, „a ces fins“,
„cinq en cinq“). Párování bloků 1 : 1 a nadpisy (kap. V 038r, VI 042v, VII 047r, úroveň 2, „Kapitola …“) jsou v pořádku.

## Změny po stranách
| Strana | Změna |
|---|---|
| 036r | „i při útocích {assaulx} [na hradby]“ (doplněk do závorek). Smazána poznámka o partyzáně (vysvětluje ji glosář). |
| 036v | „vojáky řazené do bitevních šiků“ → „vojáky, jež řadili do vojů {batailles}“ (římské voje). Smazána poznámka o kabasetu (glosář). |
| 038r | Doplněno {Phalange}. |
| 038v | Smazána poznámka o ztraceném houfu (glosář, autor ho sám definuje). Poznámka ke kaprálovi zkrácena (heslo kaprál už v glosáři je). |
| 039r | „střelců z luků a kuší {gens de traict}“ → „střelců {gens de traict} [s luky a kušemi]“. „Jeden z nich bude hejtman“ → „Z těchto mužů bude jeden hejtman“ (dvojznačné). |
| 039v | **„nejvyšší vachmistr“ → „nejvyšší šikovatel {Sergent maior}“** (ZADANI_REVIZE). „vrchní velitel“ (chef general = plukovník legie) → „společný velitel“, a to bez {} (glosářové „nejvyšší hejtman“ by tu bylo věcně chybně). „sergens ou archers comme uous uouldrez“: „kolik budete chtít“ → „podle vašeho uvážení“. Smazány poznámky o mistru ležení a nejvyšším šikovateli (obojí je v glosáři), poznámky přečíslovány. |
| 040r | „aby byli poznat“ → „aby je bylo poznat“. |
| 040v | „po sto vojácích na hlavu“ → „každý přesně sto vojáků“. |
| 042r | **„dobrodruhy“ → „aventuriéry {Auanturiers}“** (ZADANI_REVIZE). Smazána poznámka (glosář). |
| 042v | „Proto by bylo třeba odvádět je…“ → „Také by bylo třeba…“ (*Aussi*). |
| 043r | Přestavěno souvětí o nošení břemen (konstrukce „kdyby… aby“). |
| 044v | Navázání na 044r: „rozumí se i se svými lidmi“ → „totiž se svými lidmi“. |
| 045r | „aby nikdo nerozuměl jedné věci místo druhé“ → „aby nedal na srozuměnou jednu věc místo druhé“ (*qu'il ne face entendre*). |
| 046v | „kdo táhli s ležením“ → „kdo táhli s vojskem“ (*ceulx qui suyuoyent un camp*). |
| 048r | *ordonnance* (sestava roty) „šik“ → „sestava“ (3×), aby se nepletl s *bataillon*. „předával vůli hejtmana“ → „vydával rozkazy podle vůle hejtmana“. Konec strany: „jejich vlastní osoby“ → „kaprály samotné“ (navazuje na „včetně“ na 048v). |
| 037r, 037v, 040v, 041r, 041v, 043v, 044r, 045v, 046r, 047r, 047v | Bez věcných změn, jen stav. |

Celkem: 2 terminologické opravy podle zadání (vachmistr, dobrodruzi), 1 zakázaná varianta (vrchní velitel), 6 věcných a významových
oprav, 7 stylistických úprav, 3 doplněné {termíny}, 7 poznámek smazáno nebo zkráceno kvůli duplicitě s glosářem.

## Rozhodnutá sporná místa z preklad-D.md
1. capporal = kaprál, cap d'esquadre = velitel družstva, dizenier = desátník, chef de chambre = velitel světnice. Je to v souladu se
   ZADANI_REVIZE a glosářem, ponecháno.
2. 039v součet 6070 (podle textu 6058). Ponecháno s poznámkou.
3. 040v „chacun desquels six Capitaines“ (smysl: setníci) a LXI (za XI). Přeloženo doslova, poznámky ponechány.
4. 041v 282 (6 × 46 = 276) a CCCLVIII (za DLVIII). Ponecháno s poznámkami, ve skenu ověřeno.
5. 043r posunutá dvojtečka. Překlad podle smyslu, poznámka ponechána.
6. 044v „de trois mois en trois mois comme dict est“ (nesoulad s 044r). Poznámka ponechána.
7. 048r „surce“. Poznámka ponechána, interpunkce v cs upravena.
8. 039v „sergens ou archers“ = „biřici nebo pacholci“ (bez {}). Ponecháno.
9. Sergent maior = nejvyšší šikovatel, maistre de camp = mistr ležení. Rozhodnuto podle zadání.

## Dál sporné (k rozhodnutí člověkem)
- 036v „qu'ils ordonnoyent par batailles“: „vojáky, jež řadili do vojů {batailles}“ (římské řady hastátů, principů a triárů). Alternativa
  je volnější „do bitevních šiků“. Druhý výskyt „ceulx qui doyuent faire le fort des batailles“ (o Francouzích) jsem nechal jako „jádro
  bitevních šiků“.
- 039v „un chef general par dessus les Capitaines, lequel sera nommé Collonnel“ jsem přeložil „společný velitel“ bez {}, protože odkaz
  {chef general} by vedl na „nejvyšší hejtman“. Pokud se má termín vyznačit, je potřeba knižní výjimka v glosáři.
- *simple ordonnance* (044r, 047r, 047v) je přeloženo „prostý šik“, kdežto *l'ordonnance* (sestava roty) na 048r „sestava“. Bylo by
  dobré sjednotit to v celé knize, např. „prostá sestava“.

## Návrhy do glosáře (needitováno)
| id | cs | fr tvary | kategorie | pozn |
|---|---|---|---|---|
| kabaset (úprava pozn) | kabaset | cabasset | zbroj | Teď je tam „s nízkou kotlí“. Cabasset má naopak vysokou, mandlovitě protáhlou kotli s úzkou krempou, takže navrhuji „otevřená pěchotní přilba s vysokou kotlí a úzkou krempou“. |
| strazce-kazne (nové) | strážce vojenské kázně | conseruateur de la discipline militaire, conseruateur de la discipline | velitele | Autorův úřad v rotě: stojí mimo řadu, dohlíží na kázeň a trestá podle statutů plukovníka (038v, 048r). |
| snek (nové) | šnek | limasson | vycvik | Spirálovitý cvičný pohyb zástupu (047v), u Machiavelliho *chiocciola*. |
| brigantina (nové) | brigantina | brigantine | zbroj | Kabátec podšitý nýtovanými plátky (037r). |
| sik / ordonnance | – | ordonnance (sestava) | – | Rozhodnout, zda *simple ordonnance* = „prostá sestava“. Kolize s hesly ordonance (stálé roty). |

## Osoby a místa pro rejstřík
Vegetius (036v, 038r, 047v), Josephus Flavius (046v), František I. (nepřímo, legie 1534: 037r, 040v), Machiavelli (jen v poznámkách).
Národy: Římané, Řekové, Francouzi/Galové, Švýcaři, Němci, Italové, Španělé.
