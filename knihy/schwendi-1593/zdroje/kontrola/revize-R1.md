# Revize R1 – titul, portret, verse, venovani-1–4, str. 1–13

Všech 20 stran má nově `stav: zkontrolovano` a `overeno_clovekem: false`. Každou stranu jsem porovnal se skenem
(skeny 3, 5–9, 11–23; portrét přes `obrazky/portret-4.jpg`). Výsledky kontrol:
`over_strany.py … --prisne` hlásí 0 chyb a 0 varování. `over_glosar_odkazy.py` nenašel v dávce žádný nefunkční
odkaz; 8 nefunkčních odkazů je na jiných stranách (103, 105, 108, 100, 124, 164, 165).

## Přehled změn

| strana | změny |
|---|---|
| titul | cs: „od zesnulého … hrdiny“ → genitiv „zesnulého … hrdiny“ (navazuje na název); doplněno `{Feldtobersten}` (polní hejtman) |
| portret | popis: opraveno natočení hlavy (tříčtvrteční pohled doleva, oči k divákovi); odstraněn zdvojený „hrudní kus“ vedle kyrysu |
| verse | překlad: *Dioque virtutes in pectore abditas* – „božské“ patří k hrudi (*dio pectore*): „ani ctnosti skryté v jeho božské hrudi“ |
| venovani-1 | beze změn (přepis i překlad odpovídají skenu) |
| venovani-2 | plynulejší věta o římských autorech; pozn. 3: přeformulován zaokrouhlený údaj „před sedmi sty lety“ |
| venovani-3 | pozn. 1 zpřesněna: tisk mluví o *zamýšleném* vydání pod Schwendiho jménem, k němuž nedošlo (původně „nepovolené vydání“) |
| venovani-4 | beze změn |
| 001 | „dopadá ošemetně“ → „dopadá špatně“; „věci přirozené“ → „věci v přírodě“ |
| 002 | beze změn |
| 003 | sjednoceno *Abfall* = úpadek (ne „odpadnutí / rozklad“); *Abgang* = ubývání (kolidovalo s „úpadkem“) |
| 004 | *nit gar zu Boden gehe* → „docela nezanikla“ (místo doslovného „nepadla na zem“) |
| 005 | na hranici 004/005 odstraněno zdvojené „jakož i | stejně tak“; přeformulována vztažná věta o odňatých zemích (dvojznačné „jež“); „zkrotit oheň“ → „utlumit“ (*tämmen*); pozn. 1 bez nedoložené domněnky, že Schwendi psal rozpravu „jako rádce Maxmiliána II.“ |
| 006 | **doplněno vynechané sloveso** na hranici 005/006: *denen müssen die Menschen … nachhengen* → „těch se lidé … musejí rozumně řídit jako podle měrné šňůry“ (v překladu chybělo „musejí“) |
| 007 | beze změn |
| 008 | **přepis**: sken má *jhmie* (ne *jhme*) – v `de` ponechán tisk, poznámka o tiskové chybě; cs „není-li připraven měšcem“ → „nemá-li v měšci dost peněz na potřebné náklady války“; *Praticken* = „úklady {Praticken}“ podle glosáře (místo „pikle“) |
| 009 | *gerathwol* → „šťastné náhody“; průpověď *Der Krieg ist nimmer anzufahen, man sehe dann …* převedena z 2. osoby („nezačínej“) do neosobní podoby jako ostatní průpovědi |
| 010 | *auff die Faust oder Schlacht* → „na ostří meče čili na bitvu“ (místo „na pěst“) |
| 011 | na hranici 011/012 doplněno „aby člověk“, aby věta o ležení (*vnd daß man mitler weil … das Leger schlahe*) měla podmět |
| 012 | doplněny odkazy `{Entsatzung}` (vyproštění) a `{practicieren}` (úklady) |
| 013 | **přepis**: *Veruortheilung* → *Vervortheilung* podle skenu; *der Kriegs vnd Feldtherr* → „válečný pán nebo vojevůdce {Feldtherr}“ podle ZADANI_REVIZE (dříve „válečný a polní pán“); pozn. 1 zkrácena (tisková chyba *Krigsherr*); doplněno `{Befehlsleut}`; pozn. 2 zmírněna („míněno zřejmě“) |

