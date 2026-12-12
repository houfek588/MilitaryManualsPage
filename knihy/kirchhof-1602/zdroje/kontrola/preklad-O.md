# Dávka O – kirchhof-1602: strany 256–266 a rejstrik-1 … rejstrik-9 (skeny 268–287)

Přepis ze skenů HAB (OCR neexistuje) a překlad. Všech 20 stran má `stav: prelozeno`, `overeno_clovekem: false`.

Kontroly:
- `over_strany.py … --prisne`: 20 stran, 0 chyb, 2 varování (256 a rejstrik-5 „foll/ift/fein“ – falešný poplach, „fein“ je správně).
- `over_glosar_odkazy.py`: 0 nefunkčních odkazů v celé knize (dříve hlášené nefunkční odkazy na str. 188/189 z jiné dávky už zmizely).

## Obsah

- **256** – Kap. XXXVI (pokr.): výslech svědků, přísaha svědků, zápis výpovědí; strany sporu („Parten“).
- **257** – Kap. XXXVII „Schuldtrecht“ (soud o dluhy: civilní pře mezi vojáky, mírnější řízení bez profousa); kap. XXXVIII „Taxt vnd Gebür“ (sazby rychtáře, soudního písaře a soudního šikovatele).
- **258** – Sazebník poplatků v batzenech a zlatých; nadpis „Gerichtschreibers Accidentalia“ (vedlejší příjmy soudního písaře).
- **259–260** – „Zeugen vorgebieten“ (předvolání svědků); kap. XXXIX: rozsudek se nemá vykonávat ukvapeně (summum ius – summa iniuria; Mt 15,14 slepý vůdce slepých).
- **260–265** – Příběh z polního ležení před Schweinfurtem (1553): profous žaluje N. ze Schlüchternu, obhajobu vede Peter von Mellerstatt (dlouhá řeč na 262–264), pak Hans Rauffer von Ebern. Obžalovaný je zproštěn. Následuje „Nota.“ s ponaučením.
- **266** – „Beschluß“ (Závěr, nadpis úrovně 1): 2 K 3,5–6, „ENDE.“
- **rejstrik-1 … 9** – Abecední rejstřík „Register vber diese Kriegsbeschreibung“ (A–Z) jako bloky `seznam` po písmenech. V `cs` jsou odkazy [[NNN|N]] a „ibid.“ je převedeno na [[NNN|tamtéž]]. Hesla přecházející přes hranu strany mají `pokracovani: true` a poznámku.

## Sporná čtení a místa ověřená ve skenu / v textu knihy

- **258**: „Beklagien“ v tisku čteno jako „Beklagten“. V mezeře „Vom Vrtheil  de Parthey“ jsem doplnil „jede“ (poznámka).
- **259**: „fol. 234“ je odkaz na [[234|str. 234]] (sken 246).
- **262**: „wiltu“ je v tisku poškozené; „Häuptlent“ ponecháno podle tisku (= Häuptleut, poznámka).
- **264**: „Was diß vorgehendt begreifft“ – smysl nejasný, přeloženo volněji (poznámka). Uzavírací uvozovka řeči Petra v. M. chybí v tisku; v cs je doplněna.
- **rejstrik-2**:
  - Číslo „240“ je potřísněné; ověřeno na str. 240 (sken 252).
  - „Claudit“ ověřen na str. 56 (sken 68): žalářník „à claudendo“.
  - „wie lang die Fähnlein fliehen“ ověřeno na str. 113: „fliehen“ = vlát (rozvinutý praporec).
- **rejstrik-3**: „Henricus 2.“ ponecháno podle tisku (cs Jindřich II.). „Feldt bestellen 84“ – smysl (obdělávání polí?) neověřen.
- **rejstrik-5**: „Kriegsleut mit dreyen zu betriegen“ ověřeno na str. 81 (sken 93): žold, přísná kázeň, ustavičná činnost. Breune a Letz Fähnlein jsou nejistá (poznámky).
- **rejstrik-6**:
  - Číslo 182 (snad 184) je slabě otištěno.
  - Číslo 62 je poškozené, čteno podle návaznosti.
  - „Paßporten 210“ je potřísněné, čteno podle pořadí.
  - „Mum … ibi.“ ponecháno podle tisku (zkrácené „ibi.“).
- **rejstrik-7**:
  - „Rast tragen 113“ ověřeno na str. 113: praporec nese vždy jen jeden praporečník po jednu „rast“ (úsek pochodu).
  - „Rom gewonnen 136“ ověřeno: Sacco di Roma 1527 (str. 136); vypálení Říma Galy je na str. 13.
  - „Rechtsprechung … 259. 260“ a podřízené „Hiervon ein Historia … 261–265“ pokračuje v pravém sloupci; spojeno do jedné položky.
- **rejstrik-8**:
  - Heslo „Siphax vnd Hastrubal …“ je v tisku řazeno až za „Summarische“ (pod S); ponecháno.
  - „Statt Sust“ = Soest.
  - V „Stein auff die Wehr tragen / vnd Streichwehren versehen“ je tisk „Streich werhen“; přeloženo jako boční obrany.
- **rejstrik-9**: „Weinkeller im füttern“ ověřeno na str. 129 (Futter = pouzdro, přenosná bedna s víny). Rejstřík končí „ENDE.“ (KONEC).

