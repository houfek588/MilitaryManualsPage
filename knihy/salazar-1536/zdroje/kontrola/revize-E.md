# Revize – dávka E (fol. 43 r – 53 v, sken 91–112)

Salazar, *Tratado de re militari* (Alcalá 1536): konec 4. knihy, celá 5. kniha a začátek 6. knihy (ležení).
Všech 22 stran má `stav: zkontrolovano` a `overeno_clovekem: false`; žádná strana dávky neměla `overeno_clovekem: true`.
`over_strany.py … --prisne` (043r–053v): 22 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních odkazů (895 v knize).

## Postup
- Pole `de` jsem strojově porovnal s OCR BSB (porovnání po znacích s odfiltrovanými typickými záměnami h/b, f/ſ, C/L, V/G
  a rozepsanými tildami). Všechna místa, kde se lišila slova, jsem ověřil ve skenu (výřezy 1400 px):
  043r „q̃ es poner“, 043v „reprehender la pereza“ (OCR text zdvojuje), 046r „Como se han de hazer todas estas cosas: y no
  seria“ (OCR přidává „no ser“, tisk ho nemá), 048r „ni penseys que no os sepa engañar“ a „mantengan el paso ordenado“. Přepis
  ve všech případech odpovídá tisku. Chybějící ani přebývající text jsem nenašel. Hranice stran a rozdělená slova
  (enemi-go, cono-ceys … ciudada-no) navazují na 042v a 054r.
- Obrazec `obrazec-109.jpg` (052r) je vyříznutý celý (tisková plocha s foliací, všemi nápisy a 24 děly). Nápisy jsem
  zkontroloval proti obrázku.

## Přehled změn

| Strana | Změny |
|---|---|
| 043r | de: čárka „victoria, ni“ podle tisku. cs: oprava věty o Fabiovi („… a tím Hannibalovi nedodal odvahy“, dřív to vyznělo jako dvě nezávislé věty); „mil {leguas}“; „Cingentorix“ → Vercingetorix (zkomolený tvar tisku zůstává v de a v poznámce); poznámka o legue upřesněna na „kastilská míle, asi 5,5 km“ (jediná poznámka k legue v dávce). |
| 043v | „kam by nepřátelé přicházeli k lehké šarvátce“ (podle konjunktivu „vengan“); „v táboře“ → „v ležení“. |
| 044r | Bez věcných změn. |
| 044v | Nadpis sjednocen s ostatními knihami: „Pátá kniha o válečném umění“. |
| 045r | „setnin {capitanias}“ při prvním výskytu; „okrouhlých štítů {rodelas}“; „čtvrt míle {legua}“ a odstraněna druhá poznámka o legue (duplicitní s 043r); „do zadního voje {retaguarda}“ → „do týlu“ (jde o zadní řady bataillonu, ne o zadní voj vojska); z poznámky o 260/280 krocích vypuštěna spekulace o dvojkroku. |
| 045v | „retaguarda / auanguarda“ uvnitř jednoho bataillonu jsem přeložil jako „setniny v týlu / v čele“ (bez `{}`), poznámka 1 upravena stejně; „jsou už na čele řádné píky“ (místo „mají [moji] na čele“); „capitan General, o particular“ = „generální, nebo řadový“ (dřív „jednotlivý“). |
| 046r | Bez změn (de jsem ověřil ve skenu). |
| 046v | Gramatika: „udržovalo veselé a statné“. |
| 047r | „La razon quiere agora que se ayan hecho presas, rescatado pueblos“ jsem přeložil jako „Nyní je namístě předpokládat, že se nabrala kořist, vybralo výkupné od měst …“ (dřív „Rozum nyní žádá, aby se byla nabrala …“); „mnohokrát se viděl“ → „mnohokrát bylo vidět“; **maestres de campo → „mistry ležení {maestros de campo}“**, poznámka 1 přepsána (mistr ležení = velitel pluku a správce ležení; srovnání s kvestory je Salazarův přídavek). |
| 047v | **Věcná oprava:** „como las celadas no prouienen de auisaros os pueden dañar: ansi yendo bien proueydo no os pueden offender“ teď zní „A jako vám zálohy mohou uškodit, nevíte-li o nich předem, tak vám nemohou ublížit, jdete-li dobře zajištěni“ (dřív „protože vás zálohy předem nevarují“). K tomu nová poznámka 2: prouienen je patrně tvar za preuienen, srov. Machiavelli „non gli prevedendo“. Dále „abych o tomto vojsku podal dokonalou nauku“. |
| 048r | „míle {leguas}“. |
| 048v | „Vergintorix“ → Vercingetorix (tvar tisku zůstává v poznámce). |
| 049r | de: mluvčí „(El gran capitan.)“ → „(Gran capitan.)“ (sjednocení podle ZADANI_REVIZE). |
| 049v | Nadpis „Šestá kniha o válečném umění“; „ležení {alojamiento}“ při prvním výskytu. |
| 050r | Bez změn. |
| 050v | „generálního kapitána {capitan general}“ (dřív `{capitan}`). |
| 051r | **„maestra de campo“ → „mistra ležení {maestro de campo}“**; poznámka 2 zkrácena (mistra ležení vysvětluje glosář), zůstává výklad slov alguaziles, barichelo de compaña a graciosamente. |
| 051v | Údaj „a la parte yzquierda de la calle de la prouision“ je v cs přesunut do následující věty („Na levé straně zásobovací ulice by zbyl další čtverec …“): tisk ho tečkou připojuje k předchozí větě, ale podle smyslu (i podle Machiavelliho) uvádí levý čtverec se zbrojními zásobami. Zmíněno v poznámce 1. |
| 052r | Popis: „maestra de campo“ → mistr ležení (80 ubytování); nápisy přepsány přesně podle tisku: „Municiõ de armas.“, „Calle de prouisiõ.“; zpřesněna věta o ubytování jízdy (svislé pásy po bocích a dva vodorovné pásy dole, „podle textu“ kyrysníci vpravo). Nesoulad plánu s textem 51 v (pole ganados i officios jsou vlevo) zůstává v popisu, jak bylo zadáno. |
| 052v | de: „EL duque.)“ → „(El duque.)“ (sjednocení; poznámka teď uvádí jen iniciálu E a chybějící závorku v tisku); „nové valy {reparos}“ (dřív „náspy“, glosář: reparo = val). |
| 053r | „palisády {estacadas}“, „příkopy {cauas}“, „bastion“ → „baštu {bestion}“ (glosář, ZADANI); „principové {principes}“; **escuchas a centinelas = „naslouchací hlídky {escuchas} a hlídky {centinelas}“** (dřív „naslouchači a hlídky“); poznámky 2 a 4 upraveny. |
| 053v | Drobná stylistická úprava („blízko svého vojska“). |

