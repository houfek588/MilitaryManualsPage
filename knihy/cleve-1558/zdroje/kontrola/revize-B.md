# Revize – dávka B (str. 13–32; sken 20–39)

Všech 20 stran jsem porovnal se skenem (IIIF 1400 px). Přepis `de` je úplný a věrný tisku a nic jsem v něm neměnil.
Kustody a signatury jsou správně vynechány, návaznost na str. 12 a 33 je v pořádku. Všechny strany mají
`stav: zkontrolovano` a `overeno_clovekem: false`. `over_strany.py --prisne` hlásí 0 chyb a 0 varování,
`over_glosar_odkazy.py` 0 nefunkčních odkazů.

## Změny
| strana | změna |
|---|---|
| všechny | Samotné *mareschal* je nově „maršálek“ (dosud „maršál“), jak určuje ZADANI_REVIZE. *Mareschal de l'host* = polní maršálek, *mareschal des logis* = kvartýrmistr, *preuost des mareschaulx* = profous maršálů. |
| 014, 017, 018, 020, 032 | *lieutenant (general)* jako zástupce knížete = „místodržitel“ **bez `{}`**. Dříve tu bylo `{lieutenant}` / `{lieutenant general}`, které odkazovaly na poručíka / generálního místodržitele. Poručík `{lieutenant}` zůstal jen na 013 (*lieutenant de preuost*) a 016 (zástupce polního maršálka). |
| 014 | Plynulost: méně „řečený“, rozdělené souvětí. Doplněn podmět „[kníže] neustanovil“. |
| 015 | *amenez en l'host* = „přivedou do ležení“. Doplněno `{barrieres}`. Poznámka k *mort butin* zkrácena a odkazuje na str. 12. |
| 016, 017 | Vypuštěny poznámky, které opakovaly glosář (*lieutenant* = poručík; *acoustes* = escoutes). Poznámky přečíslovány. |
| 017 | „[výdaj] se písaři uzná v účtech“ (dříve nejasné „mu“). „a teprve potom polnímu maršálkovi“ (ne „svému“). |
| 018 | *ledict mareschal* (mosty a cesty) = „řečený maršálek [kvartýrmistr]“. |
| 021 | *demy ronds faicts de carroy* = „výstupky udělané přímo z vozové hradby {carroy}“. Zemina z příkopů je navršena „k vaší vozové hradbě“. Doplněno `{faulcons}`, `{barrieres}` a `{archiers de corps}` (tělesní lučištníci). *vostre mareschal* = „váš [polní] maršálek {mareschal}“. Zkráceny poznámky (vozová hradba je v glosáři). |
| 023–024 | *vostre ordre en deuiendroit moindre* = „váš šik by tím zeslábl“ (dříve „vašeho šiku by tím ubylo“). |
| 025 | Místo „le chief des premiers“ je přeloženo jednoznačně (viz níže) a poznámka zpřesněna. Ze Solmsova výkladu je vypuštěno „maršálovu“ (profousovi). |
| 030 | **Věcná oprava:** *ne feroye marcher qu'vn chariot de front* = „nechal bych jet vozy jen po jednom“ (dříve chybně „jeden vůz vedle druhého“), při širší cestě „po dvou vedle sebe“. |
| 021–031 | Glosářové `{carroy}`, `{faulcons}`, `{gens de cheual}` a `{gents de pied}` jsou doplněny při prvním výskytu na stránce. „převézt“ je nahrazeno „převést“ (vojsko přes most). |

## Rozhodnutá sporná místa (ze zprávy preklad-B)
- **025** *pi[err]es*: ve skenu je slovo zakryto skvrnou (*pi…s*). Čtení *pierres* = kamenné koule ponechávám, poznámka zůstává.
- **025** *y doibt estre le chief des premiers, s'il n'a connestable ou mareschal …*: chápu jako vrchního velitele
  (knížete), který má být sám v čele, nemá-li zkušeného konetábla či maršálka. Překlad: „Nemá-li velitel konetábla nebo maršálka znalého
  řemesla, jemuž by důvěřoval, má tam být sám mezi prvními, aby sestavil pořádek, jaký zamýšlí.“ Alternativní výklad
  i Solmsovo čtení („profous“) jsou uvedeny v poznámce.
