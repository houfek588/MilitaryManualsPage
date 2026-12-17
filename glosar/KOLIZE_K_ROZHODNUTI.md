# Kolize tvarů glosáře k rozhodnutí

> VYGENEROVÁNO – obnovíš: `python -I nastroje/kolize_glosare.py`. Ručně sem piš jen řádky
> `Odpověď: …` pod nadpis skupiny – při přegenerování se zachovají.

Tvar originálu vede po normalizaci na víc hesel; build ho přiřadí prvnímu heslu v pořadí glosáře (knižní hesla
mají přednost). **Rozhodnutí:** buď tvar odeber z jednoho hesla (`glosar/jazyky/<jazyk>.yaml` → `tvary`, případně
hesla slouč), nebo je to skutečné homonymum – pak záznam přesuň do `homonyma` a kniha si prioritu určí ve svém
`glosar.yaml` (heslo uvedené v knize má přednost). Pak záznam z `k_rozhodnuti` smaž (hlídá `testy/test_glosar.py`).

Sloupce: **výskyty** = bloky, kde tvar (i s pádovou koncovkou) stojí v originálu; **vyhrává** = heslo, na které
dnes vede odkaz; **překlad u {Termín}** = česká slova těsně před značkou s tímto tvarem (nejčastější).

_Žádné kolize k rozhodnutí. Přijatá rozhodnutí jsou v `homonyma` v `glosar/jazyky/<jazyk>.yaml`, zásady v [GLOSAR.md](../GLOSAR.md)._

