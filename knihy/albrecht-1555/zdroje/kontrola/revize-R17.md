# Revize R17 – fol. 181 r – 191 v (obrazce vozových hradeb 1–6, skeny 363–379)

Revidoval jsem 12 stran: 181r, 181v, 183r, 183v, 185r, 185v, 187r, 187v, 189r, 189v, 191r a 191v. Text jsem četl ve výřezech ×2 a sporná slova ×4. U kreseb jsem měřil v pixelech na skenech v `obrazky/`. Všechny strany mají `stav: zkontrolovano` a `overeno_clovekem: false`.
`over_strany.py … --prisne`: 12 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních odkazů v celé knize.

## Opravy přepisu `de` (proti skenu)
Písař na těchto stranách píše superlativy s vloženým e (stejně jako na 193r „eusseresten“). Přepis B17 je potichu normalizoval.

| Strana | Bylo | Opraveno |
|---|---|---|
| 185r | als der Innerst driangel | als der **Innerest** driangel |
| 187r | die eussersten vnd lengsten … die eusserst rundung | die **eusseresten** (rozděleno „eusse-\|resten“) … die **eusserest** rundung |
| 187r | die zwo Innersten … die Innerste rundung | die zwo **Inneresten** … die **Innereste** rundung |
| 187r | als die Innerste rundung | als die **Innereste** rundung |
| 189r | die eussersten vnd lengsten | die **eusseresten** vnd lengsten |
| 189r | die Innerste vberlengte rundung | die **Innereste** (rozděleno „Inne-\|reste“) vberlengte rundung |
| 191r | die eussersten zwo zeilen in dem eussersten beschluss | die **eusseresten** … dem **eusseresten** beschluss |

Na těchto místech jsem čtení potvrdil a ponechal: 189r „eusserst vberlengte“ a „innerste vberlengte runde platz“, 191r „eussersten roten linien“, „inersten zweien“ a „hineinen“, 187r „gefürt“ a 181r „bas dahinten“.

## Věcné opravy překladu, terminologie a poznámek
- **Provazec:** na 181r je teď „4½ provazce {sel}“ a „12½ provazce“, v poznámce 2 a v popisu 181v rovněž provazec. Přepočet sedí: 4½ provazce = 45 prutů = 630 stop, 12½ provazce = 125 prutů = 1750 stop.
- **181r, nadpis (úroveň 1, ponechána):** „Následuje několik obrazců“ jsem opravil na „Následují některé obrazce“, „tytéž vozy“ na „ty vozy“.
- **181r, „zu forderst von den eussersten zeilen von einer zu der andern ein wagen neben den andern füren“:** dřív stálo „nejprve z krajních řad…“, teď „úplně vpředu vést od jedné krajní řady ke druhé vůz vedle vozu“. Tak je to i na kresbě 181v, kde svislá řada vozů uzavírá čelo, a 183r překládá „zu forderst“ jako „vpředu“.
- **181r, „die Innersten zeilen … ein drey oder vier wol bas dahinten lassen“:** výraz jsem vztáhl k řadám („nejvnitřnější řady, nějaké tři nebo čtyři, nechat hodně vzadu“). Viz Sporná místa.
- **181r a 183r:** z `cs` jsem odstranil přidané věty „K obrazci viz [[…]]“, které v rukopisu nejsou. Odkaz na nákres je teď v poznámce (181r pozn. 9, 183r pozn. 4), stejně jako na ostatních revidovaných stranách.
- **181r:** doplněn odkaz „střelný prach {puluer}“ (dřív jen „prach“).
- **183r, „damit die furleuth wissen wo sie faren sollen / vnd wen sie von forn zusamen kumen / Alda sollen sie halten bleiben“:** vedlejší věta „wen … kumen“ patří k následující větě, ne ke slovu „wissen“. Nově: „…aby vozkové věděli, kudy mají jet. A když se [jezdci] vpředu setkají, mají tam zůstat stát, dokud se na tom místě nesetkají vozy.“
- **185r a 187r:** odstraněn odkaz `{driangel}`. Heslo „trojúhelník (šik)“ vykládá trojúhelníkový šik pěchoty (N·(N+1)/2 mužů), kdežto tady jde o tvar uzávěru vozové hradby. Odkaz by čtenáře zavedl jinam (viz Návrhy do glosáře).
- **189r:** „protáhlý ovál“ (pleonasmus) zkrácen na „ovál“. Termín „vberlengte rundung“ vykládá poznámka 1.
- **191r:** rozdělená věta o zvláštních místech („…chce mít každý pluk své zvláštní místo. Také válečný pán…“). Upřesněna poznámka k číslu „21“, které stojí v koncové kličce.
- Drobné stylistické úpravy na 183r a 185r („zavést je dovnitř“, „u obrazce bezprostředně předchozího“).

