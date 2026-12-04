# Překlad – dávka M (str. 229–247, sken 238–256)

Všechny strany mají `stav: prelozeno`, `overeno_clovekem: false`.
`python -I nastroje/over_strany.py knihy/barret-1598 229 … 247 --prisne` → 19 stran, 0 chyb, 0 varování.

## Zdroj skenů a výřezy obrazců
- IIIF (`iiif.archive.org`) celou dobu vracel 503. Náhledy i výřezy jsou proto z odvozených snímků archive.org
  `https://archive.org/download/<id>/page/n<sken>.jpg` (plné rozlišení asi 8000 × 12 800 px, oříznutá stránka,
  stejný mikrofilm). Výřezy jsou udělané lokálně přes PIL a zmenšené na šířku 1200 px. Kustodu „THE“ (str. 232)
  a signatury „X“ (str. 231) a „X 2“ (str. 233), které zasahovaly do rámečku obrazce, jsem v obrázku zabílil.
- Obrazce: `obrazec-238.jpg` (tabulka 7 batalionů), `obrazec-239.jpg` (křížové šiky), `obrazec-240.jpg`,
  `obrazec-241.jpg` (tabulka batalionů pro křížové šiky), `obrazec-242.jpg` (měřítko čtvrt stopy),
  `obrazec-243.jpg` (pozemek 50 × 40 kroků s měřítkem), `obrazec-244.jpg` (2324 pikenýrů), `obrazec-245.jpg`,
  `obrazec-245b.jpg`, `obrazec-246.jpg`, `obrazec-246b.jpg` (obestavění pikenýry v půlzbroji), `obrazec-247.jpg`
  (3100 střelců), `obrazec-247b.jpg` (1000 jezdců). Vše je v `knihy/barret-1598/obrazky/`.

## Přehled stran
- **229–232** (kniha VI, 1. rozhovor, pokračování): tabulka sedmi stejných batalionů (odmocnina 10–38, celkem až 10 108
  mužů) s poznámkou, proč nejsou bataliony vypsány jednotlivě; výklad, obrazce a tabulka batalionů pro křížové šiky
  (4 bataliony s prázdným středem, 5 s vyplněným; 1–4 kříže; odmocnina 5–50). Do prázdných rohů kříže se staví
  střelci.
- **233** – začíná **The Second Dialogue** (2. rozhovor 6. knihy, podtitul jako nadpis úrovně 2): kapitán uzavírá
  tabulky, šlechtic se ptá, jak vyměřit pozemek kroky chůze; geometrický krok = 5 stop.
- **234–238**: kolik mužů pojme pozemek 50 × 40 měřických kroků (250 × 200 stop): pikenýr 3 × 7 stop → 83 × 28 =
  2324 pikenýrů; obestavění 1200 pikenýry v půlzbroji trojčlenkou (boky 2 × 5 zástupů, čelo a týl 2 × 6 řad,
  varianty pro jednu stranu nebo jen čelo), střelci 4 × 4 stopy → 62 × 50 = 3100, jezdci 5 × 10 stop → 50 × 20 = 1000.
- **239**: závěr 2. rozhovoru – diamant, klín, nůžky, pila (odkaz na 3. knihu, str. 77–79), šiky ve tvaru hlemýždě
  a písmen S, D, G; tři důvody k nácviku různých šiků.
- **240** – nadpis „The Election, charge, office and dutie of a Castellano …“ (úroveň 2), pak **The Third Dialogue**
  a podtitul: volba a vlastnosti kastelána čili kapitána hradu.
- **241–243**: poslušnost vojáků vůči nevěrnému, zbabělému nebo zajatému kapitánovi; příklady (Cincinnatus
  a Minucius, Sluis 1587, Saint-Dizier 1544, Mondovì); zásoby, nedůvěřivost, volba zástupce po smrti kapitána.
- **244** – **The Fourth Dialogue** a podtitul; Berwick; mezititul „The guardes and order of watches obserued in the
  Castell of Millan“ (úroveň 2). Řád stráží milánského hradu: 30 stanovišť, ravelíny a tenaza, kaprálové,
  obchůzky a protiobchůzky, modorra.
