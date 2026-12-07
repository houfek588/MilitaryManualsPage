# Přepis – dávka C (fol. 23 r – 33 v), Londoño 1589

Režim: přepis ze skenu (`chybi_original` → `chybi_preklad`), pole `cs` nevyplněno, `overeno_clovekem: false`.
Skeny 67–78 (list N r = sken N + 44 vpravo, N v = sken N + 45 vlevo), OCR BNE / pdftotext jen pomocně.
Kontrola: `python -I nastroje/over_strany.py knihy/londono-1589 023r … 033v --prisne` → 22 stran, 0 chyb, 0 varování.

## Přehled stran
| strana | obsah |
|---|---|
| 023r | konec odstavce o vydávání delikventů (*siempre*); pravomoc guvernérů pevností (presidios) nad vojáky, soudní příslušnost |
| 023v | dvojí soudce = křivda; vyhlášky (*vandos*) s trestem smrti, Scipio Africanus; „por vn clauo vn cauallo“; kdo vyhlašuje vyhlášky |
| 024r | vyhláška v nepřítomnosti generála; přechod k obecnému výkladu o sestavení, vedení, ubytování a zásobování vojska; definice *exercito*, nebezpečí přílišné velikosti (Xerxes, Dareios, Mithridates) |
| 024v | nevýhody velkých vojsk; římské vojsko pretoriánské a konzulské, poměr auxiliářů a legionářů |
| 025r | vzpoury auxiliářů pro nedostatek výplaty; zásobování před shromážděním vojska |
| 025v | proviant (výčet potravin), pochod v blízkosti nepřítele, průzkum cesty |
| 026r | mapa provincie, nespolehlivost venkovských zvědů, včasné táboření; začátek oddílu o táboření |
| 026v | volba místa tábora (vzduch, voda), nevýhody vysokých poloh |
| 027r | Petreius a Afranius (Ilerda), Pompeius u Dyrrhachia; tábor na svahu a na rovině; tvar tábora |
| 027v | čtvrti a placy, hlavní plac, vchody a východy, opevnění tábora; římský příkop |
| 028r | římské opevnění (rozměry, úkoly setnin), Peršané s pytli písku, vozová hradba; stráže pěších |
| 028v | střídání hlídek, obchůzky šikovatelů, jízdní stráže, eskorty proviantu; vyhýbat se polní bitvě |
| 029r | co zvážit před bitvou; vrchní velitel a jeho zkušenost; rada podřízených |
| 029v | paměť (příklad spících vojáků); římský legát; prefekt metátorů = mistr ležení generální |
| 030r | furýři/aposentadores, protofyzik; povinnosti mistra ležení generálního, jeho pravomoc (auditoři) |
| 030v | meze pravomoci mistra ležení gen.; *Prefectus castrorum*, generální kapitán dělostřelectva |
| 031r | proviantní komisaři; úředníci žoldu (veedores), přijímání a propouštění vojáků, přehlídky; začátek o auditorech a barachelech |
| 031v | konec o auditorech; nutnost statut; ctnost ducha vs. síla těla; Boží přízeň, Římané a očištění vojska |
| 032r | Gómez Manrique královně Isabele – **dvě devítiveršové strofy (2 bloky `verse`)**; Hannibal; špatný příklad nadřízených (rouhání, hra) |
| 032v | zákon proti hráčům v Římě a v Egyptě; konkubíny; svévole; nadřízení mají jít příkladem |
| 033r | úvod ke statutům (*à Ioue principium musæ*); přísaha; trest za rouhání; zakázané hry; začátek o podezřelých ženách |
| 033v | statuty: ženy, opilství, krčmy, kamarádstva (*camaradas*), kněží a řeholníci, ubytování v kostelích |

## Hranice stran a struktura
- 023r začíná `pokracovani: true` – 022v (zatím nepřepsaná, ověřeno podle skenu 67) končí *deue se hazer sié-*, slovo
  **siempre** je celé na 023r.
