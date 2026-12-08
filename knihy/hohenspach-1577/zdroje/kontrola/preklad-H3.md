# Překlad dávky H3 – Hohenspach 1577, strany 016r–025v (skeny 51–70)

Všech 20 stran má `stav: prelozeno`, `overeno_clovekem: false`. `over_strany.py --prisne`: 0 chyb, 2 varování
(022v, 024r – „fein“ je skutečné slovo tisku: *fein sehen*, *fein weit*). `over_glosar_odkazy.py`: v dávce 0
nefunkčních odkazů. Originál přepsán podle skenů (`hoh/pdf/i051–i070.jpg`), OCR jen pomocně.

## Obsah
- **016r–018r** – konec vzorového přehlídkového rejstříku hejtmana Hanse von Barck (listy střelců s hákovnicemi
  a knechtů s přeplatky); každá strana = jeden list rejstříku se součtem osob, hákovnic, přeplatků. Převedeno
  jako `tabulka` (značka | jméno | přeplatek) + součet (`seznam`/`tabulka`).
- **018v** – závěr rejstříku: 145 osob, 135 přeplatků, hákovné 8 ¼ = 288 ¼ žoldu = 1153 zl.
- **019r–019v** – „Volget wie man sich in besuchung der krancken Knecht verhalten sol“: prohlídka nemocných,
  společné přepočítávání rejstříku přehlídkového a hejtmanského písaře; „Volgt, wie man die Register soll ordnen“.
- **020r–020v** – sečtení na žoldy, převod ×4 na zlaté; „Volget nun die Bezalung“; tabulka „Aussetzung im abzalen“
  (14 řádků = listy rejstříku).
- **021r–022r** – poukaz na platebníka, výplata cizí mincí, drobnou mincí v pytlích, komis, výplata suknem (loket,
  krejčí); kvitance platebníkovi – vzor listiny (Hans von Barck – Frantz Krollmann, pluk Lazara von Schwendi).
- **022v–023r** – „Volget die bezalung“: první výplata podle přehlídkového rejstříku, „dedit“, opis rejstříku.
- **023r–024v** – „Volget, wie man die Embter besetzen vnd Rotten machen solle“: volba úřadů zvednutím ruky,
  tvoření rot, lístek a původní rejstřík rot (D/H/A), půjčky a komis na rotu.
- **024v–025r** – zkratky výzbroje a ceny (celá zbroj 12 zl., ostatní 10 zl., píka 1, hákovnice 4, útočná přilba
  2 zl.), sráží se polovina; koruna po 93 kr.
- **025v** – „Doppel soldner Rott“: vzorová rota 6 dvojžoldnéřů s přeplatky, výzbrojí, půjčkami a výpočtem.

## Výpočty (přepočítáno)
- **016r, 016v, 017v, 018r** – součty stran souhlasí (9/9 H; 10/10 H; 9 os./2 H/1 přepl.; 8 os./2 H/3 ½ přepl.).
- **017r – NESOULAD:** strana má 7 jmen se značkou H (vč. „Hk.“), „Hacken 7.“; souhrn na 020v (12. řádek) uvádí
  5 hákovnic a s pěti vychází i celkových 33 hákovnic a hákovné 8 ¼. Ponecháno, poznámka na 017r a 020v.
- **020v** – součty sloupců souhlasí: osob 145, přeplatků 135, hákovnic 33; 33 × ¼ = 8 ¼; 145 + 135 + 8 ¼ = 288 ¼;
  × 4 zl. = 1153 zl. Totéž 018v a kvitance 022v – souhlasí.
- **025v** – žold: 6 osob + 8 přeplatků (i½ + ij + j½ + j + j + j) = 14 žoldů × 4 zl. × 2 měsíce = 112 zl. – souhlasí.
  **Srážka 50 zl. 58 kr. – NESOULAD:** polovina výzbroje 33 zl. 30 kr. + osobní půjčky 5 zl. 42 kr. + 2 tolary +
  půjčky rotě 3 tolary + 2 koruny (3 zl. 6 kr.) + 2 dukáty (3 zl. 30 kr.); s tolarem po 68 kr. (vychází přesně z
  výpočtu roty střelců na 026v) = 51 zl. 28 kr., tj. o 30 kr. (½ píky) víc; tištěná částka vyjde jen s tolarem po
  62 kr. nebo bez jedné píky. **„Soll euch noch zalen fl. 61. kr. 27.“ – CHYBA:** 112 − 50:58 = 61 zl. 2 kr., což
  potvrzuje součet výplaty na 026r (60 zl. 27 kr. + 35 kr.). Poznámky na 025v (shodné se zápisem agenta H4 na 026r).

## Sporná čtení a vady tisku (vše ověřeno ve skenu)
- **016r** „Fridenrich Thumb.“ na samostatném řádku bez značky, další řádek „H. – von F.“ bez jména – posunutá sazba
  jednoho záznamu (Fridenrich Thumb von F.); přepsáno 1 : 1 podle tisku, vysvětleno poznámkou.