- **245–247**: stavění noční stráže, zamykání bran a klíče, heslo, ranní alborada a otevírání bran, denní stráže
  u tří bran, oběd, zvonky, kaprálské čtvrti, kontraminy, truhla s klíči. Na str. 247 následuje mezititul
  **The Conclusion** (úroveň 2), Barretův závěr s modlitbou k „nebeskému vojevůdci Jehovovi“ a „The end of the sixt
  and last booke.“ (jako odstavec).

## Strukturní rozhodnutí
- Řádek „Captaine.“ / „Gentleman.“ nad první replikou rozhovoru je sloučený s replikou („Captaine. NOw haue I …“),
  stejně jako v ostatních dávkách. Iniciála je doplněná (NOw, THe, WHat). U „I Haue“ (str. 230) jsem zvolil mezeru,
  protože jde o zájmeno I.
- Podtituly rozhovorů a mezititulky (Election …, guardes … of Millan, Conclusion) mají úroveň 2. Úroveň 3 mají jen
  nadpisy tabulek a obrazců, jako v dávkách 209–212.
- Marginálie, které stojí vedle obrazce, jsem připojil k nejbližší větě textu (u str. 235 a 237 k větě před obrazcem
  nebo za ním), protože `popis` se do kontroly odkazů nepočítá. Početní výpočty na okraji (dělení, násobení,
  trojčlenka) jsou popsané v poznámkách.
- Odkazy na jiné strany: [[155|str. 155]] (5. kniha, ležení), [[077|str. 77, 78, 79]] (3. kniha, tvary šiků),
  vzájemně mezi stranami tabulek 229/230/231/232.

## Nejistá čtení a místa ověřená ve skenu
- Str. 235: „whereof 100 make noe account“ – ve skenu jasně „100“. Nejspíš jde o tiskovou chybu za „I do“.
  Ponecháno a vysvětleno.
- Str. 238: „will arine or imbattel“ – čtu jako „arme“ (porušené m). V `de` jsem napsal „arme“.
- Str. 242: „Sir Thomas Baskerule“ – v textu je jedno písmeno nezřetelné, na okraji „Baskeruile“. V `de` je
  „Baskeruile“.
- Str. 245: „Aluarado“ – ve skenu lze číst i „Aluzrado“. Barretův slovníček má „Alvarado“. V `de` je „Aluarado“
  s poznámkou.
- Str. 246: marginálie „At the iuneo gate“ – rozmazané, čtu „inner“.
- Str. 230 (obrazec): uprostřed pravého malého kříže je nesrozumitelný, patrně obráceně vysázený nápis „hEhEh“.
  V popisu je uveden.
- Živé záhlaví str. 241 má „Booke. 8.“ místo 6 (tisková chyba, do textu se nepřepisuje).

## Sporná místa (tiskové a početní chyby předlohy – v `de` ponechány, vysvětleny poznámkou)
- Str. 229: u odmocniny 17 je „1923“ místo 2023, u odmocniny 27 „739“ místo 729 (chyba se opakuje i na str. 231).
- Str. 231: 1610/1620, 1715/1815, 1142/1152, 1618/1728, 2308/2028, 1284/1024, 6340/6348, 10185 (nesedí). Seznam
  je v poznámce. Úplný přepočet tabulek jsem nedělal, jen namátkovou kontrolu.
- Str. 230: „and so vpwards vnto 1000“ – tabulky jdou do odmocniny 50 a do přibližně 10 000 mužů, takže jde nejspíš
  o chybu za 10 000. Překlad má „do 1000“ s poznámkou.
- Str. 235: Barret zaměňuje „breadth/length“ (7 stop = hloubka stanoviště). Přeloženo podle tisku, v poznámce
  vysvětleno.
- Str. 237: „reparting 250 foote by 4, it produceth 50“ – správně je 62 (50 je 200 : 4). Dále „head of front or your
  battell“ a „hreadth“.
- Str. 238: „which 100 shot“ místo 3100, „deuide the 20 foote“ místo 200.
- Str. 244: „visited … ten or twelue times euery houre a peece“ – přeloženo doslova („za hodinu“), v poznámce je
  uvedena pochybnost (snad za noc).
