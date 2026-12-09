# 3. revize – dávka K3D (3-041v … 3-055r)

Rozsah: 28 stran (skeny 334–361): „lékárenské“ ohně podle Marka Řeka, zápalné šípy, nabíjení a střelba z děl
(zátky, kámen, kartáč, ježek, sekané železo, tyče a šípy z děla, žhavé koule, silná voda, noční střelba) a začátek
receptů na střelný prach (hrudkovitý prach, rozklad a náprava zkaženého prachu). Sousedé 3-041r a 3-055v jen čteny,
návaznost vět sedí. Pracováno jen s `de` v YAML (bez skenů a OCR), `de` ani struktura bloků se neměnily.

Kontrola: `over_strany.py … --prisne` → **0 chyb, 1 varování** (3-042v blok 1: autentické *fein*, falešně pozitivní);
`over_glosar_odkazy.py knihy/solms-1559` → 0 nefunkčních odkazů. 3-047v je beze změny.

## Plošné změny
- **Duplicitní odkazy** (totéž heslo na stránce podruhé) odstraněny: {Büchsen Puluer}/{Büchsenpuluer} za {Puluer}
  (3-045r, 3-048r, 3-050v, 3-052v, 3-053r, 3-053v, 3-054r, 3-054v, 3-055r), {Büchsenstein}/{Büchsen stein} za {stein}
  (3-046v, 3-047r, 3-051v), {blei Kugel} (3-048r), {Saluter} (3-045v).
- **Odkaz na špatné heslo:** {Igel} na 3-050r vedl na `jezek` (šik s píkami) – v textu jde o kartáčovou nálož; odkaz
  zrušen, poznámka to vysvětluje. {Büchsen} v nadpisu 3-048r (obecně „zbraň“ – kamenná děla, ručnice, tarasnice)
  zrušen; „dělo“ → „zbraň“ na 3-048r (nadpis, blok 2) a „v děle / do děla“ → „v hlavni / do hlavně“ u šípu z ručnice.
- **Doplněné odkazy:** {Schwefel} 3-041v, 3-042r, 3-042v, 3-043r, {schwefel} 3-043v; {koln} 3-042r (verš);
  {Bech} 3-042v; {finger}/{fingers} jako míra 3-042v, 3-044r, 3-045r, 3-046v, 3-048r, 3-048v, 3-049r, 3-049v;
  {spannen} 3-045v; {Zirckel} 3-046v; {schifferling} 3-049r; {Ror} 3-049v; {Vesten} 3-050v.
- **Jednotně:** *Item* = „Dále“ bez dvojtečky (3-042v, 3-043r, 3-043v); *gebrannter Wein* = „pálené víno“ (dosud
  střídavě „pálenka“ – 3-042v, 3-043r, 3-043v, 3-048r pozn.); *zwilchen* = „cvilinkový“ (3-053v, 3-054r);
  *schwemblin* = „zápalná houba“ (3-045r jako 3-041v); tečka za nadpisy na 3-053r–3-055r jako v předchozích stranách.
- Plynulost: dělení řetězených souvětí receptů na věty (3-041v, 3-042r, 3-042v, 3-043v, 3-045r, 3-048v, 3-049r,
  3-049v, 3-050r, 3-052v) a drobné úpravy slovosledu.

## Věcné opravy po stranách
- **3-042r**: pozn. 1 *plotz* = *Bolz* „dřík šípu“ (srov. *boltz* 3-045r); „aby na ní koule nemusela ulpět“ → „neulpěla“.
- **3-042v**: opraveno pořadí poznámek (značka 3 stála v textu před 2); pozn. *Ircomedis* zkrácena.
- **3-043r**: „vlož do pálenky … až se víno vsákne“ → „vlož do páleného vína … až se víno vsákne“; doplněn podmět „[kdo]“.
- **3-043v**: *ein Eissern Rör … vnd eins eissern trat lang* – „vlož do úzké železné trubice [navlečené] na dlouhý drát“
  (dřívější „a na dlouhý drát“ nedávalo smysl); odkazy [[3-041v]] v pozn. 1–2 (dosud „f. 41v“).
- **3-044v**: pozn. 1 přepsána (*Arsenicum rubeum* = realgar, recept ho tedy uvádí dvakrát), pozn. 2 *Rebarbarum* =
  reveň (ne zkomolenina), pozn. 7 *Oleum benedictum* = cihlový olej (*oleum laterinum*); „s zápalnými“ → „se zápalnými“.
