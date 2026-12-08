# Lhor 1569 – dávka A (textové strany): titul, venovani-1–5, 001r, 001v, 027r, 027v, 034r, 034v, 035r

Všech 13 stran má `stav: prelozeno` a `overeno_clovekem: false`. Originál jsem přepsal z OCR BSB a každou stranu
opravil podle skenu (1100 px, sporná místa jako výřezy v nativním rozlišení). `over_strany.py … --prisne`: 0 chyb,
1 varování (titul, blok 5 „M. D. LXIX.“ / „M. D. LXIX. [1569]“ – nepoměr délek je tu v pořádku, stejně jako u Lochnera).

## Obsah
- **titul** (sken 7): název, rozdělení na deset knížek, zmínka o „vyznačených šicích“ (rozkládací tabule v příloze),
  tiskař Sebald Mayer v Dillingenu, císařské privilegium, 1569.
- **venovani-1–5** (skeny 9–13): věnování Sebastianu Schertlinovi von Burtenbach. Dosavadní knížky o válečných řádech
  neříkají, jak rychle sestavit čtvercový a trojúhelníkový šik. Lhor to sestavil jako kompendium pro ty, kdo neumějí
  odmocňovat. Posledních šest knížek pak slouží k „odlomení“ pochodového šiku při napadení na pochodu. Datováno ve Vídni
  7. 1. 1569, podpis Hanns Lhor, Arithmeticus. Celé věnování je v tisku jediný odstavec (strany 2–5 mají `pokracovani: true`).
- **001r–001v**: výklad první knížky (čtvercový šik z daného počtu, po 50 až do 50 000; sloupce praporce / knechti /
  řada / křídla). Příklad 1250 → 35 v řadě, 25 do křídel.
- **027r–027v**: druhá knížka (obráceně: 9–224 v řadě → potřebný počet; ke křídlům nezbývá nic). Příklad 21 → 441.
- **034r–034v**: třetí knížka (trojúhelníkový šik, 50–50 000; sloupec 3 = první, nejširší řada). Příklad 300 → 24, 23 … 1.
- **035r**: jen obrazec – trojúhelník z 300 kroužků; výřez uložen do `obrazky/obrazec-83.jpg` (1000 × 1007 px, q 78, 127 kB,
  bez ornamentu pod ním).

## Ověření autorových příkladů
| Příklad | Výpočet | Výsledek |
|---|---|---|
| 1250 mužů → 35 v řadě, 25 do křídel (001v) | 35² = 1225, 1250 − 1225 = 25; 36² = 1296 > 1250 | sedí |
| 21 v řadě → 441 (027v) | 21² = 441 | sedí |
| 224 v řadě = „přes 50 000“ (027r) | 224² = 50 176 | sedí |
| 300 v trojúhelníku → 24 v první řadě (034v, 035r) | 24 · 25 / 2 = 300; obrazec ověřen: 24 řad, první 24 kroužků, poslední 1 | sedí |

## Sporná místa a čtení podle skenu
1. **venovani-1, adresa, 1. řádek** „Dem Edlen vnnd“: horní polovina písmen je odřená a papír přehnutý. Čtu podle zbytků
   písmen a obvyklé formule (Edel vnd Gestreng). V poznámce.
2. **venovani-1** „mein erhebene beflissne dienst“: v tisku je zřetelně *erhebene*, smyslem *ergebene*. Ponecháno,
   v poznámce vyloženo jako tisková chyba („oddané“).
3. **venovani-2, 1. řádek** „etliche [verst]endige an das Liecht geben“: levou část řádku zakrývá přelepená oprava papíru.
   *etliche* dokládá kustoda na sken 9, *verst-* je odhad podle šířky mezery (asi 10 znaků) a smyslu („znalci“). Je
   v hranatých závorkách a vysvětleno v poznámce. Šlo by porovnat s jiným exemplářem (VD16 L 1474).
4. **venovani-2** „derselben noch wenig oder vil diß Kriegsvolcks zů geben oder abbrechen solle (nit) begriffen“:
   *noch* chápu jako *nach* („podle toho, je-li lidu málo nebo mnoho“) a *(nit)* jako zápor k *begriffen*. Přeloženo
   „… přidat nebo ubrat. [není v nich obsaženo]“.
5. **venovani-3** „zů Roß oder Fůß“: u ve slovech *zů* / *Fůß* má v tisku nadepsaný kroužek, ponecháno *ů*. Stejně
   je tomu na 001r („fůß“).
