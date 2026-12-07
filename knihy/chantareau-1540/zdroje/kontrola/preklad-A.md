# Překlad – dávka A (Chantereau 1540): titul, 001v, 002r – 007v (sken 7–20)

Všech 14 stran má `stav: prelozeno`, `overeno_clovekem: false`. Kontrola:
`python -I nastroje/over_strany.py knihy/chantareau-1540 titul 001v 002r … 007v --prisne` – 0 chyb, 0 varování.
Snímky jsou z PDF `zdroj.pdf` (strana PDF = sken + 2), Gallica se nepoužila. Text je přepsaný ze snímků, každý řádek
ověřený na 2–3× zvětšeném výřezu.

## Obsah stran
- **titul (f7)** – titul „Le miroir des Armes militaires, et instruction de gens de pied“, autor „Iaques Chantareau
  Officier Domesticque“ pana dauphina, dauphiny a Markéty, dcery královy. Text je psán jako zužující se obrazec.
  Foliace a signatury Colbert 2687 / Regius 7112.3.3 jsou jen v poznámce.
- **001v (f8)** – dedikační kresba `obrazky/kresba-8.jpg` (948 × 1505 px): stan, František I. na trůnu, klečící autor
  podává knihu, královský erb s řádem sv. Michala, salamandr v plamenech, erb vlevo (popsaný, majitel neurčen).
- **002r–002v (f9–10)** – věnování králi. Autor se věnuje válce od mládí. V Turíně byl ve službě zrádně zraněn
  při spiknutí, viníci zemřeli potupnou smrtí. Uzdravoval se v Lyonu a protože už nemůže bojovat, zachytil své
  zkušenosti „výkladem a obrazci“. Na 002r je razítko BIBLIOTHECA REGIA, 002v je zbytek prázdná.
- **003r–003v (f11–12)** – úvod. Kniha je určena hlavně mladým hejtmanům, které panovník dosazuje bez zkušeností.
  Autor uvádí 28 let služby od bitvy u Ravenny (1512), tedy psáno kolem 1540. Na 003v začíná oddíl s nadpisem
  **„AV CAPPITAINE.“** (úroveň 2): hejtman a výběr poručíka, verbování bez škod pro venkov („Iacques bon homme“).
- **004r–004v (f13–14)** – propustky, výběr úředníků roty, přehlídka (monstre), úcta ke komisařům, kontrolorům
  a pokladníkům, pochod po etapách (kvartýrmistr, furýři, profousové). Dále vyhlášky před odchodem, obchůzky po
  světnicích, nástup u praporu, zákaz opouštět prapor a začátek pochodového sledu.
- **005r–005v (f15–16)** – pochodový sled s praporem a halapartníky uprostřed, bubeníci a pištci. Appoinctez
  (výzbroj, oděv, koně a pážata). Rozmístění hejtmana, poručíka a šikovatelů na pochodu, zavazadla, ubytovací
  lístky, ceny potravin a výcvik při zastávce („bataillons et limassons“).
- **006r–006v (f17–18)** – vztah ke královu místodržiteli a plukovníkovi, stráže a hlídky, heslo, doprovod
  proviantu, průvodce a zvěd, pochod úžinami, pomalý krok.
- **007r–007v (f19–20)** – ticho v šiku, zpěv pijanů, kázeň a soud roty (popravy „par les picques ou harquebuses“)
  proti zásahům profousa maršálů. Dále brody, proviant a zavazadla, nedovolené výpady („coureurs de vaches“)
  a znalost počtu mužů pro stavbu šiku. Konec 007v („… kolik“) navazuje na 008r z dávky B („mají lidí v sestavě“).

## Vady rukopisu a skenu
- Zjištěná změna písaře: titul a věnování (fol. 1 r – 2 v) psala vzpřímená humanistická ruka bez akcentů. Od
  fol. 3 r píše silně skloněná kancelářská kurzíva s čárkami nad koncovým -é (proposé, iournée, preferé). Tyto
  čárky jsem v `de` zachoval tam, kde v rukopisu jsou. V poznámce 003r/1 je to uvedeno.
- 002v: akcent stojí na druhém e – „dedieés“, přepsáno beze změny. Ve stejné ruce jsou i „priué“ a „accoustumé“.
- 005v: „Soldars“ je dopsáno nad řádek se znaménkem vložení (poznámka 005v/4).
- 004r: dole archová signatura „b“ (v poznámce). Chybějící ani zdvojené listy nejsou, text navazuje v celé dávce.
- Písařské chyby ponechané v `de`: „vous gens“ místo voz gens a „manitenir“ (006v), „afin qui puissiez“ (007v),
  „Le desireroys“ (003r – nejspíš zájmeno „le“, ne chybné „Ie“).

## Nejistá čtení
- 007r „sur les aestres“ – čtení je jisté, význam ne. Přeloženo „po stranách [brodu]“ (stfr. estre/aistre =
  místo, okraj).
- 003v „dieu sait“ – může jít i o „scait“ (dlouhé s). „trauaulx“ (esperitz esueillez et trauaulx) čtu jako
  „práce“.
