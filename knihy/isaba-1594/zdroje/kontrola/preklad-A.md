# Překlad – dávka A (předsádka a tiráž)

Strany: titul, aprobace, erb, errata, privilegium-1, privilegium-2, obsah-1, obsah-2, venovani-1, venovani-2, dopis-1, dopis-2, kolofon.
Přepsáno přímo ze snímků po vodorovných pruzích; errata, čísla v obsahu na skenu 009, nápisy v erbech a sporná slova ze zvětšených výřezů.
`over_strany.py --prisne`: 0 chyb, 1 varování (velikost `drevorez-004.jpg`, 749 kB při předepsané kvalitě 88; případně zmenšit `optimalizuj_obrazky.py`).
`over_glosar_odkazy.py`: na stranách dávky žádný nefunkční odkaz.

## Obsah
- **titul, kolofon** – název, autor a dokončitel, tiskař Guillermo Druy (tiráž *Drui*), Madrid 1594, nákladem Guerrera.
- **aprobace** – schválení Pedra de Velasco (San Lorenzo, 14. května 1593); taxa Alonsa de Vallejo (Madrid, 6. června 1594), 3,5 maravedí za arch.
- **erb** – erby Pedra de Velasco a Miguela Guerrera.
- **errata** – soupis chyb, podepsán Juan Vázquez del Mármol.
- **privilegium** – San Lorenzo, 28. července 1593; žádost na 20 let, uděleno 10. Isaba je tu označen za Guerrerova švagra (*vuestro cuñado*).
- **obsah** – 22 kapitol. **věnování** – Pedru de Velasco. **dopis králi** – Guerrero o Isabovi a o průtazích se schválením.

## Zvlášť prověřované body
- **Titul:** fialové kulaté razítko knihovny, slabší otisk druhého razítka a rukopisné „del marques“ vpravo dole nejsou text a jsou vynechány.
- **Datum schválení:** na skenu zřetelně *a 14. de Mayo, del año de mil y quinientos y nouenta y tres*.
- **Nápisy v erbech:** *DON PEDRO DE BELASCO*; *D[ON] MIGVEL GVERERO DE CASEDA* (V vepsané do G, DE slitek). Z prvního slova dolního nápisu
  je vidět jen pravý oblouk písmene, zbytek je ve hřbetu; *DON* je doplněk.
- **Errata:** přepis v zadání souhlasí se skenem až na drobnosti:
  - za opravou *acta → apta* (fol. 19) stojí v tisku osamocené *fo.*, pak teprve *fol. 141*; v zadání chybí. V `de` ponecháno, v `cs` vynecháno.
  - *fol. 1. pag. 1. li. 21. lin, 22. de tener*: v tisku jsou opravdu dva údaje o řádku za sebou.
  - *que el que → que el que* (fol. 4): obě znění jsou v tisku stejná, není to chyba zadání.
  - nad *Dea* a nad první číslicí 1 jsou otisky výplňkového materiálu, ne zkratky.
  - číslice řádku u *Abrano* (12) je poškozená, čtení 12 je pravděpodobné.
- **Čísla listů v obsahu** (ověřena i proti začátkům kapitol na skenech):
  - kap. 5: tisk 22, začíná na 23 v (poznámka);
  - kap. 10: tisk 58, začíná na 54 v (poznámka);
  - kap. 22: tisk *f. 13,*, začíná na 137 r (poznámka, v `cs` 13[7]);
  - ostatní čísla listů sedí (začátky kap. 2–22 viděny na skenu). Na listu 103 r je v tisku z foliace zřetelné jen „10“; stejný štoček iniciály E jako na dopis-1 je i na 113 r.

## Použitá errata na stranách dávky
| Strana | Tisk | Oprava | Kde uvedeno |
|---|---|---|---|
| venovani-2, ř. 2 | proptecion | proteccion | jen zde |
| venovani-2, ř. 6 | misma y Dea | misma Idea | poznámka 2 |
| dopis-1, ř. 11 (errata mají 21) | acarbar | acabar | poznámka 2 |
| dopis-1, ř. 15 | vanderano, cumplidos | vandera no cumplidos | poznámka 3, **mění smysl** |
| dopis-2, ř. 14 (errata mají 4) | inclinados | inclinado | jen zde |