Mluvčí v dávce: 13× „(El duque.)“, 13× „(Gran capitan.)“, v cs „Vévoda:“ / „Velký kapitán:“.

## Sporná místa (k rozhodnutí)
1. **046r** „… en saber bien mandar. Como se han de hazer todas estas cosas: y no seria, o no pareceria possible …“: věta
   „Como se han de hazer …“ v tisku stojí osamoceně (ve skenu ověřeno). Překladatel ji připojil k předchozí větě: „umět dobře
   velet, jak se všechny tyto věci mají dělat“. Ponechal jsem to. Jinou možností je samostatná věta s doplňkem: „Jak se všechny
   tyto věci mají dělat, [ukázal jsem]: …“.
2. **045r** „sobrarian a tras dozientos, y sesenta passos“: podle čísel v textu by mělo zbýt 400 − 120 = 280 kroků. Ponecháno
   podle tisku, s poznámkou.
3. **050v** „los desarmados a la parte de Oriente, y los desarmados a la de Occidente“: tisk má dvakrát „desarmados“. V cs je
   překlad doslovný a v poznámce smysl (ozbrojení mají být na východě). Navrhuji ponechat.
4. **051v** Přesunutí údaje „a la parte yzquierda …“ do další věty (viz tabulka). Jde o výklad, smysl je však podle
   Machiavelliho jednoznačný.
5. **052r × 051v** Na plánu jsou „ganados“ i „officios“ vlevo od Zásobovací ulice, podle textu mají být řemeslníci vpravo.
   Ponecháno v popisu.
6. **047r** „ni era razon que los de la ordenança venciesen, y los otros robasen“: ordenança zde znamená „ti, kdo stojí v šiku“,
   proto je bez `{}` a nepřekládám ji jako „domobrana“.
7. **Vlastní jména** Cingentorige / Vergintorige / Vercingentorige (043r, 048v, 049r) jsou v cs jednotně Vercingetorix,
   zkomolené tvary tisku zůstávají v de a v poznámkách. Pokud správce dává přednost zachování tvarů tisku i v cs, šlo by o tři
   místa.
8. **043r** „Macedoma“: ve skenu je zřetelně „Macedoma“ (patrně slité „ni“ za m). V de je „Macedonia“. Navrhuji ponechat,
   případně doplnit poznámku o tiskové chybě.

## Nejistá čtení
Žádná nová. Čtení překladatele (049r „çahondasen“, 053r „.iiij. o alomenos tres“, 053v „numero, ya assignado“, 048r „cosa. Y
vtile“) jsem nechal beze změny.

## Návrhy do glosáře (glosar/jazyky/es.yaml)
| id | cs | španělské tvary | kategorie | pozn |
|---|---|---|---|---|
| mile | míle | + pozn. pro es | miry | Pozn. v zakladu je „Německá míle, asi 7–7,5 km“. Pro es by se hodila vlastní pozn. „kastilská legua, asi 5,5 km“; pak by mohla odpadnout poznámka na 043r. |
| nasep | násep | + valladares, vallados | opevneni | Tvary tisku 053r, 053v. |
| loket (codo) | loket | + codo, codos | miry | 053r „.vj. codos“ (asi 0,42 m); dnes je v glosáři jen braço. |
| kvestor | kvestor | questor, questores | urady (Řím) | 047r „Questores“, Salazar je přirovnává k mistrům ležení. |
| profous | profous | + barichelo de compaña | urady | 051r; ital. bargello di campagna. |
| alguacil | alguacil (biřic) | alguazil, alguaziles | urady | 051r, výkonný soudní sluha v ležení. |
| heslo | heslo a odpověď | nombre y renombre | sluzba | 053v; Machiavelli „il nome e il contrassegno“. |

Návrhy překladatele (legua, capitania, auanguarda, retaguarda, maestre de campo, escucha, alojamiento) už sloučený glosář pokrývá.

## Osoby a místa (doplněk k seznamu překladatele)
Bez nových jmen. V cs je jednotně Vercingetorix, Hannón, Nabis, Quintus Lutatius (Catulus), Lucius (správně Quintus) Minucius
Thermus, Gaius Claudius Nero, Marcus Antonius.
