# Revize – dávka C (str. 033–052, sken 40–59)

Všech 20 stran prošlo kontrolou proti skenu (archive.org `page/n<sken>_w1600.jpg`), `cs` proti `de` větu po větě,
terminologie podle `ZADANI_REVIZE.md`, všech 13 obrázků zkontrolováno Readem. `stav: zkontrolovano`,
`overeno_clovekem: false`. `python -I nastroje/over_strany.py knihy/barret-1598 033 … 052 --prisne` → 20 stran,
0 chyb, 0 varování.

Přepis `de` odpovídá skenu na všech stranách (marginálie, čísla, rozdělená slova přes hranici stran, kustody);
v originálu nebylo třeba nic doplňovat ani měnit, párování bloků odpovídá tisku.

## Přehled oprav podle typu
| typ | počet | kde |
|---|---|---|
| věcné opravy překladu (posun smyslu, chybné slovo) | 9 | 033 (Halberds = zbraně, ne halapartníci), 035 (meane dagger = středně velká dýka, 2×), 037 (definice řady a zástupu: „order“ není šik; vyvádění setnin do pole; „march vp“), 043 (to their watch = držet stráž, ne hlídka), 045 („zteči“ → zaútočí-li na ně nepřítel; věta o úřadu nejvyššího šikovatele), 034 (doplněno vynechané „or Flask-leather“) |
| terminologie podle ZADANI / glosáře | 27 | squadron (obecný útvar) = šik místo „čtverec“ (034, 036 3×, 037 3×, 041 2×); Cabo(s) de Camera = velitel světnice (033, 037); Bisognios = zelenáči (035, 037); Campes = ležení (037); vantgard / rereward uvnitř pochodového sledu setniny = čelo / týl (044 4×, poznámka); pouldron = náramenice (038, 040, 046, 052); gorget / pouldrons / vambraces / gauntlets = nákrčník / náramenice / předloketnice / plátové rukavice (035); taile = týl (046) |
| `{…}` doplněno / opraveno | 10 | {iust square of men} (034, 037), {grand square of men} (040), {traine} (034, 037, 045), {skirmish} (033), {Cabos de Camera}, {Bisognios}; zrušeno duplicitní {halberds} (033) a chybné {foote} pro pěchotu (048 – glosář vede *foote* na „stopa“) |
| stylistika (plynulost, slovosled) | 8 | 033, 038, 040, 045, 049 („tak široký jako dlouhý“, nadpis tabulky) aj. |
| poznámky | 6 | 033 n. 5 (cabo de camara podle Barretova slovníčku), 035 n. 8 a 10 (zkráceno, termíny podle glosáře), 037 n. 2, 044 n. 2 (čelo/týl místo předvoj/zadní voj), 046 n. 4 (odkaz [[032|32]]) |
| popisy obrázků | 4 | obrazec-48 (pravý rukáv má také 10 řad, ne 9), obrazec-49b (počet řad pikenýrů nejistý – splývá s obtiskem), obrazec-50 (nápis „A squadro“, oddíl ne družstvo; počet řad v obdélnících neuveden jistě), obrazec-51 (střelci týlu) |

Beze změny obsahu (jen stav): 039, 047, 050, 051.

## Sporná místa k rozhodnutí člověkem
1. **048 „a combersome tying weapon“** (luk) – přeloženo „zbraň těžkopádná a svazující“, kalivr „není zbraní
   svazující“. Smysl „tying“ nejistý: zbraň, která střelce v tlačenici „váže“ (potřebuje volný prostor pro lokty);
   možná i tisková chyba za *tyring* (unavující). Alternativa CS: „zbraň v tlačenici těžkopádná a překážející“.
2. **040 „will containe no more roome in breadth then the 8 did before“** – doslova 4 zdvojené zástupy nezaberou
   víc místa na šířku než předtím 8; logicky má jít o to, že se manipul vejde do užší úžiny. Překlad drží doslovné
   znění, výklad v poznámce 4. Ponechat?
3. **033 „some fillets of Pykes“** – čtení „fillets“ (fi…ets) nejisté, překlad „několik úzkých pruhů pikenýrů“.
4. **037 „holding the same fir[me with] the left hand“** – kaňka na mikrofilmu, doplněno odhadem (poznámka 1).
5. **042 obrazec-49b** – spodní řady čtverce pikenýrů splývají s obtiskem z rubu listu (str. 41); počet řad
   (10, nebo 11) nelze ze skenu rozhodnout.
