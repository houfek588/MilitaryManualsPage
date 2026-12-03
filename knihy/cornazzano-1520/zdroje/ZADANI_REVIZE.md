# Zadání korektury – Antonio Cornazzano, De re militari (Florencie 1520)

Platí `PRAVIDLA_PREKLADU.md`, `zdroje/ZADANI_AGENTUM.md` a `kniha.yaml` → `poznamky_k_prekladu`. Strany jsou ve stavu
`prelozeno` (přepis ze skenu + prozaický překlad po tercínách v šestnácti dávkách A–P, zprávy
`zdroje/kontrola/preklad-A…P.md` – přečti zprávu své dávky i sousedních). Cílem je **korektura překladu jako celku**:
věrnost italskému originálu, přesnost přepisu, plynulost („středně“) a jednotnost napříč knihou i s italskými knihami
knihovny (`knihy/tartaglia-1554`, `knihy/della-valle-1528`).

## Glosář a odkazy `{…}` (už upraveno)
Glosář byl po překladu doplněn z návrhů překladatelů a kolize opraveny v `knihy/cornazzano-1520/glosar.yaml`
(squadra = oddíl, ne kvadrant; balestra = kuše, ne balista; steccato = palisáda, ne kolbiště; tromba = trubka, ne
ohnivá trouba; caualli v knize II = koně, ne jízda; soldo = žold). Přečti si knižní glosář. `{…}` patří **jen
k termínům glosáře**, při prvním výskytu na stránce; doplň je tam, kde překladatelé kvůli kolizím odkaz vynechali a
tvar teď vede na správné heslo. Na konci musí `python -I nastroje/over_glosar_odkazy.py knihy/cornazzano-1520`
hlásit u tvých stran 0 nefunkčních odkazů. Chybějící termín navrhni do zprávy.

## Sjednocení napříč knihou (závazné)
- **Nadpisy:** úroveň 1 = kniha: „Kniha druhá.“ … „Kniha devátá.“ (LIBRO SECONDO …); kniha I nemá vlastní nadpis –
  formule „Capitolo primo del primo libro del arte militare de messer Antonio Cornazano“ na 005r je jeden nadpis
  úrovně 1 („Kapitola první první knihy o válečném umění pana Antonia Cornazzana“). Úroveň 2 = kapitola, vždy
  **slovem**: „Kapitola první.“, „Kapitola druhá.“ … (ne „Kapitola II.“); obsah kapitoly podle Tabuly v poznámce
  u nadpisu ve tvaru „V obsahu (Tabula): …“. Číslo kapitoly v `de` podle tisku, chybu tisku (VIII místo VI na 019r)
  vysvětli poznámkou.
- **Bloky:** jedna tercína = jeden blok `odstavec`, `de` po verších (`|-`), `cs` jedna věta / souvětí prózou;
  osamocený závěrečný verš kapitoly v bloku s poslední tercínou. Neměň členění, jen ho oprav, kde nesedí se skenem.
- **Terminologie:** capitano / capitanio = kapitán (velitel), duca / duce = vojevůdce, esercito / exercito / hoste
  = vojsko, campo = ležení (tábor), squadra = oddíl, squadrone = šik, battaglia = bitva / šik podle smyslu,
  fanti = pěšáci, huomini darme / gente darme = kyrysníci (těžká jízda), caualli leggieri = lehká jízda, caualier =
  jezdec (rytíř jen ve smyslu stavu), balestra = kuše, balestriere = kušiník, schioppo / scoppietto = ručnice,
  bombarda = bombarda, lancia = kopí (i jako jednotka: kopí = jezdec s doprovodem), elmo = přilba, corazza = kyrys,
  stendardo = korouhev (standarta jen u Římanů), legione = legie, cohorte = kohorta, centurione = setník, steccato
  = palisáda, uallo = val, trombetta = trubač, tromba = trubka. Antická jména česky v ustálené podobě (Hannibal,
  Scipio, Caesar, Pompeius, Fabius Maximus, Vegetius).
- **Doplňky a tiskové chyby:** tiskové chyby zůstávají v `de` beze změny (i „non ci cibo“ na 025r – vrať tam
  přidané „è“) a vysvětlí se poznámkou; doplněné slovo v `cs` do [hranatých závorek]. Živá záhlaví s chybou (QVARTO
  místo QVINTO apod.) jsou vynechána – poznámku o nich nech jen tam, kde pomáhá orientaci, jinak ji vypusť.
- **Rozdíl Tabula × text:** pro knihu III uvádí Tabula 7 kapitol, tisk jich má 5 (kap. V a VI chybějí, textová
  kap. V = VII Tabuly) – sjednoť poznámky na 066r a 070r, ať si neodporují.

## Na co se zaměřit
- Porovnej každý blok `cs` s `de`; **italský přepis ověř ve skenu** (u/v, ſ/f – „fe“ = fece je správně, apostrofy,
  zkratky, iniciály). Sken: `https://iiif.archive.org/iiif/bub_gb_4ZoqHCi4uhkC%24<sken>/full/max/0/default.jpg`
  (u stran se `sken_jinde` obrázek odtamtud). Výřezy pro drobné písmo v nativním rozlišení skenu.
- **Rým tercín** (aba bcb …) je kontrola přepisu: kde rým nesedí, je chyba čtení nebo chybí verš.
- **Hranice dávek** (věta přes stranu, `pokracovani: true`, malé písmeno na začátku `cs`): 012r/012v, 023v/024r,
  035r/035v, 046v/047r, 058r/058v („sei cinque e quatro“ – poměr ledku, síry a uhlí, slaď výklad), 069v/070r,
  081r/081v, 092v/093r, 103v/104r, 115r/115v, 126v/127r, 138r/138v, 149v/150r, 161r/161v, 172v/173r. Zkontroluj obě
  strany, svou uprav.
- Sporná místa ze zpráv překladatelů rozhodni, kde to jde (antické prameny: Vegetius, Frontinus, Valerius Maximus,
  Livius, Plutarchos); Cornazzanovy záměny osob nech v textu a vysvětli v poznámce.
- Plynulost: rozděl přetížená souvětí, zachovej tón poučné básně; vynechané podměty doplň jen v [ ].
- Poznámky zpřesni, zbytečné vypusť, neopakuj glosář; osoby a místa stručně (kdo, kdy, proč tu je).
- Neměň `overeno_clovekem` (zůstává `false`). Po kontrole `stav: zkontrolovano`. Ukládej stranu po straně.
- Pomocné soubory jen ve vlastní podsložce scratchpadu; skeny stahuj postupně.
- Na konci `python -I nastroje/over_strany.py knihy/cornazzano-1520 <tvoje strany> --prisne` (0 chyb) a zpráva
  `zdroje/kontrola/revize-<dávka>.md` (co jsi změnil, rozhodnutá a dál sporná místa, návrhy do glosáře). Do odpovědi
  shrnutí do 10 řádků.
