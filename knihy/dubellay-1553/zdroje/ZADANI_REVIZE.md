# Zadání korektury – Du Bellay, Instructions sur le faict de la guerre (Paříž 1553)

Platí `PRAVIDLA_PREKLADU.md`, `zdroje/ZADANI_AGENTUM.md` (originál je **francouzsky**, pole `de` = francouzský text)
a `kniha.yaml` → `poznamky_k_prekladu`. Strany jsou ve stavu `prelozeno` (přepis z OCR e-rara + překlad od 23
překladatelů, zprávy `zdroje/kontrola/preklad-A…W.md`). Cílem je **korektura překladu jako celku**: věrnost,
plynulost („středně“ – přirozená čeština, ale bez přepisování stylu) a jednotnost napříč knihou. Glosář je už
sjednocený (`python -I nastroje/glosar_io.py knihy/dubellay-1553`; fr tvary v `glosar/jazyky/fr.yaml`) – needituj ho,
návrhy piš do zprávy.

## Sjednocení napříč knihou (závazné)
- **Velitelé vojska:** *capitaine general / general / chef general* jako velitel královského (francouzského) vojska
  = „nejvyšší hejtman“ `{general}` / `{capitaine general}`; u antiky (Scipio, Hannibal, konzul) a v obecných
  úvahách („un bon chef d'armée“) = „vojevůdce“. Nahraď „nejvyšší polní hejtman“, „vrchní vojevůdce“, „vrchní
  velitel“, „generální hejtman“, „generál“. *capitaine general de la cheualerie / des gens de pied* = nejvyšší hejtman
  jízdy / pěších. *lieutenant general* = „generální místodržitel“ `{lieutenant general}` (heslo už v glosáři je).
  *Connestable* = konetábl (bez `{}`), *mareschal de France* = maršál Francie.
- **Hodnosti legie (sestupně):** colonnel = plukovník, maistre de camp = mistr ležení (ne „polní mistr“), sergent
  maieur / maior = nejvyšší šikovatel (ne „nejvyšší vachmistr“ – oprav 039v, 186v a jinde), capitaine = hejtman,
  lieutenant = poručík, enseigne / porte-enseigne = praporečník, sergent de bande = šikovatel roty, fourrier = furýr,
  **capporal = kaprál** `{capporal}` (asi 85 mužů; ne „desátník“), cap d'esquadre = velitel družstva, dizenier =
  desátník, chef de chambre = velitel světnice, chambrée = světnice, membres = hodnostáři (bez `{}`).
- **Jízda:** hommes d'armes / gendarmes = kyrysníci, cheuaux legers = lehká jízda, estradiots = stradioti,
  harquebuziers a cheual = jízdní arkebuzíři, guidon = korouhev, porte-guidon = korouhevník, cornette = kornet,
  conducteur = vůdce, decurie / decurion = dekurie / dekurion, ordonnances = ordonance (stálé roty).
- **Útvary a šik:** bande = rota, enseigne = prapor (útvar i korouhev), bataillon = šik, *bataille* = bitva (střetnutí)
  / hlavní voj (střed vojska) / voj (řada legie: hastáti, principové, triárové) – podle smyslu; enfans perduz =
  ztracený houf, poincte / corne = roh (šiku), „en poincte“ = klín, forces = nůžky, rang = řada.
- **Ostatní:** auanturiers = aventuriéři (ne „dobrodruzi“), francs archers = svobodní lučištníci, Riereban =
  šlechtická hotovost, monstre = přehlídka, pionniers = šancíři, maistre de l'artillerie = zbrojmistr, canonniers =
  puškaři, tranchée = zákop, rempar = val, bastion = bašta, gabbions = šancovní koše, guet = stráž, escoutes =
  naslouchací hlídka, uiuandiers = markytáni, saccomants / uallets = čeledíni, bagage = zavazadla, garnison =
  posádka, solde = žold, gaiges = služné, pas = krok, lieue = míle.
- **Nadpisy:** úroveň 1 = titul, obsah, předmluva vydavatele, Proeme, třetí kniha („S'ensuit le tiers liure“) apod.;
  úroveň 2 = kapitola – `cs` vždy končí „Kapitola I.“ (ne „Kap.“, „Chap.“); úroveň 3 = drobné nadpisy (oslovení
  konetábla na 281r, nadpis obrazce na 082v). „Fin du premier / second liure“ = samostatný odstavec „Konec první /
  druhé knihy.“
- **Citáty** s marginálními uvozovkami » na každém řádku: v `de` jen « » na začátku a konci citátu (tak to má dávka V).
- `{Termín}` jen u hesel glosáře, při prvním výskytu na stránce, tvar přesně podle `de`. Doplň `{}` tam, kde nové
  heslo glosáře (kaprál, velitel družstva, světnice, stradiot, halapartník, voj, generální místodržitel …) zatím
  označené není.

## Na co se zaměřit
- Porovnej každý blok `cs` s `de` (posuny významu, zápory, slovesné vazby, čísla – římské číslice tisku arabsky).
  Sporná čtení `de` ověř ve skenu (návod v `ZADANI_AGENTUM.md`, id stran v `zdroje/ocr_erara/ids.tsv`).
- Plynulost: rozdělit přetížená souvětí, přirozený slovosled, méně opakování; zachovat autorovu 1. osobu a tón rádce.
- Návaznost: první blok s `pokracovani: true` musí gramaticky navazovat na konec předchozí strany (přečti ji).
- Poznámky: zpřesnit, zbytečné vypustit, neopakovat glosář. Sporná místa ze zpráv překladatelů (`preklad-<X>.md`
  tvé dávky) rozhodni, kde to jde.
- Neměň `overeno_clovekem` (zůstává `false`). Po kontrole `stav: zkontrolovano`. Ukládej stranu po straně. Poznámky
  s „: “ piš jako `|-` blok nebo v uvozovkách.
- Na konci spusť `python -I nastroje/over_strany.py knihy/dubellay-1553 <tvoje strany> --prisne` (0 chyb) a
  `python -I nastroje/over_glosar_odkazy.py knihy/dubellay-1553` (u tvých stran 0 nefunkčních odkazů – pokud
  přidáš `{tvar}`, který glosář nezná, odstraň závorky nebo použij tvar, který zná). Napiš zprávu
  `zdroje/kontrola/revize-<dávka>.md` (co jsi změnil, rozhodnutá a dál sporná místa, tiskové chyby, návrhy do glosáře)
  a vrať shrnutí do 10 řádků.
