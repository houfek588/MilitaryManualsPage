# Revize – dávka D (fol. 32 r – 41 v, 42 v)

Stav: 21 stran `prelozeno` → `zkontrolovano`, `overeno_clovekem` zůstává `false`.
Kontrola: `python -I nastroje/over_strany.py knihy/valdes-1589 032r … 041v 042v --prisne` → 21 stran, **0 chyb, 0 varování**;
`python -I nastroje/over_glosar_odkazy.py knihy/valdes-1589` → 640 odkazů, **0 nefunkčních**.

Postup: u každé strany jsem proti skenu prošel všechny marginálie (výřezy okrajů) a namátkou celé třetiny textu
(32 r, 32 v, 35 r, 36 r, 41 v) i místa ze zpráv přepisu/překladu. Přepis odpovídá tisku. Překlad je věrný.
Opravoval jsem hlavně terminologii a odkazy podle ZADANI_REVIZE a jen několik vět.

## Opravy po stranách
| strana | přepis / marginálie | překlad / terminologie / poznámky |
|---|---|---|
| 032r | – | „do stanu i do komnaty“ → „do stanu nebo do komnaty“ (*o*); „no se acaba de entender“ → „jen mezi Španěly se tomu stále nerozumí“ |
| 032v | – | `{presidio}`; „atrauessar y andar por las ordenes y esquadrones“ → „projíždět na koni napříč sestavami a šiky a jezdit po nich“ (orden = sestava) |
| 033r | – | „překážejí pořadí“ → „sestavě“; *ginetilla* = „jinetou {ginetilla}“ (dříve „krátkým kopíčkem“, rod opraven: „kterou … ji přerazí“); pozn. 3 zkrácena (heslo jineta) |
| 033v | – | `{presidio}`, poplachové shromaždiště `{plaças de armas}` |
| 034r, 034v | – | `{posta}` (34 v); odkazy `{quarteles}` záměrně NEdávány (viz sporná místa) |
| 035r | marginálie: tisk má „placa“ (ne „plaça“) | `{caualleros}` (kavalír, opevnění) – poznámka 6 smazána, vysvětluje ji heslo; `{garitas}`, `{postas}` |
| 035v | – | `{contrarondas}`, `{presidios}`; pozn. 1 zkrácena |
| 036r | – | `{espunton}` (pozn. 3 zkrácena, heslo espuntón), `{presidio}` |
| 036v | – | `{contrarondas}`; „směna stráže“ → „směna“ |
| 037r | – | `{sobreronda}`, `{presidio}`, `{contraronda}`; poznámka „Sobreronda – …“ smazána (duplikovala heslo kontrolní obchůzka), poznámky přečíslovány 1–6 |
| 037v | – | `{sobrerondas}`, `{presidio}`, `{posta}`; „Pochopte také“ → „Uvědomte si také“ (*Entende*) |
| 038r | – | `{posta}`, `{presidio}` |
| 038v | marginálie „de **buen** talla“ (tisk; přepis měl „buena“) + poznámka | `{morrion}`; „píky v pořadí“ → „ve své sestavě“; pozn. *golondreros* zmírněna („asi“, význam nejistý) |
| 039r | foliace „36“ ověřena ve skenu | *guarnecer* „obrubí“ → „obloží“ (zadání); „pořadí“ → „sestava“ (2×) |
| 039v | marginálie „placa“ (tisk) | `{camaradas}`; „[las?]“ v marginálii ponecháno (skvrna) |
| 040r | marginálie „assienta su placa“ (tisk) | „pochodují v pořadí“ → „v sestavě“ |
| 040v | – | `{presidio}` |
| 041r | – | bez změny |
| 041v | – | `{camarada}`; aprobace „Yo he visto este libro“ → „Prohlédl jsem tuto knihu“ (úřední formule); pozn. 4 opravena: aprobace NENÍ sázena kurzívou, ale drobnější antikvou |
| 042v | `de` sjednoceno s londono 44 v: „+ SVB VMBRA. ALARVM. TVARVM. PROTEGE NOS.“ | `popis` převzat doslova z `knihy/londono-1589/strany/044v.yaml` (týž štoček – ověřeno porovnáním obou výřezů) |