- Slova rozdělená přes hranici: *ne-|cessidad* (→ 023v), *de-|struillo* (kustoda „o de-“, celé „o destruillo“ na 025v),
  *quar-|tel* (→ 027v), *cõsi-|derar* (→ 030r), *facil-|mente* (→ 029v); kustody vynechány.
- `pokracovani: true` mají všechny strany kromě **031r** (nový odstavec *De los prouehedores*, odsazený).
  030v začíná *Esta autoridad* bez odsazení → vedeno jako pokračování odstavce z 030r (věta na 030r končí tečkou na plném
  řádku; pokud by redakce chtěla nový odstavec, stačí smazat `pokracovani`).
- Nové odstavce bez odsazení, ale po krátkém řádku: 026r *Para considerar esto*, 028r *Pero si era para mas tiempo*,
  028r *Las guardias de a pie* – vedeny jako samostatné odstavce.
- Statuty na 033r–033v jsou v tisku zčásti sázené za sebou v jednom odstavci (mezera uprostřed řádku: *o a voluntad.
  Otro si porque…*, *su falta. Que ningun Soldado…*, *del delicto. Que ningun official…*) – ponecháno v jednom bloku podle
  odsazení. Podobně 028r *…trauajauan. Los Persas…* a 029v/031v.
- Čísla 1–4, 7–9 u statutů na okraji 033r/033v jsou **rukopisná** (čtenář), nepřepsána.

