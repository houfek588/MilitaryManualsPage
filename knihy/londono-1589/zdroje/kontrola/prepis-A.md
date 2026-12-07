# Přepis – dávka A (titul, 2 r – 11 v)

Režim: přepis ze skenu (`sken-0045` – `sken-0056`), OCR BNE jen pomocně. Všechny strany `chybi_original` →
`chybi_preklad`, `overeno_clovekem: false`, pole `cs` nevyplněno. `over_strany.py … --prisne`: 21 stran, 0 chyb,
0 varování.

## Přehled stran
| strana | sken | obsah | bloky |
|---|---|---|---|
| titul | 45 R | titul (nadpis 1 vč. autora), „Dirigido al …“, impresum (Brusel, Velpius 1589) | nadpis + 2 odst. |
| 002r | 46 R | nadpis věnování vévodovi z Alby (úr. 1), začátek věnování | nadpis + 1 |
| 002v | 47 L | věnování – cesta z Lombardie do Flander 1567 | 1 (pokr.) |
| 003r | 47 R | konec věnování (bez podpisu a data, za textem fleuron) | 1 (pokr.) |
| 003v | 48 L | nadpis rozpravy (úr. 1); obecný úvod o kázni | nadpis + 2 |
| 004r | 48 R | volba generálů a kapitánů, žold, odměny a tresty, entretenidos | 5 |
| 004v | 49 L | žold, přísaha vojáků, odnětí útočišť | 5 |
| 005r | 49 R | pasy, „reguladores“, evidence vojáků po zemích | 1 (pokr.) |
| 005v | 50 L | dělení kořisti; začátek veršů (tercíny) | 2 + 6 verse |
| 006r | 50 R | verše o dělení kořisti (Alfonso = Partidas) | 9 verse (1. pokr.) |
| 006v | 51 L | konec veršů; kázeň a společná kořist | 4 verse + 1 |
| 007r | 51 R | fieles pro kořist, pravomoc úředníků, kapitáni | 4 |
| 007v | 52 L | mistr ležení, praporečníci, šikovatelé | 2 |
| 008r | 52 R | desátníci, furýři, bubeníci a pištci | 2 |
| 008v | 53 L | bubeníci (signály), kaplani, nosiči praporů (vanderados) | 3 |
| 009r | 53 R | vanderados, barbíři a ranhojič, rozdělení setniny | 4 |
| 009v | 54 L | píky – délka, šik, držení píky | 2 |
| 010r | 54 R | rozměry píky (26 palmů), námitky | 2 |
| 010v | 55 L | arbolar, manejar la pica | 2 |
| 011r | 55 R | krátká vs. dlouhá píka; coseletes (výzbroj) | 2 |
| 011v | 56 L | zbroj coseletů; piqueros desarmados | 2 |

Kontrola navaznosti: každá strana navazuje na kustodu předchozí; 012r začíná „que de ordinario arrojan …“
(kustoda 11 v „que“) – v pořádku. Žádný chybějící ani zdvojený list.

## Struktura a rozhodnutí
- Titul: nadpis „El Discurso … antiguo estado, por Don Sancho de Londoño Maestre del Campo.“ (jako u Vegy
  autor v nadpisu), pak odstavec „Dirigido al …“ a impresum. Orla vlevo na skenu 45 je tiskařská značka
  z konce Valdésova dílu – do titulu nepatří.
- Věnování na 2 r – 3 r nemá podpis ani datum, končí fleuronem (3 r).
- Verše (5 v – 6 v) jsou tercíny; každá tercína = jeden blok `verse` (jako u Barreta). Tercína přes hranici
  stran 5 v / 6 r: na 6 r `pokracovani: true`.
- Slova rozdělená přes hranici stran přesunuta na následující stranu: „de-|brian“ → `debrian` na 4 v,
  „Gouernado-|res“ → `Gouernadores` na 5 r. Kustody vynechány (pozor: na 8 v je kustoda dvouslovná „o del“ –
  patří na 9 r „o del Capitan general“).
- Zkratky rozepsány: V. Exª → V. Excellencia, Illmª/Illnª → Illustrissima, Exte → Excellente, Exto → Exercito,
  Magd → Magestad, capan / capes → capitan / capitanes, Sarg. may. → Sargento mayor, sarg. mayores → sargentos
  mayores, sarto / sargto → sargento, p̄sidio → presidio, qñ → quando, q̃ → que, tildy → n/m.
- Spojená slova rozdělena (la luenga, a lo menos, a raya, en quien, a pie, a menudo, a quien, en tierra,
  que los, me agrada, no se, lo qual, cada vno, de uer, de uaxa, ordenada se, al entrar, a las mas, em parte,
  em poderio). Mezery uprostřed slova sloučeny: jurisdictiones (5 r), desarmadas (9 r), solo (6 r, tisk „so lo“).
  Ponecháno podle tisku „a de prendido“ (2 v, = ha deprendido / aprendido).
- Verzálky na začátku odstavců převedeny (Assi mismo, Deuese, Deuen, Los, Todos, Para, Pero).
- Akcenty ponechány jen tam, kde je tisk má (à, àcuerde, és na 10 r).

