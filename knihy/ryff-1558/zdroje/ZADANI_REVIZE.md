# Zadání korektury – Walther Hermann Ryff, Der Geometrischen Büxenmeisterey (Norimberk 1558)

Platí `PRAVIDLA_PREKLADU.md`, `zdroje/ZADANI_AGENTUM.md` a `kniha.yaml` → `poznamky_k_prekladu`. Strany jsou ve stavu
`prelozeno` (OCR BSB opravené podle skenu + překlad osmi dávek, zprávy `zdroje/kontrola/preklad-A…H.md` – přečti zprávu
své dávky i sousedních). Cílem je **korektura překladu jako celku**: věrnost německému originálu, plynulost
(„středně“), správnost výpočtů a jednotnost napříč knihou i s překladem Tartaglii (`knihy/tartaglia-1554`).

## Glosář a odkazy `{…}` (už upraveno)
Glosář byl po překladu doplněn (nová hesla hnaní, rovnoměrně těžké těleso, obzor, kolmice, terč, terčovnice,
puškařství, kalibrová měrka, stavitel, stavebník, architekt, mistr díla, parkán, městečko; Ryffovy tvary v
`knihy/ryff-1558/glosar.yaml`) a ze stran byly odstraněny závorky `{…}`, které nevedly na žádné heslo (obecná slova
jako Proposition, Corpus, spacium, effect). `{…}` patří jen k termínům glosáře, při prvním výskytu na stránce.
Nové `{…}` přidávej jen tam, kde tvar vede na heslo; na konci musí
`python -I nastroje/over_glosar_odkazy.py knihy/ryff-1558` hlásit u tvých stran 0 nefunkčních odkazů. Chybějící
termín navrhni do zprávy.

## Sjednocení napříč knihou (závazné)
- Dělostřelectvo: *Büxen / Büchsen / Geschütz* = dělo / děla, *Büxenmeister* = puškař, *Büxenmeisterey* = puškařství,
  *Schuß* = výstřel (*gerader schuß* = přímý výstřel, *Bogenschuß* = obloukový výstřel), *Trib* = hnaní (přirozené /
  násilné), *gleichlich schwer Corpus* = rovnoměrně těžké těleso, *Horizont* = obzor, *Perpendicular* = kolmice,
  *Elevation / erhöhung* = elevace (zvýšení), *Quadrant* = kvadrant (*Welscher Quadrant* = vlašský kvadrant),
  *Absehen* = mířidlo, *Auglini* = zorná čára, *Zil / Zweck* = cíl, *Scheibe / Blat* = terč, *Weiß* = bílý střed
  (střed cíle), *Mundloch* = ústí, *höle des Rors* = vývrt, *Dunst* = výpar, *Ladung* = nálož (bez `{…}`, glosář
  má odměrku nálože), *Leger* děla = postavení (bez `{…}`), *Visierstab* = kalibrová měrka, *Zilbüchse / Zilror* =
  terčovnice, *Handror* = ručnice, *Hacken schützen* = střelec z hákovnice (ne „hákovník“).
- Geometrie a výklad: *Definition* = definice, *Supposition / satzung* = předpoklad, *gemein sententz* = obecná
  zásada, *Proposition* = věta, *auffgab* = úloha, *Corollarium* = důsledek („Důsledek čili …“ jako na 015v),
  *Instantz* = okamžik, *spacium* = úsek, *Proportion* = proporce (poměr), *Radix (quadrata)* = (druhá) odmocnina.
- Opevnění a stavba: *Architectus* = architekt, *Bawmeister* = stavitel, *Bawherr* = stavebník, *Werckmeister* =
  mistr díla, *Werckleut* = řemeslníci, *Pastey* = bašta, *Bollwerck* = bašta (jen ve výčtu vedle Pasteyen „bolverk“
  s poznámkou, jak je na 001r), *Wahl / Walh* = val, *Schütte* = násep, *Graben* = příkop, *Zwinger* = parkán,
  *Ringmaur* = obvodová hradba, *Thurn* = věž, *Schießloch* = střílna, *Streichwehr / zwerch were* = boční obranné
  místo, *Wehr* (v opevnění) = obranné místo, *Cauallier* = kavalír, *Flecken* = městečko, *Visierung* = nákres,
  *Model* = model, *wagrecht / in die wag* = **vodorovně** (na o-024r – o-034v je místy chybně „kolmo“).
- Šiky: *Ordnung / Schlachtordnung* = šik, *Hauffen* = houf (bez `{…}`, když vedle stojí Ordnung), *Glid* = řada,
  *geuierdte ordnung* = čtvercový šik, *scharpffe spitz* = klín / špice (podle Tartaglii), *hinderhut* = zadní voj.
- Míry: *Schuch* = stopa (kde Tartaglia má kroky, nech stopy a uveď v poznámce), *Elen* = loket, *Pfund / lb.* =
  libra, *Zol* = palec, *Vntz* = unce, *Welsche meil* = vlašská míle.
- Nadpisy: úroveň 1 = `titul` a titulní list knihy II (001r); úroveň 2 = části (nadpis dělostřelecké části a „Bücher“
  I–IV; v druhé řadě „Der N. theil …“ včetně o-001r); úroveň 3 = definice, předpoklady, věty, kapitoly, předmluvy.
  Formule „Ende des … Buchs“ a opakované nadpisy části jsou odstavce.

## Na co se zaměřit
- Porovnej každý blok `cs` s `de`; **německý přepis ověř ve skenu** (číslice, písmena bodů v důkazech, ſ/f, x/r v
  „Büxen“, zkratky). Sken: `https://api.digitale-sammlungen.de/iiif/image/v2/bsb00087691_<NNNNN>/full/1600,/0/default.jpg`.
- **Hranice dávek** (věta přes stranu, `pokracovani: true`): 011v/012r, 023v/024r („geraden“), 035v/036r („nabit.“),
  o-011v/o-012r, o-023v/o-024r, o-034v/o-035r („zu bringen“). Zkontroluj obě strany, svou uprav.
- Aritmetiku a geometrické důkazy přepočítej (výpočty náloží, vah koulí, odmocnin, počtů mužů v šicích); tiskové
  chyby nech v `de` a vysvětli v poznámce.
- **Paralely s Tartagliem**: ověř poznámky „Srov. Tartaglia, Quesiti …, list …“ proti `knihy/tartaglia-1554/strany`
  (list a otázka musí sedět) a srovnej terminologii s tamním českým překladem.
- Plynulost: rozděl přetížená souvětí, zachovej tón odborné příručky; dialog Architekt / Stavitel ponech po replikách.
- Obrázky: výřezy `obrazky/*.jpg` otevři a ověř, že `popis` odpovídá (písmena, nápisy, počty).
- Poznámky zpřesni, zbytečné vypusť, neopakuj glosář. Sporná místa ze zpráv překladatelů rozhodni, kde to jde.
- Neměň `overeno_clovekem` (zůstává `false`). Po kontrole `stav: zkontrolovano`. Ukládej stranu po straně.
- Pomocné soubory jen ve vlastní podsložce scratchpadu.
- Na konci `python -I nastroje/over_strany.py knihy/ryff-1558 <tvoje strany> --prisne` (0 chyb) a zpráva
  `zdroje/kontrola/revize-<dávka>.md` (co jsi změnil, rozhodnutá a dál sporná místa, návrhy do glosáře). Do odpovědi
  shrnutí do 10 řádků.
