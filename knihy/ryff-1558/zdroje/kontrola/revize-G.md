# Ryff 1558 – revize dávky G (o-024r … o-034v, skeny 355–376)

Všech 22 stran má nyní `stav: zkontrolovano`, `overeno_clovekem` zůstává `false`.
`over_strany.py … --prisne`: 0 chyb, 0 varování. `over_glosar_odkazy.py`: na stranách dávky 0 nefunkčních odkazů.
Úplnost `de` jsem strojově porovnal s OCR BSB (shoda slov 0,80–0,91, rozdíly jsou jen šum OCR). Skeny 357, 362 a 376 jsem ověřil ručně: wagrecht, čísla bašt a kavalírů, protiminu „3 ¼“, „iij schuch“ a kustodu „zu bringen“.

## Změny podle stran
| Strana | Změna |
|---|---|
| o-024r | V nadpisu „bašty {Pasteyen} čili bastiony“ změněno na **„bašty {Pasteyen}, bolverky {Bollwerck}“** (výčet, stejně jako na o-001r). „Všechny obrany“ změněno na „všechna obranná místa“. Do pozn. 1 doplněna věta o rozlišení bašta/bolverk. Odstraněny opakované `{…}`. |
| o-024v | Bollwerck se nyní překládá jako bašta, ve dvojici s Pasteyen jako bolverk (ne „bastion“). „Hradby a obrany“ změněno na „hradby a obranná místa“. Pozn. 2 je přepsaná: Ryffovy „zwo grosser schütten / oder Cauallieren“ vznikly patrně tak, že Tartagliovu dvojici synonym „una forma piatta, ouer caualliero“ přečetl jako dvě stavby. Odstraněny opakované `{schrit}`, `{Ringmauren}` a `{Gräben}`. |
| o-025r | **wagrecht: „kolmo“ opraveno na „vodorovně“** (3×), stejně tak úvod „‚Vodorovně‘ však rozuměj…“. Pozn. 3 a 4 jsou přepsané: jde o vodorovnou ránu v pravém úhlu k líci zdi, Tartagliovo „perpendicolarmente“, Bleywag je krokvice s olovnicí. Druhá manýra je nově podaná plynulejší větou („spočívá … v tom, že“). „Usadit (se)“ nahrazeno výrazem „položit (se) ležením“. Bastiony změněny na bolverky, Wehr přeloženo jako obranné místo. |
| o-025v | „Obranná postavení“ sjednocena na **„obranná místa“**. Streichwehren se nyní překládají jako „boční obranná místa“ (podle ZADANI_REVIZE). Bastiony změněny na bašty. Odstraněny opakované `{…}`. |
| o-026r | Wehren se nyní překládají jako obranná místa (5×). Věta o sestřelení obran a lidu je zpřesněná. „Na bastionu čili baště“ změněno na „na bolverku čili baště“. Odstraněna závorka `{hauffen}` (glosář ji vede na šik, tady jde o houf útočníků). |
| o-026v, o-027r | Ve výčtech bastiony změněny na bolverky, obrany na obranná místa. To platí i pro popis dřevořezu 361. |
| o-027v | Bastiony změněny na bolverky (ve dvojicích s Pasteyen), samostatný Bollwerck je bašta. Contramina „skryté boční obranné stavby“ změněna na „skrytá boční obranná místa“. **Opravena pozn. 6:** u Tartaglii převor uvádí poměr 3 : 2 (sakr proti těžkému dělu), Ryff ho mění na 3 : 1. |
| o-028r | „Aby tuto radu nepohrdli“ opraveno na „aby touto radou nepohrdli“. |
| o-028v | Kriegßuolck se překládá jako „válečný lid“ (dříve „vojsko“). Odstraněna opakovaná `{Flecken}`. |
| o-030r, o-031r, o-031v, o-032v, o-033r, o-033v | Wehren změněny na obranná místa, „vojsko“ na „válečný lid“. Odstraněny závorky `{Hauffen}` a opakované `{Ringmauren}`. |
| o-034r | Odstraněny závorky `{hauffen}` (vedle stojí Ordnung) a opakované `{besatzung}`, `{Kriegßuolck}`, `{Schlacht ordnung}` a `{Kriegßleuthen}`. „Obrany … osazeny“ změněno na „obranná místa … osazena“, „do obran, na místa“ na „do obranných míst, na prostranství“. |
| o-034v | **„ordnung Landts / Volcks“ se nyní překládá jako „šik co do plochy, a ne co do mužstva“** (Tartagliovy české termíny). Pozn. 3 je přepsaná. „V dokonalém čtverci jak co do šiku, tak co do plochy“ změněno na „dokonale čtvercový co do šiku i co do místa“ a do pozn. 1 doplněna paralela „si di gente, come di terreno“. Popis 376b nově uvádí „co do mužstva“. Konec věty je upravený na „Proto musím, abych tento houf do čtvercového šiku“, aby gramaticky navazoval na o-035r („uvedl, stavět po 187…“). Odstraněny závorky `{Knechten}`, `{hauffen}`, `{hauff}` a opakovaná `{Radix quadrata}`. |
| o-029r, o-029v, o-030v, o-032r | Beze změn textu, jen `stav`. |