- **3-045r**: *Gummi Armeniacum* „arménská klovatina“ → „amoniaková klovatina“ (dobový tvar *armoniacum*), pozn. 4
  opravena (ne „čpavek“); vypuštěno „[správně: dutý]“ u *holtz* – doslovné „dřevěný [šíp s dírkou]“ dává smysl, pozn. 6
  přepsána jako možnost.
- **3-045v**: „prostrč je skrz pytlíček a přivaž pevně k železu“ → „a ten pevně přivaž k železu“ (podmět).
- **3-046v**: pozn. 2 (dělení vývrtu na 5 dílů) přepsána: volný pátý díl je patrně pro kámen před zátkou (nahrazuje
  spekulaci o *Flugraum* a „komoře“); „vzadu v komoře naplň“ → „vzadu vyplň“; pozn. 1 *Albram* = topol.
- **3-047r**: *es wer denn verdorben* = „ledaže by byl zkažený“ (dosud „i kdyby byl“); *zehen schrit weiter* =
  „o deset kroků dál“ (dosud „deset kroků stranou“).
- **3-049r**: *zangen oder Klopfften* „kleštěmi či úchopnými vidlemi“ → „kleštěmi či svěrkou“ (souhlasí s poznámkou).
- **3-049v**: blok o uložení děla přeložen srozumitelněji („leží lépe natvrdo, či naměkko?“); poznámky zkráceny.
- **3-050r**: *vnter das volck* „mezi lid“ → „do vojska“; *in derselben maß* = „nebo zhruba tolik“ (dosud doslovné
  „v téže míře“), *wol zwei Tausent* = „i dva tisíce“.
- **3-050v**: *merck mich wol* = „dobře mi rozuměj“.
- **3-051r**: rozhodnuto staré sporné místo (viz níže); pozn. 2 a 4 zkráceny.
- **3-051v**: nejasné *bewarnet biß mit vier Büchsen* přeloženo „tím [nálož] dobře zajisti, až čtyřnásobně“ (dosud
  neslovesná věta), pozn. 6 zkrácena; pozn. 1 (*Burras*) bez údajů o skenu/OCR.
- **3-052r**: *vmb einen grossen rocken halmen* „na délku stébla“ → „o silné žitné stéblo“; *schlags auff das feur*
  „hoď je na oheň“ → „přitiskni je na oheň“; pozn. 1, 3, 4, 5 zkráceny.
- **3-053r**: „dej každou zvlášť“ → „měj každou zvlášť“.
- **3-054v**: *bricht* „pojme“ → „vyžaduje“ (s pozn.); odkazy [[3-057r]].
- **3-055r**: nová pozn. 2 – tisk má dvakrát *Salpeter*, smyslem („jak připravit síru“, „obě přísady“) jde poprvé
  nejspíš o síru; poznámky přečíslovány 2→3, 3→4; odkaz [[3-058v]].
- Odkazy `[[id|l. …]]` doplněny i v pozn. 3-053v (l. 57r, 58v) a 3-054r (l. 61v).

## Rozhodnutá stará sporná místa
1. **3-051r** *so mach mann zuuor an ein rauch mit Puluer … vnd so auff jn geschossen ist* (revize2-kniha3-D č. 1) –
   rozhodnuto pro výklad jako lest: „Dříve než [nepřítel] vystřelí, udělej nejprve prachem kouř; a jakmile [nepřítel] na
   ten kouř vystřelí, střílej pak také ty na něj.“ Poznámka upravena.
2. **3-046v** dělení vývrtu (revize2-kniha3-D č. 6) – pozn. zkrácena podle návrhu („volný díl pro kámen před zátkou“).
3. **3-043v** *netzen* = *nützen* (revize2-kniha3-D č. 5) – výklad ponechán, odkaz na paralelu 3-041v.

## Sporná místa k rozhodnutí (přenesená a nová)
1. **3-048v / 3-049r** *haußpfeil* (přeneseno) – glosář vede na `zapalny-sip`, předpis však o zápalné náplni nemluví;
   CS „zápalné šípy {haußpfeil}“ s poznámkou. Návrh: samostatné heslo (viz níže) nebo ponechat.
