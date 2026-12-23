# Revize – dávka H (str. 121–138)

Všech 18 stran má `stav: zkontrolovano`. Přepis `de` přečten celý ve zvětšených pruzích hlavního skenu, str. 121 (horní polovina textu) a 122 i
ve druhém exempláři. `over_strany.py --prisne`: 0 chyb, 0 varování. `over_glosar_odkazy.py`: 2 nefunkční odkazy, oba čekají na
doplnění glosáře (viz níže). V dávce nejsou žádné obrazce.

## Počty oprav (37 míst; beze změny textu zůstaly 128, 131 a 136)
| Druh | Počet |
|---|---|
| přepis `de` | 0 |
| věcná oprava překladu | 4 (121, 134, 135, 137) |
| terminologie (velitel, markytán, pikenýři a halapartníci místo zbraní, odkazy) | 12 |
| čeština | 10 |
| poznámky (nové, zpřesněné, zkrácené) | 11 |

## Důležité opravy
| Str. | Změna |
|---|---|
| 137 | „rather with wisdome circumspectly to forsee **them** boldlie to fight“: „them“ je patrně tisková chyba za „then“ (= than; obě vydání). Dřívější „dohlížet, aby statečně bojovali [jiní]“ → „spíše moudře a obezřetně předvídat **než odvážně bojovat**“. Potvrzuje to následující věta (boj generála obci neprospěje) i marginálie; `de` beze změny, důvod v poznámce. |
| 134/135 | „euerie man occupieng a yard and halfe a quarter of pike“: „půl čtvrtiny [délky] píky“ bylo zavádějící (osmina délky píky by byla 0,72 yardu); nyní „z ní zabere yard a osminu“, tj. 1 1/8 yardu na řadu. 5,75 : 1,125 = 5,1 řady, souhlasí s textem. |
| 121 | „to thy great hinderance and losse“: škoda a ztráta, ne překážka; „shot on horsbacke“ = jízdní střelci. |
| 122 | Počty mužů sjednoceny se str. 123: pikenýři, sudličníci, halapartníci. |
| 124, 125, 132, 133 | Captaine v obecném smyslu = velitel (dříve vojevůdce nebo kapitán). Na 128, 129 a 132 (rozkaz „to the Captaines“) zůstávají kapitáni setnin. |
| 123, 127, 129 | proviantní → markytáni, viz sporná místa. |
| 133 | Poznámka: „sackes“ je patrně nepochopené italské „saccomanni“ (čeledíni) u Machiavelliho. |

## Ověřené počty
- 122: 40 000 = 20 000 + 16 000 + 4000; předvoj 4000 + 1000 + 5000 = 10 000; střelci 2 × 500 + 2000 + 2000 = 5000.
- 123: **10500** je ve zvětšení čitelné. Třetí číslice je slabá, ale klesá pod řádek stejně jako 5 v „.500.“ na str. 122, takže „15000“ to není.
  S 10 000 střelci hlavního šiku nesouhlasí ani 10 500, ani 15 000 z roku 1582.
- 124: 14 000 jezdců vychází jen s 2000 argoletýry na každé straně (poznámka).
- 126–128 × tab-06: pořadí obydlí i příkop 80 kroků souhlasí; lehká jízda na plánu vyznačena není.
- 135: 45 × 22 + 10 = 1000; 20 × 20 = 400.

## Machiavelli (ověřeno v `knihy/machiavelli-1521`)
Souhlasí odkazy na 65r (Sulpicius), 65v (Hamilkar, příkopy), 70v (účinky řeči), 32v (šik o 450 mužích) a 49r (sledy 5–3–2, mimořádní pikenýři po sedmi).

## Sporná místa k rozhodnutí člověkem
1. **123, 127, 129 – markytáni.** Zadání revize počítalo s tvarem „victuallers“, tisk má ale „puruaiers“, „purueier“ a „Purueiors“.
   Markytáni jsem zavedl podle zadání; oporou je tab-06, kde na jejich místě stojí „victvalers“. Jazykově bližší by byli „dodavatelé potravin“.
2. **137** – čtení „them“ jako „then“ (výše). Je to úsudek podle smyslu, žádný exemplář správné znění nemá.
3. **125** „hauing high pendles ouer it“ – „srázy“; význam slova nejistý.
4. **126** „with their Launces seruing for armed men“ – „která jim poslouží jako ozbrojeným pěším“; nejasné, má poznámku.
5. **129** „hauing his Captaine before him“ – podmět „[každý oddíl]“ je odhad.
6. **124** „euen by hand“ – „přímo na místě“; nejisté.
7. **123** „placed by quarter“ – „po úsecích“; nejisté.
8. **137** „neither that in distresse to refraine from fight …“ – „Ani se však v tísni nemá vyhýbat boji“; věta je v tisku porušená.
9. **130** „minding not to enterprise …“ – chybí podmět, vztaženo ke generálovi.

## Nejistá fakta
- 137: Onasandros jako předloha je z paměti (patrně kap. 33), text v edici není; v poznámce „patrně“.
- 128: skála u Trapani = Erice, „patrně“.
- 133: záměna saccomanni / sackes je úsudek.

## Rozdíly exemplářů
- 121 a 122: v porovnaném textu žádný. Str. 121 má v čistším exempláři chybné číslo **211**; v hlavním je začerněné a rukou nadepsané 121.
  Do `strany_poznamka` v `kniha.yaml` stojí za doplnění.

## Návrhy pro glosář
- `markytan`: doplnit tvary **puruaiers**, **Purueiors** (odkazy na 123 a 129 pak budou funkční).
- „purueier“ na 127 nechávám bez `{}`: tvar Purueier patří proviantmistrovi (125) a odkaz by vedl na nesprávné heslo.
- `kapitan`: `{Captaine}` u překladu „velitel“ (124, 125, 133, 134, 138) vede na heslo kapitán; hodí se poznámka, že Styward slovem míní i velitele vůbec.

## Rejstřík
Gaius Sulpicius Peticus, Hamilkar Barkas (133), Onasandros (137, jen poznámka), Trapani (128).
