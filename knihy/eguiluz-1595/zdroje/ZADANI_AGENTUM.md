# Společné zadání pro agenty – Martín de Eguíluz, Milicia, discurso, y regla militar (Antverpy 1595)

Kniha `knihy/eguiluz-1595`. Nejdřív přečti `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` § 2, `kniha.yaml`
a přehled glosáře `python -I nastroje/glosar_io.py knihy/eguiluz-1595`. Vzorová strana (přepis, marginálie, tón překladu):
`knihy/eguiluz-1595/strany/004v.yaml`. V Pythonu nastav `PYTHONIOENCODING=utf-8`, YAML zapisuj v UTF-8.

## Předloha
- **Text:** jen sken. OCR ani hotový přepis neexistuje; každé slovo se čte z obrázku, nic se nedomýšlí z obvyklého znění.
- **Sken:** `https://euskalmemoriadigitala.sanchoelsabio.eus/server/applet/libros/JPG/043742/043742_NNNN.jpg`
  (NNNN = pole `sken` strany, čtyřmístně). Snímek má jen asi 570 × 768 px: v celku je na čtení malý. Rozřež ho na tři
  vodorovné pruhy s překryvem a zvětši je asi 2,4× (PIL, LANCZOS, autokontrast); sporná místa a marginálie zvětši víc.
- **Převod:** pole `sken` u strany platí; `id`, `list`, `strana`, `sken` neměň. Dvanáct snímků je zdvojených a vynechaných.
- **Vady:** na některých stranách prosvítá text z druhé strany listu (zrcadlově, světleji) – nepleť ho do textu, čísel ani
  nákresů. Rukopisné přípisky a signatury knihovny nepřepisuj.

## Přepis (`de`)
- Pravopis tisku zachovej: u/v, i/j/y, ç, ss, x, ph, velká písmena, interpunkce (i dvojtečky a čárky, kde bychom je nečekali).
  Dlouhé ſ → s. Akcenty nedoplňuj (kde jsou, ponech: *à*, *è*).
- Zkratky rozepiš: vlnovka nad samohláskou → n/m (*cõ → con, cãpaña → campaña, tiẽpo → tiempo*), *q̃ → que*, *đ → de*,
  *nr̃o → nuestro*. *V. M.*, *V. A.*, *S. M.* a *&c.* ponech.
- Tisk často sází dvě slova dohromady (*porsi, aque, enel, alos, ael*): předložky, členy, spojky a zájmena, která jsou
  slepená jen sazbou, piš odděleně (*por si, a que, en el, a los, a el*). Skutečná stažení (*del, al, desto, dello, deste,
  della, dellas, quel*) a příklonky (*hazerle, darles*) nech. Slovo rozdělené koncem řádku spoj, i když chybí rozdělovník.
- **Čísla** sází tisk mezi tečkami (*de.2500.picas*): piš `de .2500. picas`. V `cs` bez teček, tisíce s mezerou („2 500 pík“).
- Živé záhlaví (*MILICIA DEL CAPITAN / MARTIN DE EGVILVZ*), foliaci, signatury a kustody vynech. Kustodu použij ke kontrole
  návaznosti; nesouhlasí-li, napiš to do zprávy.
- Zjevnou tiskovou chybu v `de` ponech; vysvětli ji poznámkou jen tehdy, když mění smysl nebo mate. Co nejde přečíst,
  označ `[nečitelné]`, nejisté čtení `[slovo?]`, a obojí uveď ve zprávě.
- Iniciála: první slovo podle tisku (*EL officio*, *ESTA es*).

## Marginálie
Tištěné marginálie (kurzíva na okraji) nejsou součást textu. Každou připoj poznámkou ke slovu v `cs`, kde její téma začíná:
„Marginálie: *Como es ruin costumbre el porfiar.* – Jak špatný zvyk je tvrdošíjně se přít.“ Potřebuje-li totéž místo i věcný
výklad, přidej ho do téže poznámky za marginálii. Přepisuj i ty, které v rohu nebo u hřbetu mizí (chybějící konec do
`[ ]`). Na okraji mohou prosvítat i marginálie z druhé strany listu: ty zrcadlové vynech.

## Struktura
- **Úroveň 1:** titul, *EL REY* (královské privilegium), věnování (*AL CATOLICO Y INVICTISSIMO REY …*), *PROLOGO AL LETTOR*,
  *LIBRO PRIMERO DE DISCVRSO Y REGLA MILITAR …* (2 r), *LIBRO SEGVNDO …* (65 r), na konci *Lo que se contiene en la presente
  obra* (86 v), *TABLA DE LOS CAPITVLOS* (87 r), *APROVACION* (87 v).
