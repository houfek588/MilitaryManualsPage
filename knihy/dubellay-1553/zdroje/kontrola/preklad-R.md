# Dávka R – překlad 216 v – 228 v (sken 431–455)

Kniha III, pokračování kapitoly o dobývání měst. V dávce není nadpis kapitoly. Tisk text neodsazuje, takže
každá strana je jeden blok `odstavec` s `pokracovani: true`. Originál je přepsán z OCR e-rara a každá strana
porovnána se skenem (900 px, sporná místa výřezem v plném rozlišení). Kontrola
`over_strany.py … --prisne`: 25 stran, 0 chyb, 0 varování.

## Obsah
- **216 v – 218 r**: Jak pohnout město k vydání bez boje. Obyvatelům se vyjednáváním slibuje pokoj,
  majetek a přízeň krále, dále se podplácejí hejtmani, aby zdržovali stavbu valů a nechali spotřebovat
  zásoby (příklad: markýz ze Saluzza a Fossano 1536). Nepřipravené město je třeba napadnout hned (Lodi,
  Bonneval). Rozdělené město se má přepadnout z dálky a dlouhými pochody, se žebříky a lehkými stroji.
- **218 v – 221 r**: Dohoda s jednou stranou ve městě (Janov 1527 a nezdařený pokus Cesara Fregosa 1536).
  Přepad dobře hlídaného města. Dobyté město se musí dát udržet: zmocnit se předáků, opevnit se, dát
  pozor na hrad v rukou protivníka (Brescia 1512, Cremona, Casale).
- **221 r – 224 r**: Řádné obléhání. Nedobytné město se nemá obléhat, ale soužit výpady z okolních posádek
  nebo „létajícím ležením“. Nejpevnější je město hájené dobrými muži (Neapol 1528, Péronne 1536,
  Mézières 1521, Sparta bez hradeb), město pevné od přírody (skály, bažiny, moře) a město opevněné
  novými valy v posledních 30 letech.
- **224 v – 225 v**: Obléhat se má jen město, které má málo potravin, nemá vodu nebo má špatně placenou
  posádku. Pochod čtyř legií k obléhanému městu, výzva trubačem a výzvědná jízda nejvyššího hejtmana
  jízdy a polního maršálka.
- **225 v – 228 r**: Prudký nápor na posádku, která vyrazí z města (příklad: markýz del Vasto u Monopoli,
  kde byl autor sám), jeho účinky na morálku, zajetí předáka (podplatit ho, nebo předstírat jeho popravu)
  a vniknutí do města v patách prchajících. Je třeba zajistit brány a padací mříž a obsadit náměstí.
- **228 r – 228 v**: Návrat výzvědného oddílu, polní maršálek vybírá místo pro ležení. Legie nesmějí stát
  daleko od sebe, přes řeku se postaví most opevněný na obou koncích. Odloučená opevnění mají mít
  dvojnásobek obránců, dvě legie se spojují proti posádce o 8–10 tisících mužích a jízda se umístí dál
  od města (pokračuje na 229 r).

## Hranice stran a navázání
- 216 r (vstup dávky) je zatím prázdná kostra. 216 v proto navazuje jen podle OCR 0430, které končí „…que par
  toute une communaulté: mais qu'ils“. Český začátek 216 v („ale že jinak budou zachováni…“) s tím počítá.
- Slova rozdělená přes hranici stran jsou přesunuta celá na stranu, kde končí: „fai-|re“ (217 r),
  „aduer-|ty“ (219 r), „trouue-|rent“ (223 r), „peu-|uent“ (223 v), „sca-|uoir“ (227 v). 228 v končí
  „cesdicts gens de“, kustoda „cheual,“ a pokračování na 229 r je „cheual, & les reculer…“.
- **Možné konce odstavců:** 222 r a 224 r jsou v tisku o dva řádky kratší a končí tečkou („…pour la
  combatre.“, „…si ce n'est de bien loing.“). Následující strany 222 v („Et pourtant ie dy“) a 224 v („Ou la &
  quand“) ale nejsou odsazené (ověřeno výřezem). Podle dosavadní praxe dávek proto zůstávají
  `pokracovani: true`. Pokud správce chce nový odstavec, stačí na 222 v smazat `pokracovani`. Na 224 v jde
  věcně o pokračování věty, takže tam `pokracovani` zůstává.

## Nejistá čtení a opravy OCR podle skenu
- 218 r „a grands iournees“ (OCR „tournees“). Ve výřezu je jasně „iournees“.
- 228 v „ramparez“ (OCR „campa rez“), 228 r „qui uouldra“ (OCR „nouldra“), 223 v „ramparer“ / „ramparees“
  (OCR „raparer“, „camparees“), 223 v „Gayette“ (OCR „Gyette“), 224 r „honte“ (sken „hōte“).
- 217 r „Ses gens corrompuz“ je v tisku tak. Patrně jde o tiskovou chybu za „Ces“, v `de` je ponecháno a vysvětleno
  poznámkou.
- 223 v „lont esté“ je v tisku bez apostrofu (srov. „lon“) a ponecháno.
- Ve všech `de` je ß převedeno na ss (assiegez, necessité) a tilda rozepsána (cõme → comme, Mōseigneur →
  Monseigneur, bōs → bons, gēs → gens, q̃ → que).

## Sporná místa
1. **221 v, 222 r „garnisons en ors“** (také „desquelles en ors soyent faictes des courses“). Čtu jako „en
   hors“ (zvenčí), srov. „de la en ors“ ve 2. knize. Překlad: „z okolních posádek“, s poznámkou.
