# Revize dávky A – Vegetius 1529, titul a listy [2] r – [9] v (sken 1–18)

Všech 17 stran (titul, 002r–009v) zkontrolováno proti skenu BSB (nadpisy, jména, čísla, začátky a konce stran,
sporná slova výřezem), `stav: zkontrolovano`, `overeno_clovekem: false`.
`over_strany.py … --prisne`: 0 chyb, 1 varování (titul, blok „D. M. XXIX“ – poměr délek kvůli „[1529]“, v pořádku).
`over_glosar_odkazy.py`: 0 nefunkčních odkazů (602 v knize).

## Přehled oprav podle typu

| typ | počet | kde |
|---|---|---|
| Přepis `de` podle skenu | 8 | titul („puluer“), 002r („wil ich“), 004r („fröligkeit“), 004v („gesport“), 006v („künstrigklich“, „neüen“, „schlingenn“, „orttern“) |
| Věcné opravy překladu | 14 | 003v „v listech“ → „v lstivosti“ (lüsten = Listen); 003v „malé a drobné shromáždění“ → houf Římanů malé postavy; 004v „pfäle zůstecken“ = kůly palisády (ne cvičný kůl) + poznámka o vynechaném „fossam ducere“; 006r podmět u bodnutí („nepřítel se zraní“ → „bodnutí zraní nepřítele“); 007v „sonder küriß vnd helm“ = kromě kyrysu a přilby (lat. praeter), ne výčet; 007v „Panonici“ podle němčiny o vojácích (ne o čepicích); 007v odstraněno přidané „opět“; 005v „frölichen“ = čilí (ne skokani); 005v „die getroffen haben“ → ti, kdo se střetli; 002r „nachkommen“ → dostál; 008r „wann aber der zeug außzeucht“; 009r Athemenses → Athéňany (tisková chyba, poznámka zůstala); 009r „fürsten“ (duces) → vojevůdci; 009v „werbunge“ → cvičení (jednotně s 003r) |
| Terminologie / odkazy `{}` | ~40 | nováčci {Tyrones/Tyron} místo „tyrones“ (004r, 004v, 005r, 006r); šik {spitz/spytz/spytze/spytzen} (003r, 003v, 004v, 005v, 006v, 007v, 008r, 008v, 009r); vojsko {zeug/zeuges/zeuge} (004v, 005r, 005v, 006v, 007v, 008r, 009r); obléhací věž, železný ježek, beran, žebřík, prak (002r); cvičný kůl {pfal/pfale} (003r, 005v, 006r, 006v); vrhací oštěp (003r, 004v, 006r, 007r, 007v); kyrys, pancíř (006v, 007v); fojt {vogte} s poznámkou (006r, jednou v dávce); tribun {Tribuni} (006r); klín {Cuneus} (008v); jízda {raysige zeuge} (008v); zrušen dvojí odkaz {ordnung} vedle {spytze} (008v) |
| Stylistika (plynulost) | ~15 | 004r (lid u slunce, rozvaha v leženích), 004v (přednost vojákům…), 005r (blaho obce, „kam obíhá slunce“, „v nezbytné míře“), 003v (potyčka, „hyne“), 006v („rozmáchl se“), 008r („sraženi a pobiti“) aj. |
| Poznámky | 9 | zkráceny nebo zrušeny poznámky, které duplikují glosář (Tyrones 004r, spytze 003r/003v/004v/005v, Cuneus 008v); 002r pozn. 3 – čtyři autoři = sborník Scriptores rei militaris (Řím 1487), „Julius / Frontinus“ jedna osoba; 002r pozn. 2 – Bolwerck jako souhrnný název strojů; titul pozn. 3 – dvojí význam Bolwerck; 007r pozn. 5 – „mit/nit“ označeno jako nejisté čtení; 006r nová pozn. 5 (Vogt = praefectus) |
| Popisy dřevořezů | 3 | titul (bez „ptáků“ a „halapartn“, kolo jen „snad“ lafety, postava nejistá); 002v (hlava v profilu doleva, nikoli „otočený doprava“; vous ne „rozdvojený“; dvě koule); 009v (**sedm** trámů, ne osm – dole místo osmého vchod) |

Párování a hranice stran beze změny (bloky odpovídaly sazbě, `pokracovani` správně; 003r→003v „be-|willige“,
003v→004r, 004v→005r, 005v→006r, 006r→006v, 006v→007r, 007r→007v, 008v→009r navazují; 009v končí „wie dann volget“
před řadou dřevořezů na 010r).

## Sporná místa k rozhodnutí člověkem

1. **007r „das wirt sie mit schweer zůthůn bedücken“** – ve skenu (sken 13, pravý sloupec nahoře) lze číst „mit“ i „nit“;
   srovnání s „die mit dem gemüte“ o dva řádky níž je nerozhodné. Ponecháno „mit“ (jak četl překladatel) s poznámkou
   „čtení nejisté“; CS podle smyslu („nebude se jim to zdát těžké“). Případně v `de` opravit na „nit“ a poznámku zrušit.
