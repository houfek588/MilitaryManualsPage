# Revize – dávka H (str. 133–152, sken 140–159)

Robert Barret, *The Theorike and Practike of Moderne Warres* (1598), kniha V: konec 3. a celý 4. rozhovor
o dělostřelectvu, oddíl o generálním kapitánovi jízdy (1. a 2. rozhovor, od str. 139) a oddíl o polním maršálkovi
(1.–3. rozhovor, od str. 145). Všech 20 stran má `stav: zkontrolovano`, `overeno_clovekem: false`.
`python -I nastroje/over_strany.py knihy/barret-1598 133 … 152 --prisne`: 0 chyb, 0 varování.
Každou stranu jsem porovnal s náhledem skenu (`archive.org/download/…/page/nNNN_w1600.jpg`). Marginálie, čísla
a sporná místa jsem ověřil na výřezech z `_w4000`. Obrazce ani tabulky dávka nemá.

## Přehled oprav podle druhu

| Druh | Počet | Strany |
|---|---|---|
| Přepis `de` opravený podle skenu | 14 | 134 (*cabies*, *tables* místo cables), 135 (*sal guma*), 136 (*pistolets*), 138 (*Frauncis*), 140 (*Vicount*, *Muscouia*, *Gran Commandador*, *Mastrich*), 141 (*Gibleio*), 143 (*committed*), 148 (*Ambuscado*), 150 (*Maris*, *Tertics*), 151 (*subsistants*), 152 (*Hanniball*), drobnosti v interpunkci na 133 |
| Znění marginálií v poznámkách | 12 | 133, 138, 140 (3×), 141 (2×), 143 (*Their partes incident*, *The due sortment*), 144, 149 (2×), 151 (2×) |
| Terminologie podle ZADANI_REVIZE | asi 60 výskytů | všechny strany (viz níže) |
| Věcné a významové opravy `cs` | 12 | 134 (campe = vojsko, osy povozů, prach „k potřebě při zřizování baterie“), 136 (vojsko v cizí zemi), 137 (zákopníci jdou před vojskem), 138 (shoda „vyřazena všechna…“), 143 (*Cuyrats* = jezdci v kyrysech, ne kyrysníci; *discipline* = vojenský řád; ztracený houf), 147 (čl. 16, 20, 28), 148 (čl. 43, 44), 152 („raději bitvu svést“) |
| Stylistika | asi 10 | 133, 135, 145, 147, 148, 152 |
| Poznámky zpřesněné nebo zkrácené | asi 15 | odstraněné zmínky o signaturách a kustodách (145, 147, 149, 150, 151), opravená tvrzení o „nečitelném“ skenu (135 *sal guma*, 136 *Andrew Dun*, 138 „58“, 146 *Infraganti* – vše je ve skenu čitelné), 141 předloketnice, 149 (smysl čl. 51) |
| Pořadí poznámek | 1 | 137 (`[^8]` a `[^9]` byly prohozené) |

**Terminologie v dávce:**
- Maister of the Ordinance = mistr dělostřelectva (dříve „zbrojmistr“).
- Generall / Captaine Generall of the Artillery = generál dělostřelectva.
- Campe-maister Generall / Maester del Campo Generall = polní maršálek (dříve „generální polní maršálek“).
- Lord high Marshall / Lord Marshall = nejvyšší maršálek, bez „pan“.
- Lord (high) Generall = (nejvyšší) generál, bez „pan“.
- Pay-maister = plátce žoldu (dříve „platmistr“).
- Bisonnio = zelenáč (dříve „bisoň“).
- quarter = kvartýr (dříve „úsek“ / „ubikace“).
- squadron v jízdě = šik (dříve „čtverec“).
- zbroj podle glosáře: nákrčník, náramenice, předloketnice, plátové rukavice, stehenice.
- děla podle glosáře: kanon, půlkanon, kulverina, poloviční kulverina, falkon (dříve kartouna / kolubrina / falkona).
- Countermine = protimina.

Odstranil jsem odkazy `{…}`, které vedly na nesprávné heslo: `{chieffront}` (vede na čelo šiku), `{Lance}` a
`{launces}` u zbraně (vedou na kopiníka) a `{small shot}` u zbraní (vede na střelce).

## Sporná místa k rozhodnutí člověkem

1. **Děla: kanon × kartouna.** Glosář (`en.yaml`) přiřazuje *Cannon* → kanon a *Culuerine* → kulverina.
   Překladatelé dávek G a H (i str. 124) psali „kartouna / kolubrina / falkona“. Řídil jsem se glosářem:
   kanon, půlkanon, kulverina, poloviční kulverina, falkon, falkonet, sakr. Na str. 134 je poznámka, že anglický
   *cannon* je česky dobově „kartouna“. **Str. 124 a další dávky je třeba sjednotit**, nebo glosář změnit
   (*Cannon* → kartouna).
2. **150, podtitul 2. rozhovoru:** „what officers are attendant vpon the Camp-maister“. Podle zadání je samotné
   *Camp-maister* plukovník, ze souvislosti je ale jasné, že jde o polního maršálka (o jeho úřadu je celý oddíl).
   Ponechal jsem „polního maršálka“ a připojil poznámku. Návrh: ponechat.
3. **134, *cabies*** („iron workes, cabies, anchors“) – v tisku zřetelně *cabies*, nejspíš poškozená litera za
   *cables*. V `de` je ponecháno podle tisku, s poznámkou. Na téže straně má tisk „There must also bee *tables*,
   plankes, & boordes“ (předtím přepsáno jako *cables*). Opraveno a přeloženo jako „desky, fošny a prkna“.
