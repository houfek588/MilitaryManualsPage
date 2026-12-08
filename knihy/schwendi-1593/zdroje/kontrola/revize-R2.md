# Revize – dávka R2 (str. 014–033, skeny 24–43)

Všech 20 stran má po revizi `stav: zkontrolovano`, `overeno_clovekem: false`. Každou stranu jsem porovnal s OCR a se skenem
(1000 px). `over_strany.py … --prisne`: 0 chyb, 0 varování. `over_glosar_odkazy.py`: v dávce 0 nefunkčních odkazů
(3 nefunkční odkazy v knize jsou na str. 100, 103 a 105, tedy mimo dávku).

Překlad T2 byl kvalitní. Párování odstavců podle tisku sedí, slova přes hranici stran jsou na správných stranách
a žádný text nechybí. Opravy jsou proto většinou drobné.

## Opravy

| str. | druh | změna |
|---|---|---|
| 014 | přepis | „Dann das wäret“ → **währet** (sken) |
| 016 | poznámka | pozn. 2 (Kay. Maiestat): místo jistého „Maxmilián II.“ nyní „za Schwendiho služby Maxmilián II., pak Rudolf II.; přesné datování rozpravy není známo“ |
| 017 | překlad, termíny | „kleine Anlehen“: „malými půjčkami“ → „malými zálohami na žold {Anlehen}“ (shodně se str. 18–19); „eben so billich vnnd gern“ → „stejně ochotně a rád“; doplněny {Mercatantern}, {Befehlsleut} |
| 018 | přepis, překlad | „wäret“ → **währet** (sken); „verliderlichet“: „zpustošil“ → „zanedbáním zničil“ |
| 019 | termíny | {Anlehen} |
| 020 | přepis, termíny | „Befelchhaber“ → **Befehlhaber** (sken, ř. 8) i v `{}`; {Feldherrn} |
| 021 | termíny | {Feldtherr} |
| 022 | termíny | {Gegenreuerß} |
| 023 | přepis, termíny | „gottslästeren. Item“ → „gottslästeren / Item“ (virgule podle skenu); {Articulsbrieff}, {Feldherrn}, {Mercatantern} |
| 024 | termíny | nadpis: „Generálporučík {General Leutenant} …“; {Feldtobersten} |
| 025 | přepis, překlad | „Stätt belägern“ → „stätt“ (sken); „spravovat pole“ → „spravovat polní vojsko“ |
| 026 | překlad, termíny | „Deß Feldtherrn Bestallung vnd Vnterhalt“ (plat podle úřadu a původu) → „Služné a vydržování“, bez odkazu (podle ZADANI_REVIZE); {Bestallung} přesunuto k „služebním listem“ (služební list s instrukcí); {Feldtoberst}, {Feldtherr} |
| 027 | překlad, termíny | „řízení pole“ → „řízení vojska v poli“; {Feldtherren}, {Feldtobersten} |
| 028 | termíny | {Feldtoberst} u prvního výskytu, druhé {Feldoberst} odstraněno; {Feldherrn} |
| 029 | termíny | {Feldherr} |
| 030 | termíny | {Feldtoberst} u prvního výskytu, druhé {Feldtoberster} odstraněno; {Feldtherr} |
| 031 | termíny | {Feldtherr}, {Feldtzeichen} |
| 032 | termíny, poznámka | {Articul Brieff}, {Capitan der Iusticia}; z pozn. 1 vypuštěno nedoložené „jemuž podléhal i trén“ |
| 033 | překlad, termíny, hranice | „mezi 10 nebo 5 dělky“ → „po 10 nebo 5 dělkách“; {Falkonötlin}, {Feldherr}; „Vojevůdce má **být** spolu s polním maršálkem …“, aby věta gramaticky navázala na str. 034 („… sám přítomen zakládání ležení a dobře si prohlédnout …“) |

