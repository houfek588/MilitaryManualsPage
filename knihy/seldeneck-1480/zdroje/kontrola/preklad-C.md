# Překlad – dávka C (fol. 101r–108v, sken 215–230)

Všech 16 stran (`101r` … `108v`) má vyplněné `cs`, je nastaven `stav: prelozeno` a `overeno_clovekem: false`.
Výsledky kontrol:
- `python -I nastroje/over_strany.py knihy/seldeneck-1480 101r … 108v --prisne`: 0 chyb, 0 varování,
- `python -I nastroje/over_glosar_odkazy.py knihy/seldeneck-1480`: OK, 0 nefunkčních odkazů.

Pole `de` jsem neměnil. Pracovní soubory leží jen ve scratchpadu (`seld-PC/`).

## Obsah stran (Neubauer s. 96–110)
| Strana | Obsah |
|---|---|
| 101r | Doplněný nadpis „[Polní zřízení jízdy]“. Otec odpovídá Friedrichovi na dotaz, který syn poslal bratrovi: jak „zřídit pole“, komu připadne nejlepší kůň, meč a zbroj, jaká slova při praporci, jak dělit kořist. Následuje první řeč k jízdě (pachole a pacholci mají vyjet stranou, zdvořilé řeči k čestným hostům). |
| 101v | Řeč o nebezpečném průchodu a o potřebě šiku, prosba o poslušnost jménem pána, pauza pro odpověď, výzva k rozhádaným. |
| 102r | Výzva ke smíru až do konce tažení. Svěření korouhve, zdvořilé odmítnutí a opětovná prosba, kdy korouhev odevzdat. |
| 102v | Korouhev vlající, nebo svinutá kolem kopí. Slavnostní předání. Řazení jezdců jménem vpravo a vlevo od korouhve, pak řady před ní až ke špici. Kníže bez velení stojí za korouhví. Předvojová korouhev a paličský praporec. |
| 103r | Hejtman střelců a jejich rozdělení. Zvláštní hejtmani pacholat stojí vzadu a pomáhají sraženým pánům na koně. |
| 103v | Shromáždění a řeč o záměru tažení, poslušnost hejtmanům, potřeba znamení. |
| 104r | Znamení (dubové listí), pokřik „Burgunde“, heslo „Naše milá Paní“, tajné heslo „der tegen“ / „das schwertt“, postup při ověřování. Úvod řeči o kořisti (po průrazu se obrátit vpravo). |
| 104v | Dělení kořisti (Panně Marii nejlepší kůň, sv. Jiří nejlepší zbroj, hejtmanům staré právo, ostatní rovným dílem), zdvižení paží. Přední a zadní jezdci, krajní jezdci, předvojová korouhev, střelci po pravé ruce, pachole před vojem. |
| 105r | Vyrazit ve jménu sv. Jiří. Jinde dostává sv. Jiří meč. Výklad „starého práva“ hejtmana: patří mu zajatci a dobytek, střelcům po jednom býku a kanci ze stáda. |
| 105v | Podíl střelců na beranech, rozsudek ve sporu se střelci. Nejlepší kus dobytka dostává korouhevník, jednu krávu průvodce a jednu ten, kdo první dorazí ke stádu. |
| 106r | Vysvětlení „rennkwe“ (předjezdecká kráva), jiný obyčej ve Vlašsku a „tam dole“. Pachole mají jet každé těsně před svým pánem, ne pohromadě před vojem (zmatek při podávání přilby a kopí). |
| 106v | Komu svěřit korouhev, čest řad, špice a hejtmanů, poslušnost. Obhlídka nepřítele. |
| 107r | Nejvyšší hejtman má vše obhlédnout sám. Pomocník k řazení více houfů. Počty: 1000 koní – 7 ve špici a 7 řad před korouhví. |
| 107v | Řady za korouhví vždy o dva širší (klínovitý houf bez „ocasu“). 200 koní: 5 ve špici a 4 řady, 100 koní: 3 a 4 řady. |
| 108r | Velcí páni nemají stát v houfu, ale s vlastní družinou za ním nebo vedle něho. Rozkazy se posílají přes předem ohlášené posly. |
| 108v | Pán zasahuje se svou odpočatou družinou a zase se stahuje. Dohled na váhavé a utíkající. |

## Terminologie a konvence (podle zadání)
- hauffen = houf s odkazem `{hauffenn}` (vede na heslo šik); ordenung = šik (s odkazem jen u šiku), bestellung = zřízení;
  „ein felt bestellen“ = **zřídit pole** (vysvětleno poznámkou na 101r).
