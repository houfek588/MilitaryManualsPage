# Revize dávky F2 – Machiavelli 1521, fol. 91 r – 99 v (skeny 189–206), Libro sesto (konec)

Stav: 18 stran `091r` … `099v` zrevidováno, `stav: zkontrolovano`, `overeno_clovekem: false`.
`over_strany.py … --prisne`: 0 chyb, 1 varování (098 r „fe sonare“ – správné dobové „fe“ = fece, ne chyba přepisu).
Odkazy `{…}` z těchto stran jsem ověřil stejným mapováním jako `over_glosar_odkazy.py` (`build.mapa_tvaru` +
`glosar_io.heslo_znacky`): všech 33 různých tvarů vede na heslo. Celoknižní běh `over_glosar_odkazy.py` v době revize
padal na chybě YAML na straně mimo dávku (ScannerError, ř. 20), proto jsem kontroloval jen své strany.

## Hranice
- 090 v → 091 r: „… ò morto il nimico, chi | lo hauesse gittato da cauallo“, cs „… zranil nebo zabil nepřítele, | kdo ho
  shodil z koně“. Navazuje, `pokracovani: true`. Pozn.: 090 v (dávka F1) má ještě „kapitána {Capitano}“, opraví revize F1.
- Uvnitř dávky ověřeno na skenu: al|tro (→ 91 v), mez|zo (→ 92 r), tem|po (→ 93 r), mag|giore (→ 93 v),
  nascon|dere (→ 94 v), man|dò (→ 95 r), aiuta|re (→ 97 v), disor|dinato (→ 98 r), Battistova otázka 98 v → 99 r
  („anchora il | uerno“). Vše správně.
- 99 v končí knihu VI („… & della edificatione loro.“), 100 r začíná nadpisem knihy VII. Navazuje.

## Opravy (souhrn)
| strana | změna |
|---|---|
| všechny | **capitano = vojevůdce** podle ZADANI_REVIZE (dříve „kapitán“ / „velitel“): 092 v, 093 r, 095 r, 095 v, 096 r, 096 v, 097 r, 097 v, 098 v, 099 r; 091 v „tromba capitana“ = „vojevůdcova trubka“ (poznámka upravena). `{Capitano/Capitani}` vždy při prvním výskytu na straně. |
| 093 r, 093 v, 094 r, 097 v, 098 v, 099 r | **Ozdobné „Et“** (ligatura Ɛ uprostřed věty) přepsáno podle skenu místo „&“: 093 r (2×), 093 v (3×; „circumuenuto. Et in fine“ i s tečkou podle tisku), 094 r („rimedij. Et cosi fia“), 097 v (4×), 098 v, 099 r. |
| 091 r | `de` „pervenie“ → „peruiene“ (u podle tisku). cs: „s velkou parádou“ → „se slavnostními průvody a s velkou okázalostí“; vypuštěno přidané „i dnes“; „popularmente“ = „hromadně“ (ne „veřejně“). |
| 092 v | „col non fare disordinare l'esercito“ = „tím, že vojsko neuvádíš do nepořádku“ (dříve „nevyvádí z jeho řádu“); „ch'ella non ti disordini“ = „aby ti nenarušila řád“. |
| 093 r | „ordini di alloggiamenti“ = „řady ubytování“ (ZADANI: ne „ubikace“). |
| 093 v | Překlep „prestálých“ → „přestálých“; „da quali impedimenti … circumuenuto“ = „jakými překážkami může být sevřeno“. |
| 094 r | Věta o oklamání obcí přestavěna (souvislost „Tanto che …“: „takže si navzájem nepomohou a nakonec jsou všichni bez možnosti nápravy zdoláni“). |
| 094 v | Anakolut „Se tu disiderassi intendere … hanno usato alcuni“ čtivěji s dvojtečkou; „pigliassi prigioni“ = „pochytáš zajatce“ (dříve „zajmeš zajatce“). |
| 095 r | Gramatická oprava „Proto se tomu … mnohokrát vydařila“ → „Proto ten, kdo takovou diverzi podnikl, mnohokrát uspěl“. |
| 095 v | `de` „facelline“ → „faccelline“ a doplněno vynechané „i“: „col fargli sospetti i suoi huomini“ (obojí podle skenu, viz sporná místa). |
| 096 v | „tenere i suoi soldati puniti et pagati“ = „své vojáky trestat a platit“. |
| 098 v | „al padre & al marito“ = „otci a manželovi“ (dříve „snoubenci“, věrně tisku; poznámka: podle Livia snoubenec). Odstraněno přidané „nejlepší“ (příklady zdrženlivosti). „lo steccato“ = „palisáda {steccato}“. |
| 098 r | „appiccare la zuffa“ = „svést srážku {zuffa}“ (dříve „začít bitvu“). |
| 099 r | „ire alle stanze“ = „do zimovišť {stanze}“, „castegli“ = „hrady {castegli}“. |
| všechny | Doplněny chybějící odkazy při prvním výskytu na straně: {esercito/eserciti}, {giornata}, {zuffa/zuffe}, {tribuno}, {impedimenti}; odstraněn zdvojený {soldati} na 091 v. |