- **Úroveň 2:** kapitoly: „Capitulo II. Que trata …“ → „Kapitola II. O …“ (číslo římsky jako v tisku), *TABLA DEL LIBRO
  Segundo*. **Úroveň 3:** tištěné mezititulky v kapitole VIII o šicích (*QVADRO PROLONGADO*, *ORDEN A MANERA DE CORONA* …).
  Jiné nadpisy nevymýšlej. Nadpis vysázený na více řádcích je jeden blok.
- Obsah (87 r – v): každá položka řádek bloku `seznam`, číslo listu na konci („… en seruicio … fol. 2“). Chybná čísla listů
  ponech a uveď jednou poznámkou.
- Podpisy (*YO EL REY.*, *Martin de Eguiluz.*, *Luis de Barrientos.*) a tiráž = samostatné odstavce.

## Nákresy šiků a výpočty
- Obrazec šiku, sloupec dělení nebo odmocňování a skupina takových prvků stojící vedle sebe = jeden blok `obrazek` se
  souborem `obrazec-<sken>.jpg` (druhý na straně `obrazec-<sken>b.jpg`), v místě, kde v tisku stojí. Soubor vyřízni ze
  snímku do `knihy/eguiluz-1595/obrazky/` (původní rozlišení, bez zvětšení, JPEG kvalita 88) a **zkontroluj ho okem**: má v něm být
  celý obrazec a co nejméně okolního textu. Sken nad celou stranou se neřeže.
- `popis` česky: jaký šik obrazec ukazuje, čísla na jednotlivých stranách a uvnitř, přepis a překlad nápisů (*Cos. saco* = vyjímám
  muže v půlzbroji, *Ar. y Mos.* = arkebuzíři a mušketýři, *Prueua* = zkouška, *Mangas* = rukávy), a krátce co se ve sloupcích počítá.
- Text zalomený kolem obrazce přepiš souvisle. Příklad vysázený uprostřed věty (45 v) patří do obrázku za odstavec, věta
  zůstane celá. Tabulku dvou a více sloupců čísel s nadpisy (57 v: *Pies – Soldados*) přepiš navíc jako blok `tabulka`.
- Obrázek otočený v tisku o 90° (61 v) ulož otočený tak, aby se dal číst, a jeho nápisy a text přepiš jako bloky.
- **Výpočty ověř** (počet mužů, řad, odmocnina, zbytek, terén ve stopách). Nesoulad v textu ponech a vysvětli poznámkou; nejdřív
  ale znovu zkontroluj čtení číslic na zvětšeném výřezu.

## Překlad (`cs`)
- Plynulost „středně“. Eguíluz píše mluvenou řečí, dlouhými větami s volnou stavbou: rozděl je, podmět doplň, kde je nejasný,
  ale nic nevypouštěj. Rady ve 3. osobě spojovacího způsobu (*Guardese …, Tenga …*) = „Ať se varuje …“, „Má …“; střídej podle
  přirozenosti. Vlastní zážitky v 1. osobě drž v 1. osobě.
- `{Termín z tisku}` jen u vojenských pojmů, při prvním výskytu na straně, tvar přesně podle `de`. Ne u obecných slov
  (*gente, guerra, hombre, tierra, enemigo*) a ne u vlastních jmen.
- Jména ustáleně česky (Filip II., vévoda z Alby, Karel V., Julius Caesar), jinak dnešní španělský tvar (Sancho Dávila).
- **Poznámky:** osoby, místa a události (stručně, a jen co víš jistě; jinak „patrně“ nebo přiznej, že osoba není určena),
  reálie španělské pěchoty, míry a mince. Neopakuj, co říká glosář.

## Terminologie této knihy
- *maestre / maestro de campo* = mistr ležení, *Maestro de Campo general* = generální mistr ležení; *Sargento mayor* = nejvyšší
  šikovatel; *Sargento* = šikovatel; *cabo de esquadra* = desátník; *Alferez* = praporečník; *Capitan* = kapitán; *Capitan general* =
  generální kapitán; *Capitan general de la artilleria* = generální kapitán dělostřelectva; *Teniente* = zástupce, u jízdy poručík;
  *Teniente general de la caualleria* = generálporučík jízdy; *Comissario general* = generální komisař; *Ayudante* = pobočník.
- *Veedor general* = generální veedor; *Contador* = účetní (úředník žoldu); *Tesorero general, Pagador* = pokladník; *Proueedor general* =
  generální proviantmistr; *Auditor* = auditor; *barrachel / capitan de campaña* = barachel / polní kapitán; *furriel* = furýr.
