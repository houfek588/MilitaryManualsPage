# Revize logiky glosáře (2026-12-03)

Kontrola všech tří vrstev (`zaklad.yaml`, `jazyky/*.yaml`, `knihy/*/glosar.yaml`) proti sobě i proti skutečným
překladům (český text před značkami `{Termín}`). Část A je už provedená (čistě technické chyby). Části B–E čekají na
rozhodnutí (B1–B3, B7 a D jsou rozhodnuté a provedené) – odpověď stačí napsat na řádek `Odpověď:`, stejně jako v [KOLIZE_K_ROZHODNUTI.md](KOLIZE_K_ROZHODNUTI.md).

## A. Provedeno (technické chyby, bez změny terminologie)

1. **Rejstřík: delší české spojení má přednost.** Výraz `hledat` kratšího hesla se nepočítá uvnitř delšího spojení
   jiného hesla (`nastroje/build.py`, funkce `vyskyty_hesel`, test `test_vyskyty_delsi_spojeni_zastini_kratsi_heslo`).
   Dosud se polnímu hejtmanovi připisoval každý „nejvyšší polní hejtman“ a pluku každý „plukovník“.
   Tím se rejstřík srovnal s kontrolou originálu, kde nejdelší shoda platí už od minula.
2. **Opraveny výrazy `hledat`, které chytaly cizí slova:**

   | Heslo | Dřív chytalo | Výskyty dřív → teď (všechny knihy) |
   |---|---|---|
   | nabiják | `pěch…` = každou pěchotu | 204 → 32 |
   | hlaveň | „hlavní houf“, „hlavní stráž“, „hlavně“ (příslovce) | 213 → 72 |
   | pluk | „plukovník“ | 712 → 190 |
   | komis | „komisař“ | 117 → 24 |
   | soud | „soudit“, „soudní písař“ | 287 → 144 |
   | hlídka | každou „stráž“ (stráž je samostatné heslo, výraz převzala ona) | 396 → 72 |
   | pikenýr | „píka“ | 240 → 98 |
   | kavalír | „kočka“ (samostatné heslo) | |
   | artikulní list | každý „článek“ | |

   Obdobně byly zúženy výrazy u hesel ležení (ne „obležení“), dělostřelectvo (ne „dělostřelec“), žold
   (ne „dvojžoldnéř“), šance (ne „šancíř“, „šancmistr“), proviant (ne „proviantmistr“), přehlídka, zbroj
   (ne „výzbroj“) a střelný prach (ne „prachovnička“).
3. **Dotažena rozhodnutí z KOLIZE:** `Lermenplatzes` → poplachové shromaždiště (bylo „poplach“), `zug ordnungen` →
   pochodový šik (bylo „šik“).
4. **Homonymum ponto/ponti:** Della Valle má knižní přednost `most: [ponte, ponti]`. Dosud jeho 8 „mostů“ vedlo do
   rejstříku na „bod (kvadrantu)“. U Tartaglii zůstávají body.
5. **Odstraněno 35 zbytečných knižních záznamů.** Šlo o záznamy, které jen opakovaly sdílené přiřazení (basta,
   falkonet, kulveriny, kartouna, Weibel, Wassergraben, Lermenplatz, Commiß…). Mapa tvarů každé knihy zůstala
   ověřeně stejná.
6. **Doplněny zjevné pravopisné varianty k existujícím heslům:** `Empter` → úřad, `Leibartz` → osobní lékař,
   `Heer` → vojsko. Tím ožily nefunkční odkazy {Empter} 8×, {Leibartz} 4× a {Heer} 5×.

## B. Dvě hesla pro jedno slovo originálu

Tytéž tvary originálu (lišící se jen pravopisem) vedou na dvě různá hesla. Výsledek pak určuje náhoda zápisu.

