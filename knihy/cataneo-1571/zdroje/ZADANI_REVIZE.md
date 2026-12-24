# Zadání revize – Girolamo Cataneo, Modo di formare con prestezza le moderne battaglie (Brescia 1571)

Všechny strany jsou přeložené (`stav: prelozeno`). Úkol: nezávislá odborná korektura dávky – přepis `de` proti skenu, věrnost a čeština `cs`,
terminologie, výpočty, obrazce, poznámky. Pravidla přepisu, obrazců a terminologie jsou v `ZADANI_AGENTUM.md` a platí dál.
Nejdřív přečti i `kniha.yaml`, zprávy `zdroje/kontrola/preklad-*.md` svých stran a přehled glosáře
`python -I -X utf8 nastroje/glosar_io.py knihy/cataneo-1571`. Zprávy jsou tvrzení, ne ověřený výsledek.

## Sjednocení napříč knihou (závazné)
- **Vykání:** v rozhovoru (002r–030v) malé „vy, vás, váš“; velké jen „Vaše (nejjasnější) Milost“. Ve věnování (dopis) velké „Vy, Váš“.
- **Oslovení jménem:** „hrabě Sebastiano“, „pane Sebastiano“ (jméno v 5. pádě neskloňuj na „Sebastiane“).
- *proportione di egualità / inegualità* = proporce rovnosti / nerovnosti; *battaglia d'inegualità* = „šik nerovné proporce“ (ne „šik v nerovnosti“), *d'egualità* = „šik rovné proporce“.
- *armati* bez dalšího určení = „pikenýři ve zbroji“ nebo „muži ve zbroji“ (podle plynulosti), vždy odlišené od *disarmati, picche secche* = „pikenýři bez zbroje“.
- *testa / coda*: šik má čelo a **týl**, pochodový šik, kompanie a manipul za pochodu čelo a **konec**.
- „dva a třetinu krát širší než hlubší“ jednotně v celé knize; *à spalla à spalla* = rameno vedle ramene.
- *corpo della battaglia* = těleso šiku (nové heslo glosáře, tvar `corpo della battaglia`); odkaz doplň jen tam, kde je tvar v `de` přesně tento a na straně poprvé.
- Nové tvary glosáře: *Caualiere* (rytíř), *scaletta* (měřítko), *quartiere* (čtvrť ležení); doplň `{…}`, kde tvar v `de` je.
- *sito* = prostor (k obsazení), jinak místo; *terreno* = plocha, místo, „kus země“.
- Nadpis obrazce bez tečky: „První obrazec“; v textu a popisech slovy, v popisech tabulí může být číslo.

## Na co se zaměřit
1. **`de` × sken řádek po řádku.** Drobný pravopis (u/v, h, &, zdvojené souhlásky, apostrofy, přízvuky), rozepsané vlnovky, vypadlá krátká slova, **každé číslo**
   (3 × 5 × 7). Pravopis ani chyby tisku se neopravují.
2. **`cs` × `de` větu po větě:** zápor, podmět, čísla, hloubka × šířka, čelo × týl × bok, kdo co staví kam. Falešní přátelé: *cauare* odečíst / vyjmout, *partire* dělit, *auanzare* zbýt,
   *però* proto, *pure* přece, *ponere* předpokládat / postavit, *affermare* zastavit, *la fronte* čelo. Pak čeština: žádné italismy, žádné doslovné gerundium. Neopravuj podle vkusu to, co je správně.
3. **Výpočty a manévry** znovu a nezávisle projdi krok za krokem a porovnej s obrazci i s ostatními stranami. Chybu předlohy ponech a vysvětli; nesmí ji vytvořit překlad.
4. **Obrazce:** `popis` souhlasí s obrázkem a s překladem nápisů, výřez je úplný (nic uříznuté), narovnaný a čitelný, pod 500 kB.
5. **Poznámky:** co stojí jen na obecné znalosti a není jisté, označ „patrně“ nebo škrtni; opakované výklady zkrať. Místo, které je odhad, má mít poznámku.

## Postup a výstup
- Edituj jen své strany a jejich obrazce. Po každé straně ulož `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`.
- Nakonec `over_strany.py … --prisne` (0 chyb) a `over_glosar_odkazy.py knihy/cataneo-1571` (na svých stranách 0 nefunkčních odkazů).
- Zpráva `zdroje/kontrola/revize-<dávka>.md`: počty oprav podle druhu, důležité opravy (před → po, důvod), **sporná místa k rozhodnutí člověkem**
  (strana, IT + CS + důvod), nejistá čtení, tiskové a početní chyby, neověřená fakta, návrhy hesel.

| Dávka | Strany |
|---|---|
| R1 | titul, venovani-1 – 4, obsah, 001r–006r, kolofon |
| R2 | 006v–014v |
| R3 | 015r–022v (bez 016v a 020v), 023r |
| R4 | 024r–030v |
