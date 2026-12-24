# Společné zadání pro agenty – Marcos de Isaba, Cuerpo enfermo de la milicia española (Madrid 1594)

Kniha `knihy/isaba-1594`. Nejdřív přečti `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` § 2, `kniha.yaml` a přehled glosáře
`python -I nastroje/glosar_io.py knihy/isaba-1594`. Vzorové strany (přepis, číslované body, tón překladu, poznámky):
`strany/033v.yaml` a `strany/034r.yaml`. V Pythonu nastav `PYTHONIOENCODING=utf-8`, YAML zapisuj v UTF-8.

## Předloha
- **Sken:** stažené snímky (šířka 1 500 px, dobře čitelné) jsou ve složce uvedené v promptu jako `hr/NNN.jpg`, NNN = pole `sken`
  strany, třímístně. Složka je jen ke čtení, nic nestahuj. Stranu čti ve dvou až třech vodorovných pruzích, ne celou v jednom
  obrázku; sporné místo zvětši.
- **OCR:** `zdroje/ocr_ia/NNNN.txt` (NNNN = sken) je špatné: vynechává řádky, míchá dvě vrstvy, plete ſ/f, c/e, u/n. Smí
  posloužit jen k rychlejšímu zápisu; každé slovo ověř na snímku. Závazný je sken.
- **Převod:** pole `sken` u strany platí; `id`, `list`, `strana`, `sken` neměň. Nesouhlasí-li tištěné číslo listu s `list`
  (tisk má chyby ve foliaci), napiš to do zprávy.
- Prosvítající text druhé strany, razítka knihovny, tužkové čáry a rukopisné přípisky nejsou text.

## Přepis (`de`)
- Pravopis tisku zachovej: u/v, i/j/y, ç, ss, x, velká písmena i interpunkci. Dlouhé ſ → s. Akcenty nedoplňuj; tištěné ponech
  (*à*, *dè*, *resultò*). *a/an/ha/han* (= *ha, han*) nech, jak je v tisku.
- Zkratky rozepiš: vlnovka nad samohláskou → n/m (*cō → con, tiēpo → tiempo*), *q̄ → que*, *đ → de*, *nr̄o → nuestro*.
  *V. M.*, *S. M.*, *V. Magestad*, *V. m.* ponech.
- Tisk slepuje a trhá slova: předložky, členy, spojky a zájmena slepená jen sazbou piš odděleně (*enla → en la, delas → de las,
  ala → a la, yq̄ → y que, enel → en el*), roztržené slovo spoj (*V elasco → Velasco*). Stažení *del, al, desto, deste, dello, della, dellas,
  dellos* (= de + zájmeno) a příklonky (*darsele, hazerle*) nech. Slovo rozdělené koncem řádku spoj; rozdělovník často chybí.
- Živé záhlaví (*Discurso, y auisos / de milicia, y otras cosas.*, *Prologo*), foliaci, signatury a kustody vynech. Kustodu použij ke
  kontrole návaznosti; nesouhlasí-li, napiš to do zprávy.
- Zjevnou tiskovou chybu v `de` ponech; vysvětli ji poznámkou jen tehdy, když mění smysl nebo mate. Nečitelné `[nečitelné]`,
  nejisté čtení `[slovo?]`, obojí uveď ve zprávě. Iniciála: první slovo podle tisku (*AVNQVE el Capitan*).