Hranice stran (slova přes zlom *angedeut-ten*, *die-sem*, *Handlun-gen*, *gleichs-fals*, *erhal-ten*, *lan-ger*,
*Hoff-nung*, *Gedan-cken*) jsou správně: slovo je vždy na straně, kde končí. České věty na sebe plynule navazují (po
opravách na 005, 006 a 011). Hranice R1/R2 (013 → 014): str. 13 končí celým odstavcem (*… die Obersten vnd
Befehlsleut.*), str. 14 začíná novým odstavcem bez `pokracovani` – v pořádku.

## Sporná místa (k rozhodnutí)
1. **str. 8, *jhmie***: tisk zřetelně má *jhmie* (výřez skenu), T1 přepsal *jhme*. Ponechal jsem tisk a připojil
   poznámku. Pokud se má zjevná tisková chyba v `de` opravovat, vrátit *jhme* a poznámku smazat.
2. **str. 12, *weil sie vnerbawen***: *weil* může v raně novohorní němčině znamenat i „dokud, zatímco“. Překlad
   „protože nejsou pevně vystavěné“ ponechán a poznámka 2 uvádí obě čtení. Navrhuji zvážit „dokud nejsou vystavěné“.
3. **str. 12, *die Frontier erödete***: z textu není jisté, jestli jde o vlastní, nebo o nepřátelské (turecké)
   pohraničí. Souvislost (bourat menší pevnosti, dobývat hlavní pevnosti) ukazuje spíš na nepřátelské. Překlad
   „zpustošilo pohraničí“ je záměrně neutrální.
4. **str. 12, *der Feind Hilff***: „pomoci nepřátel“ je doslovný překlad, výklad je v poznámce 3. Možný je i volnější
   překlad „pomoci jiných nepřátel [tohoto nepřítele]“.
5. **str. 13, *der Kriegs vnd Feldtherr***: podle ZADANI_REVIZE („Kriegs oder / vnd Feldtherr“) jsem přeložil
   „válečný pán nebo vojevůdce“, i když tisk má *vnd*. Pokud se má u *vnd* psát „válečný pán a vojevůdce“, je to
   změna jednoho slova.
6. **verse, nadpis „In imaginem Baronis Suendii.“** má `uroven: 2`. Zadání úroveň výslovně neurčuje, ponechal jsem ji.
7. **venovani-1, *Lumnitz***: ztotožnění s Lomnicí u Tišnova zůstává v poznámce jako „nejspíš“. Neověřeno.
8. **verse, šifra I. L. A. A.**: poznámka zachovává opatrné čtení (Ioannes Leunclavius Amelburnus, čtvrté písmeno
   nejisté).

## Návrhy do glosáře
| tvar v tisku | český termín | pozn. |
|---|---|---|
| Frontier | pohraničí | nové heslo (z franc. *frontière*; str. 7, 12). Dokud chybí, vysvětluje ho poznámka na str. 7 |
| Kriegsfürst (už existuje) | válečný kníže | beze změny, jen potvrzení užití na str. 8 a 13 |
| Feind, Feindt | nepřítel | heslo chybí, kniha.yaml ho uvádí (už navrhl T1) |
| Schlacht, Feldtschlacht | bitva, polní bitva | heslo chybí (už navrhl T1) |
| Krigsherr | válečný pán | volitelně jako tvar k heslu „válečný pán“ (tisková chyba na str. 13). Zatím je bez `{}` |

Osoby a místa pro rejstřík beze změny proti zprávě `preklad-T1.md`.
