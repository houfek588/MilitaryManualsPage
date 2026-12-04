# Zadání korektury – Filip Klevský, Instruction de toutes manieres de guerroyer (Paříž 1558)

Platí `PRAVIDLA_PREKLADU.md`, `zdroje/ZADANI_AGENTUM.md` (originál je **francouzsky**, pole `de` = francouzský text,
zdroj = sken / PDF `raw/bub_gb_qjs8AAAAcAAJ.pdf` – Read s `pages` = sken + 1, nebo IIIF podle zadání) a
`kniha.yaml` → `poznamky_k_prekladu`. Strany jsou ve stavu `prelozeno` (přepis ze skenu + překlad od 8 překladatelů,
zprávy `zdroje/kontrola/preklad-A…H.md`). Cílem je **korektura překladu jako celku**: věrnost, plynulost
(„středně“ – přirozená čeština, ale bez přepisování stylu) a jednotnost napříč knihou. Glosář je už sjednocený
(`python -I nastroje/glosar_io.py knihy/cleve-1558`; fr tvary v `glosar/jazyky/fr.yaml`, knižní poznámky
v `knihy/cleve-1558/glosar.yaml`) – needituj ho, návrhy piš do zprávy. Paralelní německý text: Solms
`knihy/solms-1559/strany/9-002r` … `9-030v` (jen k porozumění).

## Sjednocení napříč knihou (závazné)
- **Úředníci vojska (jako v německém překladu u Solmse):** *Mareschal de l'host* = „polní maršálek“
  `{mareschal de l'host}` (samotné *mareschal* = „maršálek“ / „polní maršálek“; „maršál vojska“ už nepoužívej –
  text byl skriptem převeden, zkontroluj shodu přívlastků a slovosled po převodu), *Mareschal des logis* =
  „kvartýrmistr“, *Preuost des mareschaulx* = „profous maršálů“ (samotné *preuost* = profous), *Connestable* =
  konetábl, *Maistre de l'artillerie* = zbrojmistr. *Lieutenant* jako zástupce panovníka (Lieutenant general,
  „vostre lieutenant“ ve smyslu velitele za knížete, admirál jako „lieutenant“ panovníka na moři) = „místodržitel“
  (bez `{}`); zástupce úředníka nebo hejtmana = „poručík“ `{lieutenant}`.
- **gens d'armes / gensdarmes / hommes d'armes:** těžká jízda (s kopím, v rotách, „gents d'armes & archiers“) =
  „kyrysníci“ `{…}`; obecně o vojácích posádky, na hradbách, na průlomu, na lodi = „vojáci“ / „váleční lidé“ –
  pak **bez `{}`** (jinak odkaz vede na kyrysníka). Projdi všechny výskyty ve své dávce.
- Ostatní: archiers = lučištníci, pietons / gents de pied = pěší, gents de traict = střelci, host = vojsko,
  camp = ležení, logis = ubytování, guet = stráž, gros guet = hlavní stráž, acoustes = naslouchací hlídky,
  carroy = vozy / vozová hradba, tranchis = zákopy, aproches = aproše (přiblížení), mandes = (šancovní) koše,
  taudis = kryty, bouleuert = bašta, bresche = průlom, barriere = závora, bastardeau = hráz, doue / douue =
  násep (u příkopu – ověř smysl, errata na str. 151 opravují str. 53 na „ont douues au dehors“), assault = útok,
  siege = obléhání, coulouurine = kolubrina, faulcon = falkon, serpentine = serpentina, orgues = varhanová děla.
- **Moře:** Amiral = admirál, nef / nauire = loď, gallée = galéra, galleace = galeasa, carracque = karaka,
  mast = stěžeň, hune = koš (na stěžni), chasteau deuant / derriere = přední / zadní kastel, maistre de nauire =
  lodní mistr, pillots = lodivodi, mariniers / maronniers = námořníci, compaignons de guerre = vojáci (na lodi),
  baniere carrée = čtyřhranný prapor, voyle = plachta (ověř výklad „voyle de la nef“ – „střední paluba“ v dávce G je
  pochybný).
- **Oslovení:** „Mon tresredoubté Seigneur“ = „můj nejmilostivější pane“, „Monseigneur“ = „můj pane“ (velké
  písmeno jen na začátku věty).
- **Errata (str. 151):** str. 38 ř. 13 a 19 a str. 40 ř. 18 – „coy“ má být „cry“ (heslo/pokřik); str. 53 ř. 27
  „ont douues au dehors“; str. 81 ř. 16 „appelle orgues“. V `de` ponech text tisku, v `cs` přelož opravené znění
  a do poznámky uveď, že jde o opravu podle errat na [[151|str. 151]].
- `{Termín}` jen u hesel glosáře, při prvním výskytu na stránce, tvar přesně podle `de`; u obecných slov `{}`
  nepřidávej.

## Na co se zaměřit
- Porovnej každý blok `cs` s `de` (posuny významu, zápory, slovesné vazby, čísla). Sporná čtení `de` ověř ve
  skenu, zvlášť místa ze zpráv překladatelů (`preklad-<X>.md` tvé dávky) – rozhodni je, kde to jde.
- Plynulost: rozdělit přetížená souvětí, přirozený slovosled, méně opakování („a“, „také“, „máte“); zachovat
  autorovu 1. osobu a tón rádce mladému knížeti.
- Návaznost: první blok s `pokracovani: true` musí gramaticky navazovat na konec předchozí strany (přečti ji),
  i přes hranici dávek.
- Poznámky: zpřesnit, zbytečné vypustit, neopakovat glosář; rozdíly proti Solmsovi jen tam, kde pomáhají.
- Neměň `overeno_clovekem` (zůstává `false`). Po kontrole `stav: zkontrolovano`. Ukládej stranu po straně. Poznámky
  s „: “ piš jako `|-` blok nebo v uvozovkách.
- Na konci spusť `python -I nastroje/over_strany.py knihy/cleve-1558 <tvoje strany> --prisne` (0 chyb) a
  `python -I nastroje/over_glosar_odkazy.py knihy/cleve-1558` (u tvých stran 0 nefunkčních odkazů – pokud
  přidáš `{tvar}`, který glosář nezná, odstraň závorky nebo použij tvar, který zná). Napiš zprávu
  `zdroje/kontrola/revize-<dávka>.md` se sekcemi `## Změny`, `## Rozhodnutá sporná místa`,
  `## K rozhodnutí člověkem`, `## Tiskové chyby`, `## Návrhy do glosáře` a vrať shrnutí do 10 řádků.