## Errata
Strana `errata` (sken 005) opravuje chyby tisku v předsádce i v textu. V `de` nech tištěné (chybné) znění, překládej podle opravy a
řekni to poznámkou: „Errata opravují *X* na *Y*.“ Drobnou opravu bez vlivu na překlad stačí uvést ve zprávě. Soupis míchá
dvě řady listů: nečíslované listy předsádky a listy 1–151 („pag. 1“ = recto, „pag. 2“ = verso, „antep.“ = předposlední řádek,
„vlti.“ = poslední); číslo listu i řádku bývá chybné, hledej slovo v okolí. Přepis soupisu (ze skenu, k ověření):
> Hoja 1. pag. 2. lin. 2 proptecion → proteccion, lin. 6 y Dea → Idea. fol. 2. pag. 1. lin. 21 acarbar → acabar, lin. 15 dereno, cumplidos → dera no
> cumplidos. fol. 2. pa. 2. li. 4 nados → nado. fol. 1. pa. 1. li. 17 proptetor → protector. fol. 4. pa. 2. li. 9 Vropa → Europa. fol. 5. pa. 1. lin. 3 tenga → tenian.
> fol. 6. pa. 2. li. 3 Califa Egito → Califa de Egito. fol. 8. pa. 2. lin. 4 Nurbega → Nuruega, lin. 21 Christianos → Christianas, antep. Assi → Asia. fol. 1. pag.
> lin. 11 espirituales → Españolas. fol. 12. pa. 1. li. 5 lo → los. fol. 1. p. 2. lin. 12 destincto → instincto. fol. 3. pa. 2. lin. 9 veniendo → viniendo. fol. 4. pag. 13 que
> el que → que el que, lin. 14 milicia. Pienese → milicia tiniese. fol. 5. pag. 1. vlti. Historias las → Historias que las. fol. 5. pa. 4 soldados: y → soldados, que. fol. 6. pag. 1.
> lin. 20 cauallos diestros, en → cauallos, diestros en. fo. 6. pag. 2. lin. 20 Heracho → Heraclio. fol. 8. pa. 1. lin. 11 de → del, lin. 14 afrentes → afrentas. fol. 8. pa. 2. lin. 14
> saluo por → saluo mejor, lin. 16 España → Española. fol. 9. pag. 1. lin. 23 Rabena → Rauena. fol. 9. pag. 1. vlti. en presas → empresas. fol. 9. pag. 2. lin. 12 Abrano → Aluiano, lin. 24 numero →
> maestro. fol. 10. pag. 1. lin. 7 descercola → de Serezola. fol. 11. pag. 1. lin. 11 a Zan baxa → Azam Baxá, lin. 17 estime → estima. fol. 21. pag. 1. lin. 4 [doplnit] „diligencias, no fue
> possible traerlos al verdadero conocimiento: y ansi“. fol. 12. pag. 1. lin. 14 tornò → tornaron, lin. 16 este → â este. fol. 12. pag. 2. lin. 6 tenida → temida. fol. 13. pag. 2. lin. 3 en teniendo →
> teniendo, lin. 4 memoria a que → memoria que. fol. 14. pa. 2. lin. 2 à Brain → Abrain, lin. 10 procu- → lo procu-. fol. 15. pag. 1. lin. 18 acta → apta. fol. 15. pag. 2. lin. 4 puede → pueda. fol. 1. pag. 1. li. 21.
> lin. 22 de tener → en tener. fol. 17. pag. 2. lin. 8 esperança → [oprava chybí]. fol. 18. pag. 1. lin. 14 cerrarles → Serralles, li. 22 corto de piscueço → cortos de pescueço. fol. 19. pag. 2. lin. 3 acta → apta.
> fol. 141. pa. 1. lin. 14 meto → metiò, lin. 18 en cauallero → cauallero, pen. casto → gasto. fol. 142. pag. 1. li. 4 poco de → poco que de. fol. 142. pag. 2. lin. 9 tiene obligacion, es → tiene, obligacion es.
> 151. pag. 2. lin. 1 auenturarse → ya que, linea 13 le dara → darle.

## Struktura
- **Úroveň 1:** titul; *APROVACION.*; *ERRATAS.*; *El Rey*; *TABLA DE LOS CAPITVLOS …*; *CARTA DEDICATORIA …*; *Señor.*; *PROLOGO …*;
  *… se desculpa el Autor con los lectores*; název díla na 1 r. **Úroveň 2:** všech 22 číslovaných kapitol, ať jsou v tisku vysazené
  jakkoli („Capitulo VII. Que …“ → „Kapitola VII. O tom, že …“; číslo římsky nebo slovem jako v tisku). Jiné nadpisy nevymýšlej;
  nadpis vysázený na více řádcích je jeden blok. Závěrečné formule (*Fin del Prologo …*, *Laus Deo*) a podpisy = odstavec.