2. **002r / titul „bolwercken / gerüsten“, „Gerüsten / Bolwercken vnd gebeüwen“** – ponecháno „baštami {Bolwercken}“,
   v poznámce uvedeno, že jde nejspíš o souhrnný název strojů (Bolwerck = vrhací stroj). Návrh: pokud má být v celé knize
   u výčtů strojů „vrhací stroj“ / „válečné stroje“, změnit na „s válečnými stroji a zařízeními“ bez `{}`.
3. **003v „Das nu ein yeder Ritter hoflich vnnd bewerlich mag …“** – CS „jak lze doufat a jak se osvědčilo“; „hoflich“
   nejisté (hoffentlich / höflich). Latina místo nemá.
4. **004v „oder dem prafösener“** (sken 8 jasně „prafösener“) – CS „profousa[^3]“; slovo nejasné (Profoß? praefectus?).
5. **004v „vnder den gegen Rittern“** (lat. alares equites) – CS „mezi vojáky stojícími proti [nepříteli]“; alternativa
   podle latiny „mezi jezdci na křídlech“.
6. **005r „den rytter tugentlich zeygklich / geschickt“** – „zeygklich“ nejisté (= gezeuglich, osvědčený?).
7. **008v „Darnach wirt ein grab wie ein grab neün schůch breyt“** – porušené místo, ponecháno doslova s poznámkou.
8. **008r „ane der Wagenburg bewarunnge“** – „ane“ čteno jako „ohne“ (bez); jinak věta odporuje smyslu.
9. **007r „die jungenn one harnisch zeug“** – „zeug“ chápáno jako „zogen“ (vytahovali se), nikoli „Zeug“ (vojsko).
10. **004v „gesport“** (tisk; = gespürt) – opraveno v `de` podle skenu (dříve „gespürt“), bez poznámky.
11. **005v „ti, kdo se [s nepřítelem] střetli“** – „die getroffen haben“; latina „cedens … exercitus“ (ustupující).
    Doplněk v hranatých závorkách drží němčinu, výklad podle latiny je v poznámce.

## Vady výřezů dřevořezů (neopraveno)

- **drevorez-1.jpg** (titul): výřez uřízne spodní část výjevu (nohy postav), řádek „D. M. XXIX.“ a spodní lištu rámu;
  vpravo je pilíř rámu useknutý.
- **drevorez-4.jpg** (002v): výřez zachycuje jen horní dvě třetiny; chybí deska s nápisem „VEGETIVS DE RE MILITARI.“,
  nohy postavy a spodní okraj; vpravo uříznutý rám a kus píky.
- **drevorez-18.jpg** (009v): vpravo uříznutý rám a písmeno G u pravého trámu.

## Návrhy do glosáře

| id | cs | tvary (de) | kategorie | pozn |
|---|---|---|---|---|
| prakovnik (doplnit tvar) | prakovník | schlingenwerffer | zbraně | tvar bez -n se neodvozuje (006v) |
| fojt (pozn.) | fojt | Vogt, vogte | hodnosti | u Vegetia za lat. praefectus (praefectus legionis); doplnit do `pozn` hesla v knižní vrstvě |
| kopi / vrhaci-ostep (rozlišit) | – | lantzen | zbraně | v I. knize „lantze“ = pilum / hasta (vrhací); tvar „lantzen“ teď vede na „kopí“ – zvážit `bez_odkazu` pro Vegetia |
| cvicny-kul (pozn.) | cvičný kůl | pfal, pfale, pfäle | výcvik | „pfäle zůstecken“ (004v) jsou kůly palisády (sudes), tam nepropojovat |
| porta-praetoria | porta praetoria (hlavní brána ležení) | porta pretoria | ležení | lat. termín (008r) |
| turma | turma (jezdecký oddíl) | turmas, turma | vojsko | I, 27 (009r) |

## Osoby a místa pro rejstřík (dávka A)
Maxmilián I.; Vegetius; Sextus Julius Frontinus; Aelianus Tacticus (Helianus); Modestus; Scipio Aemilianus;
Octavianus Augustus; Sallustius; Homér; Týdeus; Vergilius (Mantuanus); L. Quinctius Cincinnatus; Q. Sertorius;
Pompeius; Cato Censorius; A. Cornelius Celsus (tisk Comelius); Tarruntenus Paternus; Hadrianus; Traianus;
Claudius (II. Gothicus?); Diocletianus; Maximianus; Gratianus; Varro; Hannibal; Mars. – Lakedaimoňané, Athéňané,
Hispánci, Afričané, Řekové, Numantinci, Baleáry, Illyricum (Schlauenland), Gótové, Alani, Hunové, Panonci, Marsové,
Samnité, Paeligni, Épeiros, Makedonie, Thessalie, Persie, Indie, Dákové, Moesové, Thrákové, Kartágo, Řím, Tibera,
Campus Martius.
