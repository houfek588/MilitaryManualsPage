# Zadání revize – Albrecht von Preußen, Kriegsordnung (rukopis, Královec 1555)

Platí vše ze `zdroje/ZADANI_AGENTUM.md` (skeny, nástroj výřezu, pravidla přepisu a překladu, výstup) – přečti ho
celé. Přečti také zprávu překladu své dávky `zdroje/kontrola/preklad-B<NN>.md` a projdi sporná a nejistá místa.
Text je přepsán ze skenu rukopisu bez OCR – **přepis `de` je stejně důležitý jako překlad**.

## Úkol
Strana po straně: (1) přepis `de` proti skenu (výřezy ×2, řádek po řádku; čísla, částky a míry; vynechaná nebo
zdvojená slova; nejistá čtení z překladové zprávy rozhodni, nebo ponech s poznámkou), (2) věrnost a úplnost `cs`,
(3) plynulá čeština, (4) terminologie a odkazy `{}` podle tohoto zadání a glosáře, (5) poznámky – věcná
správnost, stručnost; **přepočítej součty a výpočty**, (6) nadpisy a jejich úrovně, (7) u kreseb popis proti
skenu (počty houfů, rozestavení; nic nevymýšlej). Opravy dělej přímo; po revizi nastav `stav: zkontrolovano`
(`overeno_clovekem` zůstává `false`). Ukládej stranu po straně (yaml_io.dump(obj, Path)).

**Hranice dávek:** zkontroluj navázání první strany své dávky na poslední stranu předchozí a poslední strany na
první stranu následující (slovo celé na straně, kde končí; česká věta plynule navazuje; `pokracovani: true`).
Cizí strany needituj – nesoulad uveď ve zprávě.

## Závazné sjednocení (rozhodnuto po překladu; glosář byl doplněn – odkazy, které překladatelé odstranili, vrať)
- **Sel / Seil = provazec** (knižní heslo; ne „provaz“ ani „sel“), Rut / Rutten = **prut**; 1 provazec = 10 prutů
  = 140 stop, 1 prut = 14 stop (fol. 69 r). Přepiš všechny výskyty „provaz/provazů/sel“ v této míře na
  provazec / provazce / provazců …; `{Sel}` při prvním výskytu na stránce.
- **Haufen / hauffen = houf** (knižní heslo, odkaz `{hauffen}` nyní funguje), gewaltiger / gewaltigen hauffen =
  **hlavní houf**, Schlachtordnung / Ordnung = **šik**, figur = **obrazec** (nadpisy „Volget die N figur der
  schlachtordnung“ → „Následuje N. obrazec šiku“), geuierte ordnung = čtverhranný šik.
- **Schloss = hrad** (odkaz funguje), **Arclarey = dělostřelectvo**, **Ritterschafft = rytířstvo** (nové heslo),
  Reisige = jízda / jezdci, fusknecht = pěšáci / pěchota.
- **Stadt vnd Regiment** v nadpisech = **„stav a zřízení“**; Regiment jako útvar = pluk (`{Regiment}`), jako
  vláda / správa bez odkazu.
- **Feldherr = vojevůdce** (knižní glosář; odkaz `{Feldherr}` vede na vojevůdce), Kriegsherr = válečný pán.
- **Handtlanger = pomocník u děla** (nové heslo), Futtermarschalch = **pícní maršálek** (nové heslo), fürlon =
  **vozné** (nové heslo), Last = **last** (knižní heslo; 1 last = 60 korců).
- gegenzug / gegen figur = **protišik** (nepřítel nakreslený proti šiku; bez odkazu), horn / hörner = **roh (šiku)**
  (odkaz funguje), vortheil / fortell = výhoda (bez odkazu), beschlus = **uzávěr** (vozové hradby; bez odkazu),
  malstadt = bojiště (bez odkazu), quadraten = čtverce (bez odkazu), kriegsrüstung = válečná výzbroj (bez odkazu).
