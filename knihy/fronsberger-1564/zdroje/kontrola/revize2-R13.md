# Revize 2 – dávka R13 (116r–122v)

Zkontrolováno 14 stran (116r 116v 117r 117v 118r 118v 119r 119v 120r 120v 121r 121v 122r 122v) proti skenům
bsb00045899 č. 239–252 a tiráž na skenu 253. Každá strana čtena v 4–6 pásech, sporná slova užším výřezem.
Kontext 115v jen čten. Všechny strany: `stav: zkontrolovano`, `overeno_clovekem: false`.

- `over_strany.py --prisne`: 14 stran, **1 chyba** – 122v: `drevorez-253.jpg` neexistuje (nově doplněný blok
  s tiskařskou ozdobou pod tiráží; soubor podle § 1 pravidel nevytvářím, výřez ze skenu 253 doplní správce –
  stejně jako R06 u `drevorez-120.jpg`).
- `over_glosar_odkazy.py`: v dávce 0 nefunkčních odkazů (v knize zbývá jen `{Liberey}` na 113v a
  `{Oberster Trůcksäß}` na 110r, obojí mimo dávku).
- Konce řádků ponechány CRLF jako v ostatních souborech.

## Přehled změn podle stran

### Opravy přepisu `de` (podle skenu)
| Strana | Opravy |
|---|---|
| 116r, 116v, 119v, 120r, 121r, 122v | bez změn (ověřeno) |
| 117r | *gelüffert → geliffert* (tisk) |
| 117v | ***dünckt → bedünckt*** (tisk *be-\|dünckt*, OCR ztratilo „be“ na konci řádku); ***vnplötzlich → vrplötzlich*** (ꝛ = r, tj. *urplötzlich*); *Jtem → Item* (2×, sjednoceno s knihou) |
| 118r | *Bühlen → Bihlen* (tisk) |
| 118v | *neim er → nemm er* (tisk *neñ*) |
| 120r | odstraněno chybné `pokracovani: true` u 1. bloku – odstavec začíná iniciálou *ER* pod nadpisem „Schlachtordnung.“ z 119v (nejde o pokračování odstavce) |
| 120v | *zufallen/vnd → zufallen vnd* (v tisku bez virgule); *auffůren → aufführen* |
| 121v | *Hůren vnnd Buben → Huren vnnd Buben* (tisk) |
| 122r | *endlich → endtlich* (tisk) |

