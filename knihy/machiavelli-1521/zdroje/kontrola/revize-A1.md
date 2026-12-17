# Revize – dávka A1: titul, 002r – 003r, 004r – 012v (skeny 9, 11–13, 15–32)

Všech 22 stran má `stav: zkontrolovano`, `overeno_clovekem: false`. 003v neexistuje (prázdná strana, soubor
se nezakládá). `over_strany.py … --prisne`: 0 chyb, 0 varování. `over_glosar_odkazy.py`: na stranách dávky
žádný nefunkční odkaz. Všechny strany jsem prošel po zvětšených pruzích náhledu (×3, sporná místa ×5–8).
Návaznost na 013r (už zkontrolováno) sedí: 012v končí „quanto per“ / „jako proto, že“, 013r navazuje
„sapere io anchora consigliarlo“ / „umím mu radit i v míru“.

## Hlavní nález: Errata a foliace
Errata (123 v) opravují na listech 3–12 celkem 13 míst. Ověřil jsem je proti skenu. Počítání „uer.“ (líc 1–30,
rub 31–60) se potvrdilo, nejvýš s odchylkou ±1 řádek. **List 006r má v tisku číslo „5“** (je dobře vidět)
a Errata ho tak i citují: „Car. v. uer. ij. fuggire“ míří na 2. řádek 006r („fuggiee“), ne na 005r. List
007r už nese správné číslo 7. Pro revizory errat a dalších dávek to znamená, že „Car.“ = tištěná foliace.

Do `de` jsem vrátil čtení tisku a ke každé straně přidal poznámku „Opraveno v Errata (123 v): …“:
| strana | tisk (de) | Errata |
|---|---|---|
| 003r | sanza **dnano** | Sanza danno |
| 006r | **fuggiee** | fuggire (+ poznámka o foliaci „5“) |
| 009r | à l'Aquila | all'Aquila |
| 010r | come in tra i primi; mentre che la fu | come tra primi; ch'ella fu |
| 010v | che la sia uera | ch'ella si[a] (Errata „uer. xxxi“, místo je ale na 10. ř. rubu, viz sporná) |
| 011r | **potare** pericolo; i loro **cittadi** | portare; cittadini |
| 011r | come la fece; à le mura | com'ella; alle mura |
| 012r | perche le le fortezze | perche le fortezze |
| 012v | perche la è; allegasti | perch'ella; allegaste |

Další čtení tisku, která jsem v `de` opravil podle skenu (Errata je neopravují): 011r „nutrigli“, „feciero“,
„sciemasse“, „cresciesse“ (předtím normalizováno na nutrirgli, fecero, scemasse, crescesse). Dále 005r
„ommettereno“ a 008r „interrompereno“ (předtím „-remo“, náhled ukazuje zřetelně „-reno“, obojí s poznámkou),
002r v nadpisu „sopr'allibro“ (spojení slov podle tisku, jako „illuogo“). Na 007r jsem „& uolgerò“ opravil na
„Et uolgerò“ (ozdobná ligatura). Ostatní ozdobná „Et“ v dávce už byla přepsána správně.

## Opravy překladu a sjednocení (souhrn)
- **Nadpisy** (titul, Proemio, Kniha první) jsou podle ZADANI_REVIZE: „florentského občana a sekretáře“.
- **002r**: věta „žádná se jí tolik nepodobá“ říkala opak („ne che sia tanto dissimile“), opraveno na „žádná není
  jiné tak nepodobná“. „Hledat prospěch ve vojsku ve službě za žold“ jsem změnil na „uplatnit se ve vojsku
  sloužícím za žold {soldo}“. Poznámku o iniciále jsem nahradil jednotným zněním.
- **003r**: „látka, které se jiní nevěnovali“ je teď „kterou člověk sám neprovozoval jako své povolání“
  (Machiavelli mluví o sobě). Zakončení věnování jsem uhladil.
- **004r**: „kde poznal dobro své vlasti“ je teď „jakmile v něm spatřil dobro své vlasti“. **004v**: „Proto však
  nepřestáváme … vydávat svědectví“ bylo chybně, „Non resta … che non possiamo“ znamená „to nám nebrání“.
