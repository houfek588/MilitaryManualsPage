# Cornazzano 1520 – dávka I: přepis a překlad 093r–103v (sken 186–207)

Originál přepsán ze skenů IA (bub_gb_4ZoqHCi4uhkC), OCR jen pro orientaci. Všech 22 stran má `stav: prelozeno`,
`overeno_clovekem: false`. `over_strany.py --prisne`: 0 chyb; 6 varování „fe“ (možná chyba OCR) – jde o správné
čtení *fe* = fece (094v b1, 095r b2/b10, 095v b8, 101v b5), ponecháno.

## Přehled stran (Kniha V = LIBRO QUINTO)
- **093r–094v (konec kap. 1)** – volba místa pro ležení: výšina vs. nížina (Caesar, Pompeius, Marius u Aquae
  Sextiae), nebezpečí povodní (Hannibal v bažinách Arna, Alexandr Épeirský v Lukánii), znamení deště podle
  Vergiliových Georgik, Q. Metellus ve Španělsku, Ludvík IX. u Mansúry 1250; val a hlídky. Kapitola končí
  osamoceným veršem „Che facilmente senza essa saresti.“ (připojen k poslední tercíně, blok 4 verše, 094v).
- **094v–098v (kap. 2, „la diligentia di condurre el campo …“)** – nedbalost na pochodu: Hasdrubal u Metauru,
  L. Manlius, L. Marcius, Thrasybúlos, Leone (Sforza?) u Bevagny přepadený Niccolòm Fortebracciem, Fortebraccio
  poražený Alessandrem Sforzou u Camerina, Braccio vs. Carlo Malatesta u Perugie (Sant'Egidio 1416, střídání
  oddílů z hájku); rychlost (Caesar, Totila, Belisar); tvar ležení (délka o třetinu větší), opevnění z drnů,
  příkop, kůly, zákopníci; Piacenza 1447; hlídky, Scipio pálí Syfakovo ležení, doprovody, bastie, brány.
  Závěrečný osamocený verš „A pericolo andrai di far falcetta.“ je vytištěn až na 098v → samostatný blok
  s `pokracovani: true` (verš patří na stranu, kde je vytištěn).
- **098v–102r (kap. 3, „doue siano buoni luochi ad alloggiare …“)** – vzduch, voda, potraviny: znamení
  zdravého místa (Vitruvius, obětní játra), jakost vod, hledání vody (vlna, pára, mouchy), zásobování,
  obléhání hladem (Caesar a Pompeius u Dyrrhachia), otrávené potraviny (Konrád III. a Manuel Komnenos, 2. křížová
  výprava). Konec kapitoly: 102r blok 1 = tercína + osamocený verš (4 verše).
- **102r–103v (kap. 4, „el modo del caminare del campo ad omne tempo“)** – zdraví vojska: bažiny, horko,
  zima (Gradara 1446, Trebie, Braccio u Gubbia), voda, zápach; Ludvík IX. v Tunisu 1270; péče o nemocné
  (Caesar a nemocný druh, Acilius a Scaeva, Alexandr u ohně – pokračuje na 104r).
- Nadpisy kapitol: „CAPITOLO II./III./IIII.“ → „Kapitola II./III./IV.“ (úroveň 2) s poznámkou o obsahu podle Tabuly
  (list 4 r), shodně s 091r.

## Vady tisku a návaznost
- Živé záhlaví 099r a 100r má „QVARTO“ místo „QVINTO“ (tisková chyba, záhlaví se nepřepisuje; zmíněno v poznámce 099r/100r).
- 097r: „gia non non sia rude“ – zdvojené *non* (dittografie), ponecháno, poznámka.
- 101v: letopočet „mille cento trentasette“ (1137) místo 1147 – ponecháno, poznámka.
- 103r: „Gianmaria“ jako prvorozený syn Ludvíka IX. – věcná chyba (Jan Tristan), poznámka.
- **093r začíná novou tercínou, ale pokračuje větou z 092v** („Alchun moderni allegato esser fallo / Per due cagion
  el luoco altiero molto, / Maximamente per quei da cauallo“ → 093r „Che chi el luoco soprastante ha tolto …“).
  Moje cs 093r b1 začíná malým „neboť kdo zaujal …“; až se bude dělat 092v (zatím `chybi_original`), poslední
  tercína má končit čárkou/dvojtečkou. `pokracovani` není nastaveno (tercína není rozdělena).