### Věcné opravy překladu a stylistika
| Strana | Změny `cs` |
|---|---|
| 116r | nadpis *Mär* „Zprávy“ → **„Zvěsti“** (pověsti, smyšlené řeči); *Heerwägen* = válečné vozy; doplněk „[něco] v podobě šance“ → „[ohradu]“; odkazy přesunuty do nadpisů (Läger, Schantzen, Meutterey) |
| 116v | *etliche mär wahr zumachen* = „některé zvěsti učinil pravdivými“; *in knechts gestalt* = v podobě pacholků (ne čeledínů); *redlichen Grauen* = spolehlivého hraběte; *Knechten* (staří a vyholené hlavy) = pacholci, ne „sluhové“ |
| 117r | nadpis „Aby ti nejlepší [z nepřátel] upadli v podezření ze zrady“; odkaz *Heerzugs* v nadpisu |
| 117v | *Landsässen* = **poddaní** (ne „zemané“ – *Landsasse* je usedlík/poddaný země); *Byzantinci*; zrušena pozn. *Kistenfegen* (kryje heslo glosáře „vymetání truhel“) |
| 118r | *vorzug* = náskok – **zrušen odkaz na heslo „předvoj“** (zde jde o náskok, ne o útvar); *nachzug* = „při svém postupu za ním“ (ne „se zadním vojem“); ***seinen ringen zeug* = lehká jízda** (glosář; dříve „lehký lid“), *zeug* (odkaz vedl na „výzbroj a dělostřelectvo“) odstraněn; subjekt *empfacht er jhn* = „[kníže s těžkým lidem]“; *lauff jhn … ab* = předběhne (ne „převálcuje“); věta o zrádci a znamení přeložena přesněji; zrušena pozn. *Kreiden* (kryje glosář); nadpis „Jak prorazit zátaras“ (j. č., *Auffsatz*) |
| 118v | *Landvolck* = zemský lid (glosář); *die von stund anzuhencken* = „ihned spojit“ (ne „zavěsit“); *doch jeden sunst bereyt sein* se týká lidí, ne stánků; nové pozn. *Müller* (= mezci) a k nadpisu *Kundtschafft*; pozn. *Flůt* doplněna odkazem na *Flutten* (118r); nová pozn. *enden wegschlegen* |
| 119r | ***vmb schlaffen vnd wachen* = „aby střídavě spali a bděli“** (harcovníci se střídají; dříve „aby nepřátelé přišli o spánek“ – posun smyslu, který neodpovídal navazujícímu „ty, kteří nebděli, postavit vpředu“); *Troßbuben* = trénní pacholci; *jungen* = pacholata; *Kistenfäger* = vymetači truhel; *hůren vnnd buben* = nevěstky a pacholci (sjednoceno s R06); nová pozn. *Herr* = *Heer* |
| 119v | *mördlich geschrey* = zděšený křik (ne kalk „vražedný“); *Troßbuben* = trénní pacholci; zrušena pozn. *Kürisser* (kryje heslo „kyrysník“) |
| 120r | 4. bod: ponechán výklad „udeřit na nejslabší [místo], obvykle levé křídlo“ (viz rozhodnutá sporná místa) s novou poznámkou; zrušeny pozn. *verlorner Haufe* a *Hagelgeschütz* (kryjí hesla „ztracený houf“, „kartáč“); odstraněny duplicitní odkazy |
| 120v | *Kisten fäge* = „nevymetal truhly“ + pozn. (místo obecného „nedrancoval“); *erdichte mären* = zvěsti; pozn. *zwerchspiess* zkrácena, odstraněno nepodložené „obvykle dvojžoldnéřů“ |
| 121r | *seiner trew ermanen* = „věrnost [jemu]“; *handbüchsen* = ručnice (ne „ruční pušky“); *Hůren vnd Buben* = nevěstky a pacholci; odkaz l. CXIXv převeden na `[[119v|fol. 119v]]` |
| 121v | *Hůren vnnd Buben* = nevěstky a pacholci |
| 122r | *die Knecht Rantzieren lassen* = „nechat knechty, aby za ně vybrali výkupné“; duplicitní `{hellen hauffen}` odstraněn |
| 122v | **popis vinětky** upřesněn podle skenu (pletenec se čtyřmi smyčkami do tvaru ležaté osmičky, konce s háčky); **doplněn blok `obrazek` `drevorez-253.jpg`** – drobná tiskařská ozdoba (lilie s úponky a trojlístky) pod tiráží; z tiráže odstraněny `{}` u vlastních jmen (osoby a místa se hledají přes `hledat` hesel); pozn. o tiráži opravena: tiráž je na **líci** posledního nečíslovaného listu, **sken 253** (dříve chybně „sken 247, rub“ – staré číslování) |

### Doplněné odkazy `{}`
Na všech stranách doplněny první výskyty termínů glosáře: ležení, šance, vzpoura, válečný vůz, válečný lid, zvěd,
stráž, rytíř, knecht, tažení, kořist, šarvátka, útok, polní znamení, lehká jízda (*ringen zeug, ringe Pferd*),
zemský lid, vojsko, píce, trén (*Troßbuben*), šikovatel trénu, přísaha, polní děla, ručnice, jízda (*Reutter*),
rytířstvo, zbraň, zbroj, pěchota. Odstraněny odkazy na homonyma: *vorzug* → předvoj (118r), *zeug* → výzbroj a
dělostřelectvo (118r), druhé `{Geschütz}` (118r), `{Libereyen}` (118r, heslo neexistuje), duplicitní odkazy na totéž
heslo na stránce. Záměrně **neodkazuji** *Mär/mär* (glosář → „hlasování“), *Kundtschafft* (→ „svědectví“),
*Herrschafften* (= panství, glosář → „vrchnost“).

