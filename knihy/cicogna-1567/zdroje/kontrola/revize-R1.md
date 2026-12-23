# Revize – dávka R1 (titul, portret, venovani-1 – 4, spinelli-1 – 2, odpoved, obsah-1 – 3, errata, 001r – 002r)

Všech 16 stran má `stav: zkontrolovano`. `over_strany.py --prisne`: 0 chyb, 2 varování (errata, bloky 8 a 9: hvězdička je signatura předsádky).
`over_glosar_odkazy.py`: 0 nefunkčních odkazů.

## Jak se kontrolovalo
- `de` všech 16 stran přečteno po pruzích ze skenů 4–18 a 142 prvního vydání, znění porovnáno s YAML.
- Z vydání 1583 prohlédnuty věnování (snímky 12, 13), obsah (18, 19), 2r (23), záhlaví listu 39 r (97) a závěrečný list s errata (151). Dopisy, 1r, 1v
  a poslední strana obsahu ve vydání 1583 znovu čteny nebyly.
- Čísla listů v obsahu porovnána strojově s čísly v tisku a ručně s nadpisy v souborech stran. Errata porovnána s poznámkami na 11v, 22v, 30v a 34v
  a na skenu s 22r.

## Počty oprav
| Druh | Počet |
|---|---|
| přepis `de` (obrácená písmena v tisku) | 2 |
| věcné opravy překladu | 13 |
| stylistické úpravy | 6 |
| poznámky (1 nová, 3 přepracované) a popis obrázku (1) | 5 |
| doplněné odkazy na glosář | 6 |

Beze změny textu: portret, venovani-1, venovani-4, odpoved, obsah-3, 001r.

## Důležité opravy
| Strana | Originál | Před → po | Důvod |
|---|---|---|---|
| venovani-2 | la guerra … uersi cerca Imperij | „obrací se k říším“ → „týká se říší … jako své vlastní a určité látky“ | latinské *versari circa*; jde o látku (materia) umění, ne o směr; nová poznámka 1 |
| venovani-2 | ne fu tanto lodato, che … hauesse rotti | „chválen, že“ → „chválen za to, že“ | důvod chvály, ne následek |
| venovani-2 | mal suo grado, s'inalza | vypuštěno přidané „je nucen“ | v originále není |
| venovani-3 | come Idea, & uero essempio di Capitano perfettissima | „idea a příklad nejdokonalejšího vojevůdce“ → „nejdokonalejší idea a pravý vzor vojevůdce“ | *perfettissima* se neshoduje s *Capitano* |
| venovani-3 | che si nella guerra ho imparate, si anco dal discorso, & ragione … ho compreso conseguire | přeformulováno: čemu se naučil ve válce a k čemu dospěl úvahami | věta byla nesrozumitelná |
| venovani-3 | con ambedue i quali | „s oběma“ → „s Vámi oběma“ | následuje množné *le Signorie Vostre*, tedy vévoda a syn |
| spinelli-1 | in parte di quella mercede si … si anco | „zčásti za námahy, zčásti za čas“ → „zčásti odměnou jak za námahy, tak i za čas“ | *in parte* patří k odměně |
| spinelli-1/2 | insieme con il tempo augmento, & riputatione, prendendo | „časem, který přidává na růstu“ → „spolu s plynoucím časem, nabývaje růstu a vážnosti“ | podmětem je adresát, ne čas |
| spinelli-2 | dell'arme benemerite | „zasloužily o zbraně“ → „ve zbrani dobyly zásluh“ | smysl |
| 001v | senza l'occasione, ò il fatto | „skutečného boje“ → „vlastní praxe“ | *fatto* boj neznamená, jen skutek |
| 002r | per conseruatione di esse terre, & delli soldati di ogni sorte | zrušen doplněk „[jak zacházet] s vojáky“ → „aby se tato města i vojáci všeho druhu udrželi“ | oba genitivy závisejí na *conseruatione* |
| 002r | serrarsi in fortezza … con edificij | „v pevnosti ze staveb“ → „v opevnění pomocí staveb“ | *con* je prostředek |