Pro ostatní dávky (zahlédnuto při ověřování): *Pienese* v erratech odpovídá na 4 v tištěnému *Tienese* (tento exemplář chybu nemá);
*Abrano* je na 9 v tištěno *Albrano* (Bartolomeo d’Alviano); *a Zan baxa* na 11 r *a Zambaxa*; *cerrarles → Serralles* na 18 r = serály.

## K rozhodnutí vedoucího knihy
- **`kniha.yaml`, `autor_zivot`:** „vstoupil do vojska ve dvaceti letech“ odpovídá neopravenému tisku. Podle errat mu tehdy **ještě nebylo plných dvacet**.
- **Iniciála E na dopis-1** (dravý pták, sken 012) v zadání jmenována není. Protože patří ke stejné řadě a je stejně velká jako vyřezané A na
  venovani-1, vyřízl jsem ji také (`drevorez-012.jpg`). Není-li žádoucí, stačí smazat blok a soubor.
- **Errata** jsou v tisku jeden souvislý odstavec; rozdělil jsem je na seznam po listech (39 položek) a řekl to poznámkou.
- **Věnování:** nadpis je jen *CARTA DEDICATORIA.*, adresát je samostatný odstavec.

## Sporná místa
- venovani-2 *no negarà su proptecion, a quien juzgo digno de ser imitado* → „neodepře tomu, koho pokládám za hodna následování“; může jít o Isabu i o Velasca (poznámka).
- venovani-2 *auiendo sido objeto de los de V. m.* → „paprskům Vaší Milosti“; *los* vztahuji k *rayos*, míněny jsou patrně oči nebo úsudek (poznámka).
- dopis-1 *EL ANIMO y voluntad que … tuue desseandolo continuar* – věta nemá přísudek; doplněno „[sloužit]“.
- dopis-1 *vno de los perfetos professos que le han seruido* → „mistři, kteří Vašemu Veličenstvu sloužili“; *le* může být i vojenství (poznámka).
- dopis-2 *que la recebira como la espera* – chybí *merced*; doplněno v závorkách (poznámka).
- dopis-2 *Reales Consejos de guerra y justicia* → „královské rady, Válečná a soudní“; druhá je patrně Kastilská rada (poznámka).
- obsah-1, kap. 7 *se reforman copias de ventajas* → „omezuje se množství příplatků“; *copias* chápu jako množství, ne opisy.
- obsah-1, kap. 6 *a donde se les alarga el sueldo* → „zvyšuje se jim žold“; možné je i „prodlužuje“.
- erb: dva svázané předměty v prvním poli Guerrerova štítu se nepodařilo určit (snad toulce); zvířata v lemu „podobná vlkům nebo psům“.
- Čtvrtkový rozsah v poznámce k taxe (168 listů, 42 archů, asi 147 maravedí) je můj výpočet z údajů `kniha.yaml`.

## Nejistá čtení a tiskové chyby ponechané v `de`
- titul *Isaba*: nad posledním *a* je znaménko (snad *Isabâ*), pokládám je za otisk; *guerrero* s malým g je v tisku.
- privilegium-1 *fechà* – přízvuk může být otisk; *ê primeros* a *questa* podle tisku.
- privilegium-2 *teccera* (= tercera); obsah-2 *qus, Comisserios, milicir, oficieles, sara* (= será), *Cae., nocessarias*; dopis-2 *Maagestad*.
- V tisku obrácená písmena jsem převedl: privilegium-1 *antor → autor*, obsah-2 *sn M. → su M.*, errata *Christiauas → Christianas*.
- obsah-1, kap. 1: závorka před *como* není uzavřena. Kustody navazují.

## Osoby a místa
Marcos de Isaba; Miguel Guerrero de Cáseda; Pedro de Velasco; Alonso de Vallejo; Luis de Salazar (blíže neurčen); Juan Vázquez del Mármol;
Guillermo Druy; Filip II. – Capua, Cáseda, Tudela, Neapolské království, Madrid, San Lorenzo de El Escorial, Villahermosa.

## Návrhy hesel
- `valecna-rada` | Válečná rada | *Consejo de guerra, Real Consejo de guerra* | velitele/úřady | poradní a soudní orgán krále pro vojenské věci; zde nechal knihu posoudit.
- `mistokral` | místokrál | *Visorrey, Virrey, Virreyes* | velitele | králův zástupce a zpravidla i generální kapitán v Neapoli, na Sicílii aj.
- `sofi` | Sofí | *Sofi* | reálie | perský šáh z dynastie Safíovců.
