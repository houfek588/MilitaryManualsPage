# Revize – dávka C2: 053v – 061r (skeny 114–129), konec knihy III

Stav: všech 16 stran `zkontrolovano`, `overeno_clovekem: false`. `over_strany.py … --prisne` → 0 chyb, 0 varování;
`over_glosar_odkazy.py` → žádný nefunkční odkaz ze stran dávky (dříve 8: {coda} ×2, {artiglierierie}, {antiguardo},
{retroguardo}, {barbacane}, {bandiera capitana}, {campi}, {capi}).
Každá strana porovnána s náhledem skenu (4 pruhy ×4, sporná místa ×6–9) a s `wikisource/04-libro-terzo.txt`;
tiskové chyby ověřeny v Errata (124 r).

## Návaznost
- 053r → 053v: 053r končí „Il che solamente fece per“ / „To udělal jen proto, aby“, 053v začíná „potergli tosto“ (slovo
  „po-|tergli“ celé na 053v) – v pořádku, `pokracovani: true`.
- Uvnitř dávky všechny hranice v pořádku (del-le, mo-stro, ha-uendo, met-tono, ban-diera, pre-stamente, trom-be;
  kustoda „sei braccia.“ na 56 v vynechána, 57 r jí začíná). 061r končí knihu III.

## Co bylo opraveno
| strana | opravy |
|---|---|
| 053v | `de`: „l'[importanza?]“ → „l'amportanza“ (čitelné na náhledu; = la 'mportanza, poznámka); `cs`: „[bitvu] sváděl bez střelby“ → „obešel se bez střelby“; zrušen odkaz {campagna} (glosář: předpolí – jiný význam) |
| 054r | „Et“ ×2 (ozdobná ligatura: „Et se nel primo assalto“, „Et uno buono capitano“); kapitán → **vojevůdce {capitano}**; odkazy {artiglierierie}, {coda} zrušeny; „vždycky nějací padli“ → „padali vždycky“; poznámka k Errata „perche'lle“ → „perch'elle“ |
| 054v | `de` „del[l'anti?]chità“ → „del chità“ (tisk opravdu vynechal „l'anti-“, řádky jsou plné); poznámka: opraveno v Errata „che dell'antichità“ |
| 055r | „Et“ ×2 („Et se io non hauessi“, „Et in somma“); zrušen {campagna} |
| 055v | „Et io mi ingegnerò“; zrušen {campagna} |
| 056r | „Et ordinansi“; `de` „ch'elle ui si potessono“ → „ch'lle“ (podle skenu, Errata opravuje); doplněn odkaz {carri falcati}; poznámky přečíslovány |
| 056v | „Et ben che essi“; zrušeny odkazy {schiere}/{antiguardo}/{battaglia}/{retroguardo} u tří vojů; „k rozlišení táborů“ → „ubytování v ležení {alloggiamenti}“; překlep „píkenýrů“ |
| 057r | „Et quando le file“; {barbacane} zrušen (vysvětleno v poznámce) |
| 057v | přeformulována toporná věta Luigiho („vojsko by se rozráželo obtížněji, kdyby ho…“) |
| 058r | jen stav (viz nejisté čtení „termine“) |
| 058v | „Et quelle andando“; kapitán → vojevůdce {Capitano}; zrušen {coda}; poznámka „con due corna“ přepsána: opraveno v Errata „rimangano come due“ |
| 059r | `de` „pigliare il luogo“ → „pigliare lluogo“ (podle skenu) + poznámka Errata „il luogo“; generální kapitán → **vrchní vojevůdce {Capitano generale}**; zrušen {capi} |
| 059v | kapitán → vojevůdce; „vrchní velitel {capo generale}“ → **hlavní velitel**; „řadových velitů“ → **řádných**; zrušen {bandiera capitana} |
| 060r | „Et“ ×2 („Et in uno giorno“, „Et in modo assuefargli“); generální kapitán → vrchní vojevůdce; kapitán → vojevůdce; „podle zvuku [nástrojů]“ → **podle hudby {suono}**; zrušen {campi} |
| 060v | „Et con la uariatione“; suono/suoni sjednoceno na **hudba** (místo „zvuk“); generální kapitán → vrchní vojevůdce; kapitán → vojevůdce |
| 061r | „Et“ ×3 („Et di poi“, „Et perche io non intendo“, „Et perche io credo“); kapitán → vojevůdce ×3; zrušen {trombe} (glosář vede na „ohnivá trouba“); poznámka: „de de Capitani“ a „accellerare“ opraveny v Errata |

Souhrnně: 15× ozdobné „Et“ (C2 je četla jako „E“; prosté „E“ ponecháno na 053v, 054v, 057v, 058r, 061r – na skenu
obyčejná verzálka), 4 opravy přepisu podle skenu (amportanza, del chità, ch'lle, lluogo), 6 nových poznámek
k Errata, ~15 terminologických oprav (vojevůdce, vrchní vojevůdce, hlavní velitel, hudba, řádní velité, ležení),
10 zrušených nefunkčních nebo zavádějících odkazů, 2 stylistické úpravy. Členění bloků a mluvčí beze změny (v pořádku).

## Sporná místa k rozhodnutí
- **058r** „passare il termine di quelle dinanzi“ – na náhledu spíš „termina“ (poslední písmeno jako a). Ponecháno
  „termine“ (WS i smysl); v Errata není. Pokud tisk má „termina“, je to tisková chyba – stačí doplnit do `de` a poznámku.
- **056r** „ch'lle“ – na náhledu chybí e; Errata (124 r) „ch'ell[a?]“ má konec nečitelný. Navrhuji ponechat „ch'lle“
  a poznámku; potvrdit větším skenem.
- **056v** „tre schiere, antiguardo, battaglia & retroguardo“ → „tři voje – předvoj, hlavní voj a zadní voj“ (bez
  odkazů; „battaglia“ zde není šik, „schiera“ není sled). Pokud chce autor odkazy, je třeba hesla (viz návrhy).
- **059v** „bandiera capitana“ → „velitelský prapor“ (050r má „hlavní prapor {bandiera Capitana}“ – jiná dávka).
  Navrhuji sjednotit na „hlavní prapor“ nebo „velitelský prapor“ v celé knize.
- **060v** „i Cartaginesi … la citera“ – Gellius I,11 má Kréťany; ponechán text a poznámka (omyl předlohy).
- **061r, 060v** „trombe“ – glosář it.yaml má „ohnivá trouba ← tromba, trombe“ (ohňostroj, Biringuccio aj.);
  u Machiavelliho trubky – odkaz {trombe} jsem proto nedával.

## Stáhnout ve větším rozlišení
| strana | sken | co je nejisté |
|---|---|---|
| 058r | 123 | ř. 3 vpravo: „il termine“ × „il termina“ |
| 056r | 119 | ř. 6: „ch'lle“ × „ch'elle“ |

Akcenty a apostrofy jsou na náhledech místy nejisté (à/a, ò/o, è/e), čteno podle obvyklého úzu tisku.

## Návrhy do glosáře (knihy/machiavelli-1521/glosar.yaml)
| id | cs | it tvary | kategorie | pozn |
|---|---|---|---|---|
| trubka | trubka | tromba, trombe | signály / hudba | výjimka knihy proti it.yaml „ohnivá trouba ← tromba, trombe“; u Machiavelliho signální trubka vrchního vojevůdce a jízdy |
| sled | sled | schiera (prima / seconda / ultima schiera), ordine (primo / secondo / terzo ordine) | šiky | linie šiků za sebou (5–3–2 šiky); ZADANI_REVIZE to předepisuje, ale heslo chybí – {schiera} dnes vede na „šik“ |
| voj | předvoj / hlavní voj / zadní voj | antiguardo, battaglia, retroguardo | šiky | tři voje moderního vojska, jen pro pochod a ležení (056v) |
| tyl-coda | týl (vojska) | coda | šiky | přidat tvar „coda“ k heslu „týl (šiku)“ (054r, 058v, 074r, 075r) |
| bandiera-capitana | hlavní (velitelský) prapor | bandiera capitana, bandiera Capitana | signály | prapor vrchního vojevůdce, jeho vztyčení je povel k sestavení (050r, 059v) |
| barbacane | barbakán (opěrná zeď) | barbacane | opevnění | šikmá opěrná zeď u paty hradby; 057r obrazně o zadních řadách |
| zufoli | píšťala | zufolo, zufoli | hudba | spolu s „citera“ (kithara) a „corni“ (rohy) – hudba antických vojsk (060v) |
| campagna (kniha) | otevřené pole | campagna | terén | u Machiavelliho „in campagna“ = v poli, mimo opevnění; it.yaml „předpolí“ se nehodí (053v, 055r, 055v) |
| alloggiamento | – | – | – | v it.yaml je vedle „ležení“ i „tábor (ležení) ← alloggiamento“; pro tuto knihu „tábor“ vyřadit (ZADANI: ležení) |

## Osoby a místa pro rejstřík
Publius Ventidius Bassus (053r/v), Gaius Iulius Caesar (053v), Epameinóndás (053v), Thúkydidés (060v), Alyattés,
král Lýdů (060v), Alexandr Veliký (060v); Parthové, Galie („Francia“), Švýcaři, Makedonie, Lakedaimoňané,
Kartágiňané (u Gellia Kréťané), Lýdové, Římané.