## Opravy proti OCR (výběr)
OCR je na těchto stranách velmi slabé (ſ/f, tildy, slitá slova); vše přepsáno ze skenu. Např.: „Capican“ →
Capitan, „Geixrnador“ → Gouernador, „deltas“ → dellas, „jugo delmonfenu“ → jugo del monsenu, „Lijfara“ →
Lissara, „fupltr lees faltas“ → suplir las faltas, „pfidio“ → presidio, „hauiedo“ → hauiendo, „todoíYWváque“
(10 v) → todos [y?] vna que…; titul „Jj8?“ → 1589, „ionj>on*o“ → Londoño.

## Nejistá čtení a místa poznamenaná čtenářem
- **Titul / 3 v – Londoño:** na titulu je písmeno za „LONDON“ zakryto rukopisnou opravou (čtenář dopsal
  vlnovku); na 3 v tisk „LONDONO:“ bez vlnovky. Přepsáno jednotně „Londoño“ (jak uvádí kniha.yaml). Verzálky
  tisku také nemají vlnovku v „SENOR“ – přepsáno „Señor“.
- **3 v – nadpis:** tisk má **„DISCOVRSO“** (ne „DISCVRSO“ jako titul) → přepsáno **„Discourso“** (tisková
  chyba / galicismus; ZADANI uvádí „Discurso“ – prosím o rozhodnutí, zda sjednotit). Dále „par“ (místo por)
  ponecháno a za „Londoño“ dvojtečka podle tisku.
- **7 v:** „si conuiniere castigar[l'?] in fraganti“ – mezi „castigar“ a „in“ stísněný znak (l + apostrof?);
  OCR čte „caftigar'in“. Pravděpodobně „castigarle in fraganti“.
- **7 v:** „vãnera“ → přepsáno mechanicky „vannera“ (zjevně tisková chyba za vandera); „senalado“ bez vlnovky
  podle tisku.
- **10 r:** „especialmente [Y?] hombres pequeños“ – tištěný znak přeškrtnut čtenářem (X), na okraji „a los“.
- **10 v:** „arbolando entonces todos [y?] vna quedara“ – tištěné slovo přeškrtnuto čtenářem, na okraji „a una“.
- **6 r:** v posledním verši „Podra hazer“ je nad a značka (spíš skvrna než akcent), přepsáno bez akcentu.
- **10 r:** „no és necessario“ – akcent zřejmě tištěný, ponechán.
- **4 v:** „obseruantia de el“ – nad koncovým a drobná značka (pravděpodobně skvrna).
- **8 v:** „Y assi mesmo. tuuiesse“ – tečka uprostřed věty podle tisku.

Rukopisné přípisky čtenáře (nepřepsány, text nezakrývají kromě dvou míst výše): podtržení (2 r … 11 v),
„J“ u „MEYOR“ na titulu, „7.“ se svorkou (7 r), „de“ nad „ne hazer“ (7 r – tisk „Porque ne hazer“ ponechán),
„ya“ (8 v), „Vanderados …“ pod textem (8 v), „Mal. …“ (9 r), „620“, „14“ (9 v), „Contar“ u „cantar“ (8 r),
„seguir“ u „segun“ (11 v), „c“ u „exarcelas“ (11 v).

## Tiskové chyby a zvláštnosti (ponechány v `de`, k poznámce překladatele)
- Foliace: na 2 r „3“, na 3 r „5“ (viz kniha.yaml); **na 9 r tištěno „6“ místo 9**.
- 10 r / 10 v: „con“ na konci 10 r a znovu na začátku 10 v („con las picas arboladas“) – dittografie přes
  hranici stran (kustoda 10 r je „las pi“).
- 5 v „obdicia“ (= codicia); 6 r „rebeldo“ (6 v „rebelde“); 7 r „Porque ne hazer“ (= de hazer); 8 r „cantar“
  (= contar, čtenář opravuje); 8 r „par de todo“; 9 r „reparten es coseletes“ (= en), „Barueros“ (= barberos),
  „Alphereses“ vedle „Alpherezes“; 9 v „hombre derecho“ (= hombro), „desde lo mano“, „reynas … de las armas“
  (= reyna); 10 r „verscha“ (nejasné), „al cuenta“ (= cuento, 10 v); 11 v „exarcelas“ (= escarcelas),
  „arcabuzeres“; 3 r „Estatudos“, „tradado“, „nostro casso“; 2 v „a V. Excellencia mandado“ (= ha);
  6 v „hoezes“ (= soezes); 3 v „concordan“, „emparar“, „desemparar“.
- 3 v – nadpis rozpravy: „par“ (= por) – viz ZADANI.

## Vyobrazení
Žádné dřevořezy ani vyobrazení v dávce. Ozdoby: lišta nad věnováním (2 r) a nad rozpravou (3 v), fleuron na
konci věnování (3 r). Ozdobné dřevořezové iniciály: **H** (2 r, „Hauiendo“ – postava v rámečku; první iniciála
knihy, k jedné poznámce překladatele dle ZADANI) a **N** (3 v, „No se deue“, rostlinný dekor); velké
nezdobné **A** na začátku veršů (5 v).

## Osoby a místa (pro překladatele)
Fernando Álvarez de Toledo, vévoda z Alby (titul, 2 r); Lombardie, Alpy, Mont Cenis („monsenu“), Savojsko,
Isère („Lissara“), Rhôna („Rodano“), Helvetové, Franche-Comté („Franca Contea“), Lotrinsko, Ardeny (2 v);
Římané, Gótové (11 r); tridentský koncil (8 v); „Alfonso“ ve verších (6 r) = Alfons X. Moudrý (Siete
Partidas, pravidla o dělení kořisti); David (6 r, 1 Sam 30 – dělení kořisti).