- Odstavec tisku = jeden blok. Isaba dělá málo odstavců; dlouhý blok nerozděluj, kde tisk odstavec nemá. Číslované body jsou samostatné
  odstavce s číslem na začátku jako na 034r.
- Obsah: každá položka řádek bloku `seznam`, číslo listu na konci („… Magestad. fol. 1“).
- Dřevořezy (erby na `erb`, sv. Jakub na 001r, velké figurální iniciály na `venovani-1` a v předmluvě, vinětka na konci předmluvy) = blok `obrazek` se
  souborem `drevorez-<sken 3 místa>.jpg` (druhý `drevorez-<sken>b.jpg`) na místě, kde stojí, s českým `popis`; nápis v obraze přepiš a přelož v popisu. Soubor
  vyřízni z `hr/NNN.jpg` do `knihy/isaba-1594/obrazky/` (JPEG, kvalita 88) a zkontroluj okem. Malé iniciály a řádkové ozdoby se nevyřezávají.

## Překlad (`cs`)
- Plynulost „středně“. Isaba píše dlouhými, volně navazovanými větami bez pevné interpunkce: rozděl je, doplň podmět, ale nic
  nevypouštěj a nepřidávej. Kde stavba selhává, přelož pravděpodobný smysl a přiznej to poznámkou nebo zápisem ve zprávě. Zachovej jeho
  ostrý, rozhořčený tón, ironii i lékařskou metaforu (*cuerpo enfermo, llaga, medicina* = nemocné tělo, rána, lék).
- `{Termín z tisku}` jen u vojenských pojmů, při prvním výskytu na straně, tvar přesně podle `de`. Ne u obecných slov (*gente, guerra,
  hombre, enemigo, milicia*) a ne u vlastních jmen.
- Jména ustáleně česky (Karel V., Filip II., vévoda z Alby, Sulejman, Hannibal, Scipio), jinak dnešní španělský nebo italský tvar (Antonio de Leyva, Prospero
  Colonna). Tištěná podoba, je-li matoucí, patří do poznámky. Zeměpisná jména dnešní nebo vžitá (Neapol, Cerignola, Tunis).
- **Poznámky:** osoby, místa, bitvy a letopočty, na něž Isaba naráží, reálie španělského a osmanského vojska, míry a mince (*escudo, ducado, real, marauedi*).
  Stručně a jen co víš jistě; jinak „patrně“ nebo přiznej, že osoba není určena. Omyl autora (zaměněné jméno, rok, součet) poznamenej,
  ale nejdřív znovu ověř čtení. Neopakuj, co říká glosář. Zhruba nejvýš 4–5 poznámek na stranu.

## Terminologie této knihy
- *milicia* = vojenství, ve smyslu lidí vojsko; *gente de guerra* = válečný lid; *infanteria* = pěchota; *campo* = vojsko v poli, tábor (podle smyslu); *exercito* = vojsko;
  *nacion* = národ.
- *maestre / maesse de campo* = mistr ležení; *Maestro de campo general* = generální mistr ležení; *sargento mayor* = nejvyšší šikovatel; *sargento* = šikovatel; *cabo de esquadra* =
  desátník; *alferez* = praporečník; *capitan* = kapitán; *capitan general* = generální kapitán; *teniente* = zástupce, u jízdy poručík; *castellano, alcayde* = kastelán; *visorrey* = místokrál;
  *ayudante* = pobočník; *auditor* = auditor; *barrachel* = barachel; *furriel* = furýr; *mayores* = představení; *oficiales* = důstojníci (setniny), jinak úředníci.
- *compañia* = setnina; *tercio* = tercio (střední rod); *esquadron* = šik; *esquadra* = desátka; *vandera* = prapor; *hilera* = řada; *manga* = rukáv; *vanguardia, batalla,
  retaguardia* = předvoj, hlavní voj, zadní voj; *cuerpo de guardia* = hlavní stráž; *guardia* = stráž; *centinela* = hlídka; *ronda* = obchůzka; *nombre* = heslo; *posta* = stanoviště.
