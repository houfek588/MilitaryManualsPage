# 3. revize – Solms 1559: zpracování návrhů do glosáře

Zdroj: oddíly „Návrhy do glosáře“ a zmínky o odkazech na špatné heslo ve 26 zprávách `revize3-K1A` až `revize3-K9C` a v `revize3-vyzbroj`.
Zkratky dávek: 1A = K1A atd., V = revize3-vyzbroj. Už rozhodnuté věci (Rüstung = `vyzbroj`, Zurüstung = `vystrojeni`,
Fendrich u jízdy = korouhevník, Polwerck = bašta, samostatné Oberst = plukovník) jsem neměnil.

Strany knih jsem needitoval. Tvary, které by v jiných knihách změnily cíl existujících odkazů, jsem zapsal jen do knižní
vrstvy Solmse. U každého tvaru přidaného do `de.yaml` jsem ověřil, že v žádné knize nemá odkaz `{…}`, nebo že se cíl mění
jen u Solmse. Snímek všech 34 416 odkazů před změnou a po ní se liší jen v 9 odkazech Solmse a všechny teď vedou správně
(viz oddíl C).

## A. Co jsem zapsal

### A1. Opravy cílů odkazů a homonym

| Soubor | Heslo / tvar | Změna | Dávky |
|---|---|---|---|
| de.yaml | *gewaltig hauff* | přesunuto ze `sik` do `hlavni-houf`. Tvar mají v textu jen Solms a Albrecht (ten ho už měl v knižní vrstvě). Dva odkazy Solmse (7-001v, 9-010r) teď vedou na „hlavní houf“. | 3B, 5A, 7A, 7B, 9A |
| de.yaml | *schweiben* | přesunuto z `otocny-kotouc` do `kotouc`; jediný výskyt ve všech knihách je Solms 3-027r (dřevěné kotouče) | 3B |
| de.yaml | *Einrosser* | vyjmuto z `jednokony-jezdec`, nové heslo `jezdec-o-jednom-koni`; tvar se vyskytuje jen u Solmse (6. kniha), kde stojí vedle *Einspennige* | 6B |
| de.yaml | *zwerg Schantz* | vyjmuto ze `sance`, nové heslo `pricna-sance` (jen Solms, bez odkazů) | 5B |
| de.yaml | *Feurzeugs* | vyjmuto z `ohnostroj`; v Solmsově knižní vrstvě patří k novému heslu `zapalna-hmota` | 3C |
| de.yaml | *Zelter, Zelterlin* | nové heslo `mimochodnik`. Dřív se *Zelter* přes koncovku *-er* napojoval na `stan`. | 9B |
| solms glosar | *Artickel, Artickels, Artickeln, Articul* → nové heslo `clanek` (článek) | přednost před `artikulni-list`; 2 existující odkazy (1-014v, 9-004v, česky „články“) teď vedou na „článek“. Víceslovné *Artickels Brieff* atd. dál vedou na artikulní list. | 1A, 2D, 2E, 2F, 7B, 8A |
| solms glosar | *Parthei, Partheien* → `strana-sporu` | U Solmse jde vždy o strany sporu nebo strany či frakce (25 výskytů), nikdy o výpravu. Místo „skupina stráže“ (9-023v) zůstává bez odkazu. | 1A, 9C |
| solms glosar | *Igel* → nové heslo `jezek-naboj` „ježek (kartáčová nálož)“ | jediné výskyty u Solmse jsou na 3-050r | 3D |
| solms glosar | *Stirn* → nové heslo `celni-plat` „čelní plát“ | U Solmse jde vždy o koňskou zbroj (078r, 6-002r, 6-002v), dřív tvar vedl na `celo-basty`. | 6A |
| solms glosar | *Hebzeug, Hebzeugen, Hepzeug, hebgezeugen* → nové heslo `zvedak` | Albrecht, Fronsperger a Ryff mají odkazy na `kladkostroj`, proto jen v knižní vrstvě | 4A, 4B |
| solms glosar | *vorwart* → nové heslo `predni-hlidka` | *Vorwarth* u Wintzenbergera dál vede na `predvoj` | 5A, 7A |
| solms glosar | *Musterzettel, Muster Zettel, Musterzedel, Muster Zedel, Musterzetel, Musterzetels* → nové heslo `prehlidkova-cedule` | 5 odkazů Solmse (6-007r–6-010v, česky „přehlídková cedule“) teď vedou sem. Fronsperger a Ott (*Musterzedel* = „přehlídkový seznam“) dál vedou na `prehlidka`. | 6A |
| solms glosar | *blinde Gräben, blinden gräben, verborgen Gräben* → nové heslo `slepy-prikop` | Lavater má odkaz na `prikop`, proto jen v knižní vrstvě | 8A |
| solms glosar | *Feurzeug, Feurzeugs* → `zapalna-hmota` | Fronsperger a Lavater mají *Fewrzeug* ve významu křesadlo, proto jen v knižní vrstvě | 3C |
| solms glosar | *Nachen, groß Nachen, grossen Nachen* → nové heslo `velka-lod` | jinde *Nachen* = člun | 9C |
| solms glosar | *drem, Dremlin* → nové heslo `tram-zaver` | význam je úzký (5. kniha) | 5A |
| solms glosar `bez_odkazu` | *malstat* | u Solmse vždy místo srazu nebo určené místo, ne soudní místo | 2C, 2D |
| solms glosar `bez_odkazu` | *anschlag, anschlagen, anschlags, anschlägen* | u Solmse vždy návrh, plán nebo rozpočet (35 výskytů), nikdy pažba | 3B, 5A |
| solms glosar `bez_odkazu` | *Esel, Eseln* | u Solmse vždy osli v trénu, nikdy zvedací koza | 3B |

