# 3. revize – Solms 1559, dávka K6B (6-014r – 6-027r)

Postup podle `zdroje/ZADANI_REVIZE3.md`: kontrola jen proti přepisu `de` v YAML (bez skenů a OCR), `de` beze změny, struktura bloků beze změny.
Sousední strany jsem jen četl. Strana 6-013v: návaznost tabulky (odečet za trénní koně) sedí. Za 6-027r následuje `7-erb-solms`.
Zapracovány pokyny koordinátora: *Rüstung* = „výzbroj“ (heslo `vyzbroj`), *Musterzettel* = „přehlídková cedule“, formule *seiner Lieb … Leutenant ampts halben* sjednocena s 6-005r.

Kontrola: `over_strany.py … --prisne` → **27 stran, 0 chyb, 0 varování**. `over_glosar_odkazy.py` → 0 nefunkčních odkazů.
Všechny strany mají `overeno_clovekem: false` a `stav: zkontrolovano`.
**Všechny položky rejstříků jsem přepočítal** (koně × dny × 6 bac., vozy × noci × 12 bac., 15 bac. = 1 zl.), stejně jako úhrny skupin a stran, rozpočet stavu a žoldu.

## Přehled změn po stranách

| strana | změna |
|---|---|
| 6-014r | Pozn. 2: suma položky 3 (14 zl. 12 bac.) je tisková chyba za 14 zl. 6 bac. (9.9 + 4.12). S touto hodnotou **přesně** vychází součet strany 62 zl., takže rozpor ze 2. revize je vyřešen. Pozn. 3 zpřesněna: 64 zl. 9 bac. vs. 64 zl. 2 bac. z tištěných položek. Duplicitní `{flo.}` odstraněn. |
| 6-014v | Duplicitní `{gulden}` a `{Rossen}` odstraněny. |
| 6-015r | Pozn. 1: součet 124 zl. 12 bac. **přesně** vychází s pol. 13 = 25 zl. (19 + 6), tištěná suma 18 zl. je chybná. **Nová pozn. 2** k pol. 17: počet koní chybí; ze součtu strany vychází 8 koní, částka 16 zl. odpovídá 5 dnům, ne 7. „suma sama o sobě“ → „suma: tatáž částka“ (jako na 6-023v). Duplicity `{flo.}` a `{Roß}` odstraněny. |
| 6-015v | Pozn. 3 doplněna: pol. 3 trénní kůň 2 zl. → správně 2 zl. 9 bac. (suma 91 zl. s tím počítá); pol. 4 vychází 57 zl. 9 bac., tisk má 58 zl. 9 bac. Pozn. 2: „přehlídkový lístek“ → „přehlídková cedule“. Odkaz `{Droß}` vedl na heslo *trén* a byl odstraněn. Duplicity `{gulden}`, `{roß}` a `{Anrit gelt}` v nadpisu odstraněny. |
| 6-016r | *Die Einrosser* „Jednokoní jezdci {Einrosser}“ → „Jezdci o jednom koni (*Einrosser*)“, jednotně s 6-019v a 6-022v. Odkaz `{Droß}` (heslo *trén*) a duplicitní `{flo.}` odstraněny. |
| 6-016v | „Úhrn jeho přijíždění“ → „Úhrn jeho příjezdného“; „zbývajících sum činí vše dohromady“ → „zbývajících částek činí dohromady“. Duplicitní `{gulden}` odstraněn. |
| 6-017r | Termíny podle glosáře: „přilbicemi“ → „přilbami {Helmlin}“, „šorcem“ → „zbrojním šorcem“, „kroužkovými rukávy {Pantzerermeln}“ → „pancéřovými rukávy“. Odkaz `{Feurbüchssen}` vedl na *ohnivý moždíř* (dělo), proto → „palnými zbraněmi (*Feurbüchssen*)“. Duplicitní `{Hauptharneschen}` (heslo *přilba*) → `(*…*)`. *schurtzermel* „kroužkovými rukávy“ → „šorcem a rukávy (*schurtzermel*)“ (viz Podezřelá místa). Čl. 3 „pod těmito tisíci koňmi … pro dvě stě střelců“ → „u těchto tisíc koní … u dvou set střelců“ (jako 6-005r). Čl. 5 podle 6-005r: „Dále se má Jeho Lásce na poručický úřad {Leutenant} měsíčně odvádět a platit sto zlatých.“ |
| 6-017v | Čl. 15: odkaz `{Droß}` (heslo *trén*) odstraněn; první odkaz na trénního koně je teď `{Droßpferd}`. Čl. 16: „vozovými koni“ → „tažnými koni {Wagenpferden}“. „má se ten či oni … postarat“ → „má se [jejich majitel] … postarat“. Čl. 17: shoda a slovosled („ve voze bude přesto přistižen jeden či více takových koní“). |
| 6-018r | Čl. 19 *die gerüst vnd jre zuuor gemusterte rüstung* → „jsou vyzbrojeni a mají ještě svou … výzbroj {rüstung}“; *nechst vorgehenden* „nejbližší“ → „poslední předchozí“. `{Harnesch}` zůstává (teď jiné heslo). Čl. 21 *vngeuerlich fünff, zehen oder fünffzehen tag*: „bez zlého úmyslu“ → „asi“ (přibližně). Čl. 24 slovosled. Pozn. 1 bez zmínky o OCR. Duplicity `{musterplatz}`, `{soldt}` a `{anrit}` odstraněny. |
| 6-018v | *Wirthen*: „hostinští“ → „hospodáři {Wirthen}“ (ubytovatelé, heslo `hospodar`). Doplněny `{Flecken}` a `{Geschütz}`. Duplicitní `{öbersten}` odstraněn. |
| 6-019r | `{kriegßrecht}` vedl na heslo *soud*, v textu jde o „válečné právo“, proto odkaz odstraněn. Doplněny `{Oberkeit}`, `{beut}` a `{Reichs}`. Duplicity `{musterung}` a `{flo.}` odstraněny. Čl. 31 slovosled. **Pozn. 3 věcně opravena**: roky „císařství“ se počítají od korunovace v Cáchách (X/1520), ne od volby 1519; jen tak vychází 24. rok v dubnu 1544. |
| 6-019v | „plukovník Císařského Veličenstva“ → „Jeho císařského Veličenstva“. `{Einrosser}` → `(*Einrosser*)` (heslo zní „jednokoní jezdec“, text „jezdci o jednom koni“). „pacholky {Knaben}“ → „pacholaty“ (heslo *pachole*). Duplicitní `{Einspennige}` odstraněn. Pozn. 1 zkrácena: opakovala životopis z 6-017r, nyní odkaz. |
| 6-020r, 6-020v, 6-021r, 6-021v | Doplněny `{Reutter}`/`{Reuter}`. Na 6-021v doplněny `{sold}` a `{ampt}`. Duplicitní `{Gerster pferd}` (6-020v) a `{gerüster pferde}` (6-021v) odstraněny. |
| 6-022r | Doplněny `{hohen Empter}`, `{Hauptman}`, `{Reutter}` a `{Register}`. Duplicitní `{Anritgelt}` odstraněn. **Nová pozn. 1**: mezi „6 vysokými úřady“ stojí *Ritmeister*, služební list (6-017r, čl. 6) má na tomto místě komorníka. Poznámky přečíslovány. |
| 6-022v | `{Einrosser}` → `(*Einrosser*)`, „pacholky“ → „pacholaty“. Doplněny `{Reutter}`, `{meiln}`, `{pferden}`, `{Trometern}` a `{flo.}`. „vytáhl … a stál“ → „byl na cestě a ve stání“ (*angezogen vnd stilgelegen*; nejde jen o stání). **Pozn. 3 opravena**: u Alberta Berlina je od 16. 5. do 5. 6. **20 dní**, takže tištěná částka 24 zl. je správná. Chybný je tištěný údaj „16 tag“, ne částka. |
| 6-023r, 6-023v | Doplněny `{pferden}` a `{flo.}`. |
| 6-024r | „a stál N dní“ → „na cestě a ve stání N dní“ (7 položek). Doplněny `{pferden}` a `{gulden}`. |
| 6-024v, 6-025v, 6-026r, 6-026v, 6-027r | Doplněny `{pferd}`/`{Pferde}` a `{meiln}`. Na 6-027r doplněn `{Register}` a „přespočetných vozních koní“ → „tažných koní“. |
| 6-025r | **Nová pozn. 2** vysvětluje „podíl na voze“: 1 bac. na koně a noc (plná sazba 12 bac. na 12 koní), např. 11 × 17 = 187 bac. = 12 zl. 7 bac. Výpočet sedí u všech podílů na 6-025r až 6-027r. Poznámky přečíslovány. |