### Porušená věta na 002r
`& finalmente d'ogni cosa che richiede d'ogni atto, di ogni accidente alla militare professione, con ordine & diligenza descritto` – čtení je na skenu 1567 jisté a vydání
1583 je opakuje. Předchozí překlad měl za podmět slovesa *richiede* „každý úkon a každou příhodu“. Nový výklad: tři souřadné genitivy (*cosa, atto, accidente*) závislé na
*si dichiara*, *alla militare professione* patří k *richiede*: „a konečně se s řádem a pečlivostí popisuje každá věc, kterou vojenské povolání vyžaduje, každý úkon a každá
příhoda“. Je to pravděpodobnější čtení, ne jistota; říká to poznámka.

## Sporná místa k rozhodnutí člověkem
1. **002r** – výklad porušené věty (viz výše).
2. **venovani-3** `con ambedue i quali` → „s Vámi oběma“ (vévoda a syn); možní jsou i snoubenci.
3. **venovani-3** `la inestabile allegrezza` → „nevýslovná“ podle vydání 1583 (*ineffabile*); 1567 má zřetelně „nestálá“. Vysvětluje poznámka.
4. **venovani-2** `giustamente` – konec předchozí strany má „gin|stamente“; přepsáno podle tisku `ginstamente` s poznámkou, stejně jako `iutelletto`. Chce-li správce
   obrácená písmena opravovat mlčky, týká se to tří slov (ginstamente, iutelletto, hnmilmente).
5. **spinelli-1** `i uirtuosi pari uostri` → „ctnostní muži“ (možné „zdatní“). Ponecháno.
6. **odpoved** `Minor fratello` → „mladší bratr“; může jít jen o zdvořilé „menší“. Ponecháno.
7. **001r** – dva nadpisy úrovně 1 (název knihy a Předmluva). Ponecháno, odpovídá tisku.
8. **errata** `Benche in tutte non è occorso l'errore` → „ve všech [výtiscích]“. Úsudek podporuje sken 22r, kde manipuly už mají 11 řad.

## Obsah a errata proti skutečnosti
- Čtyři čísla v obsahu nesouhlasí a každé má poznámku: Arme di maglia 60 (61v), Triangolo 40 (39r, list v 1567 chybně číslovaný 40), Rosa Lunata 44 (43v),
  Picche, di che misura 14 (15r). Ostatní souhlasí. Vydání 1583 má tatáž čtyři čísla a list 39 v něm číslo 39 má.
- Obsah udává u čtyřúhelníku správně 700 pěšáků; nadpis na 37v má 600 (poznámka je na 37v).
- Errata: Viola je na 34v, ne na listu 30. Na 22r je číslo v údaji o stranách opravené na nesprávném místě (`per due faccie di file due, & per le altre 11.`);
  poznámka 2 na straně errata je podle toho zpřesněna a souhlasí s poznámkou na 22r.
- Soupis složek: 1567 `Quinterni`, 1583 `Terni`. Při 65 listech textu a jednom závěrečném vychází na složku Q šest listů.
- `nooucento` (obsah-3) je v tisku přehozené, ponecháno bez poznámky.

## Co zůstalo nejisté
- Heslo na signetu: čitelné PRVDEN, NEGOTI, NON FOR, TV, VCAT; zbytek je doplněn v hranatých závorkách. Tvar předmětu u levého boku postavy není zřetelný, popis ho
  neuvádí. Tentýž námět s heslem je i na rubu závěrečného listu (sken 143, jiný štoček), edice pro něj stranu nemá.
- Historické poznámky (Livius XXXV, 14; Artaxerxes; obléhání Parmy 1551–1552; svatba 1565) odpovídají obecné znalosti, v pramenech dohledány nebyly.
- Lenguacci, Zoiano a Spinelli nejsou ztotožněni.

## Návrhy do glosáře
Žádná nová hesla.