### A2. Nová hesla v `zaklad.yaml` s tvary v `de.yaml`

Všechna hesla mají `cs`, `kategorie`, `hledat` a krátkou `pozn`. Jsou zařazená abecedně v seřazené části souboru.

| Heslo (cs) | Tvary v de.yaml | Dávky |
|---|---|---|
| `arzenik` (arzenik) | Arsenicum, Arsenico, Arsenicum Album | 3E |
| `auripigment` (auripigment) | Auripigmentum, Opriment | 3E |
| `banda` (banda (ordonanční rota)) | Bende, Benden Reutter | 7B |
| `delostrelecky-vuz` (dělostřelecký vůz) | Artoloreiwagen | 7A |
| `dvorska-celed` (dvorská čeleď) | Hoffgesind, Hofgesind | 7B |
| `hannibal` (Hannibal) | Hannibal | doplněk k osobám ze 7A: velitel kartáginské strany v karetní hře, v glosáři chyběl |
| `hejtmansky-zlaty` (hejtmanský zlatý) | Hauptmans gulden, ritmeister gulten | 6A |
| `hold` (hold) | huldung, Huldigung, gehuldigt, gehulden | 2F |
| `husar` (husar) | Husser, Hussar | 2D |
| `jezdec-o-jednom-koni` | Einrosser (přesun) | 6B |
| `kamenec` (kamenec) | Alaun, Alaum, Alumen, Alunien | 3E (podle revize2-3E) |
| `komornik` (komorník) | Komormeister, Kämmerling, Oberster Kämmerling | 6A, 6B, 9C |
| `markytansky-vuz` (markytánský vůz) | Marcatantenwagen, Marcatanten wagen, Macatanten wagen | 7A |
| `medenka` (měděnka) | Spangrün, Spangrön, Grünspan, Isponicum, Ispontcum | 3E (revize2-3E) |
| `milir` (milíř) | Koln hauffen | 3E (revize2-3E) |
| `mimochodnik` (mimochodník) | Zelter, Zelterlin | 9B |
| `olovny-klejt` (olověný klejt) | Litargis, silberschaum | 3E (revize2-3E) |
| `palene-vino` (pálené víno) | gebranter wein, gebrantem Wein, gebranten Wein | 3D |
| `pocta` (pocta) | Reuerentz, Reverentz | 9C |
| `podil-na-voze` (podíl na voze) | anzal des wagens, anzall des wagens | 6B |
| `prachar` (prachař) | Puluermacher, Pulvermacher | 9C |
| `prachovy-mlyn` (prachový mlýn) | Puluermöln, Puluermüln | 8A |
| `pricna-sance` (příčná šance) | zwerg Schantz (přesun) | 5B |
| `pricna-zed` (příčná zeď) | Zwergmauren, Zwergmaurn | 8A |
| `pridavac` (přidavač) | Zuffer leut | 5A |
| `rentmistr` (rentmistr) | Rentmeister | 9A |
| `salmiak` (salmiak) | Salarmoniac, Salis Armoniac | 3D, 3E |
| `skalice` (skalice) | Galitzenstein, Glaritzenstein, Kupfer wasser, Vitriolum Romanum, Vitriolum, Atrament, Atrimentum | 3E (*Atrament* podle 3E „nebo do skalice“) |
| `soumarsky-osel` (soumarský osel) | Tragesel | 7B |
| `stavidlo` (stavidlo) | Schleusen, Schleusung, Schleuse | 5B |
| `stetit` (štetit) | stettit | 3E (revize2-3E) |
| `stredni-dela` (střední děla) | mittel stück, mitteln stücken, Mittelstück | 9B |
| `sublimat` (sublimát) | sublimat, Mercurio Sublimato, Mercurius sublimatus | 3E (revize2-3E) |
| `trhaci-soudek` (trhací soudek) | Sprengton, Sprengfaß, Kalcktonnen | 8A |
| `ve-valce-zkuseni` (ve válce zkušení muži) | Kriegserfaren, Kriegserfarnen, Kriegßerfarnen | 2E, 2F |
| `vozovy-pacholek` (vozový pacholek) | wagen Knecht, Wagenknecht | 3A |
| `zapalna-houba` (zápalná houba) | schwemblin, schwemblein | 3D |
| `zapalna-hmota` (zápalná hmota) | brenzeug, fülzeug (+ Feurzeug/Feurzeugs v knižní vrstvě) | 3C |
| `zapalna-trubicka` (zápalná trubička) | Rörlin, Rörlein, plechenrörn | 3C, 8A |
| `zasek` (zásek) | verhegen, verhegung | 5B |
| `zemsky-hejtman` (zemský hejtman) | Hauptleut des Lands, Hauptleuten des Lands | 2C |
| `zentourovy-mlyn` (žentourový mlýn) | Roßmöln, Roßmöllen, Roß Möllen, Roßmülen | 8A |

