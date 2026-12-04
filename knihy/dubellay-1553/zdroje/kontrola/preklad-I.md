# Překlad – dávka I: 101 r – 112 v (sken 200–223)

Stav: 24 stran přepsáno z OCR e-rara, každá porovnána se skenem a přeložena, `stav: prelozeno`,
`overeno_clovekem: false`. `over_strany.py … --prisne`: 24 stran, 0 chyb, 0 varování.

## Přehled obsahu
Celá dávka je jeden souvislý text bez nadpisů a bez odstavcových zlomů (tisk sází text plynule, žádné odsazení),
takže každá strana má jediný blok `odstavec` s `pokracovani: true`. Jde o závěr poslední kapitoly první knihy,
v níž autor obhajuje smyšlenou bitvu (téměř doslova podle Machiavelliho Arte della guerra, kn. III):

- **101 r – 104 r**: obrana proti dělostřelectvu – rychle se ho zmocnit, těžká děla pěchotu většinou minou, jízdu
  postavit za šiky; Švýcaři u Marignana; zbroj je potřebná i proti palným zbraním, sevřené švýcarské a německé
  šiky dokazují užitečnost starých řádů.
- **104 r – 105 r**: slabiny dnešních šiků (jen 2–3 obrněné řady, žádné štíty, málo halapartníků) a dělení na
  předvoj, hlavní voj a zadní voj, které v bitvě nic nedává.
- **105 r – 107 v**: zdůvodnění průběhu bitvy – pikenýři z boků, kyrysníci čekají „jako kvintána“ (Ravenna),
  ztracený houf jako záloha, proč generální místodržitel sesedl (velitel má bojovat jen v krajní nouzi; Fabius,
  Minucius, Gaston de Foix), proč polovina kyrysníků pronásleduje a zbytek zůstává (Konradin 1268).
- **107 v – 109 v**: proč 5 rot hastátů, 3 roty principů a 2 roty triárů (105 / 63 / 42 mužů v řadě) a jak se
  přední voje stahují do zadních.
- **109 v – 110 v**: křik při výpadu lehkých oddílů a ticho při postupu šiků.
- **110 v – 112 v**: čtyři cvičení vojska (šikování, pochod v šiku, průběh bitvy, signály trubek a bubnů);
  povely hlasem, znamením a troubením.
