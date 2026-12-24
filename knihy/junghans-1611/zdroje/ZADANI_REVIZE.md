# Zadání revize – Adam Junghans von der Olnitz, KriegsOrdnung zu wasser vnd Landt (Kolín 1611)

Platí `ZADANI_AGENTUM.md` (zdroj, skeny, pravidla) a `kniha.yaml`. Strany jsou `prelozeno`; revize je **nezávislá**: ověřuj sken
a originál, nepředpokládej, že přepis, výklad ani poznámka jsou správné. Zprávy překladatelů (`zdroje/kontrola/preklad-*.md`)
čti až po vlastním porovnání strany, jako seznam míst k rozhodnutí. Glosář byl po překladu doplněn
(`python -I nastroje/glosar_io.py knihy/junghans-1611`): kde překladatel u nyní známého tvaru závorky vynechal, doplň při prvním
výskytu na straně `{tvar}`.

## Sjednocení napříč knihou (závazné)
- Lomítko v `de` má mezery z obou stran. Velké I/J tisk nerozlišuje: *Item, Ich, In, Ist, Im*, ale *Jhr, Jhm, Jhnen, Jhrer*.
- *Regiment*: útvar = pluk (`{…}`); žaloba „von Regiments wegen“ = „jménem pluku“; správa či kázeň = „zřízení“ bez `{}`;
  profousův odznak moci = „regiment“ s poznámkou při prvním výskytu na straně.
- *Reichstag* na s. 62 a 65 = „soudní den“ (chyba tisku za *Rechtstag*), vysvětlí poznámka.
- *Feldtherr* = válečný pán; *Oberster Leytenampt* / „der obersten Leytenampt“ = podplukovník; *Munster Rolla* = přehlídková rolle
  (ne role); *Lücke* = mezera; *Vmbstandt* = kruh přihlížejících; *Kundtschafft* v soudu = svědectví; *Richter* = přísedící (u práva
  dlouhých pík a komorního práva soudce); *verbannen* = zahájit soud; *mit einem Schelm entlauffen* = „utéct jako padouch“.
- *Glied(t)* = řada, *Rey(e)* = zástup, *Rotte* = rota (družina rotmistra); *Reuter* s pistolemi = jezdec, *Sperreuter/Lancier* = kopiník;
  *Spiesser* v oddílu 13 = pikenýr. *Item* = „Dále“ bez dvojtečky. *Führer* = vůdce, *Stockknecht* = pacholek žalářníka.
- Formuláře: „N. von N.“ = „N. z N.“; „N. N.“ zůstává.
- Datování: předmluva autora a tiskaře převzala starší text (kolínská válka 1583–1588 a turecká válka se tu líčí jako současné);
  podle předmluvy tiskaře autor roku 1610 už nežil. Poznámky k tomu mají být shodné a opatrné (predmluva-tiskare-*, -7, -12).
- Nadpisy: úroveň 1 velké oddíly a čísla 10.–23., 2 kapitoly/úřady/řeči, 3 drobné. Nadpis delší než asi 4 řádky tisku lze rozdělit
  na nadpis (první smysluplný celek) a odstavec; ostatní nech.

## Na co se zaměřit
1. **Přepis proti skenu:** přečti celou stranu ze skenu po pruzích a porovnej s `de` slovo od slova; čísla, jména, nadpisy, tabulky,
   první a poslední řádek ze zvětšení. Hledej vynechaný řádek, záměnu ſ/f, n/u, c/e, r/x, nn/m, chybějící přehlásku.
2. **Překlad větu po větě:** zápor, podmět, vztažné věty, časový sled, čísla, vynechávky, falešní přátelé (seznam v `ZADANI_AGENTUM.md`).
   U nesmyslné věty zkus nejdřív jiné dělení slov nebo tiskovou chybu; stejné neobvyklé slovo vyhledej v celé knize (`grep` v `strany/`).
3. **Tabulky a výpočty:** přepočti skriptem; tisk ponech, chybu vysvětli.
4. **Obrázky** (`obrazky/drevorez-NNN*.jpg` už existují): otevři je a porovnej s `popis` (co je vidět, nápisy, počty, směr).
5. **Poznámky:** věcně správné, krátké, neopakují glosář; tvrzení z obecné znalosti bez opory v textu buď zmírni („pravděpodobně“),
   nebo vypusť. Přebytečné poznámky o drobných tiskových chybách slouči.
6. **Čeština:** přirozený slovosled, žádné germanismy, soudní formule a přísahy jako živá řeč.

`overeno_clovekem` neměň. Po kontrole strany `stav: zkontrolovano`, ukládej po straně. Na konci `over_strany.py … --prisne`
a `over_glosar_odkazy.py knihy/junghans-1611` bez chyb ve své dávce. Zpráva `zdroje/kontrola/revize-<dávka>.md`: opravy
(strana, před → po, důvod), rozhodnutá místa, dál sporná místa, návrhy hesel. Glosář, `kniha.yaml` a cizí strany neměň.
