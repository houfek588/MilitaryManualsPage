# 3. revize – dávka K9C (Solms 1559, Devátá kniha, 9-021r … 9-030v, 9-erb-konec)

Pracováno jen s přepisem `de` v YAML (bez skenů, `de` beze změny). Sousední strana 9-020v jen čtena (dávka končí erbovním listem svazku).
`over_strany.py --prisne`: 21 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních odkazů.
Struktura bloků, `stav`, `overeno_clovekem` beze změny. Strana 9-erb-konec beze změny (ověřeno).

## Celodávkové úpravy (podle pokynů koordinátora)
- **Oslovení knížete v jednotném čísle** (shodně s K9A): příčestí a přívlastky u „vy“ převedeny na jednotné číslo
  („abyste byl často mezi nimi“, „Když jste celý proviant prohlédl“, „byste přesto byl obležen“, „že jste pánem města“,
  „nejste-li osobně přítomen“…) na stranách 021r–030v (cca 50 míst).
- **Rüstung = „výzbroj“** (nové heslo `vyzbroj`): 9-022r (2×, odkaz {rüstung}), 9-025r ({rüstung}), 9-025v ({Rüstung}, „výzbroj ke stavbě mostu“).
  Kvůli kolizi s „výzbrojí“ je *Zeug* na 9-022r „zbrojní materiál {Zeug}“. Tvary *gerüst / zugerüst* (příčestí) ponechány jako „připraven / vyzbrojen“.
- **Leutenant = zástupce knížete → „místodržitel“ bez odkazu**: 9-023v (*jr oder ewer Leutenant*), 9-030v už mělo. Poručík zůstává u zástupců
  velitelů částí loďstva (9-027v, 9-028r) a admirála (9-030v *seinen leuttenant*, doplněn odkaz).
- **Polwerck = „bašta“** (heslo `basta`): všechna „bolverk“ nahrazena (022r, 022v, 023r, 023v, 026r, 026v, 027r).

## Přehled změn po stranách
| strana | věcné opravy / plynulost | odkazy | poznámky |
|---|---|---|---|
| 9-021r | „první přiložit ruku“ → „jako první“ | + {Heer} | – |
| 9-021v | *Balbierer* „lazebníky“ → „ranhojiče“ (heslo `ranhojic`) | – | – |
| 9-022r | *Zeug* „materiál“ → „zbrojní materiál“; *rüstung* → „výzbroj“ (2×) | + {rüstung}, {Brücken} | pozn. 1 (kuše) zkrácena |
| 9-022v | *zu denen auff die Polwerck gehn* „dohlížet na ty“ → „chodit k těm na baštách“ | + {Porten} | – |
| 9-023r | – | {Wacht} přesunut na 1. výskyt (*wacht ansteht*) | – |
| 9-023v | *ewer Leutenant* → „místodržitel“ | − {Leutenant}, − {Parthei} (vede na `vyprava` = výprava, zde skupina stráže) | pozn. 1 (malomocní) zpřesněna, odstraněna nedoložená spekulace |
| 9-024r | – | − {kundtschafft} („zprávy“ ≠ heslo `zved`); + {außfallen}, {Flecken}, {Gräben}, {Porten} | – |
| 9-024v | *entlauffen* „zběhli“ → „odběhli“ (opozdilci, ne dezerce) | + {Flecken}, {Porten} | – |
| 9-025r | *rüstung* „vybavení“ → „výzbroj“ | + {gräben}, {rüstung} | – |
| 9-025v | vypuštěna nedoložená vsuvka „[Mají-li kryté výpady,]“ (není v `de` ani v citované franc. předloze) | + {Rüstung}, {Brücken}, {Porten}; {geschütz} přesunut na 1. výskyt, − dupl. {stück}, {Geschütz} | – |
| 9-026r | – | − {Ordnung} u *gůt Ordnung halten* (kázeň, ne šik) | – |
| 9-026v | *dasselbig stürmen* „na bolverk“ → „na srub“ (rozhodnutí 2. revize nebylo v textu provedeno) | – | – |
| 9-027r | – | – | pozn. 3 (*Patron*) zkrácena (neopakuje heslo) |
| 9-027v | závorka tisku uzavřena celou větou (dříve čárka uvnitř a „a tu bych…“ mimo závorku) | – | – |
| 9-028r | – | – | – |
| 9-028v | *dörffen … nit so nahe her zu rücken* „nesmějí“ → „neodváží se“ | – | – |
| 9-029r | – | – | – |
| 9-029v | – | – | – |
| 9-030r | „rozdělit“ → „od nich odloučit“ (jednotné číslo) | + {Trommeten} | pozn. 1 zkrácena (bez franc. citátu), „strana“ → „list“ |
| 9-030v | – | + {leuttenant} (admirálův poručík) | pozn. 3 (Mytiléna 1501) zpřesněna |