- **008v**: kapitáni-kondotiéři zůstávají „kapitáni“, ale bez odkazu `{Capitani}` (podle ZADANI_REVIZE).
  Opravil jsem tvar „pod Mathem“ na „pod Mathóem“. Pasáž „priui degli stipendij, & del uiuere licentiosamente,
  rizzano“ teď překládám podle interpunkce tisku („zbaveni žoldu a svévolného života, vztyčí prapor“) a poznámka
  uvádí moderní čtení.
- **009v / 011v**: „arte della guerra“ ve smyslu živobytí překládám jako „válečné řemeslo“, u „studij della
  guerra“ jako „válečné umění“. **010r**: „questo studio di guerra“ je teď „toto válečné umění“, ne „činnost“.
- **011r**: „rocca“ = „hrad {rocca}“ (glosář), ne „pevnost“. **012r**: „compagnia sufficiente“ je „dostatečně
  početná družina“, doplnil jsem „{soldi}“.
- Doplnil jsem drobné hranaté doplňky ([král] 011v) a odkaz {soldo} na 009r.
- Titul: v poznámce je rukou psaná značka popsána obecně (nečitelná).

## Sporná místa k rozhodnutí
1. **010v / Errata „Car. x. … uer. xxxi. ch'ella fi[a?]“**: na 1. řádku rubu (ř. 31) „ch'ella“ není. Jediné
   „che la sia“ na listu 10 je na 10. řádku rubu (ř. 40: „io credo che la sia uera“). Buď je v Errata tisková
   chyba v čísle řádku, nebo je chybný přepis errat na 123v. Poznámku jsem dal na 010v s „patrně“. Doporučuji
   ověřit řádek v errat na skenu 254.
2. **010r** „quando non militaua, harebbe uoluto non militare“: v náhledu je „nõ militare“ zřetelné a Errata
   ho neopravují. Překlad „když nesloužil, nechtěl sloužit“ se drží tisku (WS: „avrebbe voluto militare“).
   Nechal bych ho tak.
3. **005r / 008r** „ommettereno“, „interrompereno“: obě místa mají v náhledu stejnou koncovku „-reno“ (1. os.
   mn. futura). Přepsal jsem je podle tisku a dal k nim poznámku. Pokud by větší sken ukázal „-remo“, stačí vrátit
   `de` a smazat poznámky (5 r n. 3, 8 r n. 1).
4. **006r** „Disse dunque Cosimo;“: replika bez jména verzálkami. V `cs` je „Řekl tedy Cosimo:“, ne tučné
   **Cosimo.**, protože tisk nemá jmenovku. Ponechal jsem to.
5. **009r** „abbandonata“: náhled spíš ukazuje „abbandnnata“ (tisková chyba?), ale rozlišení nestačí. V `de`
   jsem nechal „abbandonata“.
6. **008v**, výklad „del uiuere licentiosamente“ (viz výše). Rozhodl jsem se pro čtení podle interpunkce tisku.
   Pokud autor dává přednost modernímu čtení, stačí vrátit „zbavení žoldu a živobytí, svévolně vztyčí“.

## Stáhnout ve větším rozlišení
| strana | sken | co ověřit |
|---|---|---|
| 005r | 17 | ř. 23 „ommettereno / ommetteremo“ |
| 008r | 23 | ř. 5 „interrompereno / interromperemo“ |
| 009r | 25 | ř. 11 „abbandonata / abbandnnata“ |
| 123v | 254 | (mimo dávku) číslo řádku u „ch'ella si[a]“ v položce Car. x |

Akcenty (futura „dubiterò, domanderò, scuserò“ apod.) náhled spolehlivě neukazuje. Préterita „diliberò, lodò,
cercò“ jsou místy vidět. Akcenty jsem ponechal podle překladu (Giuntova konvence).

## Návrhy do glosáře
| id | cs | italské tvary | kategorie | pozn |
|---|---|---|---|---|
| sluzne | služné | prouisione, prouisioni, provvisione | žold | stálé roční platy kondotiérům a šlechticům (011v, 012r, 012v); dosud jen poznámkou |
| tezka-jizda | těžká jízda | genti d'arme, gente d'arme | jízda | v it.yaml u hesla jízda; u Machiavelliho stálé kompanie těžkooděnců (012r, 012v), knižní výjimka |
| hrad (knižní pozn.) | hrad | rocca | opevnění | 011r: pretoriáni „come una rocca adosso à quella citta“ |

Osoby a místa pro rejstřík jsou beze změny proti `preklad-A1.md`. Navíc: Mathós (tisk „Mato“) a Spendios.