## Kresby – popisy proti skenu a přepočet rozměrů
Popisy B17 odpovídají skenům: počty řad, rozestavení, tečkované úseky obvodů, barvy a vodoznaky. Opravil jsem jen 191v. Šest řad tam nemá podle délky pořadí „nejdelší – kratší – nejkratší“. Krajní řady měří asi 593 px, prostřední asi 405 px a nejvnitřnější také asi 405 px. Nejvnitřnější řady jen začínají a končí dál vpravo. Doplnil jsem také slabý vodoznak na levé polovině.

Měření v px (na stejně velkých skenech 1000 px):
- **Délka řad = polovina obvodu uzávěru**, jak žádá 183r („derselbigen zeilen soll eine die helffte so lang sein als der beschlus vmbher“). Platí to na všech nákresech:
  - 183v čtverce: 615 / 620 a 435 / 438
  - 183v obdélníky: 462 / 469 a 320 / 329
  - 185v: 668 / 680 a 488 / 501
  - 187v: 548 / 548 a 391 / 390
  - 189v: 572 / 577 a 437 / 438
  - 191v: 593 / 600 a 405 / 405; nejvnitřnější řady asi 407 proti 396, tj. polovině obvodu středního šestiúhelníku i se šesti spojnicemi.

  Tuto shodu jsem uvedl jednou větou do popisů a do 183r pozn. 4.
- **Vnější : vnitřní plocha ≈ 2 : 1**: čtverec 2,02; obdélník 2,03; trojúhelník 1,84; kruh 2,0 (poloměry 174,5 : 124); ovál 1,98; šestiúhelník (vnější : druhý) 2,19.
- **Shodná plocha všech obrazců** (text 185r, 187r, 189r a 191r): vnitřní čtverec měří asi 47 960 px², vnitřní trojúhelník asi 48 450, vnitřní kruh asi 48 300, vnitřní ovál asi 45 900 a druhý šestiúhelník asi 47 350. Vnější obrazce se navzájem liší až o 8 %.
- 181v: vzdálenost krajních řad ku vzdálenosti vnitřních řad je 425 : 150 ≈ 2,83. Text dává 12½ : 4½ ≈ 2,78. Počty vozů nikde neuvádím, protože je text nedává.

## Sporná místa (k rozhodnutí)
1. **181r „Man mag auch die Innersten zeilen auff itzlicher seitten ein drey oder vier wol bas dahinten lassen“**: k čemu se vztahuje „tři nebo čtyři“?
   - Řady (nové CS): „Na každé straně lze také nejvnitřnější řady, nějaké tři nebo čtyři, nechat hodně vzadu“.
   - Vozy (B17): „Vnitřní řady … lze nechat o nějaké tři nebo čtyři [vozy] více vzadu“.

   Kresba ukazuje na každé straně pět odstupňovaně zkrácených řad a zkrácení je mnohem větší než o tři čtyři vozy. Obě čtení uvádí poznámka 4.
