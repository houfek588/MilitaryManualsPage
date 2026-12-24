# Zadání revize – William Garrard, The Arte of Warre (Londýn 1591)

Platí `ZADANI_AGENTUM.md` (přepis, bloky, skeny, terminologie). Strany jsou `prelozeno`; revize je nezávislá: ověřuj, nepředpokládej, že výklad je
správný. Nejdřív si přečti i `kniha.yaml`, zprávu překladatele (`zdroje/kontrola/preklad-*.md` pro své strany) a přehled glosáře
`python -I nastroje/glosar_io.py knihy/garrard-1591`.

## Sjednocení napříč knihou (závazné)
- **Glosář byl po překladu doplněn.** Kde termín glosáře v `cs` nemá odkaz, doplň ho (první výskyt na straně, tvar přesně podle `de` téže strany).
  `{…}` nepatří tam, kde slovo znamená něco jiného než heslo: *battell* = bitva, *quarter* = čtvrť/strana, *arme*, *shot* = výstřel, *peece* = ručnice (heslo je dělo).
- *S. George squadron / squadre* = **družstvo svatého Jiří** (i v nadpisu na 073). Jinak *squadre* a pětadvacetičlenný *squadron* setniny = družstvo, bojový *squadron* = šik.
- *Alta* = zastavení; na 011 je *Laumbande* a na 059 *Laumband* jeho protějškem (povel k pochodu, snad z italského avanti / l'avante); poznámky na obou stranách musí souhlasit.
- *Flaske* = prachovnice, *tutch-boxe* = prachovnička; *peece* u vojáka = ručnice, u dělostřelectva dělo.
- *battaillon* = bataillon; *Lord (high) Marshall, Marshall of the field* = polní maršálek; *Maister of the watch* = mistr hlídky jen v nadpisu 231, dál velitel zvědů.
- *Alfierus / Alsierus / Alfiere* = praporečník. *fyre works, arteficiall fyre* = umělé ohně. *Batterie* = ostřelování nebo baterie podle smyslu. *Trench* = zákop, *Ditch* = příkop.
- *reall* o pevnosti, příkopu nebo děle = mohutný, řádný (velkého typu), ne „královský“, neplyne-li z věty opak.
- *Cunstable* u dělostřelectva = konstábl. *approches* = přibližovací zákopy.
- Klíč písmen v obrazcích: *b* = halapartník (ne sudličník). E v obrazcích čteme jako prapor nebo praporečníka.
- Velké V/U ze začátku slova v `de` piš V před souhláskou i samohláskou podle dobového zvyku tisku (*Venecian, Vpon, Voward*), ne *U*.
- Vojenské zákony: „2. Dále, …“. České nadpisy bez tečky na konci. Čtenář se tyká.
- Míry a peníze: přepočet nebo výklad nejvýš jednou na straně, stručně. Titulek pod obrazcem je `odstavec`, nad obrazcem `nadpis` úrovně 3.

## Postup
1. **`de` × sken řádek po řádku** (pruhy `<id>-1..3.jpg`), včetně interpunkce, čísel a jmen. Dočtená místa po překladateli ověř zvlášť. Tiskové chyby nech.
2. **`cs` × `de` větu po větě:** vynechávky, zápor, podmět zájmen, čísla, falešní přátelé. Pak čeština: přirozený slovosled, žádné anglicismy, přehledné věty. Neopravuj, co je správně, jen podle vkusu.
3. **Návaznost** přes hranice stran své dávky a na sousední strany (věta musí česky plynule pokračovat; `pokracovani: true`).
4. **Obrazce:** otevři každý soubor své dávky v `obrazky/`: celý, správně otočený, bez cizího textu, popis sedí; počty v popisu přepočítej aspoň po částech. Vadný výřez udělej znovu.
5. **Poznámky:** fakta z obecné znalosti posuď; co není jisté, označ „patrně/snad“ nebo škrtni. Opakované výklady a výklady toho, co už vysvětluje glosář, zkrať nebo zruš.
6. `stav: zkontrolovano`. Potom `over_strany.py … --prisne` (0 chyb) a `over_glosar_odkazy.py` (0 nefunkčních).
7. Zpráva `zdroje/kontrola/revize-<dávka>.md`: počty oprav podle druhu, důležité opravy (strana, před → po, důvod), **sporná místa k rozhodnutí člověkem** (strana, EN + CS + důvod), nejistá čtení a fakta, návrhy tvarů.

| Dávka | Strany |
|---|---|
| 1 | titul – ctenari-2, 001–012 |
| 2 | 013–031 |
| 3 | 032–049 |
| 4 | 050–067 |
| 5 | 068–087 |
| 6 | 088–107 |
| 7 | 108–127 |
| 8 | 128–147 |
| 9 | 148–167 |
| 10 | 168–189 |
| 11 | 190–211 |
| 12 | 212–231 |
| 13 | 232–252 |
| 14 | 253–273 |
| 15 | 274–293 |
| 16 | 294–313 |
| 17 | 314–333 |
| 18 | 334–352 |
| 19 | 353–368, tab-01 – tab-07 |