- 005r „recepurez“ (= recevrez), 006r „concerne a la“ (v rukopise psáno dohromady „concernea la“).

## Sporná místa (FR – CS – důvod)
1. 003r „et colloquez non a tort es dignitez desquelles pourroyent aussi loingt estre regectez comme ilz y
   auroyent estez mys sans raison et a la volée“ – „a ne neprávem dosazení do hodností, z nichž by jinak mohli
   být svrženi stejně snadno, jako do nich byli dosazeni bez důvodu a nazdařbůh“. Syntax je nejasná, výklad je
   v poznámce.
2. 003r „neautmoings qu'il en y a assez plus que capables“ – „ačkoli je dost i takových, kdo jsou víc než
   schopní“. Smysl kontextu je nejistý.
3. 003v „Sergens de Batailles“ – „bitevní šikovatelé“. Glosář heslo nemá. Funkčně odpovídá nejvyššímu
   šikovateli (sergent maieur), ale jde o samostatný dobový termín.
4. „appoinctez / apoinctez“ – „dvojžoldnéři“ (vojáci s přídavkem k žoldu, appoinctement). Jde o přiblížení
   k německému pojmu, výklad je v poznámce 005r/2. Jiná možnost je opisné „vojáci s přídavkem“.
5. „tabourin(s)“ – podle smyslu jednou buben (004v „a son de tabourin“), jindy bubeník (005r „deux tabourins et
   vng phifre“). Glosář má jen „buben“.
6. „Lieutenant du roy“ (006r) – podle glosáře „generální místodržitel“. V Piemontu jde konkrétně o královského
   místodržitele.
7. 004v „mettre en bataille“ – „seřadit do bitevního pořádku“, bez `{}`, aby se nepletlo s glosářovým „voj“.
8. 006v „faire hault le boys“ – „velet ‚stůj, píky vzhůru‘“. Jde o výklad idiomu.

## Návrhy do glosáře (glosar/jazyky/fr.yaml nebo knižní glosář)
| id | cs | francouzské tvary | kategorie | pozn |
|---|---|---|---|---|
| bitevni_sikovatel | bitevní šikovatel | sergent de bataille, sergens de bataille, Sergens de Batailles | hodnost | důstojník, který staví šik podle rozkazu velitele |
| dvojzoldner (doplnit tvary) | dvojžoldnéř | appoinctez, apoinctez, appointé | hodnost | voják s přídavkem k žoldu (appoinctement) |
| bubenik | bubeník | tabourin, tabourins (osoba) | hodnost | odlišit od nástroje „buben“ |
| hlidka | hlídka | centenelle, centenelles, sentinelle | služba | předsunutá stráž od strážního oddílu |
| strazni_oddil | strážní oddíl | corps du guet, corps de garde | služba | |
| heslo | heslo | mot du guet | služba | |
| kontrolor | kontrolor | contreroleur, Contreroleurs | úřad | contrôleur des guerres, dohled na přehlídky a žold |
| profous_proviantu | profous pro proviant | preuost des ammonitions | úřad | dohled na proviant a ceny |
| hlemyzd | hlemýžď (útvar) | limasson, limassons, limaçon | šik | spirálový výcvikový útvar |
| propustka | propustka | congé (par escript) | správa | písemné propuštění vojáka |
| prehlidka (doplnit tvar) | přehlídka | reueue | správa | (Du Bellay „reueues“ = přehlídky) |
| hejtman (doplnit tvary) | hejtman | Cappitaine, Cappitaines | hodnost | |
| plukovnik (doplnit tvary) | plukovník | Coronnel, coronal | hodnost | |
| rota (doplnit tvary) | rota | bendes, compagnye | útvar | |
| kridlo (doplnit tvar) | křídlo | aesles | šik | |
| velitel_druzstva (doplnit tvar) | velitel družstva | Capz d'escouadre | hodnost | |
| pistec (doplnit tvar) | pištec | phifre, phifres | hudba | |
| prilba / morion (doplnit) | přilba | mourrion | zbroj | |
| rada (doplnit tvar) | řada | reng, rengs | šik | |
| zastup | zástup | file, fille | šik | v glosáři chybí, zadání ho určuje závazně |
| profous (doplnit tvar) | profous | preuost des mareschaulx, preuost des Bandes | úřad | |

## Osoby, místa, události pro rejstřík
- Osoby: František I. (král), dauphin Jindřich (pozdější Jindřich II.), dauphina Kateřina Medicejská, Markéta
  Francouzská (dcera Františka I.), Jacques Chantereau (autor; „Iaques Chantareau“ / „Iacques Chantereau“),
  Gaston de Foix (jen v poznámce), Jean-Baptiste Colbert (provenience, poznámka).
- Místa: Turín, Lyon, Ravenna, Piemont.
- Události: bitva u Ravenny 1512, obsazení Turína 1536 a válka 1536–1538.

## Obrázky
- `knihy/chantareau-1540/obrazky/kresba-8.jpg` – dedikační kresba, výřez celé kresby ze snímku 8 (JPEG q90,
  nezvětšeno).