## Terminologická rozhodnutí

- Schuldtrecht = **soud o dluhy**.
- Kriegsleute = **válečníci** (kniha.yaml).
- Kundtschafft: ve smyslu soudním = **svědectví** (podle glosáře).
- Feldtherr = válečný pán.
- Wehr (opevnění) = hradby.
- Brandtmeister = výpalný mistr (po doplnění glosáře).
- Hauffen: upřesnění koordinátora (vojsko / houf / šik) přišlo až po rejstrik-3. Tam zůstalo „celý houf {hellen hauffen}“ (heslo „Feldtherr … besichtiget den hellen hauffen“, 158–159); revize může změnit na „celé vojsko“. Na rejstrik-7–9 použito „houf“ (Scipio dělí lid na dva houfy; jak silný je houf), „trén poraženého vojska“ a „ztracený houf“.
- Salue Guarde = salva guardia; Ranzion = výkupné; Stilstandt = příměří; Stehendtrecht = stojící soud.
- Tagy, které over_glosar_odkazy hlásil jako nefunkční, jsem odstranil: {Winderlager}, {Landtknecht}, {langen Spiesen}, {Blinder Lerman}, {Verlohrner hauffen}, {Malefitzhändeln}.

## Návrhy do glosáře (knižní vrstva)

| id | cs | de (tvary) | kategorie | pozn. |
|---|---|---|---|---|
| soud-o-dluhy | soud o dluhy | Schuldtrecht, Schuldrecht | právo | civilní soud mezi vojáky (kap. XXXVII) |
| klaudit | klaudit (žalářník) | Claudit | hodnosti | profousův žalářník, „à claudendo“ (str. 56) |
| soudni-sikovatel | soudní šikovatel | Gerichtswäybel, Gerichtwäybel, Gerichtwaibels | hodnosti | |
| akcidence | vedlejší příjmy (akcidence) | Accidentalia | právo | poplatky soudního písaře (str. 258) |
| lancknecht | lancknecht | Landtknecht, Landtsknecht | hodnosti | tvar chybí v glosáři |
| zimni-lezeni | zimní ležení | Winderlager, Winderläger | tábor | v glosáři jen „Winterlager“ (→ ležení) |
| slepy-poplach | (tvary) | Blinder Lerman, blinde Lermen | | přidat skloňované tvary |
| ztraceny-houf | ztracený houf | Verlohrner hauffen | šik | |
| pravo-dlouhych-pik | právo dlouhých pík | langen Spiesen, Recht der langen Spiesse | právo | |
| hrdelni-vec | (tvar) | Malefitzhändeln, Malefitzhändel | právo | přidat tvar |
| letz-fahnlein | poslední praporec | Letz Fähnlein | prapory | význam nejistý (str. 154) |
| krvavy-praporec | krvavý praporec | Blut Fähnlein | prapory | |
| bezne-sance | běžné šance / aproše | Lauffschantzen | opevnění | |
| mum | mum (místo ke hře) | Mum | tábor | nejisté |
| rast | rast (úsek pochodu) | Rast | pochod | str. 113 |
| ranzion | výkupné | Ranzion, Rantzion | právo | |
| zoldnersky-jezdec | žoldnéřský jezdec | Solt Reuter | jízda | |
| gartujici-bratr | gartující bratr | Gartbrüder | hodnosti | toulaví nezaměstnaní lancknechti |
| breune | horečka hrdla | Breune, Bräune | lékařství | nejisté |

## Osoby a místa pro rejstřík

- **Osoby**:
  - Peter von Mellerstatt (obhájce)
  - Hans Rauffer von Ebern
  - N. von Schlüchtern (obžalovaný)
  - H. v. L.
  - Abraham
  - Martin Luther
  - Andreas Musculus
  - Philippe de Commynes
  - Scipio Africanus
  - Syfax, Hasdrubal
  - Laelius, Masinissa
  - Herodotos, Xerxes
  - Ezechiáš
  - Vespasián
  - František I.
  - Jindřich II. (Henricus 2.)
- **Místa**:
  - Schweinfurt (1553)
  - Schlüchtern, Ebern, Mellrichstadt (?)
  - Kassel
  - Calais
  - Diedenhofen (Thionville)
  - Ingolstadt
  - Gamala, Jotapata
  - Hadeln, Tecklenburg
  - Pikardie, Boulogne (Bolonien)
  - Plassenburg
  - Lichtenfels
  - Utika, Nové Kartágo, Kartágo
  - Řím (Sacco di Roma 1527; Galové)
  - Soest (Sust)

## Hranice dávky

- **255 → 256**: str. 255 (jiná dávka) končí celým odstavcem a 256 začíná novým odstavcem, takže bez `pokracovani`.
- **266**: konec textu („ENDE.“). Rejstřík začíná na rejstrik-1 nadpisem úrovně 1. Strany rejstrik-2, 3, 5–9 začínají blokem `pokracovani: true`; rejstrik-4 začíná novým písmenem G. Na rejstrik-2 → 3 přechází rozdělená položka („Feinde am Sturm … gefahr vermeiden“), vysvětleno v poznámce.
- Vady skenu: žádné chybějící ani zdvojené listy. Místy jsou skvrny (rejstrik-2: 240; rejstrik-6: 62, 182, 210).