## Rozhodnutá stará sporná místa
1. **118r *mit führen*** – ponecháno „s ohni“; poznámka přepsána: buď tisková chyba za *fewren*, nebo alemanský tvar
   *Für* = oheň (Fronsperger je z Ulmu); čtení *Fuhren* (vozy) smysl nedává, protože trén v noci odtáhne.
2. **118v *Wachten vom Blasen vnnd Trommen*** – ponecháno „nechá stráže [ohlašovat se] troubením a bubnováním“
   s poznámkou (smysl lsti jednoznačný).
3. **118v nadpis *Kundtschafft*** – přeloženo věrně „Zpravodajství“, doplněna poznámka o chybě sazby s odkazem na 117v.
4. **119r *sein Herr*** – DE podle tisku, CS „vojsko“, doplněna poznámka (*Heer*).
5. **118v *enden wegschlegen*** – CS „úzkých cestách“, doplněna poznámka (*engen wegen*).
6. **117v *Vnachtsam Thaten*** – ponecháno „Činy nehodné pozornosti“; *vnachtsam* = nehodný pozornosti/úcty (srov.
   *die achtsameste Bürger* = nejváženější měšťané, 115v), obsah odstavce (malá chvála, velké náklady) to potvrzuje.
7. **120r *die schwechste … lincken seitten*** – rozhodnuto pro čtení „udeřit na nejslabší [místo], obvykle levé
   křídlo nepřítele“: participia *gestellt* jsou absolutní, *die schwechste* je předmět k *treffen mögen*
   (při čtení jako podmět by *gestellt* zůstalo bez slovesa); věcně odpovídá Vegetiovi (III,20). Alternativa
   uvedena v poznámce.
8. **122v vinětka a tiráž** – vinětka má soubor `drevorez-252.jpg` (existuje); tiráž ověřena na skenu 253
   (přepis sedí, *Getruckt zů Franckfurt am Meyn …*), ozdoba pod tiráží doplněna jako `drevorez-253.jpg`.

## Sporná místa (k rozhodnutí)
1. **118v *die verlaßne Flůt vnuersehenlich einzunemen*** (přeneseno) – tisk zřetelně *Flůt*. Přeloženo
   „opuštěný přechod“ + pozn. (snad *Klůft* = soutěska, nebo *Flut* = vodní tok, srov. *Flutten* na 118r).
   Návrh: ponechat, případně „opuštěný [vodní] přechod“.
2. **122v `drevorez-253.jpg`** – nutno vytvořit výřez ze skenu 253 (ozdoba asi v 41–44 % výšky, střed stránky);
   do té doby hlásí `over_strany.py` 1 chybu. Pokud správce drobné tiskařské ozdoby do edice nechce, blok smazat.
3. **119v *gewichtlich gefaßt*** (polní dělostřelectvo) – přeloženo „nabité správnou vahou [prachu]“; možné je
   i „pevně (s náležitou vahou) osazené na lafetách“ (*fassen* = lafetovat). Návrh: ponechat, rozhodne odborník.
4. **119v *wo jhr hauff am schwechsten ist, gemeyniglich bereyt zurück durchbrechen*** – *jhr* může být „jejich
   [lehké jízdy / vlastních knechtů]“ i „nepřátel“; přeloženo neutrálně „tam, kde je jejich houf nejslabší, být
   připraveni prorazit [jím] zezadu“.
