# Zadání revize – Thomas Styward, The Pathwaie to Martiall Discipline (Londýn 1581)

Všechny strany jsou přeložené (`stav: prelozeno`). Úkol: nezávislá odborná korektura dávky – přepis `de` proti skenu,
věrnost a čeština `cs`, terminologie, poznámky a obrazce. Pravidla přepisu, bloků, skenů a terminologie jsou v
`ZADANI_AGENTUM.md` a platí dál. Nejdřív si přečti i `kniha.yaml`, zprávu překladatele `zdroje/kontrola/preklad-*.md`
a přehled glosáře `python -I nastroje/glosar_io.py knihy/styward-1581`.

## Který exemplář platí
Oba exempláře z roku 1581 se místy liší **opravami provedenými během tisku** (zjištěno na str. 82, 83, 85, 89).
`de` sleduje **hlavní sken** (`hlavni/<id>.jpg`), protože na něj odkazuje web. Čistší exemplář (`cisty/<id>.jpg`) je pomůcka
ke čtení. Překladatelé četli hlavně z čistšího, proto u stran do 122 porovnej **celou stranu i s hlavním skenem**.
Významový rozdíl exemplářů uveď v poznámce „Jiný exemplář téhož vydání má …“; pravopisné rozdíly jen ve zprávě.

## Sjednocení napříč knihou (závazné)
- **Oslovení čtenáře nebo velitele:** Styward střídá *you* a *thou*; v češtině vždy **tykání**. Vykání (množné číslo) zůstává ve
  věnování lordu Charlesi Howardovi z Effinghamu, v předmluvě, je-li tam čtenář osloven v množném čísle, a tam, kde mluví generál, prétor nebo
  jiný důstojník k více lidem (řeč na str. 130–131, přísaha na str. 64).
- **Glosář byl po překladu doplněn** (`glosar.yaml`). Kde termín glosáře v `cs` nemá odkaz, doplň ho (první výskyt na straně,
  tvar přesně podle `de`).
- *Captaine* = kapitán, mluví-li se o veliteli setniny; v obecném smyslu vojevůdce (hlavně 130–142) = velitel.
  *Lord high marshall* = nejvyšší maršálek; *Knight marshall* = rytířský maršálek; *Maister of the Campe* = polní maršálek.
- *Mainward / battell* mezi předvojem a zadním vojem = hlavní voj. *Iust square* = pravidelný čtverec.
- *armed pikes* = pikenýři ve zbroji, *vnarmed pikes* = pikenýři bez zbroje; *Holbardes* u počtů mužů = halapartníci.
- *paces* = kroky; přepočet na metry nejvýš jednou na straně, a to v poznámce.
- Tisková nebo početní chyba předlohy zůstává v `de`; překlad smí sledovat správné znění a poznámka to řekne. Čísla
  v obrazcích a tabulkách neopravuj.
- Pasáže převzaté z Machiavelliho (133–141) a Tartaglii (027) jsou doložené na stranách edice; jinou shodu uváděj, jen
  když ji sám najdeš.

## Postup
1. **`de` × sken řádek po řádku**, drobný pravopis (bee/be, -ie/-y, ll/l, &/and, velká písmena) i interpunkce. Čti ze skenu, ne z
   TCP (to je druhé vydání). Tiskové chyby nech, vysvětli poznámkou jen ty, které matou.
2. **`cs` × `de` větu po větě:** vynechávky, zápor, podmět zájmen, čísla, falešní přátelé. Pak čeština: přirozený slovosled, žádné
   anglicismy, úsečný vojenský tón. Neopravuj, co je správně, jen podle vkusu.
3. **Obrazce:** otevři každý soubor `obrazky/obrazec-<id>*.jpg` své dávky a ověř, že je celý, správně otočený, bez cizího textu a sedí
   s popisem; počty v popisu přepočítej u každého obrazce aspoň po částech (řady × muži). Vadný výřez udělej znovu.
4. **Poznámky:** co není jisté, označ „patrně/snad“ nebo škrtni; opakované výklady zkrať. Zkontroluj značky `[^n]`.
5. `stav: zkontrolovano`. Potom `over_strany.py … --prisne` (0 chyb) a `over_glosar_odkazy.py` (0 nefunkčních).
6. Zpráva `zdroje/kontrola/revize-<dávka>.md`: počty oprav podle druhu, důležité opravy, **sporná místa k rozhodnutí
   člověkem** (strana, EN + CS + důvod), rozdíly exemplářů, nejistá čtení a fakta.

| Dávka | Strany |
|---|---|
| A | titul, erb, venovani-1–3, ctenari-1–2, verse, 001–014 |
| B | 015–032 |
| C | 033–051 |
| D | 052–070 |
| E | 071–085 |
| F | 086–102 |
| G | 103–120 |
| H | 121–138 |
| I | 139–155 |
| J | 156–167, tab-01–09, obsah-1–4 |
