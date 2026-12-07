# Překlad – dávka A (titul, 1 v – 11 v), Valdés 1589

Režim: překlad `chybi_preklad` → `prelozeno` (22 stran). `de` beze změny (přepis proti skenu sedí; kontrolována
jen sporná místa: 9 v [nečitelné], marginálie 10 r „[Donde?]“ – sken 12). Kontrola:
`python -I nastroje/over_strany.py knihy/valdes-1589 titul 001v … 011v --prisne` → 22 stran, 0 chyb, 0 varování;
`python -I nastroje/over_glosar_odkazy.py knihy/valdes-1589` → 0 nefunkčních odkazů (587).

## Obsah stran
- **titul** – titul Valdésova Zrcadla a Londoñovy Rozpravy, impresum Velpius, Brusel 1589 (cs podle zadání, rozděleno do bloků tisku).
- **1 v** – privilegium pro Rogera Velpia (Brusel 15. 5. 1586; schválil Alonso de Vargas), brabantské privilegium.
- **2 r – 2 v** – povolení tisku Kastilské rady pro Valdése (Madrid 18. 4. 1578; pragmatika o tisku, tasa, pokuta 10 000 maravedí).
- **3 r** – věnování Fadriquemu Álvarezovi de Toledo (Deventer 20. 10. 1571).
- **3 v – 5 r** – úvod dialogu na březích Rýna; Vargas žádá výklad úřadu nejvyššího šikovatele; stížnost na volbu neschopných; etymologie „sargento“ (franc. sergent = soudní sluha).
- **5 r – 7 r** – vymezení úřadu (prostředník mezi velitelem a šikovateli při pochodu, ubytování a boji); dva druhy mužů; čtyři vlastnosti velitelů (vědění, ctnost, vážnost, štěstí – Cicero) + pátá: aritmetika; teorie a praxe.
- **7 v – 9 r** – antika neměla sargento mayor (tesserarii, optiones); římský výcvik (Livius/Vegetius); příklady malých ukázněných vojsk (Alexandr, Lucullus, Caesar, Cortés, Alba u Jemgumu); definice šiku.
- **9 r – 10 v** – tři části úřadu podle tří částí vojenství; čtyři běžné šiky (čtverec co do plochy, co do mužstva, protáhlý, se širokým čelem), další tvary; kdy který (Berberie – čtverec; Španělé – široké čelo; Němci a Švýcaři – hluboký šik); čtverec co do mužstva = druhá odmocnina.
- **11 r – 11 v** – čtverec co do plochy podle „Tartally“ (×2401, ÷1000, odmocnina) a druhý způsob (÷21, ×7, ×3); výpočty ověřeny.

## Terminologická rozhodnutí
- Podle `kniha.yaml`, Vegy a Salazara: sargento mayor = nejvyšší šikovatel, sargento = šikovatel, maestre/maestro de campo = mistr ležení, capitan general = generální kapitán, coronel = plukovník, general = generál, cabo de esquadra = desátník, esquadron = šik, hilera = řada (muži vedle sebe; potvrzeno výpočty 11 r: 61 v řadě × 26 řad), frente = čelo, tercio = tercio (stř. rod), compañia = setnina, bandera = prapor.
- **quadro de gente = „čtverec co do mužstva“, quadro de terreno = „čtverec co do plochy“** – převzato z překladu Tartaglii 1554 (046r–046v: „šik čtvercový co do mužstva / co do plochy“), z něhož Valdés čerpá. **prolongado = „protáhlý šik“** (úzké čelo, velká hloubka), **de gran frente = „šik se širokým čelem“**, **rayz quadra = „druhá odmocnina“**. Vysvětleno poznámkou na 9 v.
- „auanguardia“ / „uanguardia y retaguardia“ uvnitř šiku (10 r, 10 v) = „vpředu / vpředu i vzadu“ (s odkazem `{auanguardia}`, `{retaguardia}`), ne „předvoj“ vojska.
- „Señor Vergas“ v cs „pane Vargasi“; „vuestra Señoria (Illustrissima)“ = Vaše Jasnost; „Alemanes / Tudescos“ = Němci, „Esguizaros / Esguisara“ = Švýcaři / švýcarský.
- `{}` vynechány u tvarů, které glosář nezná: „Maestre del Campo“ (titul), „Maistre del campo“ (6 r), „Sarg. ma.“ (10 r), „Sargento major“ (11 r), „uanguardia“, „phalanges“, „moxqueteros“.
- Poznámky z přepisu (tiskové chyby) sloučeny do čtenářských poznámek; čistě technické údaje (kustody, signatury, rozdělená slova přes hranici stran, rozestavená slova) vynechány – zůstávají ve zprávě `prepis-A.md`.

