# Terminologická rozhodnutí glosáře

Záznam rozhodnutí, která mění sdílený glosář (`glosar/`) napříč knihami. Nová rozhodnutí kolizí tvarů vznikají
v [KOLIZE_K_ROZHODNUTI.md](KOLIZE_K_ROZHODNUTI.md) (řádky `Odpověď: …`) a po zapsání do glosáře se přenesou sem.

## 2026-12-03 – kolize tvarů po migraci na třívrstvý glosář (Pavel Houfek)

„Sjednotit pod X“ = kolizní tvar patří heslu X, z druhého hesla byl odebrán (hesla se neslučují). Knižní přednostní
záznamy, které rozhodnutí odporovaly, byly z `knihy/*/glosar.yaml` odstraněny.

### Němčina (`glosar/jazyky/de.yaml`)

| Tvar originálu | Rozhodnutí | Poznámka k provedení |
|---|---|---|
| Banck | homonymum: střelecký stupeň / soudní ohrada | podle knihy (Lavater stupeň, Wintzenberger ohrada – knižní priorita) |
| Eysen | homonymum: okovy / železo (píky) | podle knihy (Bern železo píky) |
| fůß | homonymum: pěchota / stopa | podle knihy (Bern, Lavater stopa) |
| Standt | homonymum: postoj / stav | podle knihy (Ott, Solms, Wintzenberger stav) |
| Beutmeister | správce kořisti | heslo „mistr kořisti“ nemá tvary |
| Weibel | šikovatel („primárně“) | biřic si ponechal jen Weiblen; Bern má přednost „biřic“ ve svém `glosar.yaml` (civilní Weibel, viz predmluva-01) |
| Streichwehr(en), streichen | boční obranná stavba | odstraněna přednost „flanka“ u Lavatera a Bernu |
| Brantmeister | ~~požární mistr~~ → homonymum, viz 2. kolo | |
| Feldgeschütz | polní děla | |
| Falkonet, Falckonet … | falkonet | |
| halbe Schlange | poloviční kulverina | |
| Notschlange | těžká kulverina | |
| halbe Carthaunen | poloviční kartouna | |
| Katze | kočka | |
| Commiß | ~~proviant~~ → homonymum, viz 2. kolo | |
| Spiesser | kopiník | odstraněna přednost „pikenýr“ u Lavatera a Bernu (tvar tam v textu není) |
| Quartier | kvartýr | odstraněna přednost „ubytování“ u Otta, Solmse, Wintzenbergera |
| Oberst Hauptman (bez „Feld“) | nejvyšší hejtman | přesunuty i Oberst Hauptmann, OberstHauptman, Obersten Hauptmans; odstraněna přednost u Otta, Solmse, Wintzenbergera |
| Feldoberster, Veldoberster … | **polní hejtman** – i v překladu | 23 bloků přeloženo znovu (Solms kn. 1 a 7, Lavater 113, Wintzenberger 021v); heslo „polní plukovník“ nemá tvary |
| Feldhauptman(n), Feldhauptmans, Feldthauptman (samostatně) | **polní hejtman** | dřívější tvary nejvyššího polního hejtmana přesunuty; heslo `polni-hejtman` zakazuje „nejvyšší polní hejtman“ (kontextově) |
| Oberste(r/n) / obrister / öberst + Feldhauptman (spojení) | **nejvyšší polní hejtman** | celé spojení je jeden tvar; doplněno 20 variant z textů (Oberste Feldhauptman, obrister Feldthauptman, Obersten Veldt Hauptman …). Kontrola dává přednost nejdelšímu spojení, takže „Feldhauptman“ uvnitř se nepočítá zvlášť. Opraven Solms 1-022r (Veldoberster = polní hejtman) a odkaz v 086v |
| Kriegs Oberster | nejvyšší polní hejtman | odstraněna přednost „válečný plukovník“ u Wintzenbergera; překlad 002r upraven ve 2. kole |
| Zugordnung | pochodový šik | odstraněna přednost „šik“ u Otta, Solmse, Wintzenbergera |
| Lermenplatz | poplachové shromaždiště | |
| Zündpulver | ~~střelný prach~~ → homonymum, viz 2. kolo | |
| Wassergraben | vodní příkop | |
| Sturmhauben | šturmhauba (`sturmhauba`) | odstraněna přednost „útočná přilba“ u Lavatera a Bernu |

### Italština (`glosar/jazyky/it.yaml`)

| Tvar originálu | Rozhodnutí | Poznámka k provedení |
|---|---|---|
| ponto | homonymum: bod (kvadrantu) / most | |
| scala | homonymum: měřítko / žebřík | podle knihy (Della Valle žebřík) |
| piazza | homonymum: plošina / prostranství | podle knihy (Della Valle prostranství) |
| bombardero, bombardiero | dělostřelec | normalizace slučuje i *bombardiera* (střílna) – i ta teď vede na dělostřelce |
| huomini d'arme | jízda | |

## 2026-12-03 – revize logiky glosáře, 2. kolo (Pavel Houfek)

Podklad: [REVIZE_GLOSARE.md](REVIZE_GLOSARE.md).

| Rozhodnutí | Provedení |
|---|---|
| Paßbort = Paßport (jedno heslo) | Paßbort přesunut z „glejt“ k „průvodní list“ (`pruvodni-list`) |
| Commissherr = Commißherrn (jedno heslo) | heslo `komisni-pan` zrušeno, Commißherrn → proviantní pán; překlad Solms 1-023r („komisní páni“) zůstal |
| Commis = Commiß (jedno heslo) a **Commiß je homonymum** komis / proviant | oba tvary u obou hesel; výchozí komis (tak překládají Solms i Lavater) |
| děla + dělo → `delo` | heslo `dela` zrušeno, německé tvary (Geschütz, Büchse, Stück…) převedeny pod `delo` „dělo“ |
| hradba + hradby → `hradba` | heslo `hradby` zrušeno, Vehste převedeno pod `hradba` |
| **Zündpulver je homonymum** střelný prach / zápalný prach | Zündpulver, Zündtpuluer u obou hesel; knižní přednost „zápalný prach“ u Fronsbergera, Lavatera, Otta a Solmse (všude tak přeloženo) |
| **Brantmeister je homonymum** výpalný mistr / požární mistr | heslo `brantmeister` má opět tvary (výchozí: Solms 022v, Wintzenberger 037v); knižní přednost „požární mistr“ u Lavatera a Bernu |
| Lermenplatz přeložit podle glosáře | „poplachové místo / prostranství“, „poplašné shromaždiště“ → „poplachové shromaždiště“ (Solms, Lavater, 33 míst); zákaz „poplachové místo“, „poplašné shromaždiště“ |
| Zugordnung přeložit podle glosáře | „pochodový řád / pořádek“, „tažný řád / šik“ → „pochodový šik“ (Solms kn. 7 a 9); zákaz „pochodový řád“, „tažný řád“. „tažný šik“ v 7-015r zůstal (originál má jen *zug*) |
| Beutmeister přeložit podle glosáře | „mistr kořisti“, „kořistní mistr“ → „správce kořisti“ (Solms 018r, 021r, 021v; Lavater 112); zákaz obou |
| Kriegs Oberster přeložit podle glosáře | Wintzenberger 002r (blok i pozn. 2) a 027r (Kriegesobersten, tvar doplněn) → „nejvyšší polní hejtman“; zákaz „válečný plukovník“ |
