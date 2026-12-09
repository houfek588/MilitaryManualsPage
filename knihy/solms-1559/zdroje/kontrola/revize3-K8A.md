# 3. revize – Solms 1559, dávka K8A (celá Osmá kniha)

Strany: 8-erb-solms, 8-titul, 8-001r až 8-014v (30 stran). Sousední strany 7-018r a 9-erb-solms jsem jen četl.
Pracoval jsem jen s `de` v YAML a `de` jsem neměnil. Struktura bloků zůstala beze změny, `stav: zkontrolovano`, `overeno_clovekem: false`.

Výsledky kontrol:
- `over_strany.py … --prisne`: 30 stran, 0 chyb, 1 varování. Varování na 8-003r (*fein reyn*) je planý poplach.
- `over_glosar_odkazy.py`: 0 nefunkčních odkazů.

Všechna čísla jsem přepočítal a souhlasí s poznámkami 2. revize:
- chléb: 8-004r–8-005r,
- maso: 8-006r–8-007v (váhy vůl 300, kráva 150, tele 36, skopec 30, ovce 20 liber),
- oves: 8-008r–8-008v (korec = 12 měřic po 12 librách),
- koule: 8-013v (8 = 4 + 2 × 2 palce).

Nenašel jsem žádnou novou početní chybu.

## Přehled změn po stranách

### Věcné opravy
- **8-002v**: *werden sie vnwillig* bylo přeloženo „stanou se nevolnými“. V češtině to znamená nevolnictví nebo nevolnost, proto nově „stanou se nespokojenými“.
- **8-003v**: *Holtz zum bawen vnnd Darressen* bylo „dříví na stavby a na sušárny“, nově „dříví na stavby a na zátarasy“.
  - Paralelní místo na 8-010r má *grobem bawe Holtz / zur not damit zu darressen vnd zu bawen*. Shodně čtou i *Dareß* na 8-012r a *verdarressen* na 4-023r.
  - Poznámku 1 jsem přepsal a doplnil odkaz na 8-010r.
- **8-012r**: *Artoloreimeister* bylo „mistr dělostřelectva“, nově „zbrojmistr“ podle glosáře a podle 1. knihy (1-023v, 1-024r, 1-037v…). Poznámku 3 jsem upravil.
- **8-012r, 8-014v**: *Letzen* bylo „stanoviště“, nově „obranné úseky“ podle hesla `letze`. Glosář vyhrazuje „stanoviště“ pro *Posten*.
- **8-011v (popis), 8-012v**: *Wolnsack* bylo „vlněný pytel“, nově „pytel s vlnou“ podle hesla `pytel-s-vlnou`.
- **8-011r**: *mit den wachten oder Zügen* = stráže neboli směny. Odkaz `{Zügen}` vedl na heslo tažení, proto jsem ho zrušil a přidal novou poznámku 2 (*Zug* = střídání stráží).
- **8-013v**:
  - „nařížnou“ → „naříznou“,
  - *ein zwerg finger* bylo „na prst napříč“, nově „na šířku prstu“.

### Plynulost (souhrnně)
Jen drobné úpravy, ostatní text 2. revize je dobrý:
- **8-001r**: odstraněno dvojí „rozličnými měřítky“ (nově „s rozličnými mírami“).
- **8-002r**: „těžké a starostné posádky“ → „obtížné a nebezpečné posádky“.
- **8-003r**: odstraněno zdvojené „Proto“.
- **8-012v**: „Udělej to takto: naplň…“.

### Odkazy `{}`
**Odebrané odkazy na špatné heslo (homonyma):**
- *Wehr/Wehren/wehrn* (obranné místo) vedly na `zbran`: 8-001r, 8-001v, 8-002r, 8-009v.
- *Ständt* (postavení) vedlo na `stav`: 8-001v.
- *Rüstung* (vybavení obranného místa) vedlo na `zbroj`: 8-001v.
- *hauffen* (houf, dav) vedlo na `sik`: 8-005v, 8-010v, 8-014r.
- *viertheil* (část posádky) vedlo na `ctvrt`, což je v glosáři obilná míra: 8-005v.
- *Artickel* (článek řádu) vedl na `artikulni-list`: 8-010v.
- *Zügen* (směny stráží) vedlo na `tazeni`: 8-011r.
- *Rör/Rörn* (železná zápalná trubka) vedly na `hlaven`: 8-012v, 8-013r, 8-013v.
- *Zeug* (zápalná slož) vedl na `zeug` (výzbroj a dělostřelectvo): 8-013v.
- *Eimer* (kožené hasičské vědro) vedl na `vedro`, které je v glosáři mírou na víno: 8-014r.