Nová hesla s tvary jen v knižní vrstvě Solmse (viz A1): `clanek`, `celni-plat`, `jezek-naboj`, `predni-hlidka`,
`prehlidkova-cedule`, `slepy-prikop`, `tram-zaver`, `velka-lod`, `zvedak`.

### A3. Doplněné tvary existujících hesel

| Soubor | Heslo | + tvar | Dávky |
|---|---|---|---|
| de.yaml | `kafr` (dosud bez tvarů) | Kampffer, Kampfer, Campfer, Camforis, Camporia, Gaffer, Ganffer | 3D, 3E |
| de.yaml | `glejt` | Compaßbrieffe | 2E |
| de.yaml | `kuse` | Armbroster (9-022r ve výčtu zbraní) | 9C |
| de.yaml | `galera` | Gallee | 9C |
| de.yaml | `brana` | pforde, pforden | 9C |
| de.yaml | `hornik` | Ertzknappen | 2B |
| de.yaml | `polni-lekar` | Feld vnd leib Artzt | 2B |
| de.yaml | `nejvyssi-porucik` | Oberster Leutenant | 2B |
| de.yaml | `vachmistr` | Wacht vnd Quartiermeister | 2E |
| de.yaml | `zemske-stavy` | Landtsschafft | 3A |
| de.yaml | `zvedaci-koza` | zigböck | 3B |
| de.yaml | `tezka-dela` | groß geschütz (*schweren Geschütz* už fungovalo přes koncovku) | 3B |
| de.yaml | `prst` | zwerchfinger | 3E |
| de.yaml | `prulom` | löcke | 4B |
| de.yaml | `prachova-stopa` | lauffende Fewer, lauffen Fewer | 4B |
| de.yaml | `sekane-zelezo` | schirfferling | 3D |
| de.yaml | `plukovnik` | Reuter Oberster, Reutter Oberster, Oberster vber alle Reutter (heslo `plukovnik-jizdy` neexistuje, plukovník platí pro pěchotu i jízdu) | 2D |
| de.yaml | `lehka-jizda` | ring pferdtlin | 9A |
| de.yaml | `ztraceny-houf` | lauffender hauff | 7B |
| de.yaml | `munice` | Monition wagen (stejně jako už zapsané *Mundicey wägen*) | 7A |
| de.yaml | `vozova-hradba` | Wagenburgwagen | 7A |
| de.yaml | `karetni-hra` | Kriegßkarten | 7A |
| de.yaml | `stradiot` (dosud bez tvarů) | Stradioten, Stradiot | 2D |
| solms glosar | `prehlidka` | Musterug (tisková chyba, 1-033v) | 1C |
| solms glosar | `karel-v` | Carolo, Carols, Karl | 6A |
| solms glosar | `ryn` | am Rein (holé *Rein* je u Solmse i přídavné jméno „čistý“ a příjmení) | 6A |
| solms glosar | `frankfurt` | Franckfurt | 6A |
| solms glosar | `jugurtha` | Juiorta | 7A |
| solms glosar | `scipio` | Publius Carnelius Scipio (holé *Carnelius* na 7-010r je rytmistr na kartě, a není proto jisté, že jde o Scipiona) | 7A |

