# Zadání revize – Luis Gutiérrez de la Vega, Nuevo tractado y compendio de re militari (1569)

Platí vše ze `zdroje/ZADANI_AGENTUM.md` (přepis, bloky, překlad, výstup) – přečti ho celé. Navíc přečti zprávy své
dávky `zdroje/kontrola/prepis-<dávka>.md` a `preklad-<dávka>.md` (sporná místa, tiskové chyby).

## Úkol
Strana po straně: (1) přepis `de` proti skenu (`obrazky/sken-NNNN.jpg`; namátkově celé odstavce, vždy místa
`[?]` a místa ze zpráv; čísla a marginálie vždy), (2) věrnost a úplnost `cs` proti `de`, (3) plynulost češtiny,
(4) terminologie a odkazy podle tohoto zadání, (5) poznámky (věcná správnost, stručnost, výpočty). Opravy dělej
přímo; po revizi strany nastav `stav: zkontrolovano` (`overeno_clovekem` zůstává `false`). Ukládej stranu po straně.

## Závazné sjednocení (rozhodnuto po překladu všech dávek)
- **hilera = řada** (muži vedle sebe; „cinco por hilera“ = pět vedle sebe, „45 por hilera“ = šířka čela).
  Dávky A a D mají místy „zástup“ – převeď na „řada“ a oprav poznámky, které vycházejí z „zástupu“ (výpočty šiků
  v kap. 47: n řad po n mužích zůstává čtverec, jen pojmenování). `{hilera}` / `{hileras}` je odkaz na heslo řada.
- **esquadra = desátka** (oddíl desátníka, asi 25 mužů; ne „desátek“, ne „desátnický oddíl“); cabo de esquadra
  i caporal = desátník; esquadron = šik.
- **bagaje(s)** = podle smyslu „soumaři / soumaři a povozy“ (zvířata a vozy, které dodávají obce) nebo
  „zavazadla“; odkaz `{bagajes}` (heslo zavazadla) při prvním výskytu na stránce v obou případech.
- **tercio** = tercio, střední rod (tercio, tercia, v terciu, tercií), odkaz `{tercio}`; kde jde o třetinu šiku
  (předvoj / hlavní voj / zadní voj při šikování, kap. 29–38), smí stát „tercio (třetina)“ – jednou poznámkou.
- **posada** = kvartýr; **poliça / boleta** = ubytovací lístek (bez `{}`); **alojamiento** = ubytování / ležení
  podle smyslu (odkaz ležení); **aposentador / furriel** = furýr.
- **guardia / guarda** = stráž, **cuerpo de guardia** = hlavní stráž, **centinela** = hlídka, **ronda** =
  obchůzka, **nombre** = heslo (odkaz jen ve smyslu hesla stráží).
- **camarada** = kamarádstvo (skupina vojáků sdílející kvartýr a stravu; bez `{}`); **vando** = vyhláška (bez
  `{}`); **ventaja** = příplatek (bez `{}`); **picas secas** = holé píky (bez `{}`); **manga** = rukáv (střelců);
  **escaramuza / escaramuça** = šarvátka; **encamissada** = kamisáda (noční přepad); **muestra** = přehlídka;
  **bastimentos** = proviant; **arcabuzeria** = arkebuzíři; **sargento mayor** = nejvyšší šikovatel;
  **maestre de campo** = mistr ležení; **general** = generál.
- **Nadpisy:** kapitoly v `cs` jednotně „Kapitola 12. Jak se mají …“ (číslo arabsky, za číslem tečka); části
  „Část první.“, „Část druhá.“, „Část třetí.“. **Obsah (Tabla, 074v–076r)** musí mít názvy kapitol shodné
  s přeloženými nadpisy v textu – revizor dávky D je po dokončení ostatních dávek sjednotí podle nadpisů
  (nadpisy v textu mají přednost).
- Oslovení kardinála: „Vaše Jasnost a Důstojnost“ (I. y R. S. rozepsat v `cs`); „Su Magestad“ = „Jeho
  Veličenstvo“; „Magestad Cesarea“ (10 r) přelož doslova „císařské Veličenstvo“ s poznámkou (titul převzatý
  z doby Karla V.).
- Odkazy `{…}`: nově jsou v glosáři i výše uvedené termíny (furriel, caporal, bagajes, posada, guardia, cuerpo de
  guardia, tercio, encamissada, muestra, escaramuza, manga, bastimentos, ronda, alojamiento, hilera, esquadra,
  nombre, sargentos mayores) – doplň `{tvar}` při prvním výskytu na stránce, kde chybí.

## Odkazy do glosáře
Po revizi spusť `python -I nastroje/over_glosar_odkazy.py knihy/vega-1569` a nefunkční odkazy **ve své dávce** buď
oprav na známý tvar, nebo `{}` odstraň (glosář needituj; chybějící důležitý pojem navrhni ve zprávě). Tvar v `{}`
musí přesně odpovídat textu `de` dané strany.

## Výstup
`python -I nastroje/over_strany.py knihy/vega-1569 <id …> --prisne` – 0 chyb. Zpráva
`zdroje/kontrola/revize-<dávka>.md`: co bylo opraveno (přepis / překlad / terminologie / poznámky, s příklady),
co zůstává sporné (ES + CS + důvod), nejistá čtení. Do odpovědi shrnutí do 10 řádků. Pracovní soubory jen ve své
podsložce scratchpadu; výřezy po použití mazat (disk C: je skoro plný).
