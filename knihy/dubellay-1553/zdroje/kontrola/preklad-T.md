# Překlad – dávka T (242 r – 254 r, sken 482–506)

Všech 25 stran má `stav: prelozeno` a `overeno_clovekem: false`. `over_strany.py --prisne` hlásí 0 chyb a 0 varování.
Každou stranu jsem porovnal s plným skenem e-rara (šířka 1000 px), sporná místa ještě s výřezem.

## Přehled stran
- **242 r – 243 v (začátek)**: konec předchozí kapitoly 3. knihy (nadpis kapitoly je před dávkou). Trest pro obránce
  neudržitelných míst (doživotní galeje), shovívavost hraběte z Tende, zákaz krutosti po bitvě a po dobytí města,
  otevření brány a provolání trubačem, péče o raněné obou stran a odměňování zasloužilých. 242 r začíná slovem
  „despendre“ (na 241 v je to jen kustoda), proto `pokracovani: true`.
- **243 v**: nadpis úrovně 2 *Comment il fault que les soldars se gouuernent selon les loix militaires … Chapitre III.*
  (iniciála „TAnt“). Následuje:
  - **243 v – 247 r**: jak udržet dobyté země. Vyhnání obyvatel a francouzské kolonie podle římského vzoru, synové Izraele
    v Kenaanu, Eduard III. a Calais, posádky, pevnosti a rukojmí, města, která se vzdala dobrovolně, cudnost a
    spravedlnost vojevůdce (Scipio, Caesar) a výchova vojáků k počestnosti pomocí vojenských zákonů.
  - **247 v – 251 v**: výčet hrdelních vojenských zákonů. Každý článek „Quiconque …“ je v tisku samostatný odstavec,
    proto je i v datech samostatný blok `odstavec`. Překládám je jednotně „Kdo …“ a úvodní „Item“ jako „Dále“.
  - **251 v – 252 v**: tresty se mají odstupňovat, zákony se mají vyvěsit u stanů plukovníků a předčítat při přehlídkách,
    přísaha na zákony podle Fridricha Barbarossy, ochrana obyvatel a úvod k soudnímu řízení.
  - **252 v – 254 r**: soudní pravomoc plukovníka a profousů legií, odvolání, vztah k profousům maršálů Francie, přísedící,
    udání, zatčení, obeslání a svolání soudu hlavním bubeníkem. Text pokračuje na 254 v („enseignes, caporals …“).
- Hranice dávky: strany 241 v a 254 v jsou zatím prázdné kostry, návaznost jsem proto ověřil podle OCR a skenu.
  241 v končí kustodou „despendre“, 254 r končí „… que tous les capitaines, lieutenans,“ a 254 v začíná „enseignes, caporals …“.