5. **117r *vnd die noch zu hauß seind*** – nejasné, zda jde o „ty [jeho lidi], kdo jsou ještě doma“ (vyšlou se
   s lehkou jízdou), nebo o panství pánů, kteří jsou ještě doma. Ponecháno první čtení.

## Nejistá čtení
- 118v *Müller* – tisk zřetelně *Müller*; podle souvislosti zvíře (mezci, *Mäuler/Mul*), dána poznámka.
- 122v tiráž *Hüter* – nad *u* drobné znaménko (ü/ů), ponecháno *Hüter* podle hesla glosáře.
- 116r *zuvmbschantzen* – tisk *zuvm̃schantzen*, rozepsáno *vmb* (jak dosud).

## Hranice dávky
- 115v → 116r: 115v končí celým odstavcem, 116r začíná nadpisem – v pořádku.
- Uvnitř dávky ověřeny kustody: *machen* (116r/v), *Daß* (nadpis 117r), *Die* (117v), *Schar-|mützeln* (117v/118r),
  *Von* (118v), *fürsatz* (119r), *fen/* = *angrif-|fen* (119r/119v), *Er soll* (119v/120r), *in geheym/* (120r/v),
  *dann* (121r), *vergraben/* (121v), *Gefangne.* (nadpis 122r), *ernstlichen* (122v). 122v je poslední strana textu.

## Návrhy do glosáře
| id | cs | de (tvary) | kategorie | pozn |
|---|---|---|---|---|
| liberej | odznak (liberej) | Liberey, Libereyen | sluzba | Barva či odznak oddílu, rozpoznávací znamení spolu s polním znamením a heslem (113v, 118r). Odstraní nefunkční `{Liberey}` na 113v. |
| vykupne | výkupné | rantzion, Rantzieren, rantziere | pravo | Výkupné za zajatce; *rantzieren* = vybrat/vyjednat výkupné (120v, 122r). |
| zveda (homonymum) | – | *Mär, mär* | – | U hesla „hlasování“ (*mär*) zvážit `bez_odkazu` nebo poznámku: u Fronspergera 116r–120v *Mär* = zvěst, pověst. |
| doplnit tvary | nevěstky a pacholci | + *Huren vnnd Buben, hůren vnnd buben, Hůren vnd Buben* | | výskyty 119r, 121r, 121v |
| doplnit tvary | vymetání truhel | + *Kisten fäge* | | 120v |
| doplnit tvary | stan | + *Zeltlin, zeltlin* | | 116r, 118v |
| doplnit tvary | válečný vůz | + *Heerwägen* (resolvuje se už normalizací – jen pro úplnost) | | |
| svedectvi (homonymum) | – | *Kundtschafft* | – | Zde nadpis „Zpravodajství“ (117v, 118v), ne soudní svědectví; zvážit samostatné heslo *kundschaft* = zprávy, zpravodajství. |

## Osoby a místa pro rejstřík (dávka R13)
- Bible: **Joáb**, **Šeba** (116r); **Judit**, **Jehú** (116v); **Absolón**, **David** (117r); **Gedeón**, Midjánci (121v);
  **Abraham**, **Lot**, **Kedorlaomer** (121v); Izrael, Hospodin Bůh zástupů (116r); prorok [Izajáš] (117r).
- Antika: **Marius**, **Jugurtha** (116v; v pozn. Sulla, Bocchus, Histiaios, Aristagoras, Démarátos, Hérodotos);
  **Alexandr Veliký**, **Fabius Maximus** (117r); Byzantinci (Byzantion), Athéňané (117v); Vegetius (pozn. 120r);
  Caesar (pozn. 118v); Horatius (115v, mimo dávku).
- Novověk: **Turek** (121v); „vlašské země“ – Itálie (119v).
- Tiráž (122v): **Johann Lechler** (tiskař), **Sigmund Feyerabend**, **Simon Hüter** (nakladatelé),
  **Frankfurt nad Mohanem**, rok 1564.