- Pozn.: „Fin du premier liure“ a začátek druhé knihy („S'ensuit le second liure …“) jsou až na **113 r**
  (mimo dávku), nikoli na 112 v, jak uvádí zadání; kniha.yaml (`strany_poznamka`: kniha I do 112 v) je tedy
  o půl strany nepřesná.

## Návaznost
- 100 v končí „S'ensuyt donc“ + kustoda „que“ → 101 r začíná „que pour rendre …“ (cs „že …“).
- Slova přes hranici stran přesunuta na následující stranu: com|mencez (101 v→102 r), l'ar|tillerie (103 v→104 r),
  re|prins (107 v→108 r), sca|chent (110 v→111 r), neant|moins (111 r→111 v), trom|pette (112 v→113 r).
- Letopočet „l'an mil | CCLXVIII“ přechází přes hranici 107 r / 107 v; v cs „roku“ na 107 r, „1268“ na 107 v
  (poznámka na 107 v).
- 112 v končí „& d'une“ (cs „a“), na 113 r pokračuje „trompette pour commencer le combat, ou au contraire“.
- Vady skenu žádné; signatury (O, O ij, O iij, O iiij), živá záhlaví a čísla listů vynechána.

## Přepis – opravy OCR ověřené ve skenu (výběr)
guldé → guidé (101 r); Eeril → peril, usur → user (102 r); fôt → font, ontimitez → ont imitez (102 v);
quis en peuuet → qui s'en peuuent (106 r); soubdoin → soubdain, te couard → le couard (106 v); legain → le gain
(107 r); I CCLXVIII → CCLXVIII („I“ je ze záhlaví; 107 v); tience → tierce (107 v); houses → homes, IXIII → LXIII,
rano → rang (108 r); esface → espace (109 r); paer → par, Xbandes → X bandes, cririè → cririe (109 v);
ramentum → ramentu, raegee → rangee (110 v); auee les ges. → auec les gens, oum → ou, betteries → batteries
(111 v); inuetees → inuentees, exer citez → exercitez (112 v). Číslovky ověřeny: CV, LXIII, XLII (108 r), XLII
(108 r, 109 r), DC, CCCCXXV, DCCCL (107 v), VIII, X (109 v).
Zkratky s tildou rozepsány (rēdre → rendre apod.); **homes** ponecháno – tisk tu má „homes“ bez tildy
(ověřeno zvětšeným výřezem 101 r), stejně jako dosud přeložená 024 r.

## Sporná místa
1. **103 r** „la picque, est la moindre partie de leur ordonnance“ – druhé „est“ zřejmě chybou místo „&“
   (Machiavelli: „una minima parte del modo antico, ch'è la picca, e una minima parte di quelli ordini“).
   Přeloženo podle smyslu („a nejmenší část jejich šikovacího řádu“), poznámka.
2. **106 v** „releuer le bastillon“ – tisková chyba za „bataillon“; ponecháno v `de`, cs „šik“, poznámka.
3. **107 v** „de la quand il entre plus auant“ – asi „de là“; cs „když do něj proniká hlouběji“.
4. **109 v** „en leurs premier ordre“ – shoda chybná v tisku, ponecháno.
5. **112 v** „ou si lon les pouoit interpreter en mauuais sens“ – logicky nesedí; přeloženo „nebo kdyby se dala
   vyložit ve zlém smyslu“ jako další podmínka, kdy se povel nemá použít; poznámka.
6. **105 r** „attendre a la Quintaine“ – cs „vyčkávat na místě jako kvintána“ (přijmout náraz stojmo), poznámka.
7. **111 v** „baiser la terre“ – cs „líbat zem“ (povel k pokleknutí / zalehnutí?), poznámka.
8. **105 v** „faict picquer tous a un temps“ – cs „všechny najednou pobídnout koně“; v souvislosti s následujícím
   „je menší nebezpečí stát pevně“ může jít o pobídnutí jen na krátkou vzdálenost; k posouzení.
9. **110 r** „capitaines anciens“ přeloženo „staří vojevůdci“ (bez `{}`), **111 r** „capitaine general“ =
   „generální hejtman“, **106 v** „chef general“ = „hlavní velitel“ (bez `{}`), **112 v** „le general“ = „vojevůdce“.
   (Glosář zakazuje „vrchní velitel“ u hesla nejvyšší polní hejtman, proto jsem se mu vyhnul.)
10. **111 v / 112 r** „trompette(s)“ ve smyslu nástroje (cris des trompettes, cry de trompette) přeloženo
    „trubka“ bez `{}`, ve smyslu hudebníka (son trompette, autres trompettes) „trubač {trompette}“.

## Terminologie použitá v dávce (bez hesla nebo tvaru v glosáři)
- lieutenant general → generální místodržitel {lieutenant general} (shodně s dávkami A/B; poznámka 105 v)
- batailles (části vojska / tři voje šiku) → voj, voje {batailles}; událost → bitva; iournee → bitva
- enfans perduz → ztracený houf {enfans perduz} (heslo `ztraceny-houf` existuje, chybí fr. tvar)
- estradiots → stradioti {estradiots} (poznámka 101 v)
- harquebuziers d'ordonnance(s) → ordonanční arkebuzíři (jízdní arkebuzíři ordonančních setnin; poznámka 105 r)
- princes → principové {princes} (heslo `princeps` existuje, chybí fr. tvar)
- hallebardier(s) → halapartník {hallebardier}
- rieregarde → zadní voj {rieregarde}; artillarie (103 r, tvar tisku) → dělostřelectvo {artillarie}
- gendarmerie / gensdarmes → kyrysníci (tvary v glosáři jsou)
- harnois → zbroj; ordonnance → šikovací řád; exercite / ost / armee → vojsko; gens de pied → pěší;
  gens de cheual / cheualerie → jízda; subsides → záloha; embusche → léčka / záloha; harquebuzade → rána z arkebuzy

## Návrhy do glosáře (glosar/jazyky/fr.yaml, příp. zaklad.yaml)
| id | cs | fr tvary | kategorie | pozn |
|---|---|---|---|---|
| ztraceny-houf (existuje) | ztracený houf | enfans perduz, enfants perdus, enfans perdus | jednotky | doplnit fr tvary |
| princeps (existuje) | princeps / principové | princes | jednotky | doplnit fr tvar; pozor na homonymum prince = kníže (`homonyma`) |
| zadni-voj (existuje) | zadní voj | rieregarde | jednotky | doplnit tvar |
| delostrelectvo (existuje) | dělostřelectvo | artillarie | delostrelectvo | doplnit tvar tisku (103 r) |
| halapartnik (nové) nebo tvar k `halapartna` | halapartník | hallebardier, halebardier | jednotky | pěšák s halapartnou; v autorově legii část každé roty |
| stradiot (nové) | stradiot | estradiot, estradiots, estradict, estradicts | jednotky | lehký jezdec balkánského původu ve francouzských a benátských službách; v autorově setnině jízdy mezi lehkou jízdou a jízdními arkebuzíry |
| generalni-mistodrzitel (nové) | generální místodržitel | lieutenant general | velitele | Lieutenant général du roi – králův zástupce s vrchním velením; homonymum k lieutenant = poručík |
| hlavni-voj / voj (nové) | voj | bataille, batailles | jednotky | část vojska nebo šiku (předvoj – hlavní voj – zadní voj; u autora i tři linie šiku: hastáti, principové, triárové); jinak bitva |
| ordonancni-arkebuzir (nové, volitelně) | ordonanční arkebuzír | harquebuzier d'ordonnance | jednotky | jízdní arkebuzír přidělený k ordonanční setnině kyrysníků |
| kvintana (nové) | kvintána | quintaine | vycvik | cvičný terč (kůl, otočná figura) pro útok kopím; „attendre a la quintaine“ = přijmout náraz stojmo |

## Osoby a místa pro rejstřík
- Osoby: Quintus Fabius Maximus Cunctator (107 r), Marcus Minucius Rufus (107 r), Gaston de Foix, vévoda
  z Nemours („monseigneur de Foix“, 107 r), Konradin Štaufský („Couradin“, 107 r–v), Karel I. z Anjou
  („Charles Roy d'iceluy pais“, 107 v).
- Místa a bitvy: Marignano 1515 („Marignan“, 102 r), Ravenna 1512 („Rauenne“, 105 v, 107 r), Neapolsko
  („Naples“, 107 r; bitva u Tagliacozza 1268).
- Národy: Švýcaři, Němci (Alemans), Španělé, Římané, Francouzi.
- Pramen: Machiavelli, Arte della guerra (zmíněn v poznámkách 101 r, 103 r, 112 v).