### A4. Poznámky hesel (`zaklad.yaml`)

Přepsané nebo nově doplněné poznámky:
- `hlavni-houf`: „pěchoty, u Solmse i jízdy“ (7A)
- `tazeni` (dosud bez poznámky): *zug* = pochod, střídání stráží, kladkostroj (1B, 2B, 2C, 3B, 3C, 8A)
- `instrukce`: rozšířeno, už nejde jen o pokyn „k přehlídce“ (3A)
- `achtel`: doplněn achtel ovsa, 041v (2C)
- `brenfanen`: „obvykle samí střelci“ (2B)
- `hlaven`: Rohr = ručnice, Rör = zápalná trubička (2D, 3C, 7A, 7B, 8A)
- `vyvrt`: Kern = vývrt (4A)

Doplněná věta na konec poznámky (vždy „u Solmse … – tam se neodkazuje“):
- `zeug`: nářadí, schwerer Zeug, Feuerzeug (2A, 3A, 5A, 8A)
- `poplach`: Lermen = rozruch (1B, 2C)
- `obec`: gemein Man, biblická obec (1B, 3A)
- `finta` (1A)
- `urad-vojensky`: územní okrsek (3A)
- `kapitan-justice`: etymologie (2C)
- `glejt`: ozbrojený doprovod (2D)
- `jadro`: Kern = vývrt (4A)
- `zbrojmistr`: Artoloreimeister (4A)
- `vrhaci-stroj`: werffzeug (4B)
- `zbran`: Wehr = obranné stavby (5A, 8A, 9B)
- `srub` (5B)
- `delova-podlaha`: Brücken (5B)
- `trenni-kun`: Droß a Trosser v 6. knize a na 078r (2F, 6A, 6B)
- `mozdir`: lékárnický hmoždíř (3E)
- `vedro`: nádoba (8A)
- `ctvrt`: čtvrtina posádky (8A)
- `porucik`: místodržitel v 9. knize (9A, 9B)
- `nejvyssi-polni-hejtman`: General Obersten v 7. knize (7B)
- `obchuzka`: Scharwacht (9B)
- `lodni-mistr`: Patron = vzor (7B)
- `kruzidlo`: Zirckel des Legers (9B)
- `hridel`: wel = val (5A)
- `jezek`: Igel = nálož (3D)
- `kladkostroj`: Hebzeug = zvedák (4A, 4B)
- `soud`: Kriegsrecht = válečné právo (6A, 6B)
- `pika`: Spieß u jízdy (6A)
- `ohnivy-mozdir`: Feurbüchsen u jízdy (6A, 6B)