Beze změny textu: zbývající části všech stran. Ostatní součty (6-016v, 6-019v až 6-022r, 6-023r až 6-027r) sedí, nebo jsou rozpory už vysvětleny v poznámkách.

## Rozhodnutá stará sporná místa
1. **6-014r součty 62 zl. / 64 zl. 9 bac.** (revize2-6-B, bod 6): 62 zl. je správně, chyba je v sumě pol. 3 (pozn. 2). 64 zl. 9 bac. zůstává nevysvětleno.
2. **6-015r součet 124 zl. 12 bac.**: odpovídá pol. 13 = 25 zl. (19 + 6). Tištěná suma 18 zl. je chybná.
3. **6-022v Albert Berlin**: chybný je počet dní (16 místo 20), ne částka.
4. **Einrosser × Einspennige** (revize2-6-C, bod 2): v dávce jednotně „jezdci o jednom koni (*Einrosser*)“ × „jednokoní jezdci {Einspennige}“. Odkaz u *Einrosser* je zrušen, dokud nebude samostatné heslo.
5. **6-017r Jeho Lásce / jejího poručíka** (revize2-6-B, bod 5): sjednoceno s 6-005r („na poručický úřad“). Tím odpadlo nejasné „jejího“.

## Sporná místa k rozhodnutí (přenesená)
1. **vberleng** (6-020r a dál) – CS „přespočetní koně“ (pracovní). Alternativa „přespřežní / tažní koně navíc“, viz revize2-6-C.
2. **6-018v čl. 26** *sollicher Reuter Oberste Hauptleut oder Ritmeister* – CS „Plukovníci {Oberste}, hejtmani nebo rytmistři“ (výčet). Glosář má tvar *Oberste Hauptleut* = „nejvyšší hejtman“. Ve služebním listu však takový úřad není, výčet proto ponechávám.
3. **6-016r *Georg Wachtmeister*** (úřad × příjmení), **6-017r *Parssen*** a ***Büglin*** – ponecháno s poznámkami.
4. **Úrovně nadpisů 6-019v / 6-022v** vs. saský díl (6-010v úroveň 2) – viz revize2-6-C, bod 3. Neměnil jsem.
5. **Rozdíl k K6A**: 6-007v má *Einrosser* = „jezdci s jedním koněm“, K6B „jezdci o jednom koni“ (6-019v, 6-022v, 6-016r). Doporučuji sjednotit na „jezdci o jednom koni“. Formule čl. 5 je teď na 6-005r i 6-017r shodná („na poručický úřad“). Na 6-005r je odkaz `{Leutenampts}`, na 6-017r `{Leutenant}` (stejné heslo).
6. Drobné nevysvětlené rozdíly tisku: 6-014r 64 zl. 9 bac.; 6-015v celkem 454 zl. 14 bac. vs. součet stran 455 zl. 6 bac.; 6-016v 50 zl. za 14 trénních koní vs. položky 49 zl. 12 bac. (s opravou pol. 3 je to 50 zl. 6 bac.); 6-014v pol. 12–13.