- *compañia* = setnina; *tercio* = tercio (střední rod); *esquadron* = šik; *esquadra* = desátka; *vandera* = prapor; *hilera, filera* = řada;
  *frente* = čelo; *costado* = bok; *guarnicion* (střelci kolem pík) = obložení, *guarnecer* = obložit; *manga* = rukáv; *centro* = střed;
  *vanguardia, batalla, retaguardia* = předvoj, hlavní voj, zadní voj; *socorro* = posila, záloha.
- *quadro de gente / quadro de terreno* = šik čtvercový co do mužstva / co do plochy; *quadro prolongado* = protáhlý šik; *raiz (quadra)* =
  druhá odmocnina; *partir por galera* = dělení „na galeru“ (vysvětli jednou, 45 r); *prueua del 7 / del 9* = zkouška sedmičkou /
  devítkou; *pie* = stopa; *passo* = krok; *onça* (dvanáctina stopy) = palec.
- *coselete* = půlzbroj, o muži „pikenýr v půlzbroji“; *picas secas* = holé píky; *calar las picas* = sklopit píky; *arbolar* = vztyčit;
  *moço* = pacholek; *camarada* = kamarádstvo (skupina na společném stravování), o jednom člověku kamarád.
- *presidio* = posádka; *campaña* = pole; *alojamiento* = ležení, v obci ubytování; *cuerpo de guardia* = hlavní stráž; *centinela* = hlídka;
  *ronda* = obchůzka; *nombre* = heslo; *posta* = stanoviště; *arma, tocar arma* = poplach; *trinchea* = šanec; *gastador* = šancíř.
- *sueldo* = žold; *paga* = výplata; *ventaja* = příplatek; *entretenido* = vydržovaný; *vando* = vyhláška; *licencia* = dovolení, propuštění.
- *pendencia* = spor, rvačka; *desafio* = výzva na souboj; *afrenta* = pohana; *mentis* = nařčení ze lži; *satisfacion* = zadostiučinění;
  *amistades* (kniha II, kap. IX) = smíření. *Su Magestad* = Jeho Veličenstvo; *V. M.* = Vaše Veličenstvo; *V. A.* = Vaše Výsost.

## Výstup
- Přepisuj a překládej stranu po straně a každou hned ulož. `stav`: překladatel `prelozeno`, revizor `zkontrolovano`;
  `overeno_clovekem` zůstává `false`. Edituj jen své strany a obrazce svých snímků; sousední strany jen čti.
- Strana končí slovem, kterým končí v tisku. Slovo rozdělené přes hranici stran patří celé na stranu, **kde končí**; první blok
  další strany má `pokracovani: true`, pokud odstavec pokračuje. Totéž platí na hranici dávek.
- Po dokončení `python -I nastroje/over_strany.py knihy/eguiluz-1595 <id …> --prisne` (0 chyb) a
  `python -I nastroje/over_glosar_odkazy.py knihy/eguiluz-1595` (na svých stranách žádný nefunkční odkaz: oprav tvar, nebo
  závorku odstraň a pojem navrhni ve zprávě). Glosář a `kniha.yaml` neměň.
- Zpráva `zdroje/kontrola/<preklad|revize>-<dávka>.md`: nejistá čtení, tiskové a početní chyby, sporná místa (originál, překlad,
  důvod), marginálie s nejasným čtením, osoby a místa, návrhy hesel (id, cs, tvary, kategorie, pozn).

| Dávka | Strany | Obsah |
|---|---|---|
| A | titul – erb, 001r – 006r | úvodní části, předmluva, kap. I o vojákovi |
| B | 006v – 015r | desátník, šikovatel, praporečník |
| C | 015v – 024r | kapitán, začátek nejvyššího šikovatele |
| D | 024v – 033r | nejvyšší šikovatel v posádce |
| E | 033v – 042r | nejvyšší šikovatel v posádce a na pochodu |
| F | 042v – 049v | konec kap. VII, kap. VIII: výpočty šiků |
| G | 050r – 056v | kap. VIII: šiky podle terénu |
| H | 057r – 064v | kap. VIII: koruna, půlměsíc, bitevní řád; kap. IX mistr ležení |
| I | 065r – 074r | kniha II: generální mistr ležení, dělostřelectvo, veedor, pokladník, jízda |
| J | 074v – 081r | generální kapitán, zásobování, proviantmistr |
| K | 081v – 087v | smiřování sporů, závěr, obsah, aprobace |
