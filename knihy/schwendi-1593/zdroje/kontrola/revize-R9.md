# Revize R9: str. 154–165, rejstrik-1, rejstrik-2, signet

Všech 15 stran má `stav: zkontrolovano`, `overeno_clovekem: false`. Každou stranu jsem porovnal se skenem (skeny 164–178, u sporných míst výřezy).
- `over_strany.py --prisne`: 0 chyb, 2 varování, obě neopodstatněná. „Kapitán justice“ je závazný termín. Nepoměr délek u „ENDE./Konec.[^1]“ způsobuje značka poznámky.
- `over_glosar_odkazy.py`: 0 nefunkčních odkazů v celé knize.

## Hranice dávek
- **153 → 154**: čl. 18 končí na str. 153 a str. 154 začíná novým čl. 19, takže `pokracovani` správně chybí.
- **Uvnitř dávky** navazují věty na hranicích 157/158 („zuge-|führt“ celé na 158), 158/159, 159/160, 161/162, 162/163, 163/164 a 164/165. Všechny mají `pokracovani: true`.

## Opravy

| strana | přepis (de) | překlad / terminologie / poznámky |
|---|---|---|
| 154 | – | čl. 19: „Dále však“ → „Víc však“ (nejde o *Item*); *nachzutrucken* → „dotírat dál na nepřítele“; *preiudiciert* → „na újmu“. Čl. 20: „bojiště a [dobývaná] místa napřed vybojována“ (*Plätz* je v plurálu). Čl. 22: „bodat a bít do něho nebo do nich“, „neprovinil / zasloužil“ (perfektum podle originálu). V pozn. 1 „po vyhrané bitvě“ → „po svedené (zpravidla vítězné)“, protože text o vítězství nemluví. |
| 155 | – | Čl. 24: shoda podmětu („Kdo by to přestoupil, ti všichni…“). Čl. 26: *Zugehörigen* → „příslušníků“, doplněno `{Feldtobersten}`. Čl. 28: *Nachtheil an den Freunden vnd Vortheil an den Feinden* → „co hrozí škodou vlastním a co skýtá výhodu proti nepříteli“. Původní znění šlo číst jako výhoda nepřítele. |
| 156 | – | Čl. 32: *der soll jne damit gebüst haben* → „ten ho tím [po právu] potrestal [a sám za to neodpovídá]“ (*büßen* = potrestat), nová pozn. 2. Pozn. 1 zkrácena, spekulace o „psanci“ vypuštěna. Čl. 34: oprava shody. Čl. 36: „prostřednictvím svého rotního druha“. |
| 157 | – | Doplněno `{Lohsung}` a „Také“ (čl. 37). *Mangel* → „stížnost“ (dříve „nedostatek“). „vybíhat“ → „vyrážet“. |
| 158 | – | Doplněno `{Mercatanter}`. Čl. 45 přeložen znovu: „překáželi a bránili profousovi … v zadržení nějakého zajatce“. |
| 159 | – | 1. odstavec: „pomáhat, radit ani napomáhat“ (*helffen rahten oder fürdern*). Čl. 51: *Fußknecht* → „pěchota {Fußknecht}“. Čl. 54: *zu Todt schlagen* → „zabíjet“. |
| 160 | *notturfftiglich / notturfftiges* → *nottürfftiglich / nottürfftiges* (podle skenu) | Čl. 57: *mässigen* → „mírnit v opíjení“. Čl. 61: *Feinds noth* → „nebezpečí od nepřítele“. Doplněno `{Feldtobersten}` a `{Befelchshaber}`. |
| 161 | – | Čl. 64: „nejvyššího hejtmana {Obersten Hauptmans}“ místo „plukovníka či hejtmana“, pozn. 1 přepsána (viz sporná místa). Čl. 66: „nechat katy požívat svobody [zaručené] obecným právem“, pozn. 2 zkrácena. Čl. 70: „víc přisazovat“ + nová pozn. 3 o nejistém *auffschlagen*. |
| 162 | – | Doplněno `{Articulsbrieff}`. |
| 163 | *Befehlsman* → *Befechlsman* (tisk, ověřeno výřezem) | Doplněno `{Befehlshaber}`, `{bestallung}`, `{Reutterrechten}` a `{Articulsbrieffen}`. Upraven slovosled v bodě 4 („proti právě zmíněnému služebnímu listu Našemu a Svaté říše“). |
| 164 | – | *Feinds verfortheilung* → „nepřátelským ošizováním“ (dříve „nadržováním nepříteli“), pozn. 1 přepsána. *bewehrten Rüstungen* → „osvědčené zbroje“ (dříve „předepsané“). Doplněno `{Schlachtschwerdern}`. Pozn. 3 zkrácena, spekulace o „novince doby“ vypuštěna. |
| 165 | – | *fewrschlagende Büchß* → „krátkou ručnici s křesacím zámkem“. *Hakenschützen* → „střelci z hákovnic“ podle zadání. Doplněno `{Kläppern}`. Poznámky přeskupeny: výpočet praporce (100 + 50 + 50 + 200 = 400, ověřeno, sedí i s čl. 8: 100 + 50 + 40 + 10 = 200 střelců) je nyní u holých knechtů. Pozn. 3 a 6 jsou zkrácené. |
| rejstrik-1 | – | **„Vom abziehen vorm Feind 47“**: v tisku 47 (číslice špatně otištěná, ověřeno výřezem), nadpis je na str. 49. Odkaz vede na `[[049\|str. 49]]`, nová pozn. 2. Ostatní čísla stran souhlasí se skenem i s nadpisy v textu. České názvy jsou sjednocené s nadpisy: „O pronásledování“, „Poručík vojevůdce {Feldtherrn}“, „Mistr vozové hradby, nejvyšší vozmistr“, „Jezdecký korouhevník“, „Šikovatelé, obecní šikovatelé“, „O válečnících obecně“. Opravené odkazy: `{General Oberster}` (glosář: nejvyšší polní hejtman!) → `{General Oberster vber die Fußknecht}` a `{Reutter}` → `{General Reutter Oberst}`. Doplněno `{General Leutenant}`, `{Feldtoberster}`, `{Feldtzeichen}`, `{Brennfahnen}`, `{Capitan de Iusticia}` a `{wartgeldt}`. Poznámky jsou přečíslované podle pořadí. |
| rejstrik-2 | *Feldts* → *Feldes* (tisk) | Doplněno `{Reutterrechten}`. Všech 6 čísel stran souhlasí („ibid.“ = 146). |
| signet | – | Popis zpřesněn podle obrázku: Pegas stojí nad okřídleným vrcholem caducea, hlavy hadů jsou obrácené k sobě, rohy hojnosti stoupají zdola. Výklad symboliky už není podaný jako jistota. |