6. **Výřezy obrázků** (nevyměňoval jsem – disk C: je téměř plný, výřezy jsou jinak úplné): obrazec-45 má nahoře
   úzký proužek okolního textu, obrazec-46b dole kousek signatury „D 2“, obrazec-51 vpravo dole zlomek kustody
   „Thus“. Výřezy mají jen 790–1200 px šířky (z náhledu w1600). Případně přeříznout z `_w4000`.
7. **035 Morion** – v textu ponecháno „morion“ (konkrétní typ přilby), glosářové heslo je obecné „přilba“.
   Zvážit samostatné heslo *morion*.
8. **042 „your squadron or battell“** – ponecháno „čtverce {squadron} čili šiku {battell}“ (jde o čtverec
   pikenýrů); jinde v dávce je obecné *squadron* = šik.

## Návrhy do glosáře (`knihy/barret-1598/glosar.yaml`, příp. `glosar/jazyky/en.yaml`)
| id | cs | tvary (tisk) | kategorie | pozn. |
|---|---|---|---|---|
| prachovnice | prachovnice | flaske, flask, Port-flask, Flask-leather | výstroj | **úprava**: nyní jsou *flaske* a *Port-flask* v hesle „prachovnička“; překlad důsledně rozlišuje prachovnici (hlavní prach) a prachovničku (*touchboxe*, zápalný prach) |
| nováček (tiro) | **zelenáč** | Bisognio, Besonnio, Bisognios, bisognios | hodnosti | **úprava cs** podle ZADANI_REVIZE (zelenáč = nováček) |
| velitel světnice | velitel světnice | + Cabos de Camera | hodnosti | doplnit množné číslo |
| lemovani | lemování (šiku) | lining, lyning, line (the battell) | taktika | střelci / lučištníci vložení mezi řady pikenýrů |
| salva | salva | vollie | taktika | podle Barreta výstřel všech najednou |
| vrava | vřava | pell mell, Pell mell | taktika | Barret: smísení mužů bojujících prsa na prsa |
| tercijovat | tercijovat (píku) | tertiar, Terciard | výcvik | nést na rameni nebo sklopit nad rukou (Barretův slovníček *Tertiare*) |
| arbolovat | arbolovat, vztyčit (píku) | arbolare, aduaunce | výcvik | |
| sudlice | sudlice | bill, billes, bils | zbraně | anglická zbraň pro boj zblízka |
| houf-pikeneru | houf pikenýrů | stand of pikes | útvary | |
| pisar-setniny | písař setniny | Clarke of the band | hodnosti | |
| picmistr | pícmistr | Forrage maister | hodnosti | |
| velitel-zvedu | velitel zvědů | Scout maister, Scoutmaster | hodnosti | uveden už v kniha.yaml |
| zakopmistr | zákopmistr | Trench maister | hodnosti | |
| polni-kapral | polní kaprál | Caporals of the field | hodnosti | pomocníci nejvyššího šikovatele |
| palec | palec | inch, inches | míry | 1/12 stopy |
| tercovy-val | terčový val | but, great but | výcvik | hliněný val s terčem (*blancke*) |
| morion | morion | morion, Spanish morion | zbroj | dnes pod obecným „přilba“ |

Doplnit tvary k existujícím heslům: *kalivr* ← Calliuers, calliuers; *mušketýr* ← Musketiers, Muskettiers;
*batalion* ← battaillions, battallions; *křížový šik* ← crosse battels; *obestavění* ← impale, garnish;
*pikenýr* ← Pykes, Picquier, Picquiers, single pikes, bare pikes; *rukáv* ← sleeues, grand sleeues;
*čelo* ← forefront; *týl* ← traine (už je), *poměr* ← proportions.

## Osoby a místa
Vegetius (033, 037 – v poznámkách), Římané (033, 037, 045), Italové a Španělé (salva v půlměsíci, 042),
Francouzi (slovo *troupe*, 047). Anglické reálie: shire, hundred, bailiwick, trained bands (033, 035).