- **017r** „Hk.“ u Leonhardta von Geging – jinde se nevyskytuje; výklad k. = kranck (nemocný) uveden jako nejistý.
- **018r, 025v** znak podobný „ʒ“ ve sloupci přeplatků = ½ (potvrzeno součty: 015v 9, 018r 3 ½, 025v 8); v `de`
  přepsán jako „½“ („i½“, „j½“, „½.“). Pozor pro H2 (listy 10 r – 15 v) – jednotný přepis.
- **018v** „Anno 1560“ × záhlaví rejstříku na 10 r „M. D. LXVI.“ a kvitance 022v „Anno 66“ – zřejmě tisková chyba
  (1566); ponecháno, poznámka.
- **019v** „ꝑ nota“ rozepsáno „per nota“; **025r** „ꝑ 12. fl.“ → „per 12. fl.“ (p s přeškrtnutou nožkou).
- **021v** „Lentenampts“ – tisková chyba za *Leutenampts* (převrácené u); ponecháno, bez `{}`.
- **023v** „mie mit diesem“ – tisková chyba za *wie*; ponecháno, poznámka.
- **023r/023v** jako první se volí „Furierer“, v příkladu hlasování však „vnser Führer“ – poznámka (záměna nebo jiný úřad).
- **024v, 023v** „bräder“ (tisk å) vs. „brüder“ – přepsáno podle tisku.
- **025r** zkratka „R. R.“ pro *gestreifft Rüstung* nesedí s přívlastkem (g R, sch. R., W. R.) – poznámka.
- **025v** „1. fl. 20. k. 17. kr.“ – „k.“ ponecháno podle tisku (= kr.).
- **021r** „im schiessen“ přeloženo „při vysypávání peněz“ (nejisté, poznámka).
- Slova přes hranici stran přesunuta: *wider-umb* → 020r, *E-len* → 022r, *V-bersöld* → 022v, *gemach-ten* → 023r,
  *he-be* → 023v; kustody a signatury (D, D 2–5, E) vynechány. Fleuron na 025r nepřepsán (ozdoba).
- Vady skenu: žádné (listy navazují, kustody souhlasí).

## Terminologická rozhodnutí
- Vbersold/Vbersöld = přeplatek (glosář); Hacken v rejstříku = hákovnice; Hackengelt = hákovné (bez `{}`, není v glosáři).
- abzelen / abzalung = (pře)počítat / vyúčtování; bezalung = výplata; dedit ponecháno (poznámka).
- gut gemacht / ausgethan = uznán / vyřazen. Quittung = kvitance; Pittschier = pečeť (bez `{}`).
- „Kriegszal oder Pfennigmeister“ = válečný platebník neboli pokladník; Zalmeister = platebník (glosář).
- Jména osob a místa ponechána; známá města počeštěna (z Ulmu, z Esslingenu, z Isny, z Füssenu, z Hamburku,
  Klosterneuburg). „Dauid“ → David (jako H4 na 026r–v).

## Návrhy do glosáře
- `hakovne` – cs: hákovné; de: Hackengelt, Hacken gelt; kategorie: žold/peníze; pozn.: příplatek střelci s hákovnicí,
  u Hohenspacha ¼ žoldu = 1 zl. měsíčně.
- `tolar` – cs: tolar; de: Thaler, Thalern, T.; kategorie: mince; pozn.: u Hohenspacha (026v) počítán po 68 kr.
- `kvitance` – cs: kvitance; de: Quittung, quittieren, quittiren; kategorie: listiny.
- `pecet` – cs: pečeť (pečetidlo); de: Pittschier; kategorie: listiny.
- `dedit` – cs: dedit (zaplaceno); de: dedit; kategorie: písařství; pozn.: lat. „dal“, poznámka písaře o výplatě.
- přehlídkový rejstřík – tvar *Musterregister* (jedním slovem) zatím glosář nemá; nyní „Muster Register“ vede na
  heslo *přehlídka* – zvážit samostatné heslo `přehlídkový rejstřík` (Muster Register, Musterregister, Musterregisterlin).
- `rejstrik-rot` – cs: rejstřík rot; de: Rottregister, Rottzedel (lístek rot).
- *Musterschreiber* je v glosáři u hesla *písař*; kniha.yaml chce „přehlídkový písař“ – zvážit samostatné heslo.
- *Embter*, *Ampter* (úřady) doplnit k heslu úřad (služební); *Leutenampts* k heslu poručík.

## Osoby a místa pro rejstřík
- Lazarus von Schwendi („Lazari von Schwenden“, 022r) – císařský rada a plukovník.
- Hans von Barck (022r; hejtman vzorového rejstříku), Frantz Krollmann (022r; válečný platebník) – osoby vzoru.
- Klosterneuburg („Closter Newburg“, 018v, 022v).
- Jména knechtů ve vzorech (016r–018r, 025v) – zřejmě ilustrační (abecední řady jmen); místa: Ulm, Esslingen, Isny („Ißna“), Füssen,
  Zeitz, Hamburg, Stein, Werth, Geging.