4. **138, zlomky v náložích:** „the ⅔ of the waight“, „41⅓ pound“. Zlomky jsou drobné. ⅔ z 64 je 42⅔, takže buď jde
   o chybu tisku, nebo o jiné čtení. Necháno s poznámkou.
5. **148, čl. 34, *disualedge*** – slovo není doloženo, může jít o tiskovou chybu. Překlad „vyplenil“ podle
   souvislosti se *spoile*.
6. **146, čl. 5**, „without licence of the Generall, or his Lieutenant“ → „bez svolení generála nebo jeho poručíka
   {Lieutenant} [generálporučíka]“. Jde o generálova zástupce. Návrh: ponechat, případně jen „generálporučíka“.
7. **143, *Cuyrats*** („Lances or cuyrats on horsebacke“, „500 Lances and armed Cuyrats“) – jsou to obrnění
   pistolníci (Barret: „I meane armed petranels or pistoliers“), ne *men at armes*. Přeloženo „jezdci v kyrysech“,
   aby se termín nekřížil s kyrysníkem.
8. **141, *Cornet*** → „korneta“ (korouhev). Heslo glosáře „kornet“ je ale praporečník nebo jízdní setnina, takže
   odkaz `{Cornet}` (141, 142, 144) vede na heslo s jiným významem. Navrhuji v glosáři doplnit význam korouhve,
   nebo zavést samostatné heslo „korneta“.
9. **150, *Tertics*** – tisková chyba za *Tertios*. Odkaz na glosář jsem odstranil, protože glosář tento tvar
   nezná. Text překladu: „pěších tercií“.
10. Beze změny zůstávají sporná místa překladatele: 146 čl. 3 („other two high Commanders“ – poznámka je nyní
    „polní maršálek a generál jízdy, popř. generál dělostřelectva“), 150 „Countie de Bury“ = hrabě z Bürenu,
    144/140 *Gibleo / Gibleio* = Gembloux.

## Návrhy do glosáře

| id | cs | anglické tvary | kategorie | pozn |
|---|---|---|---|---|
| mistr-delostrelectva (nebo doplnit k zbrojmistr) | mistr dělostřelectva / generál dělostřelectva | Maister of the Ordinance, Generall of the Artillery, Captaine Generall of the Artillerie | velitele | podle ZADANI_REVIZE; zatím vše vede na heslo zbrojmistr |
| pulkanon | půlkanon | demy Cannon, Demy-Cannon | delostrelectvo | doplnit jako protějšek k „kanon“ |
| kanon (úprava) | – | double Cannon | delostrelectvo | „dvojitý kanon“ |
| minion | minion | Minion, Mynion | delostrelectvo | lehké dělo mezi sakrem a falkonem |
| generalni-komisar | generální komisař | Commissary Generall | zasobovani | |
| velitel-zvedu | velitel zvědů | Scout-maister | velitele | |
| general-jizdy | generál jízdy / generální kapitán jízdy | Generall of the horse, Captaine Generall of the Cauallerie | velitele | |
| auditor (doplnit) | auditor | Auditor | vojenske-pravo | vojenský soudce |
| alguazil | alguazil | Alguazils | vojenske-pravo | soudní a policejní sluha |
| vyhlaska | vyhláška | bandos, Bandos | vojenske-pravo | špan. *bando* |
| profous (doplnit) | profous | Prouost Marshal | vojenske-pravo | |
| vrchni-furyr | vrchní furýr | furriels maiors, Furrier Maior | ubytovani | |
| heslo (doplnit) | heslo | Watch-word | straze | |
| petronela | petronela / petronelista | Petranell | zbrane / jizda | |
| guidon | guidon | Guidon | prapory | korouhev jízdních střelců |
| korneta | korneta | Cornet (korouhev) | prapory | viz sporné místo 8 |
| zelenac (doplnit) | zelenáč | Bisonnios | | doplnit tvar plurálu |
| prachovnicka (doplnit) | prachovnička | touch-boxe | | tvar se spojovníkem |
| taladro | taladro | talladores, Taladros | delostrelectvo | zvedák k nasazování děla na lafetu |

## Osoby a místa (rejstřík)

**Osoby:** Sulejman I., don Sebastián Portugalský, Alessandro Farnese, Jindřich V. (Azincourt), markýz de Pescara,
Charles de Lannoy, Francesco Bussone da Carmagnola, Filip Maria Visconti, Marcus Valerius Corvus, Konstantin
Ostrožský, Zikmund I. Starý, Vasilij III., Luis de Requesens, Alonso de Vargas, Francisco de Montesdoca, don Juan
Rakouský, kapitán Arrio (?), Jan Fridrich Saský, Konrád III., Marcantonio Colonna, František I., Jakub IV. Skotský,
Karel V., Maximilián z Egmondu (hrabě z Bürenu), Fabius Maximus, Hannibal, Andrew Dun (?).

**Místa:** Szigetvár, Dráva, Alcácer Quibir / Larache / Lucus, Šelda a Antverpy, Brabantsko, Flandry, Berbersko,
Terceira, Bretaň, Azincourt, Pavia, Orša (Brisna), Tienen, Maastricht, Gembloux, Labe (Mühlberg), Maiandros,
Verona, Flodden, Ingolstadt, Geldernsko.