### A5. Osoby a místa pro rejstřík (knižní hesla Solmse)

Tvary jsem ověřil v originálu Solmse.

- **Osoby:**
  - `antiochos-iv`: Antiochos IV. Epifanés, *Antiocho* (1B)
  - `jan-evangelista`: sv. Jan Evangelista, *Johannes, sanct Johann* (8A; tvar *Johannes* jinde vede na Jana Křtitele)
  - `marek-rek`: Marek Řek, *Marco Greco* (3C)
  - `vergilius` (3C)
  - `moric-sasky`: Mořic Saský (6A)
  - `albrecht-alkibiades`: Albrecht II. Alkibiades, *Margraue/Margraff Albrecht, Albrecht zu Brandenburg* (6A)
  - `christoph-von-schauenburg` (6A)
  - `johan-von-lier` (6A)
  - `andelot`: pán z Andelotu, v poznámce „patrně“ Jean d'Andelot (6A)
  - `andres-pflug` (6A)
  - `vilem-z-furstenbergu` (6A)
  - `karel-smely`: Karel Smělý, *Hertzog Carl/Carlen* (9B)
  - jména z karet 7. knihy (7A): `himilkon`, `hasdrubal`, `syfax`, `karthalo`, `magon`, `filip-v-makedonsky`, `juba`, `bocchus`, `micipsa`, `hiempsal`, `saburra`. U nejednoznačných jmen (Juba, Magón, Hasdrubal) jsem v `cs` nedával pořadové číslo a poznámka mluví jen o jménu a roli na kartě.
- **Místa:**
  - `spyr`: Špýr, *Speir*
  - `mohuc`: Mohuč, *Meintz*
  - `oppenheim`
  - `kaiserslautern`: *Keisserßlautern*
  - `landau`: *Landaw*
  - `hildesheim`: *Hildeßheim*
  - `brunsvik`: Brunšvik, *Braunschweig/Braunschwig*
  - `neuss`: *Neuß*

  Místa navrhly dávky 6A a 9B.

Strany na tato hesla zatím neodkazují. V rejstříku se objeví, až překladatel v textu označí `{tvar}`.

## B. Co jsem nezapsal: body k rozhodnutí

1. **[ROZHODNUTO 2026-12-09: ponechat `sik`, beze změny]** **Hauffen / hauff → `sik`** (1C, 2C, 3B, 3C, 6A, 7A). U Solmse vede na šik 64 odkazů a asi 58 z nich má česky „houf“.
   Šest odkazů má „šik“ (např. „hlavního šiku {Hauffen}“, „z šiků {hauffen}“). Heslo `sik` má v `hledat` i „houf“ a v poznámce
   vysvětluje *Hauffen* = houf, takže přesměrováním by se změnilo zavedené řešení. *Doporučení:* přesunout Albrechtovo
   knižní heslo `houf` do `zaklad.yaml` a u Solmse mu v knižní vrstvě dát přednost (*Hauffen, hauffen, Hauff, hauff*).
   Šest „šikových“ míst pak buď přeložit „houf“, nebo u nich zrušit odkaz.
2. **[ROZHODNUTO 2026-12-09: heslo „puška“ nezřizovat; Büchsen / Feurbüchsen / Rohr jako ruční zbraň bez odkazu]** **Büchsen / Büchse = ruční zbraň × dělo** (1A, 1B, 3B, 6A, 7B). Homonymum uvnitř Solmse: ve 3. a 4. knize jde téměř vždy
   o dělo. Poznámka hesla `delo` už na to upozorňuje. *Doporučení:* `{Büchsen}` u jezdců a pěšáků neodkazovat. Jestli má
   v rejstříku být i ruční palná zbraň, zřídit heslo „puška“ bez automatického tvaru. Souvisí s bodem 3.