## Sporná místa (k rozhodnutí)
1. **161, čl. 64** „nach erkandtnuß eines jeden Profosen / oder seines Obersten Hauptmans“: mezi *Obersten* a *Hauptmans* není virgule, proto nyní „nebo jeho nejvyššího hejtmana {Obersten Hauptmans}“ (starší titul velitele pluku). Alternativa je výčet „jeho plukovníka či hejtmana“. Ke zvážení.
2. **164, bod 4** „durch Feinds verfortheilung“: nyní „nepřátelským ošizováním“, protože jde o jednání velitelů vůči vlastním lidem. Alternativa překladatele byla „nadržováním nepříteli“. Obojí je nejisté.
3. **161, čl. 70** „auff dem Spiel mehr auffschlagen“: nyní „víc přisazovat“. Možný je i význam „dávat na úvěr“. Poznámka je doplněná.
4. **156, čl. 32** „der soll jne damit gebüst haben“: nyní ve významu *büßen* = potrestat („ten ho tím [po právu] potrestal“). Překladatel četl „má být s ním vyrovnán“. Smysl (beztrestnost) je v obou případech stejný.
5. **154, čl. 19** „obersten Leutenant“ = nejvyšší poručík (glosář). Věcně jde o císařova generálporučíka. Navrhuji k heslu v glosáři poznámku.
6. **165, bod 6** „fewr oder schwamschlossen“: výklad „ohňový (kolový) / troudový zámek“ je jen pravděpodobný a v poznámce je tak označen.
7. **rejstrik-1**: číslo „47“ je v tisku poškozené (spodek číslice chybí). Čtu 47, protože tvar odpovídá sedmičce v „37“ a „97“. Odkaz ve správném směru vede na str. 49 v každém případě.

## Návrhy do glosáře
- **Nová hesla nebo tvary**:
  - `Hakenschützen, Hackenschützen` → nové heslo „střelec z hákovnice“ (nyní tvar *Hackenschützen* nevhodně u „hákovnice“);
  - `Doppelhaken, doppelhaken` → „dvojitá hákovnice“ (glosář zná jen *Doppelhacken*);
  - `Befechlsleut, Befechlsman` → velitelé (tiskový tvar);
  - `Articul` → artikul;
  - `Kreyß Obersten` → „krajský plukovník“;
  - `Schelm` → „šelma“ (bezectný člověk);
  - `Waalstatt, Walstatt` → „bojiště“;
  - `birschrohr` → „lovecká puška“;
  - `blosser Knecht` → „holý knecht“.
- **Úprava**: k heslu „nejvyšší poručík“ (`obersten Leutenant`) přidat poznámku, že v artikulním listu 1570 jde o císařova zástupce ve velení (generálporučíka).
- **Pozor**: tvar `General Oberster` je v glosáři u „nejvyšší polní hejtman“. U Schwendiho znamená „General Oberster vber die Fußknecht“ nejvyššího plukovníka nad pěchotou, proto vždy odkazovat celým tvarem.
- **Rejstřík osob a míst**: Maxmilián II. (154, pozn.), špýrský říšský sněm 1570 (154, 162, 163), Andreas Wechel a dědicové Claude de Marne a Johann Aubry (signet).