**Odebrané duplicity (totéž heslo podruhé na téže stránce):**
- 8-001r: *Kriegßuolck*, *Prouiant*
- 8-004v: *Regel De Tri*
- 8-006r: *Pfundt*, *centner*
- 8-009r: *Kriegßman*, *Kriegßleut*
- 8-009v: *Kriegßleut*
- 8-010v: *Garköch*
- 8-011r: *wachten*
- 8-012r, 8-013r, 8-013v: *Storm*

**Doplněné odkazy (první výskyt na stránce):**
- *Flecken* (městečko): 8-titul, 8-001r, 8-008v
- *Koln* (dřevěné uhlí): 8-003v
- *Prouiant*: 8-011r
- *gräben* / *Gräben*: 8-012r, 8-013r
- *Daumen* (palec): 8-012v
- *Ton* (soudek): 8-013r
- *Finger* (prst): 8-013v
- *Kugeln*: 8-014r

### Poznámky
- **8-003v pozn. 1**: přepsána (zátarasy).
- **8-007r pozn. 1**: zpřesněna. Levý sloupec dává 350 centů až po opravě v pozn. 2, nikoli „oba sloupce“.
- **8-008r pozn. 4**: opravena větná stavba.
- **8-011r pozn. 2**: nová.
- **8-012r**:
  - pozn. 2 zkrácena, protože opakovala heslo `krizovy-jezek`,
  - pozn. 3 upravena (zbrojmistr).

## Rozhodnutá stará sporná místa
1. **8-003v *Darressen*** (preklad-8-A, č. 4) = zátarasy, ne sušárny. Viz výše.
2. **8-001v/8-002r/8-009v *Wehr(en)*** (preklad-8-A, č. 6) = obranné místo. Odkaz na `zbran` jsem zrušil a navrhuji heslo (viz níže).
3. **8-001v *Rüstung*** (8-A, č. 8; revize2 8-A, č. 6): text „výzbroj“ ponechán, odkaz na `zbroj` zrušen jako homonymum.
4. **8-005v *gantzen hauffen*** (8-A, č. 7): „celé houfy“ bez odkazu na `sik`.
5. **8-006r/8-B spojka v tabulkách** (revize2 8-B, č. 4): už sjednoceno, *Oder mag nemen.* stojí v prostředním řádku a cs zní „nebo lze vzít:“. Vyřešeno.
6. **Creutzhaspel** (8-B, č. 2): glosář už má heslo `krizovy-jezek` (vč. *creutz Hespel*). Vyřešeno, poznámku na 8-012r jsem zkrátil.
7. **gifft** (8-009r, revize2 8-B, č. 6): ponecháno „dary“ s poznámkou, protože jde o přísežnou formuli.
8. **Artoloreimeister** (preklad-8-B, návrh `mistr-delostrelectva`): rozhodnuto podle glosáře „zbrojmistr“. Samostatné heslo nenavrhuji.

## Sporná místa k rozhodnutí (přenesená)
1. **8-005v** *daß einer vnder fünffhundert Man nicht so füglich als vnder einem tausent oder sechs verschlagen kan*
   - CS: „mezi pěti sty muži se nikdo nemůže tak snadno ztratit [a podvádět]“ (pozn. 3).
   - Alternativa: „nelze tak snadno nic zpronevěřit“.
   - Ponechávám beze změny.
2. **8-005v** *mit zwei hunderten*: snad tisková chyba za *fünff hunderten*. Řeší ji poznámka 4, ponecháno.
3. **8-001v** *oder auff 100. gerechnet*: výklad v poznámce 1 ponechán.
4. **8-004r**: rozpočet chleba je v tisku řada krátkých odstavců, v edici je to `tabulka`. Strukturu jsem neměnil, rozhodne autor.
5. **8-010v, 8-011r** *Garkoch* = „polní kuchař“ (glosář). V posádce města by lépe sedělo „výdejní kuchař“. Ponecháno.
6. **8-009v, 8-010v** *Regiment* = „řízení, řád“ (bez odkazu). Chybí heslo, viz návrhy.
7. ***Letzen* – sjednocení napříč knihou**: 3-030r (jiná dávka) má stále „stanoviště {Letzen}“. Doporučuji sjednotit na „obranný úsek“.