3. **[ROZHODNUTO 2026-12-09: heslo „puška“ nezřizovat; Büchsen / Feurbüchsen / Rohr jako ruční zbraň bez odkazu]** **Feurbüchsen (6-005r, 6-017r) a Rohr/Rorn u střelců** (2D, 6A, 6B, 7A, 7B): ruční palné zbraně jízdy. *Feurbüchsen* vede
   na `ohnivy-mozdir`, kde má Fronsperger, Albrecht a Ott 18 správných odkazů. *Rohr* je u Solmse i hlaveň. Zapsal jsem jen
   poznámky. *K rozhodnutí:* heslo „puška / palná zbraň“ (návrhy `puska` v 6A a 6B), nebo jen `rucnice` bez tvaru.
4. **[ROZHODNUTO 2026-12-09: přijato doporučení: tvar ponechán, „zprávy“ na 015v bez odkazu (*kundschafft*)]** **kundtschafft = zprávy × svědectví** (2A, 2B, 2C, 3A, 5B). U Solmse je i správný odkaz „svědectví“ (087r), tvar tedy
   nelze přesměrovat. Poznámka `svedectvi` už odkazuje na zvěda. *Doporučení:* ponechat a u „zpráv“ neodkazovat. Případné
   heslo „zprávy (výzvědy)“ by bylo bez tvaru.
5. **[ROZHODNUTO 2026-12-09: přijato: heslo pochod se nezřizuje, jen poznámka]** **Zug / züg = pochod, kladkostroj, směna** (1B, 2B, 2C, 3B, 3C, 8A). Návrh nového hesla „pochod“ (2B) a přiřazení *Züg* ke
   kladkostroji (3C) koliduje s `tazeni`, kde jsou všechny tvary *Zug*. Knižní `bez_odkazu` pro *züg* (3B) by vypnul i správná
   tažení. Doplnil jsem jen poznámku. *K rozhodnutí:* zda zřídit heslo `pochod` a odkazy přeznačit ručně.
6. **[ROZHODNUTO 2026-12-09: přijato: jen poznámka, heslo valecne-pravo nezřízeno]** **Kriegßrecht** (6A, 6B): u Solmse 1-020r = soud, 6-006v a 6-019r = válečné právo. Jde o homonymum uvnitř knihy, proto
   jsem zapsal jen poznámku `soud`. Heslo `valecne-pravo` bez tvaru je možné doplnit.
7. **[ROZHODNUTO 2026-12-09: přijato: ponechat standt → stav]** **standt / stant / Stants / Stat → `stav`** (1C, 2F, 5B, 7A). Solmsova knižní vrstva tvar *standt* záměrně přiřazuje ke
   `stav` (homonymum `Standt` = postoj/stav v `de.yaml`). Revizoři hlásí i význam „postavení, hodnost“. *K rozhodnutí:* ponechat,
   nebo *standt* dát do knižního `bez_odkazu`. To by vyřadilo i správná místa (vydržování).
8. **[ROZHODNUTO 2026-12-09: přijato: Spiesser zůstává kopinik; 9-020r odkaz nemá]** **Spiesser → `pikenyr`** (9B) **odmítnout.** U Solmse má 14 odkazů *Spiesser* česky „kopiník“ (jízda). Výjimkou je 9-020r,
   kde jde o pěchotu. Doporučuji ponechat `kopinik` a 9-020r nechat bez odkazu.
9. **[ROZHODNUTO 2026-12-09: přijato: jen poznámka, nové heslo nezřízeno]** **Wehr / Wehren / Wehrn = obranné místo × obranné stavby** (5A, 8A, 9B). Dvě dávky navrhují různé názvy hesla
   (`obranne-misto` × `obranne-stavby`). Tvar navíc koliduje se `zbran`, kde má 30 odkazů v jiných knihách a 1 u Solmse.
   Zapsal jsem jen poznámku `zbran`. *K rozhodnutí:* název nového hesla. Odkazy by šly jen ručně, s jiným tvarem.
10. **[ODLOŽENO 2026-12-09]** **taras × zátaras × španělský jezdec** (2B `taras`: Darras, Tarras – dřevozemní val; 8A `zataras`: Dareß, Darreß – narychlo
    budovaná zábrana; 4B `spanelsky-jezdec`: pfel blöcher, se srovnáním s *Darreß / Creutzhäspel*). Výklady si odporují a
    `krizovy-jezek` už má poznámku „(španělský jezdec)“. Nutné rozhodnutí.
