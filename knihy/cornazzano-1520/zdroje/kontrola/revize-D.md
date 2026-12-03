# Revize – dávka D (035v–046v, skeny 74–96)

Všech 23 stran jsem prošel blok po bloku proti skenu (plné rozlišení, každá strana ve dvou výřezech, sporná místa ještě zvětšená). Stav je nyní `zkontrolovano`, `overeno_clovekem: false`.
- `over_strany.py … --prisne`: 0 chyb. Zbylo 5 varování a všechna jsou planá: jde o slovo „fe“ (= fece) na 036r, 036v a 038r.
- Glosářové odkazy na mých stranách: 23 odkazů, 0 nefunkčních. Kontroloval jsem je vlastním výběrem stran, protože `over_glosar_odkazy.py` na celé knize teď padá. Příčinou jsou neparsovatelné YAML na cizích stranách 057v, 163r, 163v, 166v, 167v a 170r.

## Hlavní druhy změn
1. **Interpunkce a pravopis `de` podle tisku.** Na všech stranách, celkem asi 110 oprav. Překladatel interpunkci tisku „normalizoval“: doplňoval čárky na konce veršů a rušil tečky uprostřed věty. Vrátil jsem stav tisku. Patří sem i tiskové tečky uprostřed věty, třeba 037r „galiuffa.“, 038r „se adopra.“, 042v „cresciuto.“, 044v „tolga.“, 045v „sotto. e“. Dále jsou to malá písmena na začátku verše, kde je má tisk:
   - 038v „milite“, „in romulo“;
   - 040v „curua“, 041r „riuolto“, 042r „son“, 042v „frutto“, 045v „dodici“, 039v „itagla“, 035v „in spagna“, 037r „à duraccio“.
2. **Čtení opravená ze skenu:**
   - 036v „Egyitto“, 036r „Veteran“ (tisk má velké V), 037v „ch'un ne dipingo“;
   - 038v „apresso“, 041r „imprompta“ (tisk má „imprōpta“), 041v „e molle“, „e messo“, „Zamorra“;
   - 042r „e il difetto“, 043r „o de“ (rozděleně podle tisku, ve výkladu ode), 043v „stregghiarlo“, „intro nun fosso“ (tisk; přidal jsem poznámku), „apoco“;
   - 045v „cominciarai“, „ch'anno“, 046r „apoco apoco“, 046v „alloco“, 040v „ample b pendente“. U posledního jsem vrátil chybu tisku do `de` a v poznámce je výklad „&“.
3. **Nadpisy podle zadání:**
   - 037v „Kniha druhá.“ a „Kapitola první.“;
   - 040r „Kapitola druhá.“, 042r „Kapitola třetí.“, 044v „Kapitola čtvrtá.“, 046r „Kapitola pátá.“.
   - Poznámky k obsahu kapitol mají nově tvar „V obsahu (Tabula): …“.
4. **Věcné opravy překladu:**
   - 035v: „Fortuna lurto non gli lasso darli“ jsem přeložil jako „nedovolila do něho strčit“ (dříve „ten náraz provést“). Tercína o Scipionovi: „dal sťít ostřím meče“. Poznámku 1 jsem zkrátil, protože opakovala 035r.
   - 036r: „aby [nepřítele] přešla chuť prolévat další krev“ (dříve „znavil chuť“). „Omlouvá je obecné dobro“. „Far carne“ = krveprolití, „la fune“ = oprátka; totéž na 036v.
   - 036v: „Dantigono el figliol la testa colse“ jsem přeložil jako „vzal jeho hlavu“, ne „uťal“ (podle Plútarcha ji uťal Zópyros). U Dareiovy matky a dcery jsem doplnil „[jako on]“. „Coltello“ je dýka, „honesta“ znamená čestné.
   - 037r: „cor pusile“ = malomyslné srdce, „uile“ = malodušnější. „Arte“ v tercínách o planých slibech je lest nebo způsob, ne „umění“. „L'anima gli uende“ = prodává mu svůj život.
   - 037v: „Se larte gli giouo …“ je nově „Že mu tento postup prospěl …“. Věta o Lucullovi je přestavěná.
   - 039r: „Luxuria col guardar“ = „bujaří pohledem“. Předtím tam bylo vymyšlené „hýří ohněm“.
   - 039v: „caualiero/caualier“ = jezdec (podle ZADANI_REVIZE). „Per un chiodo … guastare“ = zmrzačit. Opravená stavba věty „Oltramonti … in itagla“.
   - 040v: „Di quel caual per battagliar fa patto“ = „takového koně si opatři do boje“.
   - 042r: „Chi zoppica anzi“ = kulhá vpředu (anzi = inanzi, srov. první tercínu strany).
   - 044r: „el col uien pieno, chi da terra alto …“ = „krk mu zesílí, když mu krmení podáváš vysoko“.
   - 045r: „chi transporte“ = kdo s jezdcem utíká.
   - Drobná stylistická zlepšení jsou na většině stran.