- Slova rozdělená přes hranici stran jsem přesunul na stranu, kde končí: „membres“ je na 253 r, „d'autres“ na 250 v
  (tisk „d'au-|tres“) a „rangé“ na 249 r (na 248 v je to jen kustoda). Strana 248 r končí slovy „sinon en son corps“
  a 248 v začíná „defendant.“. Česky je hranice „Kdo někoho připraví o život, leda“ / „v sebeobraně.“.

## Čtení ověřená ve skenu (opravy OCR)
- 242 r: „seront“ (tisk „serõt“), „traicter“ (OCR „traister“), „grandeur“, „congnoissance“, „Piedmont“, „deuoit“ (skvrna).
- 242 v: „saccagé“, „innocents“ (OCR „innocent“), „donc y“ (OCR „doncy“), „d'aduantage“, „facent“, „auront“, „pensant“.
- 243 r: „auront bien faict“ (OCR „aurôt biëf aict“), „pour faire“.
- 243 v: „TAnt a esté procedé en ceste matiere es chapitres precedens“ (OCR „Ses chapitres“, chybí iniciála), „conduire“,
  „champs“, „conquis“.
- 244 r: „une dent de laict“, „uenger quand qu'il tarde“, „uolunté“, „si commettent“, „repeupler“, „feroit sagement“.
- 244 v: „citoyens“, „Francoises“, „Cananee“ (tisk bez akcentu); malé „ie croy“ po tečce ponecháno podle tisku.
- 245 r: „purs Anglois“ (OCR „pars“), „XI mois“.
- 245 v: „colonies Francoises“ – v tisku je „colonie;“ s poškozenou literou s (ověřeno výřezem), přepsáno „colonies“.
  „que l'en puisse retirer“ ponecháno podle tisku.
- 246 v: „Scipion“, „rancon“ (bez cedilly, podle tisku).
- 247 r: „le faist de la guerre“ (tisková chyba za „faict“) a „qu'ils est requis“ ponechány podle tisku.
- 248 r: „ennemis“ (OCR „ennemu“), „uray semblable“, „trompettes“.
- 249 v: „tumbe“, „user“, „s'il connille“, „faction“.
- 250 v: „bon gré“ (OCR „bōgre“), „trompé“.
- 251 r: „hoste“ je v tisku „oste“ a „a lœil“ bez apostrofu, obojí ponecháno.
- 252 v: „insques“ je v tisku (tisková chyba za „iusques“), ponecháno.
- 253 r: „aduouez“ (doznaní, zapsaní).
- 254 r: „si grief“ (OCR „si brief“), „sergent maieur“ (OCR „servent“).

## Sporná místa
1. **242 r** „d'un capitaine qu'il print dedans une de ses places en Piedmont“: přeloženo „kterého zajal v jednom z jeho
   opevněných míst v Piemontu“. Není jasné, zda „ses“ znamená pevnost hejtmanovu, nebo hraběte z Tende. Příhodu jsem
   nedohledal (poznámka).
2. **244 v** „i'entend s'il les uouloit traicter si humainement, & qu'il n'aimast mieulx les auoir loing que pres“:
   přeloženo „pokud by s nimi ovšem chtěl jednat tak lidsky a nedal by přednost tomu mít je spíše daleko než nablízku“.
   Smysl chápu tak, že alternativou k rozptýlení po království je vyhnání za hranice.
3. **245 r** „Si nous uoulons adiouster foy aux exemples …“: věta je anakolutická a nemá hlavní větu. Přeloženo podle
   smyslu jako podmínka k „qui est a mon iugement le souuerain remede“ (poznámka).
4. **248 r** „Quiconque tuera ses soldars par son seul appetit, & qu'ils ne gaignent d'estre mal menez“: v tisku je jasně
   „tuera“ (zabije), ale „mal menez“ ukazuje spíš na týrání. Možná jde o tiskovou chybu (např. „battra“). Přeloženo doslova
   a připojena poznámka.
5. **249 r** „& l'abandonne du tout en tout, combien qu'il soit forcé par les ennemis“: přeloženo „i kdyby na něj nepřátelé
   doléhali“. Ostatní články výjimku pro donucení připouštějí, tento ne (poznámka).
6. **249 v** „& la & quand elle ne se pourroit recouurer“: přeloženo „a kdyby ho pak nebylo možné získat zpět“.
7. **250 v** „qui prend sa derniere main“: chápu jako „vezme si zpět svůj poslední vklad“ ve hře. Jde o odhad (poznámka).
8. **251 v** „si ces crimes n'estoyent si tres priuilegez“: přeloženo „tak zvláštního druhu“, s poznámkou o „cas privilégiés“.
9. **254 r** „Or estre aduerty que le collonnel sera du tout bien au long“: anakolut, přeloženo „Když pak bude plukovník
   o všem podrobně zpraven“.
10. **„general“**: podle závazného sjednocení překládám velitele královského vojska („nostre general“, „le general“) jako
    „nejvyšší hejtman {general}“. Závorku dávám jen při prvním výskytu na straně a s tvarem z tisku, ne {Capitaine general},
    protože v tisku stojí samotné „general“. Na 246 v, kde jde o obecnou úvahu po příkladech Scipiona a Caesara
    („un general qui se monstrera chaste“), stojí „vojevůdce {general}“. Pokud má být `{Capitaine general}` i u samotného
    „general“, je třeba to sjednotit.
11. **„lieutenant general“** = „generální místodržitel“, bez `{}` podle sjednocení. Dávka L ho psala se závorkou.
12. **maistre du camp / sergent maieur**: „mistr ležení {maistre du camp}“ a „nejvyšší šikovatel {sergent maieur}“
    podle dřívějších stran. Strana 039 v ale má „nejvyšší vachmistr {Sergent maior}“, to je třeba sjednotit.
13. **Číslo kapitoly**: tisk má „Chapitre III.“. Nadpis jsem převzal podle tisku a předchozí nadpisy 3. knihy jsem nekontroloval.

## Návrhy do glosáře
| id | cs | francouzské tvary | kategorie | pozn |
|---|---|---|---|---|
| posadka | posádka | garnison, garnisons | opevnění | vojenská posádka města či pevnosti |
| basta | bašta | bouleuert, boulevert | opevnění | zde obrazně „přepevná bašta“ (římská kolonie) |
| val | val | rampar, rempart | opevnění | zemní val ležení či města |
| zakop | zákop | tranchee | opevnění | |
| straz | stráž | guet | služba | už navrženo dříve; zde i „mot du guet“ = heslo |
| naslouchaci-hlidka | naslouchací hlídka | escoutes, escoute | služba | předsunutá noční hlídka mimo ležení |
| prehlidka | přehlídka | monstre | správa | podle sjednocení; v glosáři zatím chybí |
| markytan | markytán | uiuandier, uiuandiers | trén | |
| hlavni-bubenik | hlavní bubeník | tabourin maieur, tabourin maiour | hodnost | u plukovníka, vyhlašuje a obesílá |
| nejvyssi-sikovatel | nejvyšší šikovatel | sergent maieur, sergent maior, sergent maiour | hodnost | sjednotit s 039 v |
| mistr-lezeni | mistr ležení | maistre du camp, maistre de camp | hodnost | důstojník plukovníka |
| hodnostari | hodnostáři | membres | hodnost | poručík, praporečník, šikovatel roty atd. |
| sikovatel-roty | šikovatel roty | sergent de bande | hodnost | doplnit tvar k heslu šikovatel |
| nejvyssi-hejtman | nejvyšší hejtman | capitaine general, general (o veliteli královského vojska) | hodnost | rozlišit od „vojevůdce“ |
| strazce-kazne | strážce kázně | conseruateur de la discipline | úřad | úředník roty z 1. knihy (038 v) |

## Osoby a místa pro rejstřík
- Claude de Savoie, hrabě z Tende (Conte de Tende) – 242 r
- Piemont (Piedmont) – 242 r
- Římané, římská kolonie (Colonie Romaine) – 244 v
- synové Izraele, Kenaan (Cananee) – 244 v
- Eduard III., král anglický (Edouard Roy d'Angleterre), Calais – 245 r
- Italové – 245 v, 251 v
- Scipio Africanus (Scipion), Španělsko – 246 r–v
- Gaius Iulius Caesar (Cesar), Galie („France“) – 246 r–v
- Fridrich I. Barbarossa (Frideric Barberousse), Milánští (Milanois), Itálie – 252 r
- maršálové Francie (mareschaulx de France) – 253 r