11. **[ROZHODNUTO 2026-12-09: `stocket` → „palisáda (Stocket)“, `bocni-obrana` → „boční obrana“ (Ryff si ponechává „boční obranné místo“); werkstrevice a soudek beze změny (podle doporučení)]** **Změna zavedeného `cs`:**
    - `bocni-obrana` „boční obranná stavba“ → „boční obrana“ (5B)
    - `stocket` „palisádové koše“ → „palisáda“ (5B, podle dřevořezu 5-022v)
    - `werkstrevice` „dílenský střevíc“ → „dílenská stopa“ (5A)
    - `soudek` → „sud“ pro *Tonnen* (3C)

    Doporučuji `stocket` → „palisáda“ (text 5-023r už má „palisádou“) a `bocni-obrana` → „boční obrana“. Obojí ale mění
    rejstřík všech knih.
12. **[ROZHODNUTO 2026-12-09: přijato: hledat nerozšiřovat (braniborska-marka už chytá „Braniborsk…“)]** **`hledat` u sdílených hesel:**
    - `delo` + „kus“ / „dělostřelectvo“ (3A, 3C): „kus“ by chytal běžná slova
    - `braniborska-marka` + „marka“ (5A): kolize s mincí marka

    Doporučuji nezavádět. U marky případně `Braniborsk\w* mark`.
13. **[ROZHODNUTO 2026-12-09: přijato: jen u Solmse – nové heslo bubenik (zaklad.yaml), v knižní vrstvě Trommenschlager → bubenik, Pfeiffer → pistec; ostatní knihy beze změny]** **Hudba → bubeník / pištec** (2A, 2E): přesunout *Trommenschlager / Pfeiffer* z `hudba` do `pistec` (existuje, bez tvarů) a
    nového `bubenik` by změnilo odkazy v jiných knihách. *Doporučení:* jen u Solmse v knižní vrstvě, pokud autor souhlasí.
14. **[ROZHODNUTO 2026-12-09: přijato: jen poznámky, místa bez odkazu]** **Tvary, které se nedají oddělit:**
    - *creutz Hespel* (4B): normalizace odstraňuje mezery, takže je to tentýž klíč jako *Creutzhespel*. Vyjmutím z
      `krizovy-jezek` by se rozbil správný odkaz 8-012r.
    - *Scheiben* = kladka (4B, koliduje s `kotouc`)
    - *schůch* = brzdná bota (4B, koliduje se `stopa`)
    - *Sack* = pytlík s náloží (4A, obecné slovo)
    - *span* = píď (3D, obecné slovo)
    - *Ring* = licí šev (2C)
    - *außfürung* = výběžek (5B; u Solmse i „provedení, výklad“)
    - *Pflegen* = správa (3A; koliduje se slovesem)
    - *Winden* = naviják (3B)
    - *Gesind* = družina (9B; obecně čeleď)
    - *wel* = val (5A; 4-003r má správný odkaz na hřídel)
    - *Kern* = vývrt (4A; 2 správné odkazy na jádrovou dráhu)
    - *Patron* = vzor (7B)
    - *Zirckel* = obvod (9B)
    - *Lermen* = rozruch (1B, 2C; 27 správných poplachů)
    - *Mörser* = hmoždíř (3E; 16 správných moždířů)
    - *Droß* = trénní kůň (6A, 6B; v 7. a 8. knize = trén)

    U všech jsem zapsal jen poznámku. Tato místa zůstávají bez odkazu.
