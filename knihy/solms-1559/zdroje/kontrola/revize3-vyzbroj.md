# Revize 3 – sjednocení *Rüstung* → „výzbroj“ (knihy 1–5, 7, 8)

Rozhodnutí autora projektu z 2026-12-09: *Rüstung / Röstung / Kriegsrüstung* se překládá vždy „výzbroj“, *Harnisch* dál „zbroj“.
Prošel jsem 113 bloků ze 78 stran ze seznamu `rustung-1-8.txt`. Upraveno 53 stran, zbylé už měly „výzbroj“ i s odkazem.
Pole `de`, struktura bloků, `stav` a `overeno_clovekem` zůstaly beze změny. Kontroly: `over_strany --prisne` 0 chyb
(16 varování, všechna se týkají OCR nebo „polního hejtmana“ mimo tuto revizi), `over_glosar_odkazy` 0 nefunkčních odkazů.

## Změněné strany

| Co se změnilo | Strany |
|---|---|
| zbroj → výzbroj (u jezdců a knechtů, „v těžké/lehké výzbroji“, „ve výzbroji“) | 001r, 012r, 020v, 022r, 054r, 1-006v, 1-010r, 1-010v, 1-039r, 5-015v, 7-001r, 7-002v |
| výbava / výstroj / vybavení / příslušenství / nářadí / zařízení / příprava / pohotovost → výzbroj | 1-024v, 1-025v, 1-027r, 3-025v, 3-026r, 3-028r, 3-028v, 3-030v, 4-007r, 5-001r, 5-001v, 5-008v, 5-012v, 5-013r, 5-016r, 5-016v, 5-026r, 5-026v, 7-015v, 8-010r, 8-012v, 8-014r |
| jen doplněn odkaz `{Rüstung}` při prvním výskytu (text už měl „výzbroj“) | 1-027v, 1-030v, 1-031r, 3-014r, 3-014v, 3-021v, 3-022r, 3-031r, 3-032r, 3-033v, 3-037r, 5-013v, 7-002r, 7-003r, 7-003v, 7-018r, 7-titul, 8-001v, titul-svazek |
| odkaz přesunut na první výskyt na stránce | 5-012v (z bloku 3 do bloku 0, tvar `{Röstung}`) |

Na 4-007r je dosavadní kurzíva `(*röstung*)` nahrazena odkazem `{röstung}`. Na 5-008v a 5-001r jsem kvůli změně rodu upravil shodu („taková výzbroj … má být svěřena“, „veškerá výzbroj … byla připravena“).

## Sporná místa, kde „výzbroj“ zní méně přirozeně

1. **1-025v/2** *in gůter Rüstung gehalten* (vozová hradba): dříve „v dobré pohotovosti“, nyní „udržovali ji v dobré výzbroji“.
2. **1-027r/3** *wider in einen gebrauch vnd rüstung kommen*: dříve „do užívání a pohotovosti“, nyní „aby se opět dostalo do užívání a do výzbroje“. Možná alternativa: „aby se opět stala součástí výzbroje“.
3. **5-016r/1** *soll solche Rüstung zuuor wol vnd fleissig gemacht werden*: dříve „taková příprava“, nyní „má se taková výzbroj předem dobře a pečlivě připravit“. Hned potom se mluví o proviantu a markytánech, takže smysl je spíš „válečná příprava“.
4. **5-001r/1, 5-001v/0, 5-013r/1, 8-010r/1 a 8/8**: jde o nářadí horníků, zákopníků a prachového mlýna („výzbroj a nářadí“, „stavební výzbroj“ pro motyky a lopaty). Dříve tu stálo „nářadí“ nebo „výbava“.
5. **8-014r/1** (kožená vědra proti ohni): dříve „být připraven náčiním“, nyní „je třeba mít takovou výzbroj vždy pohotově“. **8-012v/0** (rozebíratelní křížoví ježci): „tuto výzbroj rozebrat“.
6. **054r/3 a 7-014r/5**: *schwere Rüstung* tu znamená těžkou jízdu a je přeložena opisem „těžkooděnci“, který jsem ponechal. Na 7-014r tak není žádný odkaz na heslo `vyzbroj`. Kdyby se mělo psát doslova, navrhuji „těžkou výzbroj protivníka“.
7. **Nezměněno, protože nejde o *Rüstung*:**
   - *Zurüstung / zu rüstung* (3-004r „příprava“, 3-007r „přípravou“, 1-027r/2 „výstroj“, 4-008r/1 „výbavy“, 3-004v/6 „výzbroji {zurüstung}“). Tvar *zurüstung* vede v glosáři zaklad na heslo `zbroj`; pro Solmse by spíš patřil k „příprava“ nebo „výzbroj“. Doporučuji rozhodnout.
   - *notröstung* (001r „vybavení“ s poznámkou).
   - *gewapnet sessen* (1-006v „seděli ve zbroji“).
   - *Barschen* (012r „koňská zbroj“).
   - *Zeug* (012r „výstroj“, *Zeughauß* zbrojnice, *Zeugmeister* zbrojmistr).