## Sporná místa (k rozhodnutí)
- **quartel / quarteles → čtvrť (heslo `ctvrt`)**: v `glosar/jazyky/es.yaml` jsou tvary *quartel, quarteles* přiřazeny k heslu
  `ctvrt` ze `zaklad.yaml`, jehož `pozn` zní „Obilná míra – čtvrtina ingolstadtského korce …“ (kategorie míry). Odkaz
  z „úseku hradby“ by na webu ukázal obilnou míru. Proto jsem na 34 r a 34 v `{quarteles}` nedal; stejný chybný odkaz
  mají 23 v a 25 v (mimo mou dávku). **Návrh:** nové heslo (viz níže) a přesunout tam tvary *quartel(es)*.
- **32 r** „no solo perderian“ – ponechán výklad překladatele (tisková chyba za „no lo perderian“, pozn. 5).
- **32 r** „por razon de guerra“ = „podle válečného práva“ – může být i „z válečné nutnosti“; ponecháno.
- **33 r** „y yo me accordare sobre que no toque nuestro discurso“ – syntax tisku nejasná, překlad podle smyslu ponechán.
- **37 r** „de el nombre à la contraronda“ – smyslem *sobreronda*; přeloženo doslova s poznámkou, odkaz `{contraronda}`.
- **Marginálie 35 r, 39 v, 40 r: „placa“** – ve skenu (180 dpi) bez viditelné cedilly, přestože tildy (deuē, viene)
  v marginálním písmu vidět jsou; v `de` marginálií opraveno na „placa“. V hlavním textu (39 v aj.) tisk má „plaça“.
  Při vyšším rozlišení ověřit. Obdobně marginálie 35 r „Española / Españoles / estrano“ – tilda nečitelná, ponecháno podle přepisu.
- **42 v** – popis převzat z Londoña. Starší valdésovský popis zmiňoval „habsburskou říšskou orlici“, londoñovský
  „Velpiovo znamení *en l'Aguila dorada*“; ponechána londoñovská verze kvůli jednotě.

## Nejistá čtení (beze změny, poznámky existují)
35 r „[moçachos?]“, 41 r „acompaña[da?]“, 39 v marginálie „[las?]“ – zakryto skvrnami čtenáře, smysl jistý.

## Návrhy do glosáře
| id | cs | es tvary | kategorie | pozn |
|---|---|---|---|---|
| usek-hradby (nebo oprava `ctvrt`) | úsek / čtvrť (ležení) | quartel, quarteles | služba / ležení | úsek hradby nebo čtvrť ležení přidělená jednomu oddílu ke střežení či ubytování; tvary odebrat z hesla `ctvrt` (obilná míra) |
| smena-straze | směna (stráže) | quarto, quartos | služba | část noci, po kterou slouží jedna hlídka nebo obchůzka |
| golondrero | „vlaštovka“ | golondrero, golondreros | služba | voják, který bere žold a neslouží / přebíhá mezi setninami (význam nejistý) |
| branka | branka | postico, postigo | opevnění | malá dvířka v bráně nebo vedle ní |
| posadka (es) | posádka | doplnit *guarnicion, guarniciones* | služba | ve smyslu posádky (32 v „entrando de guarnicion“); POZOR – zadání užívá *guarnicion* i pro obložení šiku střelci, proto jen po zvážení |

Osoby a místa pro rejstřík (beze změny proti zprávě překladu): Karel V.; Villandrando; García de Toledo; Pedro de
Toledo; vévoda ze Somy; Giordano Orsini; kapitán Moreto; Cesare z Neapole; Alonso de Vargas; Roger Velpius;
Siena, Montalcino, Neapolské království, Turín, Düren.
