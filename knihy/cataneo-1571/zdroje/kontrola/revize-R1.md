# Revize R1 – titul, věnování 1–4, obsah, 1 r – 6 r, kolofon

Všech 18 stran porovnáno se skenem řádek po řádku (pruhy `p/`, titul a kolofon celá strana), stav `zkontrolovano`.
`over_strany.py --prisne`: 0 chyb, 0 varování; `over_glosar_odkazy.py`: 0 nefunkčních odkazů.

## Počty oprav
| Druh | Počet |
|---|---|
| Přepis `de` | 1 (obsah) |
| Věrnost a smysl `cs` | 15 |
| Plynulost | 2 |
| Vykání malým písmenem (2 v, 3 r) | 6 |
| Odkazy `{…}` | 3 (1 doplněn, 2 zrušeny) |
| Poznámky | 1 nová, 4 upravené |

Beze změny obsahu: titul, kolofon, 1 r, 4 v, 5 r, 5 v.

## Opravy po stranách
| Strana | Před → po | Důvod |
|---|---|---|
| venovani-1 | rytíř → rytíř {Caualiere} | nový tvar glosáře |
| venovani-2 | „obyčej našich předků“ → „lidí starověku“ | *de gl'antichi*; předkové v textu nejsou |
| venovani-2 | „tolik velebili…, že v něm bylo vidět“ → „neboť v něm…“ | *percioche* je příčina, ne následek |
| venovani-3 | „ve Vás samotném“ → „jen ve Vás samém“; „Vaše vznešená Milost“ → „Vaše Milost“ | *in lei sola*; v tisku jen *uostra Signoria* |
| venovani-4 | „nejen…, ale ještě víc“ → „ani ne tak… jako spíše“ | *non tanto… quanto* |
| obsah | `de` OPERA → OPFRA + poznámka | v tisku je zřetelné F; tiskové chyby se neopravují |
| 1 v | „přeurozená věda“ → „nejvznešenější“ | plynulost |
| 2 v | „z mužů vyzbrojených … zčásti k obraně půlzbrojemi“ → „k útoku všichni píky a k obraně část z nich půlzbroje“ | *tutti … & parte*: půlzbroj má jen část mužů |
| 2 v | „vzešel od nás uprostřed vznešeného národa Němců“ → „od nás, mezi vznešeným národem Němců“ | viz sporné místo 2 |
| 3 r | „záleží jen na tom“ → „na tom záleží všechno“; „důvod a počátek“ → „důvod a podstatu“; vypuštěno přidané „naopak“ | *importa il tutto*; *la ragione, & il principio* |
| 3 v | „nepochodují v hloubce rovné hloubce šiku“ → „nepochodují v tolika řadách, kolik jich má šik do hloubky“ | srozumitelnost dlouhého odstavce |
| 3 v | „říká se části…, když se jich část oddělí“ → „nazývá se také část…, když se z nich oddělí“ | dvojí „část“, nejasný podmět |
| 4 r | „nebo stejného“ → „nebo stejně širokého jako hlubokého“ | *vguale* |
| 6 r | „nebo nerovný“ → „nebo šik nerovné proporce“ | sjednocení podle ZADANI_REVIZE |
| 6 r | „ta jedna, která se vejde“ → „ta jedna, která vyjde“ | návaznost na opravené 6 v (návrh R2) |

Na 2 r a venovani-2 zrušeno `{ordinanze}`: slovo tu znamená šiky a řazení vojska obecně, ale odkaz vedl na heslo pochodový šik s výkladem o pochodu.

## Ověřená místa ze zadání
- **Příbuzenství (venovani-2):** Ottavio je syn hraběte Davida a Giulie z domu Passi. *Nato della nobilissima sorella* patří k Davidovi, kardinálova sestra je tedy Ottaviova babička. Porcia (venovani-3) je Ottaviova sestra. Překlad byl správně, výklad je teď v poznámce.
- **Město:** v tisku stojí „in **questa** Città“, ne „quella“ (ověřeno na skenu); překlad „v tomto městě“ sedí.
- **Definice šiku (2 v):** čelo, týl a oba boky z půlzbrojí, bez arkebuzírů a jízdy; souhlasí.
- **Hloubka a šířka (3 r):** co do mužstva 1 : 1 = v terénu 2 1/3krát hlubší; co do plochy = 2 1/3krát víc mužů do šířky. Souhlasí se 7 a 3 stopami na 9 v (490 ku 213 stopám) a 13 v.
- **Manipuly (3 v):** dvojí zápor *non resta … che non si faccino* čtu kladně; boční manipuly vpředu a vzadu odpovídají 22 r – 22 v.
- **Tabulky 4 v – 6 r:** všech 51 řádků přečteno ze skenu a poměr, zlomek i slova v `de` a `cs` přepočteny skriptem; vše souhlasí. U 18 : 5 je horní číslice zlomku otřelá (3).
- **Výpočet 6 r:** 70 × 70 = 4900, zbývá 100; 100 : 70 = 1, zbude 30; šik 70 řad po 71.
- **Obsah:** rozsahy listů opsané správně; začátky oddílů (6 r, 10 v, 15 r, 27 r) ověřeny na přepsaných stranách.

## Sporná místa k rozhodnutí
1. **venovani-2** „in questa Città“ – Brescia (místo datování), nebo Bergamo (sídlo rodu)? Z textu neplyne; poznámka to přiznává.
2. **2 v** „principio da noi fra la nobile natione de Tedeschi“ – „který snad vzešel od nás, mezi vznešeným národem Němců“. *Da noi* může být „od nás“ i „u nás“, *noi* Lodronové i Italové. Výklad je odhad, je v poznámce.
3. **titul** „Di nuouo dato in luce“ – „Nově vydal“; možné je i „znovu vydal“. Ponecháno.
4. **2 r × 3 r** *Capitano* – „vojevůdce“ (o Albericovi, který vede celé vojsko) proti „kapitáni“ na 3 r. Ponecháno podle smyslu.
5. **5 r** řádek 7 : 3 – v tabulkách „dva a jednu třetinu krát“ (vzor ze ZADANI_AGENTUM), v textu „dva a třetinu krát“ (ZADANI_REVIZE). Ponecháno kvůli jednotnosti tabulky.

## Chyby tisku ponechané v `de`
OPFRA (obsah), amaestmrato (2 r), chybějící tečka za „compagnia“ (3 v), „Citta“ (1 v), Sabbo (kolofon). Osamocená tečka v „nome.,“ (venovani-3) je vynechaná, stříšky v kurzivě (uâ, uirtû) přepsané jako à, ù.

## Neověřená fakta v poznámkách (z obecné znalosti)
Ztotožnění kardinála s G. G. Albanim; starší autorovy spisy z let 1563, 1564 a 1567 (2 r); bergamský původ Brembatů; Lodronové v císařských službách; erb na venovani-1.

## Návrhy do glosáře
- Heslo `sik`: zvážit význam *ordinanze* = šiky, řazení vojska obecně (venovani-2, 1 v / 2 r); dnes tvar patří jen pochodovému šiku.
- Rejstřík osob: David, Giulia a Porcia Brembatovi, Vincenzo Sabbio, Francesco a Pietro Maria Marchettiovi.
