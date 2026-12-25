# Zadání revize – Domenico Mora, Il soldato (Benátky 1570)

Strany jsou přeložené (`stav: prelozeno`), včetně doplněných dávek O1 (236–239) a O2 (247–250).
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
- *trincera* = zákop; „násep“, kde jde o vyvýšené krytí (opevnění ležení, ostřelovaný val, hradba z vozů).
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

# Druhé kolo revize (celá kniha)

Všechny strany už jednou revizí prošly (`stav: zkontrolovano`, dávky A–N, O1, O2). Druhé kolo dělá jiný agent s jinými hranicemi dávek. Platí všechno výše; navíc:

- **Čti jako první čtenář.** Nejdřív přečti jen `cs` celé dávky v kuse a zapiš si, co nedává smysl, zní jako doslovný převod nebo si odporuje s jinou stranou.
  Teprve potom porovnej `cs` × `de` větu po větě. Hladká věta není důkaz, že je správně: u příčiny, podmínky, záporu a podmětu se vždy vrať k italštině.
- **`de` × sken:** první kolo četlo řádek po řádku. Teď ověř na skenu každé číslo, nadpis, první a poslední řádek strany a každé místo, kde ti italština nebo překlad nesedí;
  k tomu nejméně dvě strany dávky přečti celé namátkou. Najdeš-li na nich chybu, přečti celou dávku.
- **Návaznosti:** věta přes hranici stran musí jít v češtině přečíst plynule, i přes hranici dávky (sousední stranu jen čti).
- **Sporná místa** svých stran v `SPORNA_MISTA.md` posuď znovu a nezávisle. Umíš-li je rozhodnout z textu, obrazce nebo jiného místa knihy, rozhodni a zdůvodni to ve zprávě;
  jinak je nech. Závazná sjednocení výše neměň, námitku napiš do zprávy.
- **Neměň, co je správně.** Každá změna musí mít důvod (chyba významu, čeština, termín, nejednotnost). Vkusové úpravy sem nepatří.
- `stav` už je `zkontrolovano`, postup z něj tedy nepoznáš: do zprávy veď od začátku řádek `Hotovo: <id …>` a doplňuj ho po každé straně.
- Zpráva `zdroje/kontrola/revize2-<dávka>.md`: Hotovo; počty oprav podle druhu; věcné opravy (strana, před → po, důvod); rozhodnutá a zbylá sporná místa;
  nejednotné termíny, které přesahují dávku; návrhy hesel. Opravy čistě stylistické jen počtem.

| Dávka | Strany |
|---|---|
| P1 | titul, venovani-1–2, porcacchi-1–8, obsah-1–3, jezdec, 001–012 |
| P2 | 013–042 |
| P3 | 043–070 |
| P4 | 071–098 |
| P5 | 099–123 |
| P6 | 124–152 |
| P7 | 153–182 |
| P8 | 183–212 |
| P9 | 213–235, 240–246, 251–254 |

Strany 236–239 a 247–250 do druhého kola nepatří (revidovány samostatně v dávkách O1 a O2): neotvírej je.