2. **222 r „la guerre guerroyable“** jsem přeložil jako „drobnou válku“ a poznámkou vysvětlil malou válku
   výpadů. Doslovný ekvivalent v češtině chybí.
3. **219 v „a faulses enseignes, c'est a dire mal accompagné“**: slovní hříčka (rčení „pod falešnou
   záminkou“ a zároveň „prapor“). Překlad „pod falešnými prapory, totiž s nedostatečnou silou“ s poznámkou.
4. **224 v „qu'ils facent la guerre peu ne prou pour le gaing“** – „peu ne prou“ bez záporu; přeloženo „jen pro
   zisk“ (poznámka).
5. **228 v „en logeant la premiere legion la hault dessus en l'autre partie“** je nejasné. Přeloženo
   doslovně („tam nahoře na druhé straně“), poznámka odkazuje na popis ležení v knize II.
6. **224 r „il n'a que faire d'en assieger pas une, si ce n'est de bien loing“**: „leda zdaleka“, tj. blokádou
   z posádek (poznámka).
7. **225 v „cedict capitaine general“** zde znamená nejvyššího hejtmana jízdy z 225 r, ne velitele vojska.
   Překlad: „tento nejvyšší hejtman [jízdy] {capitaine general}“.
8. **224 r „ce general qui se uouldroit arrester“** je obecný výrok, proto „vojevůdce {general}“. Na ostatních
   místech je „nostre general“ / „le general“ přeloženo „nejvyšší hejtman {general}“, podle závazného sjednocení.
9. **Historické poznámky s nižší jistotou:** Lodi (217 v) – dobytí Španěly roku 1522 je pravděpodobné, ale
   neověřené. Cremona a maršál de Foix (Lescun, 221 r) – kolem let 1521–1522. Casale (221 r) – datum autor
   neuvádí. Údaj „není tomu víc než 18 let“ od Mézières (1521) datuje vznik textu kolem roku 1539.

## Terminologie použitá v dávce (mimo glosář; drženo jednotně)
- rempar / ramparer = val / opevnit valy; pionniers = šancíři (jako v dřívějších dávkách); bastions = bašty;
  fossez / tranchees = příkopy; bresches = průlomy; assault = útok {assault}; charge = nápor; escarmouche =
  šarvátka; sortie = výpad; courses = výpady; garnison = posádka; composition = kapitulace; porte coulisse =
  padací mříž; approches = přibližovací práce; camp uolant = létající ležení; auantcoureurs = předjezdci;
  mareschal de l'ost = polní maršálek; Mareschal (de Foix, de la Marche) = maršál; lieue = míle.

## Návrhy do glosáře (`glosar/jazyky/fr.yaml`, needitováno)
| id | cs | francouzské tvary | kategorie | pozn |
|---|---|---|---|---|
| utok (stávající) | útok | assault, assaulx | boj | doplnit FR tvary (už navrženo v dřívější zprávě) |
| val | val | rempar, rampar, ramparer (sloveso) | opevneni | zemní val bastionového opevnění |
| basta | bašta | bastion, bastions | opevneni | |
| prikop | příkop | fossé, fossez, tranchee, tranchees | opevneni | |
| sancir (stávající) | šancíř | pionnier, pionniers | trén | doplnit FR tvar |
| padaci-mriz | padací mříž | porte coulisse | opevneni | nové heslo |
| letajici-lezeni | létající ležení | camp uolant, camp volant | lezeni | pohyblivý sbor jízdy a pěchoty bez pevného tábora, který znepokojuje nepřátelské místo |
| sarvatka | šarvátka | escarmouche, escarmouches | boj | v dávkách se už jednotně používá |
| vypad | výpad | sortie, course, courses | boj | výpad z obleženého místa / nájezd z posádky |
| posadka | posádka | garnison, garnisons | organizace | |
| nejvyssi-hejtman-jizdy | nejvyšší hejtman jízdy | capitaine general de la cheualerie, chef general des gens de cheual | hodnosti | |
| polni-marsalek (stávající) | polní maršálek | doplnit „mareschal de l'ost“ | hodnosti | |

## Osoby a místa pro rejstřík
- **Osoby:** Francesco Ludovico markýz ze Saluzza (Francois Marquis de Salusse); Germain de Bonneval (monsieur de
  Bonneual); Cesare Fregoso (Cesar Fregose); Adornové (Adornes); Gaston de Foix (Monseigneur de Foix);
  Thomas de Foix-Lescun, maršál de Foix (Mareschal de Foix); Odet de Foix, vikomt de Lautrec; Robert III. de
  La Marck, maršál de Fleuranges (Mareschal de la Marche); Anne de Montmorency, konetábl (Monseigneur le
  Connestable); Alfonso d'Avalos, markýz del Vasto (Marquis del Gouast); císař Karel V. (l'Empereur); François I.
  (le Roy); Lakedaimoňané.
- **Místa:** Fossano (Fossan), Lodi (Lodes), Janov (Genes), Brescia (Bresse), Cremona (Cremone), Casale
  Monferrato (Casal de Montferat), Neapol (Naples), Péronne, Mézières, Sparta, Flandry, Benátky, Ferrara,
  Mantova, Ischia (Iscle), Gaeta (Gayette), Taranto (Tarente), Padova (Padoue), Crema (Cresme), Turín,
  Verona (Veronne), Monopoli (Monople), Itálie, Francie.
- **Události:** dobytí Janova 1527, Fregosův pokus o Janov 1536, Brescia 1512, obléhání Neapole 1528, Péronne
  1536, Mézières 1521, Fossano 1536, Monopoli 1529.
