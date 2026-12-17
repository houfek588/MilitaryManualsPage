# Kontrola podle exempláře BNCF – dávka K03 (022 v – 032 v)

Zdroj: `obrazky/bncf-0053.jpg` … `bncf-0073.jpg`. Každou stranu jsem četl po pěti vodorovných pruzích zvětšených 2,6–3,2×. Sporná slova jsem si zvětšil ve výřezech 5–14×. Kde se čtení BNCF lišilo od `de`, porovnal jsem ho s náhledem RAH (`raw/machiavelli-1521/rah/sken-NNNN.jpg`).
`over_strany.py … --prisne` pro 21 stran dává 0 chyb a 0 varování. `over_glosar_odkazy.py` hlásí 0 nefunkčních odkazů.
`stav` ani pole `overeno_*` jsem neměnil.

## 1. Opravy `de`
Řádky čísluji na stránce od 1. U rubu odpovídá ř. n řádku 30 + n v číslování Errat.

| strana | řádek | původně | nově | druh |
|---|---|---|---|---|
| 022v | 10 | sieno sue, & à non | sieno sue. & à non | chyba přepisu (tečka) |
| 022v | 25 | io uel dirò | io uel diro | chyba přepisu (akcent v tisku není, „ò“ a „à“ na témž řádku akcent mají) |
| 022v | 25 | io ui harò detto | io ui haro detto | chyba přepisu (totéž) |
| 024r | 19 | una battaglia di Suizzeri | una battagiia di Suizzeri | tisková chyba (v BNCF i RAH dvě krátká písmena s tečkou, bez dříku „l“). Errata ji neopravují, doplněna pozn. 3 |
| 026r | 2 | il modo delloro armare | il modo del'loro armare | chyba přepisu (apostrof v BNCF i RAH) |
| 026r | 12 | ordinati & obstinati | ordineti & obstinati | tisková chyba (BNCF i RAH; o 15 řádků níž je správně „ordinati“). Nová pozn. 2 |
| 026r | 24 | le sue genti d'arme | le sue genti d'armi | chyba přepisu. V `cs` je odkaz upraven na {genti d'armi} a funguje |
| 026v | 1 | Io ue l'ho | Io uel'ho | chyba přepisu (umístění apostrofu) |
| 026v | 2 | io ue lo replichero | io uelo replichero | spojení slov podle tisku |
| 027r | 18 | apersono le fanterie | apersero le fanterie | chyba přepisu |
| 027r | 20 | gli potterono aggiugnere | gli poterono aggiugnere | chyba přepisu |
| 027v | 20 | con piu difficulta | con piu difficultà | chyba přepisu (akcent) |
| 028r | 13 | l'Italia ne tempi nostri | l'italia na tempi nostri | „l'italia“ s malým i je v obou exemplářích. „na“ je zřetelné v BNCF, v RAH spíš „ne“, náhled je ale rozmazaný. Nová pozn. 3, viz oddíl 4 |
| 028v | 4 | FABRITIO. O io ui ho detto | FABRITIO. O'io ui ho detto | chyba přepisu. Za „O“ je v tisku apostrof/akcent a slova jsou spojená |
| 028v | 23 | gli habitatori radi: Dimodo | gli habitatori radi. Dimodo | chyba přepisu (tečka) |
| 029r | 1 | però uoglio | pero uoglio | chyba přepisu (akcent v tisku není) |
| 029r | 21–22 | queste disparità d'animo | queste disparitadi d'animo | chyba přepisu (tisk „dispa-\|ritadi“). Smysl se nemění |
| 029v | 5 | si uoltera à destra | si uolterà à destra | chyba přepisu (akcent) |
| 030r | 30 | portare l'armi | portare larmi | chyba přepisu (bez apostrofu v BNCF i RAH) |
| 031r | 1 | che io ue lo insegni | che io uelo insegni | spojení slov podle tisku (jako 26 v) |
| 031v | 14 | che militassono à cauallo | che melitassono à cauallo | tisková chyba (BNCF i RAH). Nová pozn. 3 |
| 031v | 29 | da una generatione | da una generatiomi | tisková chyba (BNCF zřetelně „-tiomi“, RAH nejasné). Pozn. 3 |
| 032r | 11 | ha ciascuno il luogo | ha ciascuno illuogo | spojení slov podle tisku (stejně jako jinde v edici, 005 r, 040 v …) |
| 032v | 19 | soli dell'antica militia | soli dellantica militia | chyba přepisu (bez apostrofu) |

### 1a. Spojení slov podle tisku (podle upřesnění koordinátora)
Řídil jsem se pravidlem z kniha.yaml „apostrofy a spojení slov podle tisku“ a všech 21 stran jsem znovu prošel po pruzích zvětšených 3×. Spojil jsem slova tam, kde v BNCF **zřetelně chybí mezera**, a to u těchto druhů spojení:
- klitika a zájmena se slovesem: sene, uelo, uidiro, sidisse, gliamazzo, egliera, enonsipotrebbe …;
- vztažná zájmena: iquali, delquale; ilche;
- gli + samohláska: gliantichi, glialtri, gliordini;
- di + zájmeno nebo příslovce: diquegli, diloro, disopra.

Kde je mezera úzká, ale vidět ji je, slova zůstala rozdělená. Týká se to hlavně „i quali“, „il quale“, „le quali“, „di sopra si è detto“ a „di quegli dello scudo“. Spojení člen + podstatné jméno (ifanti, iRomani), předložka + podstatné jméno (confanti) a podstatné jméno + příslovce (Tedeschisolo) jsem nezaváděl. V tisku jsou časté, ale edice je jinde nepoužívá a ani ostatní dávky je nezavádějí.

| strana | rozdělené → spojené (`de`) |
|---|---|
| 022v | à gli antichi → à gliantichi; à gli altri → à glialtri; come gli armeresti → gliarmeresti; di quegli → diquegli |
| 023r | di quelle → diquelle; di loro → diloro; di sopra → disopra; di sotto → disotto |
| 023v | in asta → inasta; il che ne gli ordini → ilche ne gliordini; di lunghezza → dilunghezza; ui sia → uisia; ui sono → uisono; se ne ualessono → seneualessono; Tito Liuio → Titoliuio; in quelle → inquelle |
| 024r | e poteuano → epoteuano; I quali → Iquali |
| 024v | se ne uide → sene uide; i meglio → imeglio; Tito Liuio → Titoliuio; ha il ferro → hail ferro; I quali → Iquali; i quali → iquali |
| 025v | potendogli sostenere → potendoglisostenere; ui sara → uisara |
| 026r | egli era → egliera; gli amazzo. I quali → gliamazzo. Iquali |
| 026v | si disse → sidisse; I quali → Iquali (dříve už uel'ho, uelo) |
| 027r | mi penso → mipenso; ui ricordassi → uiricordassi |
| 027v | ui diro → uidiro; ui mostrero → uimostrero; se ne tenesse → sene tenesse; come di sopra → disopra; del quale → delquale |
| 028r | E mi occorrono → Emi occorrono |
| 028v | si diuisono → sidiuisono; O' io → O'io; I quali → Iquali |
| 029r | ui dico → uidico; lo spingono → lospingono; lo ritiene → loritiene; lo uolesse → louolesse; lo facciano → lofacciano |
| 029v | ui uoglia → uiuoglia; ui dieno → uidieno; che il cauallo → cheil cauallo |
| 030r | si conduchino → siconduchino; se ne lasciaua → sene lasciaua |
| 030v | ò e non si potrebbe → ò enonsipotrebbe; lo uolesse → louolesse; di loro → diloro; ui ricordo → uiricordo |
| 031r | gli antichi → gliantichi; egli erano → eglierano; di quegli → diquegli (dříve už uelo) |
| 031v | ti si tolgono → tisi tolgono; il che è → ilche è; gli antichi → gliantichi; egli usano → egliusano |
| 032r | gli esercitauano → gliesercitauano; si dissono → sidissono; gli uogliamo → gliuogliamo; gli potere → glipotere; si uogliono → siuogliono (dříve už illuogo) |
| 032v | i quali soli → iquali soli |
| 025r | beze změny (spojení v tisku nejsou zřetelná) |

Na `cs` ani na poznámky tyto změny nemají vliv.

Strany bez věcné opravy `de` (opravy písmen, akcentů nebo interpunkce): 023r, 023v, 024v, 025r, 025v, 030v.
Hranice stran (první a poslední slovo, slova rozdělená přes stranu: dar-|do, met-|teuano, caua-|gli, po-|tuti, alabar-|de) i hranice replik souhlasí. Na 24 v dole je samostatné „pouertà.“ a na 32 v dole „quali“. Obojí jsou kustody na konci složek c a d, ne text, takže `de` je v pořádku.

## 2. Opravy `cs`
- **025v**: „Rozdíl mezi nimi tedy bude ten, že…“ → „Výhoda jedné před druhou tedy bude v tom, že…“ Původní znění vypouštělo slovo „uantaggio“ („ui sara questo uantaggio dall'una all'altra“).
- **026r**: odkaz {genti d'arme} → {genti d'armi} podle tisku.
- **031r**: doplněn termín „ručnici {scoppitto}“ (heslo ručnice) při prvním výskytu.
- U ostatních oprav `de` se smysl nemění (pravopis, interpunkce, tiskové chyby), `cs` proto zůstává. Při čtení `cs` proti `de` jsem na všech 21 stranách nenašel vynechávku, posun smyslu ani chybné číslo či mluvčího.

## 3. Poznámky
- **024r pozn. 3**: doplněna věta o tiskové chybě „battagiia“ (ř. 19).
- **026r pozn. 2 (nová)**: „ordineti“ (ř. 12), tisková chyba, stejná i v RAH, Errata ji neopravují.
- **028r pozn. 3 (nová)**: „l'italia na tempi nostri“ (ř. 13), „na“ místo „ne“. V RAH se čte spíš „ne“, buď jde o opravu za tisku, nebo jen o slabý otisk.
- **031v pozn. 3 (nová)**: „melitassono“ (ř. 14 rubu) a „generatiomi“ (ř. 29), tiskové chyby, Errata je neopravují.
- Poznámky s odkazem na „náhled“ nebo „sken N“ na stranách dávky nejsou, nic jsem nevypouštěl. Čísla řádků v poznámkách k Erratům (22 v ř. 48; 24 r ř. 6, 10, 23; 24 v ř. 56; 28 r ř. 10; 32 v ř. 31, 47, 58) jsem ověřil na BNCF a sedí.

## 4. Zůstává nejisté
- **028r ř. 13 „na“ × „ne“**: BNCF má zřetelné „a“, náhled RAH ukazuje spíš „e“. Edice se řídí BNCF a poznámka uvádí obě čtení. Jde o možný rozdíl exemplářů, případně jen o slabý otisk.
- **031v ř. 29 „generatiomi“**: na BNCF jsou konce slova zřetelné („-mi“), na RAH nejednoznačné („-ni“ / „-mi“).
- **024r „battagiia“**: nelze úplně vyloučit, že jde o poškozenou literu „l“ bez dříku. Čtení „ii“ je ale stejné v obou exemplářích.
- **Akcenty na „à“ a „ò“** jsou na BNCF většinou dobře vidět. Na 023r (nadpis „à Lorenzo“) a na 029v (ř. 5 „à destra“) je akcent slabý, `de` jsem ponechal s akcentem.

## 5. Návrhy
- **Spojování slov**: podle upřesnění koordinátora jsem slova spojil podle tisku (oddíl 1a). Navrhuji zapsat do `poznamky_k_prekladu` pro celou knihu jednotnou hranici. Buď spojovat jen klitika, vztažná zájmena a gli/di + zájmeno, jak to dělá tato dávka, nebo spojovat všechna spojení, tedy i „ifanti“, „iRomani“, „confanti“. Jinak budou dávky postupovat různě. Ostatní části textu edice zatím zůstávají převážně rozdělené („gli altri“ asi 70×, „il che“ 42×).
- **Glosář**: nic nového. Odkaz {genti d'armi} funguje (heslo „jízda“, tvar „gente darmi“ se normalizuje). Do tvarů hesla lze pro přehlednost doplnit „genti d'armi“.
- **SPORNA_MISTA.md**: do oddílu „Zůstává nejisté i na BNCF“ doplnit 028 r „na/ne tempi“ jako možný druhý rozdíl exemplářů vedle 092 v „uittorioso/uittoriose“.
