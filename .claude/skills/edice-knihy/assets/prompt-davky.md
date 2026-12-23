# Zadání jedné dávky agentovi

Typ agenta: `prepisovac` (jen přepis), `prekladatel` (překlad), `kontrola-prekladu` (revize). Pravidla ani zadání knihy do
promptu neopisuj, agent si je přečte.

```
Projekt <cesta>, kniha knihy/<kniha>, dávka <X>: strany <id id id … – všechna id, over_strany.py rozsah nebere> (<obsah jednou větou>).
Závazné zadání: knihy/<kniha>/zdroje/ZADANI_AGENTUM.md <a ZADANI_REVIZE.md>.
Dočasné soubory jen do <scratchpad>/<kniha>/<X>/. <Skeny už jsou připravené v …, nic nestahuj.>
Zvlášť prověř: <konkrétní strany a otázky – bez tvé domněnky o odpovědi>.
Souběžně pracují jiní agenti na stranách <…>; ty jen čti. Glosář a kniha.yaml neupravuj, nic necommituj.
Zprávu ulož do knihy/<kniha>/zdroje/kontrola/<preklad|revize>-<X>.md. Odpověz shrnutím do 12 řádků:
počty oprav podle druhu, nejdůležitější opravy, sporná místa.
```
