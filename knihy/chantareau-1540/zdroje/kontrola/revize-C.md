# Revize – dávka C: fol. 14 r – 22 v (sken 33–50)

18 stran zkontrolováno proti snímkům z PDF (strana PDF = sken + 2), všechny `stav: zkontrolovano`,
`overeno_clovekem: false`. `over_strany.py … --prisne`: 18 stran, 0 chyb, 0 varování. Nefunkční odkazy do glosáře
v dávce nejsou.

## Přehled oprav

| typ | počet | kde |
|---|---|---|
| přepis `de` (akcent rukopisu) | 1 | 020v „rengees“ → „rengées“ (čárka nad e v rukopisu je zřetelná) |
| věcná oprava překladu / výkladu | 3 | 019v (k čemu se vztahuje „de plus gros nombre ou tel“), 022v (vztažná věta „qui sont en nombre cinq“ – ne „jichž [halapartníků] je pět“), 016v („a descouuert“ = bez krytí, souvětí přeskládáno) |
| stylistika | 3 | 014v (2 věty), 017v („les faire marcher et charger“ = nechat pochodovat i útočit; „se doibuent suyure“) |
| terminologie / odkaz `{}` | 1 | 014r nadpis: doplněno „šnek {Limasson}“ (heslo snek) |
| poznámky | 6 | 014r (zkrácena, výklad pojmu je v glosáři), 014v (legenda), 018v (rozmístění 12 pikenýrů), 019v (doplněn výklad), 022v (počet: s 20 pikenýry je jich 510; kresba na fol. 23 r má na obou koncích řad halapartníků vždy 2 pikenýry, ne „1–2“), 016v |
| popisy obrazců | 4 | 014r (legenda je na fol. 13 r, ne 13 v), 015r, 016r (arkebuzíři kresleni kosočtverečky = znakem obrněných, ne „o“), 020r (bloky arkebuzírů nejsou šikmo, počet arkebuzírů text neuvádí) |
| výřezy obrázků (stejný název) | 3 | obrazec-41.jpg, obrazec-43.jpg, obrazec-49.jpg – byl useknutý spodní ornament (u 49 asi 60 px), výřez prodloužen dolů; šířka beze změny |
| interní odkazy `[[id|fol. …]]` | ve všech stranách | odkazy „fol. N r/v“ v popisech a poznámkách převedeny na prokliky |

Počty mužů v kresbách jsem namátkou přepočítal (015r, 017r, 018r, 019r, 020r, 021r, 022r, 023r) – údaje překladatele
sedí (kromě 022v, viz výše). Párování bloků 1 : 1 odpovídá rukopisu (na každé straně jedna kartuše, na recto nadpis +
obrazec), nic nechybí.

## Sporná místa k rozhodnutí člověkem
1. **016r nadpis „Bataillon de cent arquebusiers pour vng fort“** – CS „pro pevnost“. Může jít o šik k obraně
   opevnění, nebo o šik, který sám tvoří „pevnůstku“ s čelem na všech šesti stranách (rám je šestiúhelný, FRONC
   na všech stranách). Ponecháno „pro pevnost“ s poznámkou.
2. **016r kresba** – arkebuzíři jsou nakresleni stejnými kosočtverečky, jaké legenda na fol. 13 r vyhrazuje
   obrněným mužům („gens armez“), ne kroužky „o“. Buď je to chyba kreslíře, nebo jiná konvence pro „fort“. Uvedeno
   v popisu, nic neopraveno.
3. **019v „de plus gros nombre ou tel les pouuez armer“** – přeloženo „můžete [tak] obložit šiky většího počtu nebo
   takové [jako tento]“ (vztaženo k šikům). Překladatel měl „obložit [arkebuzíry] ve větším počtu nebo v takovém“
   (vztaženo k arkebuzírům). Obě čtení jsou možná, alternativa je v poznámce.
4. **020v „rengées“** – čárka stojí spíš nad druhým e („rengeés“). Přepsáno jako „rengées“ (podle běžného místa
   akcentu), protože čárka je zřejmě jen posunutá.
5. **014v „en protecture“** – čtení jisté, smysl nejspíš „en pourtraicture“ (ve vyobrazení). Ponecháno, vysvětleno
   v poznámce.
6. **016v „ez rengez dix“** – čtení jisté, tvar nejasný („es rengs dix“ / „et rengez dix“). Přeloženo „a řad 10“.
7. **Sloveso „marcher“** – v dávce C se překládá jednotně „postupovat“ (015v, 017v, 018r, 018v, 020v), v dávce B
   (013v, šnek) „táhnout“. Doporučuji sjednotit v celé knize – navrhuji „táhnout“ u pochodu (šnek) a „postupovat“
   u šiků. Neměnil jsem.
8. **Nesoulady text × kresba** (v `de` ponecháno, vysvětleno v poznámkách): 014v/015r 134 × 148 mužů; 015v/016r
   100 × 84 arkebuzírů; 017v 27 × 14 = 378 (kresba 396); 018v 70 halapartníků (kresba 100); 020v 33 × 12 = 396
   (halapartníci 120 × kresba 150); 021v 459 místo 500, pro 1000 mužů 54 × 34 = 1836; 022v 35 × 14 + 20 = 510.

## Návrhy do glosáře (glosar/jazyky/fr.yaml)
| id | cs | francouzské tvary | kategorie | pozn |
|---|---|---|---|---|
| rada | řada | doplnit *rengées* (020v, 028v) | sik | odstraní nefunkční odkaz v 028v |
| oblozit (nové) | obložit (šik) | armer de, armez de, arment | sik | krýt boky a křídla šiku jiným druhem pěchoty (arkebuzíry, pikenýry); ≠ „armez“ o mužích = obrnění |
| obrneni (nové) | obrnění (muži v půlzbroji) | gens armez, picquiers armez | zbroj | na obrazcích kosočtverečky ◇ (legenda fol. 13 r); jednotné vysvětlení by ušetřilo poznámky na 013r a 014v |
| pridavani (nové, volitelně) | přidávání (šikování) | addictions, adictions | sik | tvoření šiku z pochodového zástupu přistavováním dílů vedle sebe (fol. 21 v–22 r) |

Osoby a místa: v dávce žádná.

## Obrázky
Zkontrolováno všech 9 výřezů (obrazec-33, 35, 37, 39, 41, 43, 45, 47, 49). Nově vyříznuty ze snímku PDF
(JPEG q90, bez zvětšení): obrazec-41.jpg (815 × 972), obrazec-43.jpg (635 × 957), obrazec-49.jpg (855 × 987).
U obrazec-45.jpg je u levého okraje vidět kousek hřbetu, nevadí.