### B1. Paßbort × Paßport
`glejt` „glejt / průvodní list“ má Paßbort, Compaßbriff a Geleit. `pruvodni-list` „průvodní list“ má Paßport,
Paßporten a Paßborten. Návrh: Paßbort přesunout k průvodnímu listu a glejtu nechat jen Geleit/Glait/Compaßbriff
s cs „glejt“.

Odpověď: stejné heslo → provedeno (Paßbort pod průvodní list).

### B2. Commissherr × Commißherrn
`proviantni-pan` „proviantní pán“ (Commissherr, Proviantherr…) a `komisni-pan` „komisní pán“ (jen Commißherrn).
Návrh: sloučit pod proviantního pána, ve shodě s rozhodnutím Commiß → proviant.

Odpověď: stejné heslo → provedeno (komisní pán zrušen, vše pod proviantní pán).

### B3. Commis × Commiß
Commiß se podle rozhodnutí počítá jako „proviant“. Commis (jiný zápis téhož slova) ale vede na heslo `komis`
(„zásobovací rozvrh, chlebový a masový řád“), stejně jako Commis/Commiß Ordnung. Návrh: Commis → proviant;
spojení Commis/Commiß Ordnung nechat u hesla komis.

Odpověď: stejné heslo; Commiß je homonymum komis / proviant → provedeno.

### B4. werckschuh × werckschůhe
werckschuh je u hesla „stopa“, werckschůhe u hesla „dílenský střevíc“ (`werkstrevice`). Návrh: obojí pod „stopa“,
heslo `werkstrevice` zrušit, nebo obojí pod dílenský střevíc.

Odpověď:

### B5. Katz × Katze
Katz vede na kavalír, Katze/Katzen podle rozhodnutí na kočku. Pozn. kavalíru přitom uvádí Lavaterovo
Cavalieurs = Katzen. Návrh: Katz také → kočka.

Odpověď:

### B6. Kundtschafft × kundschafft
Kundtschafft vede na „svědectví“, kundschafft (malým) na „zvěd“. Překlady Kundtschafft jsou z 10 z 18 míst
„zprávy / zpravodajství / zvědové“, ne svědectví. Návrh: Kundtschafft prohlásit za homonymum (svědectví / zprávy)
a vojenské „zprávy o nepříteli“ vést pod zvěd. Druhá možnost je nové heslo „výzvědy, zprávy“.

Odpověď:

### B7. Stejný český pojem jako dvě hesla podle jazyka
- `dela` „děla“ (němčina: Geschütz, Stück, Büchse…) × `delo` „dělo“ (italština: pezzo).
- `hradby` „hradby“ (němčina: jen Vehste) × `hradba` „hradba“ (italština: muro, muraglia).

Funguje to (každá kniha má jen jeden jazyk), ale rejstřík má zbytečně dvě hesla. Pozor: *Vehste* = Veste spíš
znamená pevnost než hradby. Návrh: sloučit děla+dělo a hradba+hradby; Vehste zkontrolovat v textu.

Odpověď: sloučit pod `delo` a `hradba` → provedeno.

## C. Hesla, která nikdy nic nedělají

Bez tvarů originálu se heslo nedostane do rejstříku a jeho zákazy `nepouzivat` se neuplatní.
- Po rozhodnutích bez tvarů: `beutmeister` „mistr kořisti“, `polni-plukovnik` „polní plukovník“,
  `valecny-plukovnik` „válečný plukovník“ (`brantmeister` má od 2. kola zase tvary jako homonymum). Pozn. polního plukovníka tvrdí, že heslo zůstává
  „kvůli starším odkazům“, ale žádné odkazy na něj nevedou. Návrh: všechna tři smazat.
- Osoby a místa bez tvarů: `galate` „Galaté“ (v originále „die Gallier“), `karel-veliky` („Carolus der groß“ –
  dnes padá pod Karla V.) a `kreta` (v originálech nenalezeno). Návrh: Karlu Velikému dát tvar „Carolus der groß“,
  Galatům „Gallier“, Krétu smazat.

Odpověď:

## D. Překlady, které nesouhlasí s přijatým rozhodnutím

Glosář po KOLIZÍCH říká jedno, hotové překlady druhé. Kontextová kontrola je nehlásí, protože starý termín není
v `nepouzivat`. Je potřeba rozhodnout, zda přeložit znovu (a doplnit zákaz), nebo připustit obojí.

| Originál | Glosář | V překladu | Míst |
|---|---|---|---|
| Lermenplatz | poplachové shromaždiště | většinou „poplachové místo“ | 15 |
| Zugordnung | pochodový šik | většinou „pochodový řád“, 1× „tažný řád“ | 9 |
| Beutmeister | správce kořisti | „mistr kořisti“, „kořistní mistr“ | 4 |
| Zündpulver | střelný prach | „zápalný prach“ | Ott, Solms, Wintzenberger |
| Commiß | proviant | „komis“ | Solms |
| Brantmeister | požární mistr | „výpalný mistr“ | Solms 022v, Wintzenberger 037v |
| Kriegs Oberster | nejvyšší polní hejtman | „válečný plukovník“ | Wintzenberger 002r |

Návrh: Lermenplatz, Zugordnung, Beutmeister a Kriegs Oberster přeložit podle glosáře. U Zündpulver, Commiß
a Brantmeister zvážit, zda rozhodnutí nebylo příliš hrubé. Zápalný prach (na pánvičku) je u Solmse skutečně jiný
pojem než prach do hlavně a výpalný mistr (Brandschatzung) je jiný úřad než požární mistr (hašení). U těchto
tří by bylo věcně správnější homonymum, ne sjednocení.

Odpověď: Lermenplatz, Zugordnung, Beutmeister a Kriegs Oberster přeloženo podle glosáře; Zündpulver, Commiß a Brantmeister zavedeny jako homonyma → provedeno (viz ROZHODNUTI.md, 2. kolo).

## E. Heslo neodpovídá tomu, jak se slovo skutečně překládá

| Heslo (cs) | Tvar | Jak je přeloženo | Návrh |
|---|---|---|---|
| obranný úsek (Letze) | Letze | „stanoviště“ 12 z 13 | cs → „stanoviště (Letze)“, nebo přeložit znovu |
| matros | Matrosen | „lodník“ 5 z 6 | cs → „lodník“ |
| odstup | Distantz | „rozestup“ 5 z 8 | cs → „rozestup“ |
| soudní místo | Malstatt | „shromaždiště, tábořiště“ | Malstatt je i shromaždiště – homonymum nebo jiné cs |
| výprava | Parthey(en) | „strany“ (soudní), „oddíly“, „skupina“ | tvar je příliš obecný → `bez_odkazu` |
| pažba | Anschlag | „návrh, úklad, útok, líc valu“ | tvar je příliš obecný → odebrat z pažby, `bez_odkazu` |
| odměrka nálože | Ladung(en) | „nálož“ 9 z 11 | nové heslo „nálož“ (Ladung), odměrce nechat Ladmaß |
| povel | beuelch (dosud nefunkční) | „velení, pravomoc, povinnost“ | doplnit k povelu, nebo heslo „velení“ |

Odpověď:

## Co kontrola ověřila jako v pořádku

- Žádný neplatný regulární výraz; zákazy rovné jinému heslu (hejtman × kapitán, rotmistr × desátník, šancíř ×
  zákopník…) jsou záměrné a díky kontextové kontrole už neškodí.
- Kolize odvozených tvarů (tvar + koncovka = tvar jiného hesla, např. Schantz/Schantzer, Droß/Drosser,
  Spieß/Spiesser) jsou neškodné: přesný tvar má vždy přednost před odvozeným.
- Kontrola stran: 0 chyb. Zbývají jen 3 známá varování z odstavců, kde stojí polní i nejvyšší polní hejtman
  (Solms 065v, Wintzenberger 021v).
- Testy (31) i `build.py --prisne` prošly.