2. **3-041r** *Tuch* / *Eyer 15.* (přeneseno, mimo dávku – K3C).
3. **3-053r** *damit gereit der stück eines* a *dann hebt sich der Zeug an zustossen*; **3-055r** *thů der zweier species
   von Mercurio sublimato darzů*; **3-053v** *Salpartica* (přeneseno z revize2-kniha3-E č. 1–3, 5) – z textu nelze
   rozhodnout, poznámky ponechány.
4. **3-047r** *du solt aber treuges Puluer auff die Büchsen vnd auffs zindtloch legen* – CS „suchý prach“; smyslem
   (zpoždění, abys stačil odstoupit, „wag Puluer“) by sedělo i *träges* „pomalý prach“ (srov. *träg Puluer* 3-045r).
   Návrh: ponechat „suchý“, případně doplnit poznámku.
5. **3-044v** *Alsponicum / Aspalcum* – přeloženo „asfalt“; *Alsponicum* může být i *Isponicum* = měděnka (3-054r,
   3-062r). Ponecháno.
6. **3-045r** *der schlachende pfeil soll holtz sein* – ponecháno „dřevěný“ (dřívější „[správně: dutý]“ zrušeno).

## Podezřelá místa přepisu (`de` neměněno)
- 3-055r: *DV solt nemen des Salpeters der mit … Quecksilber gesterckt ist … wie mann den schwefel bereiten soll* –
  smyslem patrně *des Schwefels* (tisková chyba nebo přepis; pozn. 2 doplněna).
- 3-047r: *treuges Puluer* vs. *treg Puluer* na 3-045r – viz sporné č. 4.
- Ostatní zvláštní tvary (*plotz*, *darduch*, *sie* za *sei*, *Lieder*, *pleiß*, *netzen*, *Calonefemia*, *eichen feur*,
  *breit*, *Lolen*, *gescherpffte*, *heffliche*, *des nachs*, *jelgiche*, *os*, *gorß*, *feindtlichem*, *Büchenpuluer*,
  *böß salpeter*, *garbs*) jsou už vyloženy v poznámkách jako tiskové chyby předlohy.

## Chyby struktury
Žádné nenalezeny. Mimo dávku: 3-041r (K3C) má ještě „Dále:“ s dvojtečkou (blok nadpisu a odstavce).

## Návrhy do glosáře
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| jezek-naboj (nové; ne `jezek`) | ježek (kartáčová nálož) | Igel (3-050r) | delostrelectvo | Nálož ze stovek nasekaných kousků železa před železnou miskou; nezaměňovat s šikem `jezek`. Pak u `jezek` přidat `bez_odkazu` nebo přesměrovat tvar *Igel* v 3. knize. |
| sekane-zelezo | sekané železo | + schirfferling | delostrelectvo | Doplnit tvar z 3-048v. |
| pid | píď | + span | miry | Tvar *einer fordern span* (3-044r); pozn. hesla případně doplnit o „přední píď“ (palec–ukazovák, menší). |
| ledek | ledek | (Saluter je v hesle) | – | Pokud vznikne heslo `sanytr` (návrh revize2-E), přesunout *Saluter* z 3-045v. |
| domovni-sip (volitelné) | domovní šíp | haußpfeil | delostrelectvo | Viz sporné č. 1; jinak ponechat u `zapalny-sip`. |
| zapalna-houba | zápalná houba | schwemblin, schwemblein | delostrelectvo | Kousek troudové houby jako roznětka zápalného šípu (3-041v, 3-045r). |
| palene-vino | pálené víno | gebranter wein, gebrantem Wein | delostrelectvo | Destilát (pálenka) k vlhčení a uhnětení prachu; v 3. knize hojně. |
| salmiak | salmiak | Salarmoniac | delostrelectvo | Podporuji návrh revize2-E (3-050r, 3-053r, 3-054v, 3-055r). |
| kafr | kafr | Gaffer, Ganffer, Camforis, Kampffer, Campfer | delostrelectvo | Podporuji návrh revize2-E; doplnit tvary *Gaffer* (3-043r), *Ganffer* (3-045v). |
| oleum-benedictum | požehnaný olej | Oleum benedictum | delostrelectvo | Cihlový olej (*oleum laterinum*); 3-044v, 3-045v, 3-046r, 3-050r – pak lze zrušit poznámky. |
