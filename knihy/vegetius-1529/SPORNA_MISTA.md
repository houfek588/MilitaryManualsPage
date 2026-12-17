# Vegetius 1529 – sporná místa a otevřené otázky

Souhrn věcí k rozhodnutí člověkem po překladu (dávky A–H) a revizi (dávky A–F). Podrobnosti jsou ve zprávách
`zdroje/kontrola/preklad-*.md` a `zdroje/kontrola/revize-*.md`.

## 1. Nepřeložená část přídavku (095r–100v)

Listy [95] r – [100] v (skeny 189–200) obsahují návody na výrobu střelného prachu, zápalných směsí a ohňostrojů
(„Fewerwerck“). Automatický překlad těchto stran byl zastaven bezpečnostními omezeními modelu, resp. agent je odmítl
zpracovat. Strany zůstávají ve stavu `chybi_original` bez přepisu i překladu. **Rozhodnutí, zda a jak je doplnit, je na
editorovi.** Strany 096r–097v, které jeden agent částečně rozpracoval, byly vráceny do prázdné kostry.

## 2. Ediční otázky

- **Český název.** Pracovně „Čtyři knihy o vojenství“ (podle „Vier bücher der Ritterschafft“). Alternativa „O vojenství“
  (podle nápisu na dřevořezu „VEGETIVS DE RE MILITARI“).
- **Překladatel a předloha.** Neověřeno, zda je augsburské vydání 1529 přetiskem erfurtského vydání 1511 a kdo text
  přeložil (v literatuře se uvádí Ludwig Hohenwang pro starší překlad z 1475). V `kniha.yaml` není uvedeno.
- **Otočené dřevořezy.** 22 dřevořezů je vytištěno napříč stranou (skeny 20, 23, 24, 27, 28, 32, 33, 34, 36, 39, 40, 46,
  47, 48, 62, 70, 72, 75, 81, 84, 110, 113, revizoři doplnili i 133 a další). Výřezy ponechávají orientaci tisku, protože
  správnou orientaci nelze vždy spolehlivě určit.
- **Přídavky ilustrátora.** Řada dřevořezů (potápěči, čerpadla, plovací pomůcky, mlýny) nemá ve Vegetiově textu oporu;
  pocházejí z obrazové tradice válečných knih (Kyeser, Feuerwerkbuch). Přiřazení ke kapitolám je v popisech uvedeno jako
  „srov.“ / „snad“.
- **Nadpis přídavku (090r).** Iniciála je texturové H: „Hye nachuolget…“ (dříve čteno „Dye“). Opraveno v `de`
  i v `kniha.yaml`.

## 3. Terminologie – pravidla k potvrzení

- **Zeug = vojsko** (exercitus). Revizoři na několika místech odchýlili: 090r „mit jrem zeug“ → „se svou výzbrojí“;
  069v „mit grossem zeug“ (spíš „výprava, příprava“); 070r „der zeuck vnd gerüste“ → „výzbroj a stroj“. Potvrdit.
- **Bolwerck.** V knize IV (kap. 22, 29, 44) a na titulu znamená spíš vrhací stroj (tormentum), ne baštu. Dnes bez `{}`
  nebo s poznámkou; 048v má odkaz na baštu u valu ležení. Zvážit knižní heslo „vrhací stroj“.
- **Gerüst / Machinament** (machina) – „stroj“, zatím bez odkazu; heslo `stroj` v základu je Della Valleho model.
- **kürissen** = kyrys i kyrysníci (045v); tvar vede na kyrys, na 045v bez odkazu.
- **graffen** (comites) – „hrabata“ s poznámkou, alternativa „komité“ (048v, 049r).
- **Hauptmann** = dux → „velitel“; „hejtman“ jen u setnin.
- **lantzen** v knize I = pilum / hasta; tvar vede na „kopí“.

## 4. Sporná místa v textu (výběr)

Dávka A (titul–009v):
- 007r „mit/nit schweer“ – nerozhodnutelné ve skenu, ponecháno „mit“ s poznámkou.
- 003v „hoflich“, 004v „prafösener“, 004v „gegen Rittern“ (alares?), 005r „zeygklich“ – nejasná slova.
- 008v „ein grab wie ein grab neün schůch breyt“ – porušené místo, doslova s poznámkou.

Dávka B (010r–030v):
- 025r seznam kapitol IX–XI: tisk „volcks“, přeloženo „fojta“ (tisková chyba za „vogts“).
- 025v „mit vormals“, 028v a 030v „mit alleine“: tiskové chyby „mit“ za „nit“ – v `de` podle tisku, s poznámkou.
- 026r „lieplichem“ (lat. corporali); 027v „reychsinnigkeit“; 029r zkomolená věta „gelerte riter / haben die von den
  Tiron gelobt“; 030r „vnstendikeit“; nejistá čtení „beschwertige“ (025v), „Flauiales“ (026v).
- „bolwerck“ v knize II = val (vallum), „Rittermayster“ = velitelé vojska, „fürsten“ (dux) = vojevůdce.

Dávka C (031r–050v):
- 046v chybějící zápor (si imparatos) – přeloženo podle smyslu jako tisková chyba.
- 049v „graber mit dreck werffen“; 050v „principes vnd fürsten“ → „principes a knížata“; „prafewßnen“ nejasné.
- 047r „Rottflamen“ – červené plaménky (snad), 047v „in vier verweser“ – čtení nejisté.

Dávka D (051r–067v):
- 051r „merlich“; 051v němčina obrací smysl latiny (imperitorum → imperatorum); „gleubigen fürer“ = kopiníci?
- 053r zmatené souvětí na konci kap. XXII; 053v „Ramelthier“ (R/K?); 054r „auff gelücke ein mittel“.

Dávka E (068r–077v):
- 069v „mit mer blůt vergiessen der belegtenn“ – ověřit proti latině IV,12.
- 070v „schnecken“ přeloženo „želva“; 072v „brennet on mittel“ – „hned“ / „bez přestání“.
- Nejistá čtení: 068r „belegtenn“, „zůerkennen“; 069v „süsse“; 070r „blassen/vlassen“; 071r „geschossen/gestossen“.

Dávka F (078r–094v):
- 090v otázka 3: „den dritteil hyntz an den vierdten geteilten“ a tvrzení, že menší nálož dostřelí dál – doslova.
- 092v porušený výčet „Alant / herdt / weyß“; 093r vypadlé číslo u ceny ledku; 094r „nultter“ – význam neznámý.

## 5. Návrhy do glosáře (nezapracované)

Drobné chybějící tvary byly doplněny do knižní vrstvy. Nová hesla zatím nebyla založena:
- vojsko/hodnosti: vojevůdce (Fürst = dux), náměstek (verweser), mistr zbraní, obchůzkář, komes, turma, velites,
  lehkooděnci, ferentariové, porta praetoria, impedimenta, pomocné sbory;
- rozlišovací znak (stimata); signály: trubka, válečný roh (hörhorn), pozoun (posaune), plaménky (Rottflamen);
- taktika: nůžky (forfex), pila (serra), globus;
- stroje a lodě: karoballista, onager, kormidelník, lodní pán, šlachy (nervi), vrhací stroj (Bolwerck);
- přídavek: alant, taras, pára (dunst), ucpávací železo (schopeysen), hrudkový prach, rtuť, klín k zaklínování
  (`klin-delo`, protože `klin` je u Vegetia šik);
- reálie: slon.