- *sueldo* = žold; *paga* = výplata, měsíční žold; *ventaja* = příplatek (*auentajar* = přiznat příplatek; „výhoda“ jen kde nejde o žold); *entretenimiento* = vydržovací plat;
  *entretenido* = vydržovaný; *plaça* = místo (ve vojsku); *lista, libros* = seznamy, knihy; *muestra* = přehlídka; *contador* = účetní; *pagador, tesorero* = pokladník; *veedor* = veedor;
  *comissario* = komisař; *alguazil* = biřic; *conduta* = verbovací list; *leuantar gente* = verbovat; *hazienda (del Rey)* = [královy] finance, pokladna; *cedula* = královský list; *vando* = vyhláška.
- *soldado viejo, platico* = starý, zkušený voják; *bisoño, visoño* = nováček; *moço* = pacholek; *camarada* = kamarádstvo (skupina), o jednom člověku kamarád; *presidio* = posádka;
  *alojamiento* = ležení, v obci ubytování; *licencia* = dovolení, propuštění; *motin* = vzpoura; *coselete* = půlzbroj, o muži „pikenýr v půlzbroji“; *arma* (tocar, salir al) = poplach;
  *trinchera* = šanec; *bateria* = postavení děl, průlom; *asalto* = zteč, útok; *facion* = akce; *pretensor, pretendiente* = žadatel; *fauor* = přízeň, protekce.
- *Turco* = Turek (sultán: „Velký Turek“); *Sofi* = perský šáh (Sofí); *baxa* = paša; *genizaro, ianiçaro* = janičár; *espahi* = sipáhí; *Su Magestad* = Jeho Veličenstvo; *V. M.* = Vaše Veličenstvo;
  *V. m.* = Vaše Milost.

## Výstup
- Přepisuj a překládej stranu po straně a každou hned ulož. `stav`: překladatel `prelozeno`, revizor `zkontrolovano`; `overeno_clovekem` zůstává
  `false`. Edituj jen své strany; sousední jen čti.
- Strana končí slovem, kterým končí v tisku. Slovo rozdělené přes hranici stran patří celé na stranu, **kde končí**; první blok další strany má
  `pokracovani: true`, pokud odstavec pokračuje. Totéž platí na hranici dávek. Český text musí přes hranici plynule navázat.
- Po dokončení `python -I nastroje/over_strany.py knihy/isaba-1594 <id …> --prisne` (0 chyb) a `python -I nastroje/over_glosar_odkazy.py knihy/isaba-1594` (na svých stranách
  žádný nefunkční odkaz: oprav tvar, nebo závorku odstraň a pojem navrhni ve zprávě). Glosář a `kniha.yaml` neměň.
- Zpráva `zdroje/kontrola/<preklad|revize>-<dávka>.md`: nejistá čtení, tiskové chyby, použitá errata, sporná místa (originál, překlad, důvod), osoby a místa, návrhy
  hesel (id, cs, tvary, kategorie, pozn).

| Dávka | Strany | Obsah |
|---|---|---|
| A | titul – dopis-2, kolofon | předsádka, tiráž |
| B | predmluva-01 – ctenari-4 | předmluva, omluva čtenářům |
| C | 001r – 009v | kap. 1–3 |
| D | 010r – 018v | kap. 3 |
| E | 019r – 028v | kap. 4–5 |
| F | 029r – 038v | kap. 6–7 (033v a 034r hotové jako vzor) |
| G | 039r – 048v | kap. 7–8 |
| H | 049r – 057v | kap. 8–10 |
| I | 058r – 067v | kap. 11 |
| J | 068r – 077v | kap. 11–13 |
| K | 078r – 086v | kap. 13 |
| L | 087r – 095v | kap. 14–15 |
| M | 096r – 104v | kap. 16–18 |
| N | 105r – 113v | kap. 18–19 |
| O | 114r – 122v | kap. 19–20 |
| P | 123r – 131v | kap. 20–21 |
| Q | 132r – 141v | kap. 21–22 |
| R | 142r – 151v | kap. 22, závěr |