## Opravy proti OCR (výběr)
OCR je slabé (dvoustrany slité, ſ/f, tildy); text přepsán celý ze skenu. Typicky: *fon/toldados/fe* → son/soldados/se,
rozepsané tildy (*delinquẽtes, fueré, jurisdictió, cõ, quãdo, algũas, padeçẽ, nũca, entrãbas, hõrra, calũnias, qñ → quando,
Magd → Magestad, Extº/Extºs → Exercito/Exercitos*), spojená slova rozdělena (*aquien → a quien, alos → a los, hastaaqui →
hasta aqui, poragora → por agora, apie/acaballo → a pie / a caballo, ingenere → in genere, Portanto → Por tanto, sino
(= si no) → si no, deporsi → de por si*), OCR „Ihquitar“, „i5“ apod. odpadá. Stažení ponechána (*destar, desquadra, dello,
desto, ques, l'agua*).

## Nejistá čtení a tiskové chyby (v `de` ponecháno podle tisku – k poznámce překladatele)
- **023r** *pre'assi* – za *siem-pre* zdvižená čárka (apostrof), přepsáno jako čárka: „siempre, assi porque…“.
- **023r** *se le quitaria podarla a quien no la tiene* – tisk „podarla“, čtenář vpisuje „r“ (= **por darla**); asi tisková chyba.
- **023r** *Capitan de guerra si y no seria* – lomítko mezi *si* a *y* je rukopisné.
- **023v** *a los soldados que an vn mesmo delicto* – tisk „quean“ (asi „que a vn“ / „que en vn“).
- **023v** *conseruar la villa de vn amigo* – tisková chyba za **vida** (Scipionův výrok „raději zachránit jednoho občana…“).
- **023v** *estuuiesse reparado del exercito* – asi za **separado** (čtenář na okraji „se-“).
- **024v** *por la lengua experientia* – za **luenga** (čtenář „luenga / larga“); *a las Romanos* – za **a los** (čtenář „o“);
  *el supremo hara vn pretor* (= era); *dies mile*, *anadiase* bez tildy, *esforçado* (asi esforçando) – podle tisku.
- **024v** *Finalmente'aunque* – zdvižená čárka, přepsáno „Finalmente, aunque“.
- **025r** **[especien?]** – *pretenden merced [especien?] officios*: konec slova přeškrtnut čtenářem, který vpsal „al en“
  (= *especial en*); tištěné znění nejisté, označeno `[especien?]`. Dále *çufrir* (= sufrir), *cousume* (= consume).
- **026r** *permitira caminar* – v tisku těsně „permitir a“, čtu jako futurum.
- **026v** *no pueda mejor de asiento* (čtenář „mejorar“), *no puedo offender* (čtenář → pueda), *aqua*, *desmasiada*, *a campado*.
- **027r** *Gabelerida* – čtenář slovo přeškrtl; zřejmě **cabe Lerida** (Caesar proti Petreiovi a Afraniovi u Ilerdy 49 př. n. l.);
  *el de Pompeo en Duraço* = Dyrrhachium. *en la dexa* (čtenář „lada…“, asi ladera), *offenpido* (= offendido).
- **027v** *teniendo enemigos çercã* – tilda nad a zřejmě bez významu, přepsáno „çerca“; *quando auia cerco enemigos* –
  tisk „cerco“, čtenář opravuje na „cerca“.
- **028r** *infinitud* (čtenář nadepisuje „dad“), *tãda* → tanda, *cindas* (= ceñidas), *entorne* (= en torno).
- **029v** *Il auia vn Prefecto* – „Il“ asi tisková chyba (Y / Auia).
- **030v** *aunque todo pendo del Generalissimo* – čtenář opravuje na „pende“.
- **031r** *en quien es concurian*, *en mienden* (= enmienden), *tan poco* – podle tisku.
- **031v** *osseruantia* (tisk „osseruã?ia“, písmeno za ã rozmazané – t/c).
- **032v** *promulgãdo y obseruãdo* → **promulgando y obseruando** (tilda v této sazbě vypadá jako čárka).
- **033r** *treinta pias de drision* – tisková chyba za **dias de prision** (čtenář na okraji „días de prision“);
  *ó a voluntad* – tisk má akcent, ponechán. *à Ioue principium musæ* (Vergilius, Ecl. 3,60 „Ab Iove principium, Musae“;
  čtenář vpisuje „Ab“).
- **033v** *se emboreache* (tisk „ẽbo-|reache“), *palabres*, *que pare el sustento* (= para el), *de todos Por todos* (bez
  tištěné interpunkce, velké P podle tisku), *punga* (= ponga), *4. doblado* (čtyřnásobně).

Místa `[nečitelné]`: žádná. Rukopisné přípisky a podtržení čtenáře v exempláři BNE jsou hojné (zejména 023r, 024v, 025r,
027r, 029r, 032r–033v), text nikde nezakrývají tak, aby nešel přečíst; výjimkou je přeškrtnuté místo na 025r (viz výše).

## Vady skenu
Žádné – skeny 67–78 kompletní, foliace 23–33 souvislá (na 023r číslo „23“ s rozmazanou číslicí), signatury f 3, g, g 2, g 3, h,
h 2, h 3 vynechány. Kustody ve všech případech navazují.

## Vyobrazení
Žádné dřevořezy ani vyobrazení. Na 032r dvousloupcové verše (Gómez Manrique, *Regimiento de príncipes*, strofy pro
královnu Isabelu) – zapsány jako dva bloky `verse` po 9 řádcích (levý, pak pravý sloupec).

## Osoby a místa (pro překladatele)
Scipio Africanus; Xerxes, Dareios, Mithridates; Římané (legie, pretor, konzulové, legát, *metatores*, *Praefectus castrorum*);
Peršané; Petreius a Afranius (Ilerda / Lérida), Pompeius (Dyrrhachium / Durazzo); Hannibal (sestup z Alp do Piemontu,
souboj zajatých horalů – *Mantaneses* = montañeses, Livius 21,42); Cicero (zákon proti hazardu); Egypťané; Gómez Manrique
a královna Isabela Kastilská; Jupiter / Múzy (Vergilius). Terminologické náměty: *Protophisico* (vrchní lékař vojska),
*metator / assentador*, *prouehedor*, *comisario general*, *Vehedor general*, *officiales del sueldo*, *camarada*,
*cauallo ligero*, *hombre de armas* – ověřit v glosáři při překladu.
