# Zadání revize – Philipp von Seldeneck, Kriegsbuch (BLB Karlsruhe, Cod. Durlach 18, fol. 78r–116r)

Platí vše ze `zdroje/ZADANI_AGENTUM.md` (zdroj, přepis z Neubauera, rozhodnuto po přepisu, překlad, výstup) – přečti
ho celé. Navíc přečti zprávy své dávky `zdroje/kontrola/prepis-<dávka>.md` a `preklad-<dávka>.md` (aparát,
sporná místa, terminologická rozhodnutí).

## Úkol
Strana po straně: (1) přepis `de` proti Neubauerovi (`raw/seldeneck-neubauer/nNNN.jpg`; namátkově celé odstavce,
vždy čísla, nadepsaná písmena a místa ze zpráv; sporná čtení a hranice stran ze zpráv ověř i v rukopisu přes IIIF
podle `ZADANI_AGENTUM.md`), (2) věrnost a úplnost `cs` proti `de`, (3) plynulost češtiny, (4) terminologie
a odkazy podle tohoto zadání, (5) poznámky (věcná správnost, stručnost, výpočty, aparát Neubauera jen vlastními
slovy s „(Neubauer)“), (6) u kreseb (95r–96r) popis proti obrázku. Opravy dělej přímo; po revizi strany nastav
`stav: zkontrolovano` (`overeno_clovekem` zůstává `false`). Ukládej stranu po straně.

## Závazné sjednocení (rozhodnuto po překladu všech dávek)
- **„Jtem“** na začátku odstavce = „Dále“ (u krátkých výčtů a hned pod nadpisem smí chybět).
- **hauff / hauffen / hauffenn** = houf (odkaz `{hauffen…}` – tvar podle `de`); **ordenung** = šik, kde jde o bitevní
  sestavu (odkaz), jinak řád / pořádek / zřízení bez `{}`.
- **reißwagen / reißwagenn / reißwegen** = **válečný vůz** (vůz vozové hradby; *Reise* = válečná výprava) – odkaz
  `{reißwagen…}` teď vede na heslo „bojový vůz“. Dávka A (78r) má „cestovní vůz“ – převeď a poznámku zkrať.
- **knecht** = pacholek / válečný pacholek (odkaz `{knecht}` teď ukazuje „pacholek“); **knabe** = pachole;
  **reysig(er)** = jízdní, jezdec.
- **wagenburgk** = vozová hradba; **wagenburgkmeister** = mistr vozové hradby; **zeil** = řada vozů,
  **zeilfurer** = vůdce řady; **schliesflugel / rennflugel** = uzavírací / předvojové křídlo; **flugel** = křídlo.
- **spis / spissenn:** u pěchoty (94r–96r) = píka s odkazem; **u jízdy = kopí bez `{}`**; **glene / glenn** (jízdní
  jednotka – rytíř s družinou) = kopí s odkazem `{glenn}`.
- **banner / panner** = korouhev; **venlein / fenlein / venlen / felenn** = praporec; **rennfelein** = předvojová
  korouhev; **glid / glider / glitt** = řada (ale „glidernn“ v kletbě 93v = údy, bez `{}`).
- **Přísahy (87v–93v):** „getreulich vnnd ongeuerlich“ = „věrně a bez lsti“; eydegenossenn = spříseženci (odkaz);
  rozdíly proti basilejskému originálu jen stručně v poznámkách.
- **Oslovení syna** (od 101r): tykání; Friedrich, bratr Hans (114v).
- **Nové odkazy:** glosář teď zná tvary banner(n/nn/ß), baner, panner, venlen(n), fenlenn, felenn, fennerich,
  vnderfenerich, waybell, rottmeinster / rottmeynster / rottmenster / rotmeinster, haubtman(s/n), hawptman,
  hawbtmann, hauptmener, veldthaubtmann, obersten haubtmans, wagenburck, wagennburgk, wagenburckmeister,
  wagennburckmeister, wagenburgkhaubtman, wagennmeister, schuczen(n), bogennschuczenn, spis, spissenn, spicz,
  spiczen(n), spicze, glitt, glidt, glit, gelit, glyd, flugell, flugen, zeil(n/nn/l), zeillenn, zeilfurer,
  schliesflugel, rennflugel, eydegenossenn, beut(t/ten), flegel, trischel, puchssenn, geschucz, haubtbuchssen,
  hanttbuchsenn, hockennbussenn, hackennpuchssenn, veltgeschucz, puchssenmeister, reißwagen(n), reißwegen, lossung,
  helmpartten, helmpart, armbrust, armprust, hauptharnasch, hauptharnisch, gezeltten, gezeldt, pruckenn, eidenn,
  solld, besolldung, fusvolck, reysiger zewck, heͤrschreier / herschreier, trumenschlager, nochrichter, vorzuck,
  nochhut, nochtraber, rennfelein, renfelein, verlornn / verlornen schuczenn, stabschlingen, kolb(en), glenn.
  Doplň `{tvar}` při prvním výskytu na stránce, kde chybí (tvar přesně podle `de`) – jen u skutečného termínu.
- **Falešné shody – nikdy neodkazuj:** jme, thon(n), woll, halten, schlagen, recht (právo), zehenn, kernn, han,
  krafft, ler, wel, lauffen, basten, stat, maß, schaff(en), pessem, gassenn, stein, strick, troffen, mitteln,
  gang, horn, wirt, rotten / roͤt (barva), hackenn (háky, sekery), gesellenn (druhové), harn (moč).
- **Hranice stran:** ověř napojení 102v/103r a 108v/109r (věta přes hranici – překlad obou stran musí navazovat;
  slovo rozdělené přes hranici patří na stranu, kde končí).

## Odkazy do glosáře
Po revizi spusť `python -I nastroje/over_glosar_odkazy.py knihy/seldeneck-1480` a nefunkční odkazy **ve své dávce**
buď oprav na známý tvar, nebo `{}` odstraň (glosář needituj; chybějící důležitý pojem navrhni ve zprávě). Tvar v `{}`
musí přesně odpovídat textu `de` dané strany.

## Výstup
`python -I nastroje/over_strany.py knihy/seldeneck-1480 <id …> --prisne` – 0 chyb, žádná „poznámka bez odkazu“.
Zpráva `zdroje/kontrola/revize-<dávka>.md`: co bylo opraveno (přepis / překlad / terminologie / poznámky, s příklady),
co zůstává sporné (DE + CS + důvod), nejistá čtení. Do odpovědi shrnutí do 10 řádků. Pracovní soubory jen ve své
podsložce scratchpadu; stažené snímky po použití mazat (disk C: má málo místa).