5. **Odkazy `{…}`:** doplněno {terre} (035v), {hosti} (036r), {corsier} (038v, 039v) a {Corsier} (040r).
6. **Poznámky:**
   - 043r: poznámku 1 jsem zpřesnil.
   - 043v: nová poznámka k „nun“, ostatní jsem přečísloval.
   - 046v: do poznámky jsem doplnil možný výklad „Susa“.
   - 037r a 042v: doplněna zmínka o tiskových tečkách.

Hranice: 035r/035v a 046v/047r jsou celé tercíny, takže `pokracovani` není potřeba. Rým navazuje (035r ferute → 035v spontano–suso–Ottauiano; 046v attende–lare–prebende → 047r chiare).

## Rozhodnutá sporná místa ze zprávy preklad-D
- 037r „non to ma fame el ghiaccio.“: ponecháno čtení tô = toglie a tečka je tisková chyba (poznámka).
- 038v „quantun caual ne hauesse“: výklad „ačkoli koně neměl“ odpovídá slovní hříčce milite/miles. Ponecháno.
- 040v „ample b pendente“: podle zadání zůstává chyba tisku v `de` a vysvětluje ji poznámka.
- 042v „& tō[da]“: ve výřezu je vidět jen „tō“ na okraji hřbetu. „tonda“ je doplněno podle rýmu, s poznámkou.

## Dál sporná místa (k rozhodnutí člověkem)
- **036r „Che preso el primo mur che piu ne embratta“**: nyní „která nám dá nejvíc práce“. Embrattare = imbrattare (potřísnit). Možné je i „která nás nejvíc zdržuje“.
- **038v „sopra el farro“** (Pégasos): nyní „nad zemí“, doslova „nad špaldou“. Snad jde o rýmovou výplň.
- **039r „capo maschin“**: nyní „hlavu mužnou“. Hipologický termín jsem nedohledal.
- **040v „tutte soste“**: nyní „ke všem zastávkám“. Navrhuji zvážit „ke všem břemenům“ (sostenere).
- **041v „lo moto è landatura“, „per non nulla al uenditor sel conta“**: ponecháno s poznámkami.
- **042r „lurtichetta … finestra“, „in coltre“**: výklad nejistý, poznámky ponechány.
- **042v „el seme tento“**: nyní „zadržované símě“.
- **044r „Onde tal pasto spesso uolte pende.“**: smysl nejistý.
- **045r „segli sface“**: vlčí zuby se odstraňují, nebo jde o výměnu mléčných zubů? Ponecháno „ať se mu odstraní“, s poznámkou.
- **046r „La notte de leta fin qui gli asconde“**: ponecháno s poznámkou.
- **046v „per che tal uesco, / Susa, & alloco poi frigido scende“**:
  - Nyní „leckterý biskup [je-li] nahoře a sestoupí na studené místo … není-li Němec“.
  - Alternativa: „Susa“ = město pod Mont Cenis.
  - Čárka za „uesco,“ v tisku vazbu biskup/Susa spíš odděluje.
- **043v „intro nun fosso“**: čteno jako n'un = in un. Může jít o tiskovou chybu za „intro un“.

## Návrhy do glosáře (`knihy/cornazzano-1520/glosar.yaml`)
| id | cs | it (tvary) | kategorie | pozn |
|---|---|---|---|---|
| hribe | hříbě | poledro, puledro | kůň | v knize II časté; zatím bez odkazu |
| udidlo | udidlo | morso, morsi, freno | výstroj koně | freno též uzda; 044v–045r |
| kovani | kování (koně) | ferrare, ferrato, ferro | výstroj koně | 043v, 044v |
| handlir | koňský handlíř | cozone, cozzone | osoba | 037v; překupník a zajížděč koní |
| kun (úprava) | kůň / oř | + corsier, Corsier | kůň | tvar corsier už linkuje. Doporučuji do poznámky hesla připsat, že corsiero = ušlechtilý válečný kůň (oř) |

Hesla `vojevudce` a `oddil` už v glosáři jsou. Návrhy z preklad-D jsou tím vyřízené.

## Osoby a místa (rejstřík)
Beze změny proti preklad-D. Navíc Zópyros (Plútarchos, Pyrrhos 34, v poznámce jen nepřímo) a Susa (jen jako alternativní výklad na 046v).