- spis u jízdy = **kopí bez `{}`** (i ratiště korouhve na 102v: „ovinutou kolem kopí“); zeuck / zeug = **voj bez `{}`**.
- banner = korouhev `{banner}`, fenlein = praporec `{fenlein}`, rennfelein / renfelein = předvojová korouhev, brennfelein =
  paličský praporec (bez odkazu, tvar v glosáři chybí), glid / glider = řada, spicz = špice, schuczenn = střelci,
  knaben = pachole, knecht = pacholek (`{knecht}`), reysigen / reutterey = jízda, hauptharnisch = přilba,
  harnasch / harnisch / rustung = zbroj, losung = heslo, heimlich losung = tajné heslo, geschrey = pokřik, zeychen = znamení,
  beutt = kořist, oͤrtterer = krajní jezdci (bez `{}`), vortraber / nochtraber = přední / zadní jezdci (`{nochtraber}`).
- Oslovení syna tykáním, oslovení skupiny („Liebenn herrenn …“) a jednotlivce v přímé řeči („jr / euch“) vykáním podle `de`.
  Jedinou výjimkou je odmítavá odpověď na 102r („Du finst …“), kde i `de` tyká.
- „Jtem“ = „Dále“, u krátkých výčtových odstavců (105v krávy, 106v čest, 107v počty) vynecháno. „etc.“ = „atd.“, „N“ = „N.“.
- Falešné shody glosáře (thon, halten, schlagen, mitteln, basten, gesellen = druhové v oslovení) jsem do `{}` nedával.

## Sporná místa
- **101r** „vff wen das velt zu bescheydenn am billichstenn sey“ → „komu je nejspravedlivější přiřknout pole“
  + poznámka (podle Neubauera = komu připadne kořist). Doslovné „pole“ jsem ponechal kvůli návaznosti na „felt bestellen“.
- **101r** „das sunst gegenn lantleuden vnd hoffgesinne nit so gar nott dette“ → „čehož by jinak u domácích zemanů
  a dvorské čeledi nebylo tolik třeba“. „lantleute“ může znamenat i obecně „venkovany“; volil jsem výklad podle kontrastu
  s čestnými hosty „zu dinst geschickt“. Viz poznámka.
- **102r** „bis jnn jglichs wider gewarsam“ → „dokud nebude každý zase v bezpečí“. Smysl je nejistý (poznámka).
- **102v/103r** „so orden ynen den gresten hauffen | zu dem ersten, yglichenn noch seiner zall“ → „seřaď jim jako první
  největší houf | a každý [další] podle jeho počtu“. Syntax je nejasná, v poznámce uvádím dva výklady.
- **104r** „'der tegen' oder 'das schwertt'“ – v textu ponechávám německy a v poznámce překládám (dýka / meč).
  Pokřik ‚Burgunde‘ ponechán, poznámka spojuje pokřik s burgundskými válkami (1474–1477) jen jako „patrně“.
- **104v** „das wir mit den feinden schuffenn“ → „že bychom nad nepřáteli uspěli“ (volně), „reysig hab“ → „jízdní statky“
  (poznámka).
- **105r** „deß der rutt vnd die sach jst“ → „komu náleží velení i věc“. „rutt“ (prut) vykládám jako odznak velitelské
  moci. Výklad je nejistý a v poznámce je uveden doslovný význam. „der den zeuck … geliffertt hott“ → „kdo voj vydržuje“
  (Lieferung = zaopatření, srov. 106r „lifferung“).
- **105r** Zdvojené „den hauptleutten jr alt(e) recht“ v jedné větě jsem v překladu nezopakoval (poznámka).
- **105r** „ein ganczen vnuerschnitten ochsenn“ → „jeden celý nevykastrovaný vůl“ + poznámka „tj. býk“.
- **105v** „die wider oder die ganczenn sternn“ → „berani“ (Ster = nářečně beran, poznámka).
  „jn eyner jrrung zwischenn edeln vnd vnedeln, gegen den schuczen gewesenn“ → „ve sporu, který byl mezi šlechtici
  a nešlechtici na jedné straně a střelci na druhé“. Rozdělení stran je můj výklad (poznámka).
- **106r** „gegenn dem dorff“ → „od vesnice“ podle Neubauera, i když navazující „das sie nit in das dorff komen“ tomu
  úplně neodpovídá (poznámka). „jn welschenn vnd danidenn jm land“ → „ve Vlašsku a tam dole v té zemi“. „da niden“
  vykládám v poznámce jako Nizozemí, kde je Friedrich (srov. 101r).
- **107v** „vier glider mit dem banner“ → „čtyři řady s korouhví“ + Neubauerův výklad „vor dem banner“ (poznámka).
  „gleych hinden vnd hinden“ → „vzadu a úplně vzadu … stejně“ (poznámka).
- **108r** „zu bald, oder zu langsam“ → „příliš brzy, příliš pomalu“. „des kriegs hauptman“ → „hejtman války“ + poznámka
  (vrchní velitel).
- **108v** „etlich bey jm verorden mit einer anzall, die vff denselbenn warten“ → „několik [velitelů], každého
  s určitým počtem [jezdců], kteří jsou jim podřízeni“ – podle Neubauera.
