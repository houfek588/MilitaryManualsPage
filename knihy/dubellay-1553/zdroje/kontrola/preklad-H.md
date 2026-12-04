# Překlad – dávka H (Du Bellay 1553), listy 89 r – 100 v

Strany: `089r`–`100v` (24 stran, sken 176–199), všechny `stav: prelozeno`, `overeno_clovekem: false`.
Kontrola: `python -I nastroje/over_strany.py knihy/dubellay-1553 089r … 100v --prisne` → 0 chyb, 0 varování.
Přepis: OCR e-rara (`zdroje/ocr_erara/0176–0199.txt`) porovnán s každým skenem (1000 px, výřezy z plného rozlišení);
OCR je jednořádkové, odstavce určeny podle skenu. Kniha v tomto rozsahu nemá žádné vnitřní odstavce kromě začátků kapitol –
každá strana je tedy jeden blok `odstavec` (s `pokracovani: true`), plus nadpisy kapitol XII a XIII.

## Obsah
- **Kniha I, konec kap. XI (89 r – 93 v)** – rozmístění čtyř legií v bitevním postavení (dvě uprostřed, dvě na rozích, mezery 30 kroků,
  kyrysníci na křídlech, ztracený houf vpředu); dvanáct stupňů služebního postupu u pěchoty a u jízdy, úřady mimo pořadí (furýr,
  šikovatelé, kvartýrmistr, polní mistr/profous); hlavní velitelé (generální místodržitel, nejvyšší hejtman jízdy a pěchoty)
  a úředníci (kancléř, zbrojmistr, správce financí, polní maršálek, nejvyšší profous) a jejich místa v bitvě; přednosti tohoto
  šikování (trojí obnovení boje hastáti → principové → triáři, ochrana proti jízdě pikenýry).
- **Kap. XII (94 r – 99 r)** – smyšlená bitva „v představách“ podle Machiavelliho Arte della guerra III: jediná salva,
  útok ztraceného houfu a lehkých jezdců na nepřátelská děla, srážka šiků, hastáti odkládají píky a bojují štítem a mečem,
  boje jízdy na obou křídlech, zásah generálního místodržitele pěšky, útěk nepřítele a pronásledování.
- **Kap. XIII (99 v – 100 v, pokračuje na 101 r)** – zdůvodnění: proč jen jedna salva, proč zaútočit rychle a rozptýleně na
  nepřátelské dělostřelectvo, a že šik zůstává pohromadě.

## Návaznost
- `084v` (sken 175) zatím přeložen není. Jeho text končí „… à celle fin que sans rien“ (kustoda „changer“); `089r` začíná
  „changer ne oster de la place …“ a v cs „měnili nebo hýbali z místa, měli jsme ihned čím jim odpovědět …“ – překladatel
  `084v` by měl končit např. „… aby, aniž bychom cokoli“. Foliace 85–88 chybí jen v číslování, text navazuje (vada tisku není).
- `100v` končí „S'ensuyt donc“ / „Z toho tedy plyne,“ – navazuje na již přeložený `101r` („že chceme-li …“).
- Slova přes hranici stran přesunuta: au|ront (→ 090r), re|querroit (→ 091v), gene|ral (→ 096r), com|pagnies (→ 098r),
  artille|rie (→ 100r).

## Místa ověřená ve skenu (opravy OCR)
- 089r „rãgee/bõs/uiennẽt/pourrõt“ – rozepsány nosovky; 090r „en la re militaire“ (OCR „remilitaire“), „Collonnels“;
  090v „le unziesme capitaine“ (OCR vložilo „gls.“), „œuure“, „estradiot“ (OCR „estradicts“ na více stranách);
  094v „se ruent sur elle“ (OCR „seruent“); 095r „Attendez uous aux …“; 098v „d'eulx rallier“ (OCR „rollier“);
  100r „que uous soyez“ (OCR „nous“), „n'aduienne“; 096v „froissiz des lances“.
- 094r „empoict“ – v tisku bez titlu (= en poinct), ponecháno, poznámka.
- 093v „C'est icy que ie dresse“ – tisková chyba místo „Cest [ost] icy“, ponecháno, poznámka.
- 100v „a scduoir est“ – tisková chyba místo „a scauoir est“ (ověřeno výřezem), ponecháno, poznámka.
- 089v/090r „a scauoir“ – tisk bez cedily, ponecháno.