- 103v → 104r: zkontrolováno; poslední tercínu 103v jsem uzavřel větou, 104r začíná „Spatřil jednoho …“.

## Nejistá čtení ze skenu (ověřeno výřezem)
- 093v: „Ellosco duce“ (tisk E + lloſco = el losco); „ual fatta à fodina“ – první písmeno *f* nebo dlouhé *ſ* nezřetelné,
  čteno *fodina* (lat. jáma); „Quando e il tempo“ (nad *o* snad skvrna, ne přízvuk).
- 094v: „à chi da me si sgionge“ (tisk ſiſgionge).
- 095r: číslo listu vypadá jako „91“ – ve výřezu „95“ s ulomenou pětkou, v pořádku.
- 096v: „à si uil terme / … palescherme“ (ligatura *rm* vypadá jako *rin*; rým s *inerme*).
- 097r: „longitudine“ (nerýmuje se přesně s *rude/chiude*), „Et hebbe“ (tisk „Et.hebbe“).
- 101v: „ditto el patuso“ – čtení jisté, význam nejasný.
- 102v: „Slandar si die“ (= s'el andar si dee), stažená podoba v tisku.
- 103r: „Che hauer el duca possa aer glinfermi“ – *aer* jasně čitelné.
- Rozepsané zkratky: adunq; → adunque (100v), donq; → donque (102r), cõuiẽ → conuien, ĩ pỡto → in ponto (098v),
  cãpo → campo, ĩsidie → insidie (102r), prõpti → prompti (100v).

## Sporná místa (IT – CS – důvod)
- 093r „Talhor la eletion non uale e more“ – „Někdy volba nic nezmůže a [vojsko] hyne“ – chybí podmět k *more*.
- 093v „Giua & à pena si uedea le piante“ – „stromy bylo sotva vidět“ – *piante* může být i „chodidla“ (slona).
- 094r „Cosi ti guarda (se non sai aposta)“ – „(pokud to nevíš najisto)“ – *aposta* nejasné.
- 094v „Et quello assalti se sei pellegrino“ – „jsi-li zdatný“ – *pellegrino* = vzácný / cizinec / poutník.
- 096r „Gli piu da i men dinsieme si straccaro“ – „většina se odtrhla od menšiny“ – snad tisková chyba za *si staccaro*.
- 097r „Non mai lassar in tutto el preso centro, / Fin chel ual gli togliea lhostil possanza“ – volný výklad (nechat
  vojsko ve zbrani, dokud val není hotov).
- 098v „A pericolo andrai di far falcetta“ – „vystavil by ses nebezpečí, že ti podrazí nohy“ – idiom nejasný.
- 099r „Ferrara el sa che cosi uolta ha lorza“ – „Ferrara to ví, neboť tak obrátila kormidlo“ – námořní obrat, narážka nejasná.
- 101r „Di piu obstinatione molin non corre“ – „mlýn se už netočí, ať se kdo vzpírá sebeumíněněji“ – nejasné.
- 103r „Lantico Re e col Cardinal dalbona“ – „starý král“ nejasné (Ludvík / Theobald Navarrský).
- 103v „Mille homini & non piu de gli altri boni, / Quanto altro capitano li teneua“ – výklad: muži ne lepší než
  u jiných kapitánů, ale s Caesarem jako draci a lvi.
- 095v „Leon sfrenato“ / 095r „el signor leon“ – patrně Leone Sforza; událost u Bevagny neověřena.

## Terminologie – rozhodnutí a návrhy do glosáře
Použito: kapitán {capitano} (glosář), vojsko {exercito}, ležení / vojsko {campo} podle smyslu, nepřátelské vojsko /
nepřítel {hoste}, val {uallo/ual}, příkop {fossa/fosso}, násep {argin}, hlídka {scolte}, stráž {guardia},
zákopník {guastator}, pěchota/pěšák {fanti/fante}, jízda {caualli}, ručnice {schiopetti}, šarvátka {scaramuccie},
stopa {piedi/piei}, míle {miglia}, hradba {mure}, voják {soldato}, pevnost {fortezza}, obléhání {assedio}.

**Kolize glosáře** (tvary s jiným významem v tomto textu – proto bez `{}`):
- *balestra/balestre* je v it.yaml pod „balista“; u Cornazzana (100v) = kuše → navrhuji knižní výjimku.
- *squadra/squadre* je v it.yaml pod „kvadrant“; zde = oddíl (096r) → knižní výjimka „oddíl“.
- *steccato/steccati* je pod „kolbiště“; zde = palisáda (096r, 097r) → knižní výjimka „palisáda“.
- *chiaue* (pod „kotva (bašty)“) zde obecně „klíč“ (101r) – jen upozornění.
- *schioppo* (096v „rendono schioppo“ = dělají rachot) – není zbraň, bez `{}`.

Návrhy hesel (knižní glosář cornazzano-1520):
| id | cs | italské tvary | kategorie | pozn |
|---|---|---|---|---|
| campo | ležení / vojsko | campo, campi | ležení | podle smyslu: tábor i vojsko v poli |
| hoste | nepřátelské vojsko, nepřítel | hoste, hosti, lhoste, oste | vojsko | též „vojsko“ obecně |
| vallo | val | uallo, ual, vallo | opevnění | val římského ležení (vallum); odlišit od *terrapieno* |
| lancia | kopí | lancia, lance | zbraně | |
| bastia | dřevěná věž (bastida) | bastia, bastie | opevnění | dřevěný srub/věž k ochraně cest a obléhání, ne bašta |
| scorta | doprovod | scorta, scorte | vojsko | ozbrojený doprovod zásob |
| targone | velký štít | targone, targoni | zbroj | pavéza pěšáka |
| compagnia | kompanie | compagnia | jednotky | družina kondotiéra |
| exercito | vojsko | doplnit tvar *exercito/lexercito* do hesla „vojsko“ (je tam), OK |
| balestra (výjimka) | kuše | balestra, balestre | zbraně | přepisuje it.yaml „balista“ |
| squadra (výjimka) | oddíl | squadra, squadre | jednotky | přepisuje „kvadrant“ |
| steccato (výjimka) | palisáda | steccato, steccati | opevnění | přepisuje „kolbiště“ |

## Osoby a místa pro rejstřík
Osoby: Caesar, Pompeius, Gaius Marius, Hannibal, Hasdrubal (bratr Hannibalův), Gaius Claudius Nero, Alexandr I.
Épeirský, Quintus Caecilius Metellus (Pius), Ludvík IX. Svatý, sultán (egyptský), Lucius Manlius (praetor),
Lucius Marcius Septimus, Thrasybúlos, Leone Sforza (?), Niccolò Fortebraccio, Alessandro Sforza, Taliano Furlano,
Braccio da Montone, Carlo Malatesta, Totila, Belisar, Scipio Africanus, Syfax, Mojžíš, Bakchus, Samson, Plinius,
Marcus Antonius, Konrád III., Manuel I. Komnenos, Ludvík VII., Francesco Sforza, Jan Tristan („Gianmaria“),
kardinál z Albana (Raoul Grosparmi), Theobald II. Navarrský, Gaius Acilius („Attilio“), Cassius Scaeva,
Alexandr Veliký, Nero, Orion (mytol.), Merkur (astrol.).
Místa: Arno, Toskánsko, Lukánie, Pontus, Přední Španělsko (Hispania citerior), Káhira, Nil, Kalábrie, Marky,
Metauro, Bevagna, Lucca, Camerino, Cesena, Perugia, Tibera, Řím, Rhôna, Saguntum, Apulie, Piacenza, Ferrara,
Parthie, Konstantinopol, rameno sv. Jiří (Bospor), Gradara, Gubbio, Provence, Berbersko, Kartágo, Tunis, Navarra,
Makedonie.