## Hranice dávky
- **013 → 014**: 013 končí celým odstavcem, 014 začíná novým odstavcem s odsazením. Návaznost je v pořádku.
- **033 → 034**: DE navazuje („Zeugmeister /“ | „etwan auch dem Wagenburgmeister …“). Česká věta potřebovala „být“. Doplnil jsem ho na
  str. 033, takže str. 034 není třeba měnit.
- Uvnitř dávky jsem prověřil přechody 15/16, 16/17, 17/18, 18/19, 19/20, 20/21, 22/23, 25/26, 26/27, 27/28, 28/29, 29/30, 30/31 a 32/33.
  Všechny jsou v pořádku. Na 029/030 je český přísudek („aby na něho tolik nepadla nelibost“) přesunutý ze syntaktických důvodů na str. 029.
  Závorka uvnitř věty přitom pokračuje na str. 030, což je přijatelné.

## Sporná místa (k rozhodnutí)
1. **str. 018** „Darvmb soll **durch sie** in der Bestallung dieser Puncten halben gute Fürsehung beschehen“. Není jasné, k čemu se
   „sie“ vztahuje: k jezdcům, ke komisařům, nebo k válečným pánům. CS (ponecháno): „Proto je třeba kvůli těmto bodům učinit
   v **jejich** služebním listu dobré opatření.“ Alternativa bez výkladu: „Proto se má z jejich strany ve služebním listu
   kvůli těmto bodům učinit dobré opatření.“
2. **str. 033** „Stücklein oder Falkonötlin / **die sich vberwerffen**“. Ponechána nejistá poznámka (přehodit přes vůz/překážku,
   nebo otočit na podstavci). Možné je i „které lze snadno převrátit / obrátit“. Rozhodnutí nechávám na odborníkovi.
3. **str. 033** „so theilt **mans** vnter die Reißwägen eyn“. Překladatel doplnil „[dělka]“, výklad je pravděpodobný, ale ne jistý
   (může jít i o „celé ležení“).
4. **str. 024** Nadpis „Folgen die Empter deß Kriegs.“ (menší písmo, nadřazený všem kapitolám o úřadech) má stejně jako následující
   nadpis kapitoly úroveň 2. Rejstřík ho neuvádí. Ponecháno, případně ho lze změnit na úroveň 1.
5. **str. 023** {Reutter Recht} odkazuje v glosáři na obecné heslo *soud*, ne na nové heslo *jezdecký soud*. Odkaz funguje,
   ale vede na obecnější heslo (viz návrh níže).
6. **str. 016** „gebrauch sich **nun** seiner Ritterschafft“: na skenu to může být i „num“. Ponecháno „nun“ (= nur).
7. **str. 014** „machts doch **ber** Außgang“ (= der), **str. 024** „ein **guster** Verstandt“, **str. 023** „salua quardia“
   a **str. 033** „Streiwägen“ jsou tiskové chyby. Ponechány podle tisku, jak rozhodl překladatel.

## Návrhy do glosáře
| tvar z tisku | heslo | pozn. |
|---|---|---|
| Reutter Recht | jezdecký soud | přesunout z hesla *soud* do *jezdecký soud* (str. 23) |
| Kriegsarticul | artikulní list / válečné artikuly | str. 21; nyní bez `{}` |
| Rittermeister | rytmistr | str. 21; nyní bez `{}` |
| Stücklein, Stücklin | dělko (k *dělo*) | str. 33 |
| Doppelhaken | dvojitá hákovnice | str. 32–33 |
| Hakenschützen | střelci z hákovnic | str. 32 |
| Kriegsraht (sbor) | válečná rada | glosář má jen osobu *válečný rada* |
| Vnderregiment / Vnterregiment | nižší velitelství | str. 20–21, bez odkazu |

Osoby a místa pro rejstřík: žádná jmenovaná osoba. Zmínky: Kay. Maiestat (str. 16), Turci (str. 16, 31), „die alten Teutschen Völcker“ (str. 31).