- Str. 247: „Lieutenaut“, „thas as herein“.
- Str. 241: „(as Lieutenant then to his Prince)“ – „Lieutenant“ zde znamená náměstek či zástupce vladaře, ne hodnost.
  Přeloženo „jako náměstka“ bez `{}`, aby se nevytvořil odkaz na poručíka.
- „Rereward“ a „traine/trayne“ na str. 235–236 znamenají zadní řady jednoho šiku. Přeložil jsem je jako „týl“,
  ne „zadní voj“ podle závazného sjednocení, s poznámkou.

## Terminologie použitá v dávce (návrhy do glosáře)
| id (návrh) | cs | tvary tisku | kategorie | pozn |
|---|---|---|---|---|
| batalion | batalion | Battallion, Battallions, battallions | útvar | menší čtverec pikenýrů; tak už používají jiné dávky |
| krizovy-sik | křížový šik | Crosse battell, Crosse battels, Crosse Battels | šik | 4 bataliony kolem prázdného středu nebo 5 s vyplněným |
| kastelan | kastelán | Castellane, Castellano | úřad | velitel hradu či citadely (Barretův slovník: Castellano) |
| praporecnik | praporečník | Alferez, Alferes | hodnost | šp. alférez = Ensigne bearer |
| cabo-de-escuadra | cabo de escuadra (kaprál) | Cabo de squadra, Cabo de esquadra | hodnost | šp. kaprál, velitel družstva |
| druzstvo | družstvo | squadra, esquadra | útvar | 20–25 mužů pod kaprálem |
| protiobchuzka | protiobchůzka | contra Round, counter Round, Contra Round | stráž | kontroluje stráže i obchůzky |
| obchuzka | obchůzka | Round, Rounds, Roundes | stráž | (závazně podle ZADANI) |
| hlavni-straz | hlavní stráž | Corps de guard, Corps de guards | stráž | (závazně podle ZADANI) |
| ravelin | ravelin | Rauellin, Rauellins, Rauelines, Rauellynes | opevnění | |
| tenaza | tenaza | Tenaza | opevnění | Barret: „a little hold or Keepe“; v Miláně tvrz vně těla hradu |
| tvrz | tvrz | Keepe | opevnění | donjon, poslední útočiště |
| citadela | citadela | Citadell, Citadels, Cytadels | opevnění | |
| kontrmina | kontramina | Contra Mines | opevnění | protipodkopy obránců |
| puskar | puškař | Gunner, Gunners | úřad | dělostřelec (tak i v dřívějších dávkách) |
| obestaveni-siku | obestavění šiku | empale, empalement, impale (doplnit k arme) | šik | |
| geometricky-krok | geometrický (měřický) krok | geometricall pase, pase of measure | míra | 5 stop; „going pase“ = krok chůze, 2 na geometrický krok |
| modorra | modorra | Modorra | stráž | druhá noční hlídka (šp.) |
| alborada | alborada | Aluarado, Alvarado | stráž | ranní signál bubnem k propuštění noční stráže |

Navíc navrhuji doplnit tvar „Sergeant Maior“ k heslu `nejvyssi-sikovatel` (glosář zná jen Sargeant/Seargiant Maior).

## Osoby a místa pro rejstřík
- Lucius Quinctius Cincinnatus (diktátor 458 př. n. l.), Lucius Minucius (konzul), Gracchus Cloelius
  (Barret: Clodius Gracchus), Aequové a Volskové (Egues and Vulcies) – str. 242.
- Sir Roger Williams, Sir Thomas Baskerville, Alessandro Farnese, vévoda parmský; Sluis (Sluys) 1587 – str. 242.
- „Captaine Sansier“ = Louis de Bueil, hrabě de Sancerre; Saint-Dizier (San Desyre) 1544; František I. (Francis
  the French king); císař Karel V. – str. 243.
- Alfonso d'Avalos, markýz del Vasto (Marquis de Guasto); „Carolus Drusio“ (neověřeno); Mondovì (Mondeuy), Piemont
  – str. 243.
- Berwick-upon-Tweed (Barwicke); Milán – milánský hrad (Castello Sforzesco); Antverpy (citadela) – str. 244.
- Královna Alžběta I. (our good Queene) – str. 247.
