# Revize R1 – Lhor 1569: titul, věnování, výklad knížek 1–3, první strany tabulek 1–3

16 stran: `titul`, `venovani-1` … `venovani-5`, `001r`, `001v`, `027r`, `027v`, `034r`, `034v`, `035r`, `002r`, `028r`, `036r`.
Všechny mají `stav: zkontrolovano`, `overeno_clovekem: false`. Každá textová strana byla porovnána se skenem BSB
(1100 px, sporné místo výřezem v nativním rozlišení). Tabulky 002r, 028r a 036r jsem ověřil přepočtem všech
20 řádků na výřezu.

Kontrola: `over_strany.py … --prisne` → 0 chyb, 1 varování (titul, blok 5 „M. D. LXIX.“ / „M. D. LXIX. [1569]“ –
nepoměr délek je tu v pořádku). `over_glosar_odkazy.py knihy/lhor-1569` → 0 nefunkčních odkazů ze 109.

## Opravy po stranách
| strana | přepis `de` | překlad / terminologie / poznámky |
|---|---|---|
| titul | *Freyheit* → *Freyhelt* (podle tisku, viz sporná místa) | „nakreslených“ → „vykreslených“ šicích; v pozn. 3 je uvedena tisková chyba |
| venovani-1 | bez změny (ověřeno) | v pozn. 1 je odkaz [[072r]] |
| venovani-2 | bez změny | *Ordnung der Schlacht* = „při sestavování šiku {Schlacht}“ (dříve „při šikování k bitvě“); *Quatrat* = čtverec {Quatrat} (dříve „kvadrát“); doplněn odkaz {Driangels}; zdvojené „přece … však“ odstraněno; *abbrechen* = „odlomit {abbrechen}“ (dříve „ubrat“) a nová pozn. 4 vykládá *noch* = *nach*, *abbrechen* = ubrat přebytek a *(nit)* |
| venovani-3 | bez změny | drobná stylistika („podjal toho, sestavil to …“) |
| venovani-4 | bez změny | *dises Büchlin … Dediciren*: chybné „touto knížkou připsat“ → „tuto knížku věnovat a připsat“; doplněn odkaz {abbrechen}; dvě poznámky jsem smazal (výklad pojmu odlomit dává heslo glosáře, druhá nic nevysvětlovala) |
| venovani-5 | bez změny | pozn. 2 zmírněna („Bližší údaje o autorovi nejsou známy.“) |
| 001r | bez změny | *die quatrirten oder geuirte Schlachtordnungen*: přeloženo v množném čísle („kvadrátní čili čtvercové šiky“); „jak silný lidem je některý velitel“ → „kolik lidu který velitel {beuelchshaber} má“; doplněn odkaz {Schlacht} („co se do šiku nehodí“) |
| 001v | bez změny | doplněn {Schlacht}; *in der fördern linien* = „v dalším sloupci“ (dříve „v předním“) a pozn. 1 upravena: *förder* = další, následující (srov. *fürder*), nejde nutně o tiskovou chybu |
| 027r | bez změny | stylistika; pozn. 1 upřesněna (4. sloupec je bez nadpisu) a odkazuje na [[028r]] |
| 027v | bez změny | *zů ruck gegen vber*: „vzadu naproti“ → „naproti, o sloupec zpět“; doplněn {Schlacht} |
| 034r | bez změny | nadpis přeložen věrněji: „Třetí knížka o šicích {Schlachtordnungen} do trojúhelníku {Driangels}“; „s 300 muži“ → „na 300 mužích“ |
| 034v | bez změny | doplněn {drieckete Schlacht}; „nejprve přijde“ → „vpředu … se postaví“ (*zů forderst … an zustehn*) |
| 035r | – | v popisu jsem škrtl „rovnoramenný“. Ověřeno: 24 řad, v první 24 kroužků, v poslední 1 |
| 002r, 028r, 036r | – | popis sloupců odpovídá výkladu (001r, 027r, 034r) a do popisu je doplněn odkaz na stranu s výkladem; 002r: doplněno „u 900 nulou“ |

## Tabulky – ověření
- **002r (sken 17):** 50–1000, praporce 1 (u 400) a 2 (u 800). Všech 20 řádků odpovídá ⌊√N⌋ a zbytku. Ve sloupci
  Flügel je u 100 a 400 pomlčka, u 900 nula. Výřez je úplný.
- **028r (sken 69):** Glid 9–28, Knecht 81–784 (= Glid²), praporec 1 u 400. 4. sloupec je bez nadpisu a prázdný.
  Výřez je úplný.
- **036r (sken 85):** 50–1000, praporce 1–2. Přepočet n(n+1)/2 potvrzuje dvě chyby, které už popis uvádí: u 50 je
  vytištěno 10 / 0 (správně 9 / 5) a u 800 Glid 38 (správně 39, zbytek 20 sedí). Ostatní řádky sedí, příklad
  300 → 24 / 0 je v 6. řádku. Výřez je úplný.

## Sporná místa (k rozhodnutí)
1. **titul, „Mit Röm. Kay. May. Freyhelt.“** – na výřezu v plném rozlišení má čtvrté písmeno od konce dřík až do
   výšky dotahů, takže se čte *Freyhelt*, ne *Freyheit* (OCR čte totéž). Podle § 2 jsem tiskovou chybu do `de` převzal
   a zmínil ji v poznámce. Pokud jde jen o poškozenou literu *i*, vrátit *Freyheit*.
2. **venovani-2, *abbrechen*** – jde o obecné „ubrat (přebytek)“ (protiklad *zů geben*), ne o technické odlomení
   pochodového šiku. Podle zadání je tu „odlomit {abbrechen}“, význam vysvětluje poznámka. Alternativa je
   „přidat, nebo ubrat“ bez odkazu.
3. **venovani-2, „etliche [verst]endige“** – čtení se nemění (začátek řádku zakrývá oprava papíru, viz pozn. 1).
   Ověřit by to šlo jen na jiném exempláři.
4. **001v, *in der fördern linien*** – čtu „v dalším sloupci“ (*förder* = další), ne jako tiskovou chybu za *vierdten*.
   Smysl je v obou případech stejný (4. sloupec Flügel).

## Návrhy do glosáře (needitováno)
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| trojuhelnik (doplnit) | trojúhelník (šik) | + Driangels, drieckete, driecket | útvary | chybí `pozn`: „Šik, v jehož první řadě stojí n mužů a v každé další o jednoho méně, celkem n(n+1)/2; Lhor 1569, knížky 3–4.“ Pak lze zkrátit pozn. 3 na venovani-2 a pozn. 3 na 034r |
| ctverec (doplnit) | čtverec | Quatrat, Quadrat | útvary | chybí `pozn`, např.: „U Lhora čtvercový šik se stejným počtem řad jako mužů v řadě (srov. šik čtvercový co do mužstva).“ |
| sik (tvary) | šik | + geuirte Schlacht, geuierten schlacht, geuierdte Schlachtordnung, driecketen Schlachtordnung | – | tvary z textu Lhora (odkazy teď stojí jen na *Schlacht* / *Schlachtordnung*) |
| sloupec | sloupec (tabulky) | linie, linien, lini | ostatní | podle zadání bez odkazu; heslo jen kdyby bylo potřeba do rejstříku |

**Rejstřík:** Sebastian Schertlin von Burtenbach (tisk *Schärtel zů Burtenbach*), Hanns Lhor (*Arithmeticus*),
Sebald Mayer (*Sebaldum Mayer*), Otto Truchsess z Waldburgu (jen v poznámce); místa Dillingen (*Dilingen*),
Vídeň (*Wien*), Burtenbach.
