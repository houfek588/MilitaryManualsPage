# Junghans 1611 – revize R3: strany 013–027 (skeny 37–51)

Všech 15 stran je `zkontrolovano`. Každá byla přečtena ze skenu celá (tři pruhy na stranu, s. 26–27 pět zvětšených pruhů)
a porovnána s `de`. Přepis byl kromě jednoho místa v pořádku. `over_strany.py --prisne`: 0 chyb, 3 planá varování
(s. 15, 16, 19: skutečné slovo *fein*). `over_glosar_odkazy.py`: v dávce žádný nefunkční odkaz.

## Opravy
| Strana | Před → po | Důvod |
|---|---|---|
| 013 | mistr dělostřelectva → zbrojmistr (nadpis i text) | glosář: *Artlereimeister* = zbrojmistr; doslovný význam je v poznámce |
| 013 | krumpáče kalené ocelí → s ocelovým ostřím; „vymyslet dovednosti“ → „způsoby, jak se ubránit“; „úřad od vrchnosti“ → „zřízený vrchností“; vazby kolem zátravek a vrhání ohně | *von Stahl gescherfft*; germanismy |
| 014 | „nechali ho projít“ → „prohlédli a prošli“ praporec | *besehen vnd durchziehen* má stejný podmět |
| 015 | „a že smí dosáhnout [vyslyšení své] přímluvy“ → „hájit, co je po právu a čeho může přímluvou dosáhnout“ | *was billich ist / vnd vorbit erlangen kan* |
| 015 | „být často proti nim“ → „stát téměř proti nim“ | *fast* = téměř |
| 017 | „mistrem hejtmana, který…“ → „takového hejtmana, který…“ | vztažná věta je omezovací |
| 018 | „za ty či ony [velitele] uznala“ → „v tom či onom úřadě uznala“ | *vor diese oder jene erkennen* |
| 019 | kuchař ve vývařovně → vývařovník | stylistika |
| 020 | dvakrát „před nepřítelem“, nejasný podmět „chtěli“, „na náměstí“ → „na veřejném prostranství“ | stylistika, *auff dem Platz* v ležení |
| 021 | nejvyšší poručík → podplukovník | ZADANI_REVIZE (*Oberster Leytenampt*) |
| 021 | rozkaz „brát, ne však jinde“ → „a nebere se jinde“ | *nimpt* už na rozkazu nezávisí |
| 021 | `de` Kriegs leut → Kriegsleut | slovo rozdělené koncem řádku |
| 022 | krajiny „nám kdysi i nedávno odňaté“ → „stále znovu odnímané“ | *vor vnd vor* = *für vnd für* (dokládá Kirchhof 1602, s. 95) |
| 022/23 | „s plným výkonem“ → „s plným oprávněním“ | viz sporná místa |
| 023 | „přijde nebo požádá, aby směl verbovat“ → „požádá nebo osloví [vás] kvůli najímání“ | *anlangen* = požádat |
| 024 | polní pán → válečný pán {Feldtherrn} | ZADANI_REVIZE |
| 024 | panské zlaté {Gülden} → {Herrn Gülden} | nové heslo; poznámka vypuštěna |

Doplněné závorky (10): {Lehnung} s. 15 a 18, {Gemeinwebel} 17, {vnterfendrich} 18, {Hurenwebel} 20, {Klauditgen} 21, {Kriegsraht} 22,
{Feldtherrn} a {Herrn Gülden} 24, {Gartbrüder} 25.
Poznámky: 4 vypuštěny (15 Lehnung, 17 verteiben, 21 ironie, 24 Herrn Gülden), 2 nové (22 *vor vnd vor*, 27 Georg z Holle), 14 upřesněno.

## Zadané kontroly
- **Úřady.** Führer zastupuje knechty a mluví za ně před veliteli; Gemeinwebel je pomocník velitelů, ne mluvčí; Hurenwebel dostává úřad
  jako zaopatření zmrzačeného; Rumormeister zasahuje u rvaček, ohně a povodně. Podměty v překladu souhlasí s tiskem. Stockknecht stojí
  v nadpisu a v závěru oddílu, jinak text říká Klauditgen a Steckenknecht; jde o tutéž osobu.