6. **001v** „in der fördern linien gegen den 35. Mann vber bleiben 25.“: *fördern* („přední“) neodpovídá, smyslem jde
   o čtvrtý sloupec (Flügel). Nejspíš jde o chybu za *vierdten*. Přeloženo doslova „v předním sloupci“, s poznámkou.
7. **027v** „sihet er alßbald in derselben lini“: tady *lini* znamená řádek tabulky, ne sloupec. Přeloženo „na tomtéž
   řádku“, s poznámkou.
8. **034r** *driecketen* (OCR „drieckeren“) a *drieckete*: ověřeno ve výřezu. *Kriegßuocks* je v tisku chybně (bez l),
   ponecháno, s poznámkou.
9. **Zkratky:** *wañ, Mañ, mañ, hieriñ, stehē, geuiertē, liniē, deßgleichē, gůtē, begegnē, Schlachtē, hienebē* jsem
   rozepsal na -nn/-en. *vñ* → *vnnd*, *od'* → *oder*, *dz* → *das*. *komē* (001r, 001v) → *kommen*.

## Terminologická rozhodnutí
- **Feldoberster (001v)**: zadání uvádí „nejvyšší polní hejtman“, ale sloučený glosář řadí *Feldoberster* k heslu
  **polní hejtman** a „nejvyšší polní hejtman“ má u tohoto tvaru v seznamu zakázaných variant (✗). Držel jsem se glosáře:
  „polní hejtman {Feldoberster}“. *Feld General Oberster* ve věnování (venovani-4) = „nejvyšší polní hejtman {General Oberster}“
  (tvar *General Oberster* glosář má). **K rozhodnutí:** sjednotit `kniha.yaml`/ZADANI s glosářem, nebo pro Lhora přidat
  výjimku v `knihy/lhor-1569/glosar.yaml`.
- *hauffen* (Kriegsvolcks) = „houf“, bez `{…}`. Glosář totiž *Hauffen* řadí k heslu „šik“, kdežto tady jde o houf válečného lidu.
- *Rath* (Schertlinův titul) = „rada“, bez `{…}`. Glosář má *Rath* pod „válečný rada“, Schertlin byl ale císařský rada.
- *Quatrat, Driangel, quatrirt, Demonstrationes, Præcepta, linie* zůstaly bez `{…}`, protože v glosáři nejsou
  (podle ZADANI se `{…}` dává jen u hesel glosáře). Vysvětluji je v poznámkách.
- *E. gestrengsam* = „Vaše Statečnost“ (Euer Gestrengheit), *E. G.* = „Vaše Milost“, *Röm. Kay. May.* = „Jeho římské
  císařské Veličenstvo“, *Freyheit* = „privilegium“, *Arithmeticus* = „počtář“ (s poznámkou).

## Návrhy do glosáře (knihy/lhor-1569/glosar.yaml nebo jazyky/de.yaml)
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| ctvercovy-sik | čtvercový šik | quatrirte Schlachtordnung, quatrirten Schlachtordnungen, geuirte Schlachtordnungen, geuierdte Schlachtordnung, geuirte Schlacht, geuierten schlacht, Quatrat | útvary | šik se stejným počtem mužů v řadě i řad; počet v řadě = celá část druhé odmocniny |
| trojuhelnikovy-sik | trojúhelníkový šik | drieckete Schlachtordnung, driecketen Schlachtordnung, drieckete Schlacht, Driangel, Driangels | útvary | první řada nejširší, každá další o jednoho méně; n(n+1)/2 mužů |
| odlomit | odlomit | abbrechen | taktika | rozdělit dlouhý pochodový šik v dané řadě na díly a postavit je vedle sebe do čtvercového šiku (Lhor, knížky 5–10) |
| sloupec | sloupec (tabulky) | linie, linien, lini | ostatní | jen u Lhora (*linie herab*); jinak se v glosáři linie týká opevnění |
| polni-hejtman (výjimka) | nejvyšší polní hejtman? | Feldoberster | hodnosti | rozhodnout podle bodu Feldoberster výše |

## Osoby a místa pro rejstřík
- Sebastian Schertlin von Burtenbach (1496–1577), tisk *Schärtel zů Burtenbach* – adresát věnování.
- Hanns Lhor, *Arithmeticus* – autor.
- Sebald Mayer (zemř. 1576), tiskař v Dillingenu (*Sebaldum Mayer*).
- Místa: Dillingen (*Dilingen*), Vídeň (*Wien*), Burtenbach.