15. **[ROZHODNUTO 2026-12-09: přijato: nezapisovat]** **Další návrhy, které mění jiné knihy nebo nejsou jednoznačné:**
    - `prehlidkove-misto` pro *Musterplatz* (6B; tvar je v `prehlidka` sdílený)
    - *Wagen Pferdt / wagenpferd* → `tazny-kun` (6B; Albrecht, Fronsperger a Ott mají 6 odkazů „vozní koně“ na `kun`)
    - `proviantni-pan` × „komisní pán“ pro *Commißherrn* (1B)
    - `valecnik` (*Kriegßleut*, 1C; heslo `valecny-lid` už v poznámce stanoví „válečníci“)
    - `majestat` (*May., Mai.* koliduje s měsícem *Mai*, 2A)
    - `cena-proviantu` (*Schatzung*, 2A)
    - `sanytr` (*Saluiter*, revize2-3E a 3D; „sanytr“ je v češtině synonymum ledku, *Saluter* je v `ledek`)
    - `tristiva-koule` (3C): překlad 3-033v rozlišuje „třaskavé“ (*schlagende*) a „tříštivé“ (*springende*) koule, jedno
      heslo by tedy nesedělo
    - `generalni-vachmistr` (7A; nové heslo, nebo tvar k `nejvyssi-vachmistr`)
    - `kapitan-delostrelectva` (7A; tvar *Capitan der Artolorei* jsem v poli `de` nenašel, je asi jen v popisu karet)
    - `zadni-straz` / *nachwart* (7B „zadní stráž“ × 7A „zadní hlídka“)
    - `ostrelovat-z-boku` (7B; sloveso *streichen* je v `bocni-obrana`)
    - `rizeni` (*Regiment* = správa, 8A)
    - `mistr-strelby` (*Schützmeister*, 9B) × poznámka u `puskar` (9A): rozpor
    - `ostep` (*Scheffelein*, 9B; čtení nejisté)
    - `domovni-sip` (3D, volitelné)
    - `ledkar`, `dulni-celedin`, `lici-sev`, `mistodrzitel`: navrženy bez tvaru. Heslo `generalni-mistodrzitel` už existuje.
    - *Romormeister* ke `komornik` (6B): jde spíš o rumormistra, tvar už na `rumormistr` vede
16. **[ROZHODNUTO 2026-12-09: přijato: nezapisovat]** **Osoby a místa, která jsem nezapsal:**
    - jména jen z poznámek 7B, která v originálu nemají tvar (Emanuel Filibert, Vilém Oranžský, Luis de Ávila, Konrad
      z Bemelbergu, Maarten van Rossem, Jáchym II., don Carlos)
    - Hans z Nassau (6A): totožnost nejistá
    - Sommersburg (6A): v originálu jsem ho nenašel
    - Francie, Španělsko, Itálie (9B): obecné státy. Pokud mají být v rejstříku, patří do `zaklad.yaml`.
17. **[ROZHODNUTO 2026-12-09: vyřízeno: kniha.yaml už uvádí „bašta“]** **Mimo glosář:** `kniha.yaml` → `poznamky_k_prekladu` stále uvádí „bolverk“, ale glosář má „bašta“ (2B, 2F, 9C). Doporučuji
    poznámku sladit. Neupravoval jsem ji.

## C. Kontroly

- `python -m unittest discover -s testy -t .`: **37 testů OK**, včetně `test_kolize_tvaru_jsou_rozhodnute`. Žádná nová
  kolize, `homonyma` a `k_rozhodnuti` beze změny.
- `python -I nastroje/over_glosar_odkazy.py`: **0 nefunkčních odkazů z 34 416** v 26 knihách.
- `python -I nastroje/over_strany.py knihy/<kniha> --prisne`: všech 26 knih **beze změny proti výchozímu stavu**. Všude
  0 chyb a stejný počet varování (solms 16, cornazzano 157 atd.).
- Snímek cílů všech odkazů `{…}` před změnou a po ní: změnilo se jen 9 odkazů, všechny u Solmse a všechny záměrně:
  - 1-014v *Artickel* a 9-004v *Artickeln*: artikulní list → článek
  - 6-007r, 6-007v, 6-009r, 6-009v, 6-010v *Musterzettel/Muster Zedel/Musterzetel*: přehlídka → přehlídková cedule
  - 7-001v, 9-010r *gewaltig hauff*: šik → hlavní houf

  V ostatních knihách se cíl žádného odkazu nezměnil.