- **Služební list Rudolfa II.** Císař jmenuje hraběte N. a dává mu moc; žádost o průchod a verbování míří k sousedním vrchnostem; plukovník
  a hejtmani nesmějí verbovat bez vědomí místní vrchnosti; příjezdné 20 říšských tolarů na koně, běžné 1 říšský tolar na pěšího; žold
  4 panské zlaté po 60 krejcarech, měsíc 30 dní. Datum 13. července [15]98 ověřeno ve zvětšení.
- **Služební list profouse.** Arnošt Bavorský přikazuje profousovi objíždět zemi a zajímat, úředníkům pomáhat mu; 13. května [15]87.
- **Součty 1598.** Koně 10 400 souhlasí. Pěchota: položky 66 000, tisk 52 500. Rozdíl je přesně 13 500, takže „Peische 15000“ je zřejmě
  chyba za 1500; poznámky podle toho upraveny.
- **Součty 1558.** 7000 souhlasí; nizozemské roty 2500 proti 2400 („250“ za 150); celá jízda 16 000 souhlasí; celek 62 400 vychází při
  300 mužích na praporec (tisk sílu praporce Němců neudává).
- **Jména 1558.** Ve Fronsbergerovi obdoba není. Je u Solmse 1559, 7. kniha, list 11 (soupis 1554, „Benden Reutter“): potvrzuje výklad
  *Bende* = ordonanční roty i čtení Aarschot, Boussu, Morbecque, Arenberg, Mansfeld, Eberstein, Bemelberg.

## Sporná místa
- **022/23** „mit vollem | zoge ein völlige Macht vnd gewalt gegeben“: čtení je jisté (i v kustodě). Vykládám jako chybu za „mit vollem
  Fuge“ (s plným oprávněním), protože sedí pád i ustálený obrat; druhá možnost je „vollenzogene“. Úsudek, uvedeno v poznámce.
- **026** „Peische“ – neurčeno; „Lidhawer“ – Litevci, nebo jméno velitele; „Sältz“ – pravděpodobně Sulz.
- **026** „Chanstuerda Bemeren“ snad Beveren, „Callain“ snad Lalaing – jen v poznámce jako možnost, v textu podoba tisku.
- **027** „Neuß“ snad Roeulx (u Solmse „Röß“); „Graff Wilhelm von Naisse / Printz in Germanien“ pravděpodobně Vilém Oranžský;
  „Georg von Hall“ pravděpodobně Georg z Holle (z obecné znalosti, v pramenech neověřeno). Burchhard, Nerlian, Quest von Rindin,
  Neuroda, Grupperberg, Grunwel a Walradt neurčeni.
- **016** „die jhn fügen helffen“ a **018** „Schaffyrer“: čtení jisté, výklad jen pravděpodobný (poznámky zůstaly).
- **021** „erblichen Landt oder Feldtgalgen“: skvrna u začátku slova, *erblichen* je ale ve zvětšení čitelné.
- **176** (cizí dávka) má v překladu „nejvyšší poručík“; prověřit podle ZADANI_REVIZE.

## Návrhy do glosáře
- `ubytovaci-listek`: ubytovací lístek ← Ballet, Balleten, palleten; kategorie zold. Dnes tyto tvary vedou na *propustka*, což je zde špatně;
  proto jsou na s. 14–16 a 19 bez `{}`.
- `pacholek-zalarnika`: pacholek žalářníka ← Stockknecht; kategorie pravo.
- `cestna-rota`: čestná rota ← Edelrotte, Edel Rotten; kategorie jednotky.
- `komisni-reznik`: komisní řezník ← Commißmetzler, Commißmetzlern; kategorie zasobovani.
- Tvary k heslům: zbrojmistr ← Arkoleymeister; podplukovník ← Oberster Leytenampt; válečný rada ← Kriegesräthen, KriegesRaht.
- Heslo *obecní šikovatel*: poznámka o mluvčím obce na tuto knihu nesedí (s. 17); *vůdce*: doplnit úlohu mluvčího knechtů (s. 15).
