# Cataneo 1571 – překlad, dávka D (022r–030v)

17 stran ve stavu `prelozeno`; `over_strany.py --prisne`: 0 chyb, 0 varování; všechny `{termíny}` dávky vedou na heslo.
Text i každé číslo jsem četl ze skenu (pruhy `p/`, tabuli po zvětšených výřezech), OCR sloužilo jen k druhému porovnání.

## Obsah
- **022r–022v, 023r, 024r–024v:** třetí způsob pochodu (manipul za manipulem), obrazce 24–28, výpočet manipulů, složení šiku.
- **024v–025v:** rukávy a rohy arkebuzírů, obrazce 29–31; poměr střelců a pikenýrů 2 : 1, třetina pikenýrů ve zbroji.
- **026r–026v:** jízda po bocích rukávů, obrazce 32–35.
- **027r–030v:** obsazení prostoru: měřený a běžný krok, prostor 40 × 30 kroků pro pikenýry, arkebuzíry a jízdu, obrazce 36–43; závěr rozhovoru.

## Chyby tisku a výpočtů
Všechny výpočty na 024r–030v vycházejí; chybné je jen číslo na 029v. V `de` je ponechán tisk.
| Strana | Tisk | Správně | Kde vysvětleno |
|---|---|---|---|
| 023r | číslo listu 20 (perem přepsáno na 23) | 23 | pozn. 1 |
| 023r | obrazce 25 a 26 mají 19 manipulů (2 celé ve zbroji + 17) | podle 024r 21 (2 + 18 + 1); vnitřek obrazce 27 má správně 19 pruhů | pozn. 2 |
| 029v | „piedi 45, per lungo“ | 4 stopy (027r; počítá se 200 : 4 a 150 : 4) | pozn. 1 |
| 029r | odkaz na obrazec 38 u obestavění čela, týlu i boků | patrně 39 (38 ukazuje jen boky) | pozn. 2 |
| 024r | tuttti | tutti | bez poznámky |
| 024v | archibugie/gieri (slabika dvakrát na přelomu řádků) | archibugieri | pozn. 2 |
| 025r | secon la volontà | secondo | pozn. 2 |
| 026r | stà bane | bene | pozn. 1 |
| 027v | msura | misura | pozn. 2 |
| 029r | Trigesima nona Figurai | Figura. | pozn. 1 |
| 030r | hnomini | huomini | pozn. 1 |

Přepočteno: 108 − 15 = 93; 93 : 5 = 18, zb. 3; 8 + 18 × 5 + 3 + 7 = 108; 40 a 30 kroků × 5 = 200 a 150 stop; 200 : 3 = 66, zb. 2; 150 : 7 = 21, zb. 3 (autor zbytek
neuvádí, pozn. na 028r); 21 × 66 = 1386; 21 × 550 = 11550; : 87 = 132, zb. 66; 550 − 132 = 418; 132 : 21 = 6, zb. 6; 424 : 60 = 7, zb. 4; 550 : 66 = 8, zb. 22;
200 : 4 = 50, 150 : 4 = 37, zb. 2; 37 × 50 = 1850; 200 : 5 = 40, 150 : 10 = 15, 15 × 40 = 600.
Kroky: 2 běžné = 1 měřený o 5 stopách; 80 a 60 běžných = 40 a 30 měřených. Obrazec 36 udává měřené.

## Sporná místa (úsudek)
- **022r** „Ne gli angoli, ouero à i due fianchi della battaglia“ → „v rozích, nebo na obou bocích šiku“: dokončení věty z 021r přes obrazce 23 a 24. V tisku začíná velkým
  písmenem bez odsazení. Blok má `pokracovani: true`, i když není na straně první; souvislost vysvětluje poznámka.
- **024v** „nel principio del libro, nell'vltimo del terzo modo“ → „na začátku knihy, v závěru [výkladu] o třetím způsobu“: patrně konec výkladu na 003v (oddělování mužstva ke
  střežení průchodu a šarvátkám). Stejný odkaz je na 021r.
- **025r** „& questo sarà volendo fare essa battaglia, con li suoi corni d'archibugieri“ → „To platí, má-li se šik stavět i se svými rohy“: vztahuji k délce rukávu; opora je na 025v
  (rukávy, které zastupují rohy, jsou delší než šik).
- **026r** „l'altra parte farà l'officio, come di sopra“ → „jejich druhá část“: druhá část lehké jízdy (šarvátky a průzkum).
- **026r/026v** popisek „Delle seguenti tre figure“ patří k obrazcům 33–35; přiřazení oddílů v popisech 026v z něj vychází, v obrazcích nápisy nejsou. Pořadí i velikost
  obdélníků odpovídají obrazci 32 a popisku.
- **027r** „natione“ → „národ“ (s poznámkou): mužstvo z jedné země.
- **027v** „nel mio libro di fortificationi“: mluví Alberico, ale za autora. Ztotožnění s *Opera nuova di fortificare, offendere et difendere* (Brescia 1564) je z obecné znalosti,
  v poznámce „patrně“; ve svazku je přivázán i *Nuovo ragionamento del fabricare le fortezze* (1571).
- **027v** „né veniranno“: čárka nad e je podle skenu šmouha v poškozeném místě, čtu „ne“.
- **027r** úsečka čtvrti stopy má na snímku stejnou délku jako na 007r (shodně 1148 px při šířce 1800).

## Obrázky
- Výřezy `obrazec-<id>` pro všechny obrazce 24–43 a pro čtvrtinu stopy (027r). U obrazců 30–32 je nadpis vysázen uvnitř kresby, proto na výřezu zůstal.
- 023r, 023r-b, 023r-c nejsou z `vyrez.py`: levá část snímku je přesvětlená a skript ji smazal, proto jsem vyrovnal pozadí (`<SCR>/D/tab.py`). Na 023r-c jsou
  bíle zakryté sousední obrazce 27 a 28 a nadpisy, které zasahují do obdélníku výřezu; samotná kresba je beze změny.
- Číslovky obrazců jsem sjednotil s dávkou C (čtyřiadvacátý, ne dvacátý čtvrtý).

## Návrhy do glosáře
| id | cs | tvary | kategorie | pozn |
|---|---|---|---|---|
| taborova-ctvrt | čtvrť (tábora) | quartiere, quartieri | taboreni | Díl tábora přidělený jednomu národu (027r). |
| narod-vojsko | národ (v žoldu) | natione, nationi | jednotky | Mužstvo naverbované v jedné zemi (027r). |

Kategorie ověřit podle existujících; v textu tyto tvary v `{}` nejsou. Chybějící tvary stávajících hesel: žádné. Nové osoby ani místa se v dávce nevyskytují.
