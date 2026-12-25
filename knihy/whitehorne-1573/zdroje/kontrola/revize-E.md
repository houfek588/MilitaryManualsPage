# Whitehorne 1573 – revize, dávka E (`031r–032v`, `048r–052r`)

Nezávislá odborná korektura 13 stran (`031r`, `031v`, `032r`, `032v`, `048r`, `048v`, `049r`, `049v`, `050r`, `050v`, `051r`, `051v`, `052r`) proti 250 DPI skenům a výřezům (`obrazky/tabulka-031r.jpg` až `tabulka-032v.jpg`, `obrazky/obrazec-048r.jpg`). Všech 13 stran nastaveno na `stav: zkontrolovano` (`overeno_clovekem: false`).

**Validace:**
- `over_strany.py knihy/whitehorne-1573 031r 031v 032r 032v 048r 048v 049r 049v 050r 050v 051r 051v 052r --prisne`: **13 stran, 0 chyb, 0 varování**.
- `over_glosar_odkazy.py knihy/whitehorne-1573`: **OK (346 odkazů, 0 nefunkčních)**.
- Výřezy obrázků: všech 5 výřezů ověřeno (úplné, bez uříznutí, bez kustod a živých záhlaví, velikost 208–394 kB < 500 kB).

## Počty oprav podle druhu

| Druh opravy | Počet | Strany |
|---|---:|---|
| Přepis originálu (`de` × sken) | 4 | `048r`, `048v`, `049r`, `050v` |
| Struktura (`uroven` nadpisu) | 1 | `031r` |
| Terminologie (`cs` + sjednocení) | 1 | `051r` |
| Glosářové značky `{…}` | 7 | `031r`, `050v`, `051r` |
| Popisy obrázků / tabulek (`popis`, tabulka `cs`) | 2 | `032v`, `048v` |
| Poznámky (zpřesnění ověřeného pramene) | 1 | `049v` |

## Přehled stran a provedených oprav

| Strana | Změny (před → po) a důvod |
|---|---|
| `031r` | `uroven: 2` → `uroven: 3` (podle `kniha.yaml` a `ZADANI_AGENTUM.md` je úroveň 3 pro nadpisy druhů prachu; v obsahu `051r` není samostatnou kapitolou). Doplněna glosářová značka `{sarpentine pouder}` v nadpisu. Poznámka 1 ověřena proti `knihy/tartaglia-1554/strany/039r.yaml`–`040r.yaml`; recepturní tabulka ponechána jen jako obrázek, podnadpisy č. 2–6 v `popis` ověřeny proti skenu. |
| `031v` | Beze změn v textu; podnadpisy č. 7–11 v `popis` ověřeny proti skenu, nastaveno `stav: zkontrolovano`. |
| `032r` | Beze změn v textu; podnadpisy č. 12–17 v `popis` ověřeny proti skenu (`vv → w`), nastaveno `stav: zkontrolovano`. |
| `032v` | V `popis` zpřesněny pravopisné varianty v tisku u č. 20–23 (`nowe a daies` / `nowe adayes` / `nowe adaies`). |
| `048r` | V `de`: `wherunto` → `Wherunto`, `whereof` → `Whereof` (na skenu zřetelně velké švabachové `W`). Ověřeno tiskové `Soudiour` (bez `l`). `{Girdle}` správně neznačkováno (glosářové `girdle` vede na opasek střelců). Výřez `obrazec-048r.jpg` i `popis` (včetně 3 dvojic oček a píšťaly) ověřeny. |
| `048v` | V `de`: `betweene` → `between` (ř. 15 na skenu `betw[ee]n` bez koncového `e`). Ověřeno tiskové `twco` (v tisku `tvvco`) i oba díly klíče (a–l / 11 písmen, m–w / 10 písmen). V `cs` tabulky upraveny popisky řádků z `tato část písmen jedním světlem a [počet světel]` / `tato část dvěma světly [počet světel]` na `tato část písmen jedním světlem [počet světel]` / `a tato část dvěma světly [počet světel]`, aby spojka `&` netrčela před závorkou. Poznámka 1 ověřena proti `046r` (`Cap. xli.`) a `048r` (`Cap. xlii.`). |
| `049r` | V `de`: `coppye` → `copye` (ř. 4 na skenu jedno `p`: `doeth copye after the lighte`). `cs` i poznámka 1 věrné a plynulé. |
| `049v` | `de` ověřeno řádek po řádku (včetně tiskového `the the`, dobového `renowmed`, hranaté závorky `Romanes,]`, oříznutého `kinde` u okraje). V poznámce 1 zpřesněn ověřený odkaz na `Machiavelliho Florentských dějin (kniha I, kap. 2)`. |
| `050r` | `de` i `cs` ověřeny řádek po řádku; poznámka 1 (Machiavelli, *Vladař*, kap. 24) ověřena v pramenu. Nastaveno `stav: zkontrolovano`. |
| `050v` | V `de`: `suddaine` → `sudddaine` (ř. 5 na skenu tisková chyba se třemi `d`: `ſudddaine`). V `cs` doplněny glosářové značky `{sheeres}` a `{Sawe}` (první výskyt na straně). Názvy i odkazy položek 1–12 ověřeny proti skutečným nadpisům v `strany/`. |
| `051r` | V `cs` položky 8 (`039v`) opraveno `tábora` → `ležení {Campe}` podle jednotné terminologie (`*campe* = ležení`). Doplněny glosářové značky `{Saltepeter}`, `{toucheholes}`, `{assaulte}` a `{battelraye}` (u položky 11; položka 9 má v tisku `battellraye` se dvěma `l`, které v glosáři není). Názvy i odkazy všech 15 položek ověřeny proti nadpisům v `strany/` (včetně nově doplněných `023v`, `027v`, `040r–043v`). |
| `051v` | `de` i `cs` ověřeny řádek po řádku (`Horsemen staues` rozděleno ze slitého `Horsemenstaues`, chybějící číslo listu u `fireworkes:` v tisku potvrzeno). Názvy a odkazy všech položek ověřeny proti nadpisům v `043v–048v` (a `046r` v pozn. 1). `{Pikes}` úmyslně neznačkováno (v glosáři vede na heslo *pikenýr*, zde jde o hroty pík). Nastaveno `stav: zkontrolovano`. |
| `052r` | `de` ověřeno proti skenu (`Ihon Wight.`, shodně s `titul.yaml`), `cs` a poznámka 1 ověřeny. Nastaveno `stav: zkontrolovano`. |