## Rozhodnutá stará sporná místa (revize2-kniha9-C)
- **4. 9-029r *reicher*** – poznámka cituje franc. předlohu *la mer Oceane est plus rude* → čtení *rauher* („drsnější“) potvrzeno; uzavřeno.
- **3. 9-026v *Blochhauß … daselbst hin*** – ponecháno „na tom místě“; zároveň opraveno *dasselbig stürmen* → „na srub“ (srub je nejbližší antecedent, jemu platí i *es wol mit leuten besetzen*).
- **2. 9-030v *ewer Leuttenant*** – „místodržitel“ (sjednoceno s K9A), bez odkazu.
- **6. 9-024v/9-025r kustos *spüren*** – ve `cs` se přes hranici čte souvisle; poznámku nepřidávám (věc tisku, ne textu).

## Sporná místa k rozhodnutí
1. **9-021v** *vnd anzeigen er hett die wort geredt* – CS „a vypovídat o tom, jak ta slova pronesl“ + pozn. 2. Smysl nejistý (možná „tvrdit, že ta slova [jen tak] řekl“). Bez francouzské předlohy nelze rozhodnout; ponecháno.
2. **9-029r / 9-029v** *Fendlin* jako signální praporek lodí – CS „praporec {Fendlin}“ (heslo `praporec` = útvar i prapor pěchoty). Zvážit „praporek“ bez odkazu.
3. **9-029v** *was jr für ein wacht haben wölt* – CS „jaké heslo stráže {wacht} chcete mít“; doslova „jakou stráž“. Ponecháno (pravděpodobně noční heslo).
4. **9-029v** *keins bei grosser straff hinder euch faren lassen* – doslova „žádnou… nenechat plout za vámi“, což odporuje následujícímu bloku (lodě plují za lampou). CS podle smyslu „nechat plout za sebou; pod velkým trestem nesmí žádná z nich plout jinak“. Ponecháno.
5. **9-erb-konec / 9-erb-solms** – *Mintzenberg* (681) × *Müntzenberg* (617): sjednocení ověří správce podle skenu 617 (mimo dávku).
6. **9-021r** *gemeinen man* – odkaz na heslo `obec` (samosprávné mužstvo); zde spíš „prostí vojáci“. Ponecháno.

## Podezřelá místa přepisu (de beze změny)
- 9-023v b4 *hab ich euch die Ordnung … [geschrieben]* – chybí sloveso (CS „[popsal]“).
- 9-024v *nachuolgents sie durch allweg von jnen abgezogen* – snad *durch abweg* („bočními cestami“, tak přeloženo).
- 9-025v *da sie die vnd dannoch kein Thor eröffnen* – porušená věta (pozn. 2).
- 9-027r *beschlossen* za *beschossen* (pozn. 1); 9-028r *verspert* (pozn. 1); 9-029r *wie derhalben* (pozn. 3).
- Ostatní tisková čtení (*volbnbringen, belergert, Fleiß, tag vnd anch, verretei, laslasen, weitzeichen, bei manchen, garben, scheim, Kencht, solllen, einigßweiß, gering hortig, hindersehen, Kriegßornung*) jsou vysvětlena v poznámkách.

## Chyby struktury
Žádné nenalezeny.

## Návrhy do glosáře
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| kuse (rozšíření) | kuše | Armbroster | zbrane | Tvar z 9-022r; nyní neodkazuje. |
| galera (rozšíření) | galéra | Gallee | zbrane | Jednotné číslo (*Königliche Gallee*, 9-027v). |
| komornik | nejvyšší komorník | Oberster Kämmerling | velitele | Dvorský úředník, chystá panovníkovy komory na lodi (9-027v). |
| velka-lod | velká loď | Nachen, groß Nachen, grossen Nachen | zbrane | Vysoká plachetní loď (franc. *nef*), ne člun. |
| prachar | prachař | Puluermacher | delostrelectvo | Výrobce prachu a zápalných směsí (9-026v). |
| pocta | pocta | Reuerentz | sluzba | Večerní a ranní pozdrav lodí admirálovi (9-029v, 9-030r). |
| brana (rozšíření) | brána | pforde, pforden | opevneni | Tvar z 9-023v. |
| bez_odkazu | – | Parthei | – | Zde „skupina stráže“; heslo `vyprava` jen pro *Parthey* = výprava. |
| kniha.yaml | – | Polwerck / Bollwerck | – | `poznamky_k_prekladu` stále uvádí „bolverk“; glosář má „bašta“ – sladit. |
