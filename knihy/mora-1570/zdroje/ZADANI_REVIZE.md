# Zadání revize – Domenico Mora, Il soldato (Benátky 1570)

Strany jsou přeložené (`stav: prelozeno`) kromě 236–239 a 247–250, které zůstávají prázdné pro ruční překlad: neotvírej je a nedoplňuj.
Úkol: nezávislá odborná korektura dávky – přepis `de` proti skenu, věrnost a čeština `cs`, terminologie, výpočty, obrazce, poznámky.
Pravidla přepisu, obrazců a terminologie jsou v `ZADANI_AGENTUM.md` a platí dál. Nejdřív přečti i `kniha.yaml`, zprávu `zdroje/kontrola/preklad-<dávka>.md`
svých stran a přehled glosáře `python -I -X utf8 nastroje/glosar_io.py knihy/mora-1570`. Zpráva je tvrzení překladatele, ne ověřený výsledek.
Snímky: `<SCR>/s/<id>.jpg`, pruhy `<SCR>/p/<id>_1..3.jpg` (`<SCR>` je v zadání dávky), koncept OCR `zdroje/ocr_ia/NNNN.txt`.

## Sjednocení napříč knihou (závazné)
- *Luogotenente generale* = **generální poručík** (tituly kap. I/VI „poručík generálního kapitána jízdy“, II/II „poručík a generální kapitán pěchoty“); *general Gouernatore* = generální guvernér; *Gouernatore & Capitan generale* = guvernér a generální kapitán.
- *fascina* = **fašina**; *oncia* = palec (délka); *batteria* = ostřelování, místo jí proražené = „průlom“ / „prolomené místo“, postavení děl = „baterie“.
- *sortita* = výpad, otvor ve zdi = **výpadní branka** (ne „výpadová“); *guancia* = tvář bašty (zapuštěný bok se střílnami); *sfiatatore* = průduch; *scaloni* = nástupní rampy; *tagliata* = průkop; *ritirata* = ústupová hradba; *pomerio* = pomerium.
- *huomini / genti d'arme* = těžcí jezdci; *cauallieri* v kompanii = jezdci, jako stav nebo hodnost cti = rytíři; *caualliere* jako stavba = kavalír, bez `{…}` (značka vede na rytíře).
- *squadra* = družstvo (u antických vojsk smí být „houf“); *battaglione* = bataillon, kde se liší od *battaglia*; *corpo di battaglia* = těleso šiku nebo hlavní šik podle souvislosti; *arme in haste* = dřevcové zbraně; *rotella* = kulatý štít; *picche secche* = pikenýři beze zbroje.
- *ale* = křídla, *maniche* = rukávy, *fianchi (d'archibugieri)* = boky (malé skupiny u rohů). *testa / coda*: šik má čelo a **týl**, pochodový šik čelo a **konec** (nebo týl, kde to vyžaduje výklad).
- *alloggiamento, campo* = ležení (vojska), u antiky smí být „tábor“; *quartiero* = čtvrť ležení; *quarto dell'essercito* = čtvrtina vojska; *piazza d'arme* = shromaždiště.
- *Pietro Strozzi* v textu = Piero Strozzi; *Marignana* = z Marignana; *Durazzo* = Dyrrhachium. „Vaše Excelence“ aj. s velkým V jen ve věnováních a v dopise.
- Názvy kapitol v obsahu = názvy v textu, kde je italské znění stejné. Kde se tisk v čísle kapitoly liší, zůstává číslo podle tisku a vysvětluje ho poznámka.
- Glosář byl doplněn o návrhy ze zpráv; `{…}` smíš doplnit u prvního výskytu na straně, má-li být a tvar je v `de`.

## Na co se zaměřit
1. **`de` × sken řádek po řádku.** Drobný pravopis (u/v, h, &, zdvojené souhlásky, apostrofy, přízvuky), rozepsané vlnovky, vypadlá krátká slova, **každé číslo**. Pravopis ani chyby tisku se neopravují.
2. **`cs` × `de` větu po větě:** zápor, podmět, čísla, kdo co velí a staví kam, čelo × týl × bok, vlevo × vpravo, co je příčina a co následek v dlouhých souvětích; nic nesmí vypadnout ani přibýt. Falešní přátelé: *però* proto, *pure* přece, *anchora* i / také,
   *tuttauia* stále / přece, *auanzare* zbýt i předčít, *ualere* platit, *ragione* důvod / právo, *effetto* účinek / skutek, *fermare* zastavit / postavit, *ualoroso* statečný. Pak čeština: žádné italismy, žádné řetězy vedlejších vět. Neopravuj podle vkusu to, co je správně.
3. **Výpočty, míry a manévry** projdi znovu a nezávisle a porovnej s obrazci. Chybu předlohy ponech a vysvětli; nesmí ji vytvořit překlad.
4. **Obrazce:** `popis` souhlasí s obrázkem a s překladem nápisů, výřez je úplný a čitelný, pod 500 kB.
5. **Poznámky:** co stojí jen na obecné znalosti a není jisté, označ „patrně“ nebo škrtni; konkrétní odkazy na knihu a kapitolu antického autora nech jen tam, kde si jsi jistý. Dlouhé výklady zkrať. Místo, které je odhad, má mít poznámku.

## Postup a výstup
- Edituj jen své strany a jejich obrazce, glosář jen čti. Po každé straně ulož `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`. Necommituj, další agenty nespouštěj.
- Nakonec `over_strany.py knihy/mora-1570 <id …> --prisne` (0 chyb) a `over_glosar_odkazy.py knihy/mora-1570` (na svých stranách 0 nefunkčních odkazů).
- Zpráva `zdroje/kontrola/revize-<dávka>.md`: počty oprav podle druhu, důležité opravy (před → po, důvod), **sporná místa k rozhodnutí člověkem**
  (strana, IT + CS + důvod), nejistá čtení, tiskové a početní chyby, neověřená fakta, návrhy hesel.

Dávky revize = dávky překladu (tabulka v `ZADANI_AGENTUM.md`), jen každou dělá jiný agent; k B patří i 002, k F 083, ke G 106.