## Podezřelá místa přepisu (`de` neměněno)

| strana | citace | navrhované čtení |
|---|---|---|
| 6-017r | *auch **schurtzermel**/ krägen/ Hendschůch* | *Schurtz/ Ermel* (šorc a rukávy), případně *Pantzerermel*; přeloženo „šorcem a rukávy (*schurtzermel*)“ |
| 6-018v | *so Oberste Velthauptleut von den feinden **niderlegen*** | *nidergelegt* (přeloženo podle smyslu) |
| 6-022r | *nemlich **Ritmeister**/ Quartirmeister …* | snad *Komormeister* (srov. 6-017r čl. 6, 6-005r *Romormeister*); poznámka doplněna |
| 6-015r | *Velten Mörlen … ist **7 tag** gereiset* | 5 tag (podle částky), viz pozn. 2 |
| 6-022v | *Albert Berlin … **16 tag*** | 20 tag |

## Chyby struktury
Žádné. `pokracovani` (6-024r → 6-024v → 6-025r, 6-026v → 6-027r) sedí.

## Návrhy do glosáře

| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| trenni-kun (doplnit) | trénní kůň | *Droß, Drossen* jen v Šesté knize (6-005v, 6-009v–6-017v) | sluzba | Homonymum: v knihách 7–8 *Droß* = trén (heslo `tren`), v 6. knize = trénní kůň. Navrhuji do knižního glosáře pravidlo, nebo přidat *Droß* do `bez_odkazu` a v 6. knize odkazovat jen *Drosser/Droßpferd*. Odkazy `{Droß}` na 6-009v–6-013v (K6A) vedou na `tren`. |
| jezdec-o-jednom-koni (nové) | jezdec o jednom koni | Einrosser | jednotky | Vyjmout *Einrosser* z `jednokony-jezdec`; tisk uvádí obě skupiny vedle sebe (6-019v, 6-022v). |
| ohnivy-mozdir (úprava) | – | vyjmout *Feurbüchssen* | delostrelectvo | Na 6-017r jde o ruční palnou zbraň jízdních střelců. Navrhuji heslo `puska` / „palná zbraň“ (*Feurbüchssen, Büchse am sattel*). |
| valecne-pravo (nové) | válečné právo | Kriegßrecht (*nach kriegßrecht*), Kriegsrecht | pravo | Dnes vede *Kriegßrecht* na `soud`; na 6-019r jde o právo, ne o soud. |
| korouhevnik (nové) | korouhevník | Fendrich, Fenderichen, Fendrichen (u jízdy) | velitele | Opakuji návrh 2. revize. Dnes odkazy vedou na `prapornik` (s poznámkou o jízdě). |
| komornik (nové) | komorník | Komormeister, Romormeister | velitele | 6-005r, 6-017r; jeden ze „6 vysokých úřadů“. |
| podil-na-voze (nové) | podíl na voze | anzal des wagens, anzall des wagens | zold | 1 bacen na koně a noc (12 bac. za celý vůz na 12 koní). |
| kara (nové) | kára | Karn | zold | 6-025v, 6-026r. |
| tazny-kun (doplnit) | tažný kůň | wagenpferd, Wagenpferd | sluzba | 6-027r *57 wagenpferd vberleng*. Tvary *Wagen Pferdt, Wagenpferdt* dnes vedou na `kun`, navrhuji je přesunout k `tazny-kun`. |
| prehlidka (pozn.) | přehlídkové místo | Musterplatz | zold | Text překládá „přehlídkové místo“, odkaz vede na „přehlídka“. Zvážit samostatné heslo `prehlidkove-misto`. |