## Sporná místa
1. **capporal = desátník?** Glosář (`fr.yaml`) má `desatnik: [caporal, dizenier]`. U autora je však capporal = centenier
   (velitel ~85 mužů, nad čtyřmi „caps d'esquadre“; viz 5. kap. a pozn. na `048v`). Držel jsem se glosáře a souběžné dávky
   („desátník {capporals}“), ale ve výčtu hodností na `090v` („le sixiesme … dizenier, le septiesme cap d'esquadre, le huictiesme
   capporal“) by „desátník“ pro dizenier i capporal splynul. Proto: **dizenier = „velitel světnice {dizenier}“** (autor jej ztotožňuje
   s chef de chambre, tak i pozn. na `048v`), cap d'esquadre = „velitel čety“, capporal = „desátník“.
   Návrh: v knižním glosáři přesunout `dizenier` z `desatnik` k heslu „velitel světnice“ a zvážit, zda `capporal` u Du Bellaye
   nepřekládat „setník“ (rozhodne člověk – týká se celé knihy).
2. **lieutenant general (du Roy)** – překládám „generální místodržitel“ (u souběžné dávky „Lieutenant du Roy“ = místodržitel), bez `{}`,
   aby web neodkazoval na heslo „poručík“; vysvětleno v poznámce na `090r`.
3. **capitaine general (de la cheualerie / des gens de pied)** – „nejvyšší hejtman jízdy / pěšího lidu“ (shodně se souběžnou
   dávkou); „chef general“ = „nejvyšší velitel“ (vyhýbám se zakázanému „vrchní velitel“).
4. **batailles / bataille / bataillon** – „batailles“ (bitevní tělesa legií) = „voje“, „la bataille“ jako celé postavení =
   „bitevní postavení“, jinak „bitva“; „bataillon“ = „šik“ podle glosáře.
5. **poincte / pointe** – jako část postavení „roh“ (obdoba římského cornu, srov. „Corne droict“ na 84 r), „en poincte“ = „klín“;
   „aile“ = „křídlo“ (stojí tam jízda). Poznámka na `089v`.
6. 090v–091r „maistres de camp, ou preuost (car c'est tout un)“ – autor ztotožňuje polního mistra s profousem; přeloženo
   doslova „polní mistři neboli profous (neboť je to totéž)“.
7. 098v zmatená interpunkce „lesquels se remettent en leur premiere ordonnance ainsi que uous uoyez les enfans perduz de son costé:“ –
   přeloženo podle smyslu (do šiku se vracejí kyrysníci, ztracený houf pronásleduje), poznámka.
8. 096v „Mal ait celuy … s'il eschappe des mains des gens de pied sans mort“ – volněji „Běda tomu…, kdo bude sražen: z rukou pěšáků
   živ neunikne!“, doslovné znění v poznámce.
9. 097v „il les a arrestez sur le cul“ – hovorové, přeloženo „zarazil je na místě“.
10. 093v „XXI mil homes de pied“ pro čtyři římské legie – číslo ponecháno, neověřováno proti dřívějšímu textu (84 r).

## Návrhy do glosáře (`glosar/jazyky/fr.yaml`, příp. knižní výjimky)
| id | cs | francouzské tvary | kategorie | pozn |
|---|---|---|---|---|
| ztraceny-houf (existuje) | ztracený houf | enfans perduz, enfants perdus | jednotky | doplnit fr tvary |
| princeps (existuje) | princeps / principové | prince, princes | jednotky | doplnit fr tvary |
| kornet (existuje) | kornet | cornette | velitele | korouhev vrchního velitele (Du Bellay: „l'enseigne des chefs des armees“) |
| polni-hejtman? / nové „nejvyssi-hejtman-fr“ | nejvyšší hejtman | capitaine general | velitele | velitel celé jízdy nebo celé pěchoty pod generálním místodržitelem |
| nové „generalni-mistodrzitel“ | generální místodržitel | lieutenant general, lieutenant du Roy | velitele | královský náměstek ve vrchním velení vojska; ne poručík |
| nové „stradiot“ | stradiot | estradiot | jednotky | lehký jezdec balkánského (albánského, řeckého) původu ve francouzských a benátských službách |
| nové „ordonancni-arkebuzir“ | ordonanční arkebuzír | harquebuzier d'ordonnance | jednotky | jízdní arkebuzír ordonančních rot |
| nové „korouhevnik-guidon“ / korouhev | korouhevník; korouhev | guidon, guydon | velitele | menší korouhev ordonanční roty kyrysníků i její nositel |
| nové „velitel-cety“ | velitel čety | cap d'esquadre | velitele | velí četě (esquadre) o 20 mužích + sobě |
| nové „ceta“ | četa | esquadre | jednotky | 21 mužů, jedna řada šiku |
| nové „velitel-svetnice“ | velitel světnice | chef de chambre, dizenier | velitele | velí světnici (chambree) o 9 mužích |
| nové „dekurion“ | dekurion | decurion | velitele | nejnižší velitel jízdy (podle římského dekuriona) |
| nové „nejvyssi-sikovatel“ | nejvyšší šikovatel | sergent maior, sergens maiours | velitele | obdoba Oberstwachtmeister (nejvyšší vachmistr) |
| kvartyrmistr (existuje) | kvartýrmistr | mareschal des logis | velitele | doplnit fr tvar |
| zbrojmistr (existuje) | zbrojmistr | maistre d'artillerie | delostrelectvo | doplnit fr tvar |
| palcat (existuje) | palcát | masse | zbrane | doplnit fr tvar |
| dyka (existuje) | dýka | dague | zbrane | doplnit fr tvar |
| barda (existuje) | koňská zbroj (barda) | barde, bardez | zbroj | doplnit fr tvar; chanfrain = čelní plát, crinieres = šíjová zbroj |
| tren (existuje) | trén | bagage | jednotky | doplnit fr tvar |
| furyr (existuje) | furýr | fourrier | velitele | doplnit fr tvar |
| delostrelec (existuje) | dělostřelec | canonnier | delostrelectvo | doplnit fr tvar |
| korouhev / rota | rota | compagnie (jízdní) | jednotky | „compagnie d'homes d'armes“ = rota kyrysníků |
| val | val | rempar | opevneni | |

Problematické mapování v `fr.yaml`: `desatnik: [caporal, dizenier]` (viz sporné místo 1).

## Osoby a místa pro rejstřík
- Osoby: Machiavelli (zdroj kap. XI–XIII, jen v poznámkách), Vegetius (poznámky), Fabrizio Colonna (postava Machiavelliho dialogu, poznámky).
- Místa/národy: Římané, Řekové (falanga); světové strany v příkladu šikování (bez konkrétních míst).