- Nově fungují tvary mj.: grob / gros geschütz (těžká děla), feldtgeschutz, geringsten pferdt (lehká jízda),
  wundtartzt (ranhojič), Ernholt (herold), Trumeter, heuptleuth, Feldtheuptman (nejvyšší polní hejtman),
  feldtmarschalch, kriegs Reth / kriegsrethen (válečný rada), leuttenampt, geschirmeister (vozmistr), zeugk,
  zeugkdiener, schantzpauren, Basilischken, scharffe metzen, Feltschlangen, Mortir / martir, Nachtigal,
  falckonetlein, Pfeningmeister, ladtschauffeln, hagelgeschos, Zintstrick, thunen, profiant, peuth, schulthes,
  bassart, pruckwagen, furiren, getzelt, panir, Jgel, Stadthalter. Ověř výpisem glosáře a odkazy doplň.
- **Verše** (titul, kartuše, rýmovaná předmluva) jsou bloky `typ: verse` (seznam řádků de = seznam řádků cs).
- Titulatura: E. Kö. Mt. = **Vaše královská Milost**.
- Turecké hodnosti (209r–212r): Beglerbeg = beglerbeg, Bascha = paša, Sanziack = sandžakbeg, Janitscharen =
  janičáři (`{}` jen u janičářů – heslo existuje), ostatní bez odkazu s krátkou poznámkou.

## Nadpisy
Úroveň 1 jen u oddílů: titul, věnování, rýmovaná předmluva, rejstřík, 001r (posádka hradů), 003v (artikulní list),
015r (dělostřelectvo), 035r (polní zbrojmistr), 051r (výsada dělostřelectva), 053r (rytířstvo a jízda), 060r
(hlavní houf pěchoty), 073r (jezdci a pěšáci na tažení), 077v (tažení, obléhání, bitva), 085r (obrazce šiků),
171r (obrazce přeskupení), 181r (obrazce vozových hradeb), 203r (ležení – nadpis podle rukopisu), 209r (zpráva).
Úroveň 2 = kapitoly a jednotlivé obrazce, úroveň 3 = drobné podnadpisy (např. „Das erste geschlecht“ u děl).

## Známé mezidávkové věci (ověř ve své dávce)
- 028r: souhrn „Suma aller stuck“ (232 kusů, 1660 vozů, 8058 koní, 3546 osob, 87 586 zl.) podle přepočtu B05
  SOUHLASÍ – oprav poznámku, která tvrdí, že nelze přepočítat.
- 063r/063v (B09) × 064r (B10): součet praporce 2468 zl. obsahuje hejtmana dvakrát (správně 2360); čtení
  „geuar“ (063v) × „angenar“ (064r) – sjednoť podle skenu (ohne alle gefährde = přibližně).
- 036v → 037r a 082v → 083r: ověř navázání věty.
- Úrovně nadpisů u druhů děl (018r–027v): „Volget das N geschlecht“ = 3, „Nun folget das feldtgeschutz“ = 2.

## Odkazy do glosáře
Po revizi spusť `python -I nastroje/over_glosar_odkazy.py knihy/albrecht-1555`; nefunkční odkazy ve své dávce
oprav nebo `{}` odstraň (glosář needituj; návrh do zprávy). Tvar v `{}` musí přesně odpovídat textu `de`.

## Výstup
`python -I nastroje/over_strany.py knihy/albrecht-1555 <id …> --prisne` – 0 chyb. Zpráva
`zdroje/kontrola/revize-R<NN>.md`: co bylo opraveno (s příklady; zvlášť opravy přepisu `de`), oddíl **„Sporná
místa (k rozhodnutí)“**, oddíl **„Nejistá čtení“**, problémy na hranicích dávek. Do odpovědi shrnutí do 10 řádků.
Pracovní soubory jen ve své podsložce scratchpadu (`...\scratchpad\alb\R<NN>\`).
