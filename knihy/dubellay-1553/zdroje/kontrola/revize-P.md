# Revize – dávka P: 190 v – 203 r (sken 379–404)

26 stran, všechny mají `stav: zkontrolovano` a `overeno_clovekem: false` (beze změny).
`over_strany.py … --prisne`: 26 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních odkazů (2048 v knize).

Přepis `de` jsem po slovech strojově porovnal s OCR e-rara (všech 26 stran). Ve skenu jsem ověřil 194 v, 196 r a 197 r.
Opravy OCR od překladatele odpovídají tisku: „homes d'armes“, „les princes de l'artillerie“, „XXXVI enseignes“,
malé „mais“ po otazníku (197 r) a „facon“ bez cedilly (196 r). Text `de` jsem neměnil.
Párování: tisk v celé dávce nemá odsazené odstavce, proto má každá strana jeden blok `odstavec` s `pokracovani: true`.
Na 203 r je navíc samostatný odstavec „Fin du second liure.“ / „Konec druhé knihy.“ Párování jsem ponechal.
Návaznost 190 r → 190 v („neměli mít | trpělivost“), 202 v → 203 r a 203 r → 203 v (nadpis 3. knihy) je v pořádku.

## Změny po stranách
| strana | změna |
|---|---|
| 190 v | „Jedno z obého se nutně přihodí tomu, kdo tomu rychle neučiní přítrž“ → „Jedno z obojího jistě nastane, nezjedná-li se rychle náprava“ (*qui n'y donnera ordre* = nezjedná-li někdo nápravu) |
| 191 r | Opraven posun významu: „n'y a remede qu'ils s'abusent plus … & qu'ils ne murmurent“ bylo přeloženo „nedá se zabránit, aby se přestali dát klamat a nereptali“, nově „nic naplat: už se tím klamat nedají a všelijak reptají“. Opravena dvojznačná věta o platu hejtmanů („i jejich plat se opožďuje“). Ve větě „on ueult … que les mensonges tiennent lieu de paye“ je nově „žádá, aby lži zastupovaly žold {paye}“. |
| 191 v | Gramatická návaznost na 191 r („a aby se vojáci často krmili slovy“). *lieutenant du Roy* „královský místodržitel“ → „generální místodržitel {lieutenant du Roy}“ (podle glosáře) |
| 192 r | Souvětí o měřičích rozděleno vazbou „aby hned, jakmile …“. *quartiers* „ubikace“ → „kvartýry“ (glosář). Poznámka o „čtyřech úřednících“ opravena: jde o přísedícího, polního maršálka, zbrojmistra a vrchního správce financí, probírané od [[188r]]. |
| 192 v | *quartier* → kvartýr. „Tomu Římané nijak podrobeni nebyli“ → „Římané však polohou nebyli nijak vázáni“ (*laquelle* = l'assiette). „nejmenšího kusu, jímž“ → „nejmenšího děla, jakým“ |
| 193 r | „mu [hlína] stěží odolá“ → „[hlína] dělu stěží odolá“. „Výjimkou je, že bychom“ → „Leda bychom“. Přestavěna věta o ležení u Avignonu. Poznámka o kavalírech zkrácena. Poznámka o Avignonu odkazuje na [[139r]] místo nejasného „kap. III“. |
| 193 v | Doplněno `{lieutenant general}` a plynulost („musí mít na zřeteli“) |
| 194 r | *le susdict general*, *cedit general*: „vojevůdce“ → „nejvyšší hejtman {general}“ (velitel královského vojska podle ZADANI_REVIZE, shodně se 112 v a 203 v nn.). *tranchee*: „příkop“ → „zákop“ (glosář). Poznámka zkrácena. |
| 194 v | „nemá se takovým počínáním dát zmást“ → „nemá se na takové počínání ohlížet“ (*s'attendre a*). „sans bouger de ce lieu“ se týká všech vojsk („a nehnout se z místa, dokud …“). *logis* „ubikace“ → „ubytování“. Poznámka k „princes de l'artillerie“ zkrácena. |
| 195 v | Z poznámky o Robervalovi vypuštěna zmínka o OCR |
| 196 r | *quartiers* → kvartýry; *logis* → ubytování (i u stanu místodržitele). Doplněno `{lieutenant general}` a `{escoutes}`. Poznámka 1 zrušena, opakovala heslo *naslouchací hlídka*. |
| 196 v | *tranchees*: „příkopy“ → „zákopy“. „způsob hlídkování“ → „způsob naslouchání“ (*maniere d'escouter*) |
| 197 r | Doplněno `{lieutenant general}`. „Já tedy nevím“ → „Věru nevím“. V poznámce k číslu XXXVI přidán odkaz na [[038v]] (12 rot v legii). |
| 197 v | *quartier* → kvartýr (5×). *la personne du general* → „nejvyššího hejtmana {general}“. `{lieutenant general}` |
| 198 r | *le trompette du general* → „trubač nejvyššího hejtmana {general}“. Poznámka k jízdě zpřesněna: 2 roty × 300 koní na legii ([[070v]]), celkem 2400, pětina 480. |
| 199 r | *quartiers / logis* → kvartýry / ubytování (3×) |
| 199 v | Doplněn podmět „[Nero] strávil několik dní se svým druhem [v konzulátu]“ (*compaignon*) |
| 200 r, 200 v, 202 r | Doplněno `{lieutenant general}` při prvním výskytu |
| 201 r | „[vojevůdce]“ → „[místodržitel]“. *ce general* → „tento nejvyšší hejtman {general}“ |
| 201 v | „neříká se, že je třeba pečovat jen o to“ → „nestačí dbát jen na to“ (*il n'est pas dit que*) |
| 195 r, 198 v, 202 v, 203 r | Beze změny textu, změněn jen `stav` |

## Rozhodnutá sporná místa ze zprávy preklad-P
1. **197 r XXXVI enseignes**: ponecháno v `de` i `cs` (36) s poznámkou o pravděpodobné chybě za XVI. Sken potvrzuje „XXXVI“. Výpočet 4 + 12 = 16 rot autor sám provádí na 197 v.
2. **196 v „l'utilité“**: ponecháno „[ne]užitečnosti“ s poznámkou.
3. **194 v „les princes de l'artillerie“**: ponecháno „principové [a] dělostřelectvo“ s poznámkou.
4. **200 r „changeoyent“ → chargeoyent**: souhlasí s Machiavellim, překlad i poznámka ponechány.
5. **194 r „ou l'assiette …“**: ponechán výklad „leda by“, poznámka zkrácena.
6. **191 v „pellent de faim“**: „hynou hladem“ ponecháno s poznámkou.
7. **198 r jízda**: výklad potvrzuje skladba jízdy legie na 070 v (C homes d'armes, C cheuaux legers, L estradiots, L harquebuziers na rotu, 2 roty na legii), poznámka zpřesněna.
8. **192 r čtyři úředníci**: totožnost ověřena podle 091 r a 188 r – 192 r.
9. **general**: velitel autorova (královského) vojska = „nejvyšší hejtman {general}“ (194 r, 197 v, 198 r, 201 r), shodně s revizemi 112 v, 203 v a dalších. U Římanů zůstává „vojevůdce“ (199 v *capitaine general*, 200 r *ledict general*).
10. **escoutes / guet / ueilles**: naslouchací hlídka {escoutes}, stráž {guet}, vigilie (s poznámkou na 198 r).
11. **„cheualets“ = kavalíry**: ponecháno s poznámkou.
12. **Signály**: „sedlat! – na koně! – ke korouhvi!“ ponecháno.

## Dál sporné (k rozhodnutí člověkem)
- **quartier**: glosář má *kvartýr*, překladatelé pozdějších dávek (182 v, 192 r – 199 r) psali „ubikace“. Ve své dávce jsem sjednotil na „kvartýr“ a *logis* překládám „ubytování“. Na 182 v (mimo dávku) zůstává „ubikace“.
- **193 r „luy peult encores resister“**: *luy* chápu jako dělo, resp. dělostřelbu („[hlína] dělu stěží odolá“). Může jít i o samotnou ránu (*coup*), smysl je stejný.
- **188 r – 189 v (mimo dávku)**: „vojevůdce“ pro *general* (u přísedícího) a „velitel dělostřelectva {maistre de l'artillerie}“ na 189 v neodpovídají glosáři (*zbrojmistr*). Navrhuji sjednotit při revizi dávky O.

## Tiskové chyby (ponechány v `de`)
192 r „recepura“ · 193 r „& n'estoit“ po tečce malým písmenem · 194 v „les princes de l'artillerie“ · 196 v „l'utilité“ (za l'inutilité) ·
197 r „XXXVI“ (za XVI?) · 197 v „de de la tierce“ · 198 v „ceulx qu'il auroyent faict“ · 199 v „& &“ a malé „de cecy“ ·
200 r „changeoyent“ (za chargeoyent) · list 200 označen „100“.

## Návrhy do glosáře
| id | cs | fr tvary | kategorie | pozn |
|---|---|---|---|---|
| kvartyr (úprava) | kvartýr | quartier, quartiers | lezeni | doplnit do pozn: u Du Bellaye čtvrtina ležení pro jednu legii (ne ubikace jednotlivce); *logis* = ubytování |
| vigilie (nové) | vigilie | ueille, ueilles | sluzba | čtvrtina noci, po níž se střídá stráž (lat. vigilia) |
| heslo (nové) | heslo | mot du guet | sluzba | denně měněné heslo stráže |
| kavalir (nové) | kavalír | cheualet, cheualets | opevneni | vyvýšený násep pro děla nad úrovní valu (u Du Bellaye v ležení) |
| plukovnik (úprava) | plukovník | + collonnel, collonnels | velitele | tvar se dvěma „l“ z tisku (198 r, 189 r) |
| generalni-mistodrzitel (úprava) | – | – | – | do pozn: u Du Bellaye týž velitel, kterého jinde nazývá „general“ |
| nejvyssi-hejtman (úprava pozn) | – | – | – | doplnit „u Du Bellaye capitaine general / general / chef general = velitel královského vojska“ |

## Osoby a místa pro rejstřík
Osoby: Anne de Montmorency (konetábl), René de Montejean, Jean-François de La Rocque de Roberval, baron de Castelnau,
vikomt d'Orthe, pan d'Ambres, Polybios, Vegetius, Gaius Claudius Nero, Marcus Livius Salinator, Hannibal, Hasdrubal,
Guillaume Budé, sultán al-Kámil.
Místa: Avignon, Moncalieri, údolí San Martino a Luserna, Kalábrie, Anconská marka, Nil, Káhira, Paříž (míra).