Ostatní přepis (`de`) jsem porovnal se skenem po pruzích ×3, sporná místa po výřezech ×5–6. Odstavcové členění
(repliky Battisty a Fabrizia jako samostatné bloky) a poznámky (Frontinus, Livius, Polybios) odpovídají. Poznámky jsem
věcně ponechal (Fulvius × Kimbrové, Tomyris, Hannibal a Fabiův statek, Garigliano 1503 jsou v pořádku).

## Sporná místa
1. **095 v** „pose di notte **faccelline** accese“ – ve výřezu spíš dvojité „cc“ (Wikisource „facelline“). Přepsáno
   „faccelline“; jisté to při rozlišení náhledu není.
2. **095 v** „col fargli sospetti **i** suoi huomini“ – v tisku je mezi „sospetti“ a „suoi“ krátké slovo („i“, snad
   „ĩ“/„in“); překladatel ho vynechal. Doplněno „i“ podle Wikisource.
3. **099 v** „basti alla domanda **uostra**“ – v náhledu spíš „nostra“ (u/n v kurzívě). Ponecháno „uostra“ podle smyslu
   (odpovídá na Battistovu otázku); je-li v tisku „nostra“, je to tisková chyba → poznámka.
4. **099 v** „il mal tempo **l'offende**“ – v náhledu bez apostrofu („loffende“, jako „dellacqua“ na téže straně).
   Ponecháno s apostrofem; drobnost.
5. **091 v** „proibitione **molta** difficile“, **092 v** „**tanta** utile“ – shoda příslovce s přídavným jménem je
   v dobové toskánštině běžná, ne tisková chyba; bez poznámky.
6. **094 v** „mantenere i **segni** & gli ordini interi“ – „znamení a řady“ (polní znamení a řady stanů); bez odkazu,
   protože glosář má segno = cíl.
7. **098 r** „come noi diremo, un perdono“ – překlad „jak bychom řekli dnes, odpustky“; „dnes“ je výkladový doplněk
   (Machiavelli převádí antickou slavnost do dobových pojmů, vysvětleno v poznámce na 98 v). Lze dát do [ ].

## Návrhy do glosáře
| id | cs | italské tvary | kategorie | pozn |
|---|---|---|---|---|
| zavazadla (knižní výjimka) | zavazadla | impedimenti, impedimento | vojsko | ZADANI_REVIZE: impedimenti = zavazadla, carriaggi = vozy (trén); nyní `{impedimenti}` vede na heslo „trén“ |
| trubka (knižní výjimka) | trubka | tromba, trombe, tromba capitana | hudba / signály | u Machiavelliho signální trubka, ne „ohnivá trouba“ (94 v „sentire le trombe“, 91 v „tromba capitana“ – zatím bez odkazu); shodně s návrhem revize G2 |
| znamení (prapor) | polní znamení | segni, insegne | vojsko | 94 v „i segni & gli ordini“ – homonymum k segno = cíl |
| přeběhlík | přeběhlík | fuggitiuo, fuggitiui | vojsko | 98 r (Memnón, Lucullus) |

## Osoby a místa pro rejstřík
Viz zpráva `preklad-F2.md` (úplný seznam); doplňuji: Q. Fulvius Flaccus (97 r), Publius Valerius Laevinus a Epidaurus
(98 r–v), Allucius (98 v, jen v poznámce), Gonzalo Fernández de Córdoba (99 v, poznámka).

## Stáhnout ve větším rozlišení
- **095 v** (sken 198) – ř. 3 „facelline / faccelline“, ř. 7 „sospetti i / in suoi“.
- **099 v** (sken 206) – ř. 20–21 „alla domanda uostra / nostra“.

Akcenty (mandò, operò, prestò, insospettì, considerò) a apostrofy jsou v náhledu jen částečně čitelné; přepis je
ponechán podle toho, co je v náhledu patrné.