## Podezřelá místa přepisu (`de` neměněno)
Všechna místa už mají poznámku a 2. revize je ve skenu ověřila jako tisk:

| strana | tisk | čtení |
|---|---|---|
| 8-003r | *Feysch* (2×) | *Fleysch* |
| 8-003r | *witter* | *wider* |
| 8-005r | *vberschlagdn* | *vberschlagen* |
| 8-005r | *angrzeigt* | *angezeigt* |
| 8-005r | *in. 84.* | snad 48 |
| 8-005v | *bekmopt* | *bekompt* |
| 8-008r | *gennt* | *genennt* |
| 8-009r | *befastung* | *befestung* (bez poznámky; smysl jasný) |
| 8-009v | *Beschatzung* | *Besatzung* |
| 8-011r | *gůng* | *gnůg* |
| 8-013r | *Trachteten* | *Racketen* |
| 8-013v | *mit zweien Rören* | patrně *Oren* (ucha) |

- Tvary *Küe* × *Kůe* (8-006r × 8-006v ad.) se střídají podle tisku.

## Chyby struktury
Žádné nové jsem nenašel. Přechody přes hranice stran sedí (8-001r/v, 8-002r/v, 8-004r/v/8-005r, 8-009r/v, 8-009v/8-010r, 8-010r/v, 8-011r/8-012r, 8-012r/v, 8-012v/8-013r, 8-013r/v, 8-013v/8-014r, 8-014r/v).

## Návrhy do glosáře
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| obranne-misto | obranné místo | Wehr, Wehren, wehrn, wehr (ve smyslu stanoviště obrany) | opevneni | úsek pevnosti, na který se rozpisuje posádka a děla (8-001r–8-002r, 8-009v); dnes tvary padají do `zbran` |
| zbran (úprava) | zbraň | vyjmout holé *Wehr/Wehren* nebo je dát do `bez_odkazu` | zbrane | kolize s obranným místem (8. kniha) |
| zataras | zátaras; zatarasit | Dareß, Darreß, Darressen, darressen, verdarressen | opevneni | narychlo budovaná zábrana v průlomu (dřevo, hlína, ježky); 8-003v, 8-010r, 8-012r, 4-023r, 5-005r |
| rizeni | řízení, řád | Regiment (ve smyslu správa) | sluzba | odlišit od `pluk`; 8-006r, 8-009v, 8-010v |
| ctvrt (úprava) | čtvrť | *viertheil* jako část posádky (8-005v) dát mimo heslo obilné míry, případně do `bez_odkazu` | jednotky | |
| vedro (úprava) | vědro | *Eimer* jako nádoba (8-014r) × míra na víno | miry | zvážit rozlišení nebo poznámku v hesle |
| hlaven (úprava) | hlaveň | *Rör/Rörn* jako zápalná trubka (8-012v–8-013v) | delostrelectvo | homonymum; zvážit heslo „zápalná trubka“ |
| prachovy-mlyn | prachový mlýn | Puluermöln | delostrelectvo | 8-010r |
| zentourovy-mlyn | žentourový mlýn | Roßmöln, Roßmöllen, Roß Möllen | zold | 8-010r, 8-011r |
| polni-kuchar (doplnit) | polní kuchař | Garköch, Garköchen | zold | plurálové tvary už fungují přes koncovky; jen pro úplnost |
| trhaci-soudek | trhací soudek | Sprengton, Sprengfaß, Kalcktonnen | delostrelectvo | 8-012r–8-013v |
| slepy-prikop | slepý příkop | blinde Gräben, blinden gräben, verborgen Gräben | opevneni | 8-012r, 8-013r |
| pricna-zed | příčná zeď | Zwergmauren, Zwergmaurn | opevneni | 8-012r |

Rejstřík: sv. Jan Evangelista (8-009r, *S. Johannes*). Pozor, glosářové heslo `jan-krtitel` má tvar *Johannes* a na tomto místě by vedlo na Jana Křtitele (odkaz zde není).