- Počty jezdců (107r–107v) jsou přeloženy beze změny: 1000 = 7 ve špici + 7 řad, 200 = 5 + 4, 100 = 3 + 4. Text neuvádí
  součty, takže nic nepřepočítávám. Pravidlo „každá řada o dva více“ je převzato doslova.

## Položky aparátu použité v poznámkách (vlastními slovy, Neubauer)
101r okrajové „da heb an“, „nyder landt“, bratr Hans. 102v nový řádek s M v rukopisu. 103r „freunden“ na okraji.
103v doplnění „jcht furnemen wurd“. 104r „etc.“ u pokřiku. 104v „gleyche beutt“ dopsáno, „aht“ = číslice 8. 105r „man“
doplněno. 105v nový řádek „Dornoch“, Neubauerův výklad „ein mos …“. 106r „gegenn dem dorff“, oprava „eyn jglicher
verordenter“. 106v čtyři přeškrtnuté řádky. 107v okrajový přípisek, „vor dem banner“, „gleych hinden vnd hinden“.
108r „do so“, vypuštěné „sich“. 108v doplněné „das“, vypuštěné „jmand“, „hinttren“ = otálet.
Pravopisné drobnosti (škrty jednotlivých písmen, „vendt“, „Num“ apod.) jsem do poznámek nedával.

## Sken
Sken jsem tentokrát neotevíral, protože hranice stran a odstavců ověřil přepis (zpráva `prepis-C.md`). Neubauerovy snímky
`n107.jpg` a `n108.jpg` jsem prohlédl kvůli „rutt“, „sternn“ a „gegenn dem dorff“. V dávce nejsou žádné kresby.

## Návrhy do glosáře (glosář jsem needitoval)
| id | cs | tvary (de) | kategorie | pozn. |
|---|---|---|---|---|
| palicsky-praporec | paličský praporec | doplnit **brennfelein** | útvar | praporec oddílu, který pálil a vybíral výpalné |
| krajni-jezdec (nové) | krajní jezdec | **oͤrtterer** | služba | jezdci zajišťující boky pochodujícího voje (104v). Teď je v textu bez odkazu. |
| predni-jezdec (nové) nebo předvoj | přední jezdec | **vortraber** (+ „trabenn“) | služba | hlídka před vojem. Tvar `vortraber` teď vede na předvoj, `nochtraber` na zadní voj, což vyhovuje. |
| hejtman | hejtman | doplnit **hauptmanschafft** (nebo nové heslo hejtmanství), **hauptleutt** | hodnost | 103r, 106v |
| nejvyssi-hejtman | nejvyšší hejtman | doplnit **oberstenn hauptmans** | hodnost | 103v (teď bez odkazu) |
| pokrik (nové) | válečný pokřik | **geschrey** | služba | pozor, „geschrey“ jinde znamená křik nebo poplach (106r, 096r) – jen s poznámkou |
| znameni (nové) | polní znamení | **zeychen** | služba | dubová ratolest (104r); případně spojit s heslem „polní znamení“ (Kreide), to má však jiný význam |
| heslo | heslo | doplnit **heimlich losung, heimliche losung** | služba | tajné heslo |
| zaopatreni (nové) | zaopatření (Lieferung) | **lifferung, geliffertt** | žold / zásobování | strava a píce, kterou pán dává voji (105r, 106r) |
| rennkwe (nové) | předjezdecká kráva | **rennkwe** | kořist | odměna tomu, kdo první obrátí prchající stádo (105v–106r) |
| spor | spor (rozepře) | ověřit **jrrung** (j/i) | právo | 105v |
| rada | řada | doplnit **glyd** | šik | 107r |
| knecht | – | – | – | Heslo „knecht“ má cs „knecht“, kdežto zadání u Seldenecka vyžaduje „pacholek“. Odkaz `{knecht}` proto vede na heslo s jiným českým termínem. Zvážit výjimku v knižním glosáři (cs pacholek). |
| pacholek / pachole | – | – | – | Tvar „knaben“ vede na heslo s id `pacholek`, ale s cs „pachole“. Je to v pořádku, jen upozorňuji na nesoulad id a cs. |
| zbroj | zbroj | doplnit **harnischt** | výzbroj | 101r |

## Osoby a místa pro rejstřík
- **Friedrich ze Seldenecku** (Friderich von Seldenneck) – syn autora, adresát (101r).
- **Hans ze Seldenecku** – bratr adresáta, v textu jen „dein bruder“ (101r; podle Neubauera, srov. 114v).
- **Nizozemí** (Nyderlanndt, 101r; snad i „danidenn jm land“, 106r).
- **Vlašsko** (welsch, 106r) – románské země, zejména Itálie.
- **Burgundsko** – pokřik „Burgunde“ (104r).
- **sv. Jiří** (sant Jorg, 104v, 105r) a **Panna Marie** („vnser liebe fraw“, 104r, 104v, 105r).
- **Říše** („jm ganczenn reych“, 105v).
