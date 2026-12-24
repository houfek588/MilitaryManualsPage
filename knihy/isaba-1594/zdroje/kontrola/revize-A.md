# Revize – dávka A (předsádka a tiráž)

Strany: titul, aprobace, erb, errata, privilegium-1, privilegium-2, obsah-1, obsah-2, venovani-1, venovani-2, dopis-1, dopis-2, kolofon.
Přepis všech stran porovnán se snímky řádek po řádku (vodorovné pruhy v plném rozlišení; tiráž a erby na celém snímku, erb Guerrerův i ve výřezech).
Všechny strany `zkontrolovano`; `over_strany.py --prisne`: 0 chyb, 0 varování; `over_glosar_odkazy.py`: 0 nefunkčních odkazů.

## Počty oprav
| Druh | Počet |
|---|---|
| přepis `de` | 1 (obsah-1, kap. 8: roztržené *a horra* → *ahorra*) |
| věcné opravy překladu | 7 (venovani-2 1, venovani-1 1, errata 2, dopis-2 2, dopis-1 1) |
| obsah sjednocený s nadpisy kapitol | 17 položek z 22 (kap. 1, 2, 4, 6–12, 14–18, 20, 22) |
| doplněné české výklady v erratech | 9 |
| terminologie, nové odkazy do glosáře | válečná rada malým písmenem (3×), odkaz *Consejo de guerra* 3×, *Corregidores*, *Virreyes*; korehidor → korregidor; biřicové → biřici |
| čeština | 6 |
| poznámky | 2 nové (errata 4 a 5), 1 přepracovaná (venovani-2), 4 zkrácené nebo upravené |

## Důležité opravy
- **venovani-2** *no negarà su proptecion, a quien juzgo digno de ser imitado*: bylo „koho pokládám za hodna následování“, nyní „koho uznala [Vaše Milost]“. Viz sporná místa.
- **errata, fol. 141** *meto → metiò*: výklad „[vložil]“ byl chybný. Jde o konec slova *prometo → prometiò* (141 r) = slíbil.
- **errata, fol. 12** *tornò → tornaron*: bylo „vrátil se“, na 12 r však *se torno en humo los grandes gastos* = obrátily se v dým.
- **errata, fol. 2** *nados → nado*: vysvětleno jako konec slova *inclinado* (dopis-2).
- **venovani-1** „jeho knihy si cenily osoby“ se četlo jako množné číslo; nyní „jeho knihu měly v ceně osoby…“.
- **dopis-2**: *remissiua* není příkaz, ale postoupení věci radám; *mas de las ordinarias* = další šetření nad ta obvyklá.
- **dopis-1**: *professos* „mistři“ → „zasvěcenci“ (srov. poznámku 4).

## Errata položku po položce
Přepis soupisu souhlasí se snímkem ve všech 39 položkách. Zařazení oprav jsem ověřil hledáním v přepsaných stranách:
- „fol. 21, ř. 4“ patří na 12 r, „fol. 1, pag. 1, li. 21 / lin. 22“ na 17 r (nové poznámky 4 a 5).
- První řada listů (bez čísel): fol. 1 a 2 = věnování a dopis, dále předmluva; „fol. 1, pag. [ ], lin. 11“ = ctenari-2.
- *Pienese* v erratech: na 4 v je v našem exempláři *Tienese* (poznámka 3 platí). *Destincto*: na 001v je přepsáno *distincto*.
- Místo opravy *lo → los* (fol. 12, pa. 1, li. 5) jsem v textu nedohledával.
- Členění souvislého odstavce na seznam ponecháno; říká to poznámka 1.

## Dopis králi
- **Věk:** tisk *debaxo vanderano, cumplidos veinte años*, errata *vandera no cumplidos*. Překlad „ještě nebylo plných dvacet let“ platí a souhlasí s ním součet v textu
  (zemřel v šedesáti, sloužil čtyřicet let) i údaj v `kniha.yaml`.
- **Kdo co udělal:** Isaba dílo začal, Guerrero je dokončil a vydal; Isaba mu zemřel v náručí; u dvora dílo prosazoval Guerrero. Překlad tomu odpovídá.
- Odkaz `{vandera}` se opírá o opravené znění, v `de` je *vanderano*.

## Sporná místa k rozhodnutí člověkem
1. **venovani-2** *a quien juzgo digno de ser imitado* → „tomu, koho uznala za hodna následování“. Čtu *juzgó*: podmět věty je Velasco, knihu schválil a tisk přízvuk u minulého času
   vynechává i jinde na téže straně (*doto*). Druhá možnost: *juzgo* = „koho [já] pokládám“. Uvedeno v poznámce 1.
2. **venovani-2** *auiendo sido objeto de los de V. m.* → „paprskům Vaší Milosti“; *los* = *rayos*, míněny patrně oči nebo úsudek (poznámka 3).
3. **dopis-1** *professos que le han seruido* → „Vašemu Veličenstvu sloužili“; *le* může být i vojenství (poznámka 4).
4. **dopis-2** *que la recebira como la espera* – chybí *merced*, doplněno v závorkách (poznámka 2).
5. **dopis-2** *Consejos de guerra y justicia* – „soudní rada“ je patrně Kastilská rada (poznámka 1).
6. **obsah-1, kap. 7** *se reforman copias de ventajas* → „omezuje se množství“; nadpis na 36 r mluví o jejich vypovězení.
7. **obsah-2, kap. 17** *la pena y castigo* → „pokuty a tresty“ podle nadpisu na 98 v; může jít jen o synonyma.

Vyřešeno: *a donde se les alarga el sueldo* (obsah-1, kap. 6) = zvyšuje se žold; potvrzuje to 32 r (*crecer el sueldo*) a 35 v (*se alargue el sueldo*).

## Domnělé omyly předlohy (znovu ověřeno)
Čísla listů v obsahu: kap. 5 má 22 (začíná na 23 v), kap. 10 má 58 (začíná na 54 v), kap. 22 má *13,* (začíná na 137 r). Ostatní sedí.
Výpočty v poznámkách souhlasí: 168 listů = 42 archů × 3,5 = 147 maravedí; 50 000 maravedí ≈ 133 dukátů.

## Neověřená fakta
Luis de Salazar (jen „královský tajemník“); předměty v prvním poli Guerrerova štítu; poloha komendy Villahermosa, tiskař Druy a úřad Vázqueze del Mármol jsou z obecné znalosti.

## Návrh do glosáře
- `valecna-rada`: doplnit tvary *Consejos de guerra* (dopis-2), odkaz tam zatím není.