## Ověření dějinných narážek (`049v–050r`)

Všechny prameny zmíněné v poznámkách překladatele byly nezávisle ověřeny:
- **Vortigern, Frankové, Burgundi, Anglové** (`049v`, pozn. 1): ověřeno v Machiavelliho *Istorie fiorentine*, kniha I, kap. 2 (*„Presono gli Angli, sotto Vortigerio loro re, la impresa, e prima gli difesono, di poi gli cacciorono della isola…“*). V poznámce ponecháno „patrně“, protože Whitehorne předlohu nejmenuje.
- **Řekové a Turci** (`049v`, pozn. 2): ověřeno v Machiavelliho *Vladaři*, kap. 13 (konstantinopolský císař povolal deset tisíc Turků proti sousedům); ztotožnění s Janem VI. Kantakuzenem ponecháno s „patrně“.
- **Lucullus** (`049v`, pozn. 3): ověřeno v Ciceronově *Academica* (*Lucullus*), II, 1–2 (studium knih a dotazování znalců cestou do války proti Mithridatovi).
- **Alexander Severus** (`049v`, pozn. 4): ověřeno v Machiavelliho *Vladaři*, kap. 19 (dobrý panovník zavražděný vojáky).
- **Závěr o štěstěně a bouři za pěkného počasí** (`050r`, pozn. 1): ověřeno v Machiavelliho *Vladaři*, kap. 24 (*„nel tempo quieto non si pensare che si possa mutare… non fare conto, nella bonaccia, della tempesta“*).

## Tiskové chyby a zvláštnosti předlohy (ponechány v `de`)

- `048r`: `Soudiour` (bez `l`).
- `048v`: `Cap. xli.` (stejné číslo má již `046r`, předchozí `048r` má `Cap. xlii.`; pozn. 1); `twco` (v tisku `tvvco` místo `twoo`); v klíči chybějí `x, y, z` (pozn. 3).
- `049v`: `taking vpon the the same enterprise` (zdvojené `the` – zřejmě vynechaná nosovková vlnovka nad prvním `the` za `them`); hranatá pravá závorka za `Romanes,]` (pozn. 3); slovo `kinde` na konci strany u okraje oříznuté (zbývá začátek `e`).
- `050v`: `sudddaine` (tři `d`); `perfectes` (bez `t`).
- `051v`: `fireworkes:` bez čísla listu (pozn. 1).

## Sporná místa k rozhodnutí člověkem

1. **`031r–032v` (tabulka 23 receptur prachu)**: Tabulka zůstává jen jako 4 obrázky podle zadání (čísla nepřepisována), zatímco předloha v `knihy/tartaglia-1554` (`039r–040r`) je v edici přepsaná a přeložená jako blok `tabulka`. Zůstává otevřené k případnému pozdějšímu rozhodnutí správce edice.
2. **`048v`, `051v` – překlad *without sending anye message***: Ponecháno „bez posílání jakéhokoli vzkazu“ (dobové *message* může znamenat vzkaz i poselství/posla; v kontextu listů a opisování textu je „vzkaz“ přirozené a jednotné mezi nadpisem a obsahem).
3. **`048r` – `Wherunto`, `Whereof`**: Na skenu jsou po dvojtečce a na začátku řádku zřetelně velká švabachová `W` (`made: Wher-vnto`, `by helpe Whereof`), přepsáno s velkým `W` podle zásady věrnosti tisku; pokud edice preferuje normalizaci velkého počátečního `W` uprostřed věty, lze vrátit na malé.

## Návrhy do glosáře a rejstříku (glosář neměněn)

- Doplnit variantní tvary existujících hesel:
  - `mina`: `Muines` (`051r`)
  - `průlom`: `breache` (`051r`)
  - `šik`: `battellraye` (`051r`)
- Zvážit nová hesla (pokud ještě nejsou z jiných dávek): `ohnivá trouba` (`trombes`, `trunckes`), `divoký oheň` (`wilde fire`), `ohňové dílo` (`fireworke`, `fireworkes`), `píka` (zbraň, odlišit od `pikenýr` ← `Pikes`), `lutum sapientiae` (`lutum Sapientia`).
- Rejstřík osob a jmen: Vortigern, Lucullus, Alexander Severus, William Williamson, John Wight; Anglové, Britové, Frankové, Burgundi.