2. **181r, členění odstavců.** Ponechal jsem dva bloky (hranice před „Es sollen auch die wagen“). Rukopis ale začíná vysunutým velkým písmenem s kličkou i řádky „Man mag auch aus solchen…“ a „So man sehe das der feindt…“. Pokud by se mělo dělit podle všech vysunutých začátků, vyšly by 4 bloky. Velká písmena s kličkou však písař klade i doprostřed řádku a předchozí řádky nejsou kratší, proto jsem je za odstavce nepovažoval.
3. **181r „das allemal des einen fürmans pferdt neben des andern fürmans seinem wagen gehe“**: smysl zůstává nejistý (viz pozn. 8). Na kresbě se vozíky v řadě překrývají jako šupiny, takže jedou těsně za sebou.
4. **191r „Trosplatz etc. anders itzlich sunderlich abgescheiden“**: „anders“ překládám jako „jinak“. Možné je i čtení „a jiná [místa]“: „…místo pro trén atd. a další mají být každé zvlášť oddělené“.

## Nejistá čtení
- 181r „bas“ (b/d) je ponecháno, „das“ nedává smysl. „fassung“ čtu jistě, ale význam je nejistý (pozn. 7).
- Superlativy s -erest- (viz tabulka výše) jsou ve výřezech ×4 zřetelné. Písmeno za „eusser-/Inner-“ má na 191r tvar blízký o; přepisuji ho jako e, ve shodě s 193r.
- 189r „fünfte“: v kaligrafickém nadpisu jsou za f čtyři minimy a jedno f. Čtení „fünfte“ ponechávám.
- 191r „21“ pod textem jsem nepřepsal (pozn. 4).

## Hranice dávek
- 180v (B16) → 181r: 180v končí uzavírací větou předchozího oddílu („…gnugsam erklert“), 181r otevírá nový oddíl nadpisem úrovně 1. Přechod je čistý.
- Uvnitř dávky: každý výklad na rectu má nákres na následující dvojstraně. Žádná věta nepřechází přes hranici stran.
- 191v → 193r: 193r začíná nadpisem „Volget die sibende figur“. Přechod je čistý.
- **Mimo dávku (needitováno):** 195r (pozn. 3 a text) a 199r mají dosud „provaz/provazů“ místo „provazec“. Stejně tak 201v („1½ provazu“, „22½ provazu“). Opravit při revizi těch dávek.

## Návrhy do glosáře (glosář jsem neupravoval)
| heslo (cs) | tvar(y) | kategorie | pozn. |
|---|---|---|---|
| uzávěr (vozové hradby) – nové | beschluss, beschlus | opevneni | uzavřený obvod vozové hradby, do něhož se zavádějí dvě řady vozů. Každá řada je dlouhá polovinu obvodu (fol. 183 r). Dvojitý a trojitý uzávěr = dva či tři soustředné okruhy. Rozhodnout, zda zůstat bez odkazu (podle ZADANI_REVIZE), nebo heslo zavést. |
| trojúhelník (šik) – úprava | driangel | jednotky | Heslo popisuje jen trojúhelníkový šik. Buď doplnit do `pozn` i význam „trojúhelníkový uzávěr vozové hradby“ (Albrecht, fol. 185 r), nebo založit knižní heslo „trojúhelník (vozové hradby)“. Do té doby je odkaz na 185r a 187r odstraněn. |
| řada vozů – úprava pozn. | zeilen | opevneni | Pozn. jmenuje jen Seldenecka. Doplnit: „u Albrechta (fol. 181 r–199 v) řady, v nichž se vozy zavádějí do uzávěru“. |
| přepážka (vozové hradby) – nové | vnterschiedt, vnterschidt | opevneni | vnitřní dělení vozové hradby na samostatná prostranství (183r, 191r) |
| předjezdec – nové | vorreutter | opevneni | jezdci, kteří sypáním chrastí, otrub nebo řezanky vyznačují vozkům dráhu uzávěru (183r) |

Osoby a místa pro rejstřík: žádné.
