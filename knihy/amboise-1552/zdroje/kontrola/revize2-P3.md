# Revize, druhé kolo – dávka P3 (026r–039v)

Hotovo: 026r 026v 027r 027v 028r 028v 029r 029v 030r 030v 031r 031v 032r 032v 033r 033v 034r 034v 035r 035v 036r 036v 037r 037v 038r 038v 039r 039v

Postup: nejdřív `cs` celé dávky v kuse, potom `cs` × `de` větu po větě. Všech 28 stran jsem prošel na snímcích celých stran proti `de`; sporná písmena jsem zvětšil
a přepis navíc strojově porovnal s OCR (zbylé rozdíly jsou zkratky, iniciály, ſ/f a chyby OCR).

## Počty
- `de`: 2 opravy na jedné straně (027v), obě vracejí tiskovou chybu, kterou přepis mlčky opravil.
- `cs`: 3 opravy smyslu nebo jednoznačnosti, 4 opravy češtiny (026v nadpis, 035r čas slovesa, 038r nadpis, 039r „tak bohatý“).
- Poznámky: 1 přepsaná (034r).
- Beze změny 19 stran.

## Věcné opravy
| Strana | Před → po | Důvod |
|---|---|---|
| 027v `de` | *craincte* → *eraincte*; *proprement* → *propremeut* | tak to tiskař vysadil (záměna e/c, obrácené n); ostatní takové chyby (*Baabares, qn'il, cuerus*) v `de` také zůstávají |
| 028r | „Co ti říkám o barbarech, platí o nevěřících, například o Turcích“ → „Když ti mluvím o barbarech, míním nevěřící, například Turky“ | *Ce que ie te dis des barbares: c'est des infideles*: autor vysvětluje, koho barbary myslí, nerozšiřuje výrok na další skupinu; jen tak navazuje věta o křesťanech |
| 031r | „než by se dostali do jeho kruté moci“ → „… do moci někoho tak krutého“ | „jeho“ se v české větě nemělo k čemu vztahovat |
| 033r | „odvaha a jistá zkušenost s vítězením“ → „odvaha a osvědčená zkušenost“ | *seure experience*; „jistá“ se četlo jako „nějaká“ |
| 034r pozn. 2 | „Míní se patrně Gaius Marius“ → „Tisk má *Marcus* místo *Marius*…“ | viz níže |

## Sporná místa
**Rozhodnuto**
- **034r** *Marcus* = Marius. Dvojí porážka krále Boccha, jeho žádost o příměří, spor mezi veliteli i úvaha o nestálosti štěstí dohromady odpovídají jen Mariovi ve válce s Jugurthou.
  Opírám se o obecnou znalost Sallustia; v připravených pramenech jeho text není, proto poznámka číslo kapitoly neuvádí.

**Zbývá k rozhodnutí člověkem (text beze změny, poznámky odpovídají)**
- **031r** *par leger droict*, „při tak malém právu“. Pokračování na 031v (krutost nemá být větší než vítězství) zvolený smysl podporuje, doslovné znění ale jisté není.
- **033r** *en faisant la cause*, „udat důvod“ × „vymyslet si“ (*faignant*). Pro druhé mluví 033v, kde má hejtman vojákům namlouvat i nepravdu, a tvar *faignant* jinde v knize; tisk má ale zřetelně *faisāt*.

## Poznámky a prameny
V `<SCR>/lat/` jsem znovu ověřil obsah: Frontinus I 5, 22 (026v, Spartacus), II 4, 9–10 (035r), II 5, 23 (037r); Vegetius III 26 (033v, 034r). Poznámky odpovídají textu a netvrdí víc.

## Přes hranici dávky
Přechody 025v/026r a 039v/040r se čtou plynule. Obrácená nebo zaměněná písmena mohl přepis mlčky opravit i na jiných stranách; ve zbytku knihy jsem to neprověřoval.

## Kontrola
`over_strany.py --prisne`: 28 stran, 0 chyb, 1 varování (037v blok 1, nepoměr délek; krátký zbytek odstavce, text je úplný). `over_glosar_odkazy.py`: 0 nefunkčních odkazů.
Glosář: bez návrhů.