## Sporná místa (ES – CS – důvod)
- 3 v: „me digays,) aun (si bien me acuerdo) por vuestra parte me ha sido prometido“ – „abyste mi pověděl, a co jste mi (pokud se dobře pamatuji) … i slíbil“ – nadbytečná závorka, snad poškozené „y“.
- 4 v: „no poderse formar el esquadron en tiempo, y pares de gran necessidad“ – „i ve chvílích velké nouze“ – „pares“ snad za „partes“/„pasos“.
- 6 v: marginálie „In oratione pro Murena“ – Ciceronův výčet ctností vojevůdce je ve skutečnosti v Pro lege Manilia 28–29; ponecháno, vysvětleno poznámkou.
- 8 r: „dize el mesmo Liuio que los tirones dos vezez al dia se exercitauan en los exercitos“ – „ve cvičeních“ – údaj je z Vegetia II, 23; „exercitos“ snad za „exercicios“.
- 9 v: „otros, de[nečitelné] algunos dellos“ – „z nich některé“ – skvrna (ověřeno ve skenu 12, nečitelné zůstává; snad „destos“ nebo jen „de“).
- 10 r marginálie 4: „[Donde?] batalla esquadron de gran frente …“ – „Kde [se svádí] bitva …“ – ve skenu „D.ade“; možné i „Dada batalla“; smysl stejný.
- 10 v: „no ya para que de tenerme aqui“ – „není třeba, abych se zde zdržoval“ – = „no ay para que detenerme“ (oprava čtenáře „ay“).
- 11 r: Valdés připisuje Tartagliovi pravidlo ×2401 ÷1000 pro čtverec co do plochy; u Tartaglii (046r) jde o šik podobný vzoru 1000 mužů se 49 v čele, vlastní pravidlo pro čtverec co do plochy (÷21 → ×7, ×3; 046v) Valdés uvádí jako „druhý způsob“ (11 v). Vysvětleno poznámkou.
- 11 v: „añadiendo el Sargento mayor, tres hileras … de cincquenta y nueue soldados por hilera“ – přidávají se 3 řady i 3 muži do každé řady (56 → 59); text zmiňuje jen řady. Poznámka.
- 8 v: „Hernan Aluarez de Toledo“ – Hernán je varianta jména Fernando (zpráva přepisu ji uvádí jako chybu) – v cs ponecháno „Hernán“, vysvětleno.

## Výpočty (ověřeno)
10 v: 40² = 1600, 50² = 2500. 11 r: 49² = 2401; 1600 × 2401 = 3 841 600; ÷1000 = 3841; ⌊√3841⌋ = 61; 1600 = 26 × 61 + 14.
11 v: 1600 = 76 × 21 + 4; 76 = 8² + 12; 56 × 24 = 1344; 12 × 21 + 4 = 256; 27 × 59 = 1593, zbývá 7. Vše souhlasí.

## Návrhy do glosáře (`glosar/jazyky/es.yaml`)
| id | cs | tvary ES | kategorie | pozn |
|---|---|---|---|---|
| musketyr | mušketýr | moxquetero, moxqueteros, mosquetero, mosqueteros | hodnost/zbraň | těžká mušketa s vidlicí, ve španělských terciích od Alby (1567) |
| ctverec-co-do-mužstva | čtverec co do mužstva | quadro de gente, quadros de gente | šik | stejný počet mužů v řadě jako řad (druhá odmocnina); shodně s Tartaglia 1554 |
| ctverec-co-do-plochy | čtverec co do plochy | quadro de terreno, quadros de terreno | šik | šik zabírá čtvercovou plochu, řada má asi 7 : 3 víc mužů než je řad |
| protahly-sik | protáhlý šik | esquadron prolongado, prolongado, prolongados | šik | úzké čelo, velká hloubka (Němci, Švýcaři) |
| sik-sirokeho-cela | šik se širokým čelem | esquadron de gran frente, de gran frente | šik | čelo asi 3× širší než hloubka (12 r) |
| doplnit tvary | mistr ležení | Maestre del Campo, Maistre del campo | – | titul, 6 r |
| doplnit tvary | nejvyšší šikovatel | Sargento major, Sarg. ma., Sarg. mayor | – | 10 r, 11 r, 36 r |
| doplnit tvary | předvoj | uanguardia, vanguardia | – | 10 v |
| doplnit tvary | falanga | phalanges | – | 7 v |
| doplnit tvary | nováček (tiro) | bisoño, bisoños | – | 7 v; „soldados bisoños“ |

## Osoby a místa (rejstřík)
Francisco de Valdés; Sancho de Londoño; Alonso de Vargas („Vergas“); Fadrique Álvarez de Toledo; Fernando (Hernán) Álvarez de Toledo, 3. vévoda z Alby; Ludvík Nasavský; Filip II.; Roger Velpius; S. de Grimaldi; I. de Witte; Juan Fernández de Herrera; Fuenmayor, Juan Tomás, Francisco de Villafañe, Francisco de Avedillo, Aguilera, Covarrubias (Kastilská rada); Bonaventura Vulcanius (přípis); Cicero; Titus Livius; Vegetius; Plútarchos (v poznámce); Alexandr Veliký; Dareios III.; Lucullus; Tigranes II.; Mithridates VI.; Julius Caesar; Hernán Cortés; Moctezuma II.; Niccolò Tartaglia; devět slavných rekovů.
Místa: Brusel, Madrid, Deventer, Brabantsko, Flandry / Nizozemí, Rýn, Frísko, Emže (Amasio), Jemgum, Mexiko, Asie, Galie (Francie), Helvécie, Berberie, Řím, Sparta (Lakedaimoňané), Calatrava.