## Rozhodnutá sporná místa (ze zprávy preklad-G)
1. **wagrecht (o-025r)**: podle ZADANI_REVIZE se překládá „vodorovně“. Ryff tím míní ránu vedenou v rovině, která zasáhne líc zdi v pravém úhlu (sám ji přirovnává ke kolmici na přímku). Tartaglia má „perpendicolarmente“, to je vysvětleno v poznámce.
2. **ordnung Landts / nicht ordnung Volcks (o-034v)**: podmětem Ryffovy věty je „solcher raum“, tedy prostor, který šik zabírá. Ten se nazývá „šikem co do plochy“, ne „co do mužstva“. **Formulace podle mě není převrácená**, jen zkratkovitá: Tartaglia říká totéž přímo („non sara quadrata di terreno“). Přebírám tamní termíny co do plochy / co do mužstva. Doslovné „země / lidu“ je v poznámce.
3. **„inn perfecter vierung einer ordnung / oder eins platzes“** se nyní překládá jako „co do šiku i co do místa“ (Tartaglia „si di gente, come di terreno“).
4. **hauffen**: vedle Ordnung se překládá jako houf, bez `{…}`. Závorky jsem odstranil i jinde (o-026r, o-030r), protože heslo glosáře vede na „šik“ a v kontextu by mátlo.
5. **zwo schütten (o-024v)**: patrně jde o nedorozumění Ryffa nad dvojicí synonym „forma piatta, ouer caualliero“. Text zůstává podle tisku a vysvětlení je v poznámce.

## Dál sporné (k rozhodnutí člověkem)
- **wagrecht**: pokud by se rozhodlo pro „kolmo“, je to doložitelné. Dobové *wagrecht* (od *Bleiwage*) mohlo znamenat i „lotrecht“ a Ryffův vlastní výklad „wie ein perpendicular“ ukazuje na kolmost k líci zdi. Teď platí „vodorovně“ s poznámkou.
- **Streichwehr**: ZADANI_REVIZE ho vede jako „boční obranné místo“, glosář jako „boční obranná stavba“. V dávce jsem použil ZADANI. Navrhuji sjednotit heslo glosáře (cs: boční obranné místo), nebo naopak upravit ZADANI.
- **Coritore / „die Schwellen“ (o-027v)**: v textu zůstává „ochoz, to jest ‚práh‘“. Tartaglia má „corritore“ (ochoz). Ryffova glosa je nejasná.
- **„die einziehung deß vntersten platzes“ (o-027v)**: v textu je „zatažení“, Tartaglia má „retirata“ (tamní překlad „hloubka“). Lze zvážit „zatažení (hloubka)“.
- **o-029r „in America“** (Livius míní Asii), **o-032r stadium „225 schridt“** (správně 125) a **o-032v etruské věky 122/120** (Censorinus 123/119): tisk ponechán, vysvětleno v poznámkách.

## Návrhy do glosáře
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| bocni-obranna-stavba (úprava) | boční obranné místo | Streichwehr, streichwehren, zwerch were | opevnění | sjednotit s ZADANI_REVIZE |
| obranne-misto | obranné místo | Wehr, Wehren (v opevnění) | opevnění | glosář dnes mapuje Wehr na zbraň; v opevňovacím textu jde o obranné místo |
| bolverk | bolverk | Bollwerck (jen ve výčtu vedle Pastey) | opevnění | nebo pozn. u hesla bašta; dnes řešeno poznámkami na o-001r a o-024r |
| houf | houf | Hauffen, hauff | vojsko | výjimka knihy: vedle Ordnung = houf; dnes vede `{hauffen}` na šik |
| sik-co-do-mustva / co-do-plochy | šik čtvercový co do mužstva / co do plochy | ordnung Volcks / ordnung Landts | šiky | shodně s Tartagliem (quadra di gente / di terreno) |
| operny-pilir | opěrný pilíř | Contraforten, Contrafort | opevnění | Tartaglia contraforti |
| ochoz | ochoz | Coritore | opevnění | Tartaglia corritore; Ryffova glosa „Schwellen“ |
| zemska-obrana | zemská obrana | Landwehr, Landtwehre | opevnění | o-030r |
| strazni-vez | strážní věž | wart Thurn | opevnění | dnes vede na věž |
| model | model (stavby) | Model, modell | stavba | glosář má jen licí formu |

Osoby a místa pro rejstřík beze změny oproti preklad-G.md.

## Paralely s Tartagliem (ověřeno proti knihy/tartaglia-1554)
Odkazy v poznámkách sedí: VI, dotaz 1 = 64 r, 2 = 64 v – 65 r (Turín, 360 kroků), 3 = 65 r – v (1. podmínka), 4 = 66 r, 5 = 66 r – v, 6 = 66 v, 7 = 67 r – v (2 až 4 děla, 25–30 mužů na 150 kroků), 8 = 67 v – 69 r (rozměry na 68 r – v, malá děla na 69 r). IV, 1 = 43 r – v (100, 200, 35 000, 3 × 7 stop, 70 × 30). Opraven jen poměr výstřelů na o-027v.