- **020, 025** *gensdarmes* = celé vojsko → „válečný lid“ bez `{}`. Odpovídá to ZADANI_REVIZE (obecný význam).
- **013, 016** *lieutenant* jako zástupce úředníka = poručík `{lieutenant}`. Potvrzeno.
- **021** *ceulx qui doibuent estre de l'ordre de bataille*: ponechávám „ti, kdo mají náležet k bitevnímu šiku“ s poznámkou.
- **027** *qu'en tout le carroy … seroit passée*: *passée* se shoduje s *bande*, tedy „aby za celým vozovým vlakem
  dělostřelectva šla ještě rota pěších“. Výklad sedí s důvodem uvedeným hned dál (největší rota uprostřed). Ponecháno.
- **024** *conuiue*, **029** *au bat*, **030** *pissent*, *orde*, **027** *reterroye*: tiskové chyby jsou ponechány v `de`
  a vysvětleny v poznámkách. Ověřeno ve skenu.

## K rozhodnutí člověkem
- **Sjednocení „maršálek“ vs. „maršál“ v sousedních dávkách**: dávka A (např. str. 12 „maršála {mareschal}“,
  „řečenému maršálovi“) a dávka C (str. 33 a dál) mají ještě „maršál“. Doporučuji v celé knize používat „maršálek“.
- **018** *Item doibt ledict mareschal, scauoir tous les ponts …*: podmět je nejistý. Může jít o polního maršálka
  (o mostech pak knížete zpravuje kvartýrmistr), nebo o kvartýrmistra, o němž je celý oddíl. Zvolil jsem kvartýrmistra
  („řečený maršálek [kvartýrmistr]“).
- **019** *vn pot pour l'afforaige de la mesure*: překládáno „jako poplatek za stanovení ceny podle míry“. Přesnější
  by mohlo být „za úřední stanovení (ocejchování) míry“. Ponecháno s poznámkou.
- **015** *amenez en l'host*: přeloženo „do ležení“ (smysl), doslova „do vojska“.

## Tiskové chyby
- 024 *conuiue* (za *conuine*), 027 *reterroye* (za *retiendroye*?), 029 *au bat* (za *au bout*), 030 *pissent*
  (za *puissent*), *orde* (za *ordre*) a *ennemus* (tisk; v `de` je *ennemis*, ponecháno), 031 *larmée* (bez apostrofu).
- 025: inkoustová skvrna na slově *pierres* (vada exempláře).

## Návrhy do glosáře
| id | cs | fr tvary | kategorie | pozn |
|---|---|---|---|---|
| vozova-hradba (doplnit tvar) | vozová hradba / vozy | carroys, charroy | ležení | doplnit množné *carroys* |
| dělo (doplnit tvar) | dělo | pieces d'artillerie | dělostřelectvo | `{pieces d'artillerie}` nyní nefunguje (jen jednotné číslo) |
| falkon (pozn) | falkon | faulcon(s) | dělostřelectvo | heslo nemá poznámku. Návrh: „lehké polní dělo malé ráže (koule asi 1–3 libry), u Filipa Klevského v ležení ve výstupcích vozové hradby a na pochodu v čele i na konci vozů“ |
| jezdecka-hlidka | jezdecká hlídka | coureurs | jízda | lehcí jezdci na výzvědách před vojskem a za ním |
| predjezdci | předjezdci | auantcoureurs | jízda | přední jízdní hlídka (v noci slouží jako naslouchací hlídka) |
| zadni-hlidka | zadní hlídka | arrierecoureurs | jízda | jezdci za zadním vojem, drží výšiny a nesmějí ztratit zadní voj z dohledu |
| kolubrinnik | kolubrinník | coulouuriniers | zbraně | střelec z ruční kolubriny |
| zasobovaci-stanice | zásobovací stanice | estape, estapes | zásobování | místo shromažďování a výdeje potravin na trase |
| korouhev (doplnit tvar) | korouhev | estandart | útvary | signál *sonner l'estandart* = ke korouhvi |

Osoby a místa pro rejstřík: Karel Smělý (str. 23), Olivier de la Marche (str. 23), Itálie (*esplanade*, str. 27).
