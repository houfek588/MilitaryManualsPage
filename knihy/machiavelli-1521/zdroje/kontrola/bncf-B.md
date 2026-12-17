# Ověření podle exempláře BNCF – úsek B (061 v – 124 v)

Zdroj: exemplář BNCF Firenze téhož vydání (`raw/machiavelli-1521/bncf/strany/<id>.jpg`, asi 460 × 700 px, barevně).
Čteno po zvětšených pruzích (2,3–3×) a výřezech (5–14×). Sporná místa jsem porovnal i s náhledem RAH (`obrazky/sken-NNNN.jpg`).
`over_strany.py knihy/machiavelli-1521 --prisne`: 246 stran, 0 chyb, 1 varování (098 r „fe sonare“, známé, správné).
`over_glosar_odkazy.py`: 0 nefunkčních odkazů. Stav stran (`zkontrolovano`) ani `overeno_*` jsem neměnil, glosář jsem needitoval.

## Ověřeno a opraveno (strana: původně → nově)

### Text (`de`), případně i `cs` a poznámky
| strana | původně | nově | pozn. |
|---|---|---|---|
| 061v | aggiugnere | beze změny | potvrzeno |
| 063r | Scipine (pozn.: „nebo titula Scipiõe“) | Scipine | titula v tisku není, poznámka zkrácena |
| 064r | Fecie | beze změny | potvrzeno |
| 064r | auezzare | **aduezzare** | obě kopie zřetelně |
| 064r | souuenire | **sobuenire** | obě kopie zřetelně (latinizující tvar) |
| 067v | dolní polovina | přepis zkontrolován celý; opraveno „esercito Annibale“ → „esercito**.** Annibale“ (tečka v tisku), „Andò“ → „Ando“, „necessita“ → „necessità“ | ostatní souhlasí |
| 070r | à casa alcuna loro | à casa**,** alcuna loro | čárka v tisku |
| 070v | gl'inganni; [fugegili?] | **glinganni**; **fuggili** (tisk „di fug-\|gili“; „/“ je dělítko) | pozn. 2 upravena; Errata „xxxiij“ potvrzeno, místo je ř. 43 (13. řádek rubu) |
| 071v | auueniua, assattaco | beze změny | potvrzeno; z pozn. odstraněno „podle náhledu“ |
| 072r | ciascnno, aramti, discostrare | beze změny | potvrzeno; z poznámek odstraněno „podle náhledu“ |
| 076v | all'atro, giente, le altri uoci | beze změny | potvrzeno; poznámky bez „podle náhledu“ |
| 079r | aggirarsi | beze změny | potvrzeno |
| 080r | uuole | beze změny | potvrzeno („se ti uuole“); poznámka upravena |
| 081r | camminino, allaggiamento | beze změny | potvrzeno |
| 092v | t'impedisca | **t'mipedisca** | přesmyk v tisku (obě kopie); nová pozn. 2 (Errata „non ti impedisca“ s chybným ř. xli místo li; i „curare da medici“ ř. 43) |
| 092v | proueggano | **prouueggano** | |
| 092v | uittorioso | ponecháno podle RAH | **rozdíl exemplářů?** BNCF čte „uittoriose“, RAH spíš „uittorioso“ → nová pozn. 1 |
| 095v | faccelline | beze změny | potvrzeno (cc) |
| 095v | sospetti i suoi | sospetti **in** suoi | |
| 099v | uostra | beze změny | tvar shodný s „u“ v „uegnamo“ |
| 101v | fece; fecero | **fecie**; **feciero** | |
| 107r | à noi (cs „nám“) | **à uoi** (cs „vám“) | první písmeno má otevřený horní konec jako „u“, ne oblouk „n“. Poznámka přepsána: Fabrizio mluví k Florenťanům (Arno 1504) |
| 107r | diuentò | diuento | bez akcentu (uotò hned vedle akcent má) |
| 108r | [leggere?] | **leggiere** (= leggere) | poznámka upravena |
| 113r | Tullio Hostilio | beze změny | čte se „Tullio“ (antikva) |
| 113v | come e manca | come **è** manca | akcent zřetelný |
| 114v | e uoleuano | **è** uoleuano | akcent zřetelný |
| 114v | quegli huomini | quegli **huomeni** | |
| 115r | [potro?] | **poteo** (= poté) | 4. písmeno je slabě otištěné „e“; tvar „poteo“ má tisk i na 65 v („il Turco poteo“); pozn. 2 upravena |
| 115v | Capidieci; Huomini d'arme | **Capidieri**; **Huomeni d'arme** | obojí stejně i na RAH; nové pozn. 3 a 7 |

Nevalidní YAML na 107r, který hlásil koordinátor, způsobila moje úprava poznámky (dvojtečka v nezalomeném textu). Je opravený a všechny strany knihy se znovu načtou bez chyby.

### 115v – tabulka značek
Značky podle BNCF: **O** (velký kroužek, dříve „o“), ó, **X** (dříve „x“), r, t, C, ƨ (tvar otazníku bez tečky, v obrazcích otočený jako 9), Φ, ω, s, **Z** (dříve „z“), ‘φ’, Y, θ (plný ovál se špičkou). Opraveno v `de` i `cs`. Pozn. 2 přepsána
(zrušeno „čtou se jen přibližně“, doplněny otočené podoby v obrazcích). Poznámky přečíslovány podle pořadí odkazů.

### Obrazce 116v – 123r
Popisy souhlasí s BNCF (rozmístění bloků, nápisy FRONTE, CARRIAGGI ET / DISARMATI, mandrie, di mezo, munitioni darmare,
uia di piazza, piazza, artefici priuati et publici, uia, munitioni di uiueri, uia trauersa, uia … capitana). Ze všech
poznámek jsem odstranil větu „Podoba značek v náhledu skenu je jen přibližná“. Doplnil jsem tyto údaje:
- 119v/120r: skupina „ʃ92“ = hudba (ʃ), konetábl (otočená značka jako 9) a prapor (2 = otočené z). Doplnil jsem také
  skupinu vrchního vojevůdce u vnitřního okraje mezi bataillony: ʃ a ω naležato (jako 8) na 119 v, ω a prapor 2 na 120 r,
  nad nimi i pod nimi Y (lehká jízda). Na 120 r tím nahrazuji dřívější „drobný znak, patrně část skupiny…“.

### Errata 123v – 124r (přepsáno znovu podle BNCF a RAH)
BNCF má levý okraj stránky skrytý ve vazbě. Na 124 r je pravý okraj papíru navíc utržený. Začátky „Car.“ proto beru z RAH,
konce řádků z BNCF.

**123 v**, změny:
- ch'ella fi[a?] → **ch'ella fia**
- alle mu[ra?] → **alle mura**
- allegast[e?] → **allegasti.**
- ch'eg[li?] habbiano → **ch'egli habbiano**
- introdurrebbesi → **introdurrebesi** (jedno b)
- list 15: ò ella sia (2×) → **ò ella fia** (souhlasí s 15 r „ò la fia“)
- list 16: ch'e[l]la … ella fu[nečitelné] → **ch'ella … ella fu.** („ch'el“ + „(la“ na dalším řádku)
- list 20: mentre ch'ella … oltre a questo → **mentre chella … oltre aquesto**
- list 22: potrebbon[o?] [nečitelné] → **potrebbono** (položka tu končí)
- person[a] → **persona**
- Il che → **Ilche**
- list 46: uer. xivij → **uer. xlvij** (zřetelné „l“; poznámka zkrácena)

Potvrzeno beze změny:
- list 39: „uer. vi. i cõpagnia“ – vlnovka je nad „o“, ne nad „i“, takže zůstává „i compagnia“;
- „Car. xl,“ (s čárkou);
- „Car. xli.“;
- „Cab. xxix.“ (podle RAH, v BNCF je místo ve vazbě);
- „148“.

**124 r**, změny:
- list 54 perch'elle → **perch'lle** (v tisku zkratkou „ꝑch'lle“, v položce errat vypadlo „e“). Toto hlášení koordinátora se
  potvrdilo, přidal jsem pozn. 3.
- list 59: il luogo → **illuogo**
- list 92 „xli. non ti impedisca“ – „xli“ je zřetelné; nová pozn. 4: chyba errat za „li“ (51 = 92 v, ř. 21, kde je tisková chyba
  „t'mipedisca“).
- Pozn. 1 upravena (okraje v obou exemplářích), poznámky přečíslovány 1–6.

Potvrzeno beze změny:
- lxxxiij (list 83; druhé „i“ je slabé);
- lxvij (list 51; zůstává pozn. 2 – patrně xlvij);
- lxv ř. lv „ch'egli“ (konec „era“ je v BNCF utržen);
- „disidererei“;
- tiráž „**Philippo**“ (zřetelně „o“), „adi.“.

### Poznámky na stranách mimo rozsah (upravena jen citace Errat, text nedotčen)
- 010v: „ch'ella fi[a]“ (konec mizí ve hřbetu) → „ch'ella fia“
- 014v: „introdurrebbesi“ → „introdurrebesi“
- 015r: „ò ella sia“ → „ò ella fia“
- 020v: „mentre ch'ella“, „oltre a questo“ → „mentre chella“, „oltre aquesto“
- 039r: „in compagnia“ → „i cõpagnia“
- 054r: „perch'elle“ → položka „ꝑch'lle“ (vypadlé e; míněno perch'elle)
- 059r: „il luogo“ → „illuogo“ (= il luogo)

## Zůstává nejisté i na BNCF
- **124r**: konce položek listů 49 („l'u[na?]“), 52 („ammazza…“, číslo řádku slabé) a 56 („ch'ell…“) jsou utržené, proto
  zůstávají v `[…]`.
- **123v**, list 37: číslo „xxxvij“ je v BNCF ve vazbě a v RAH se čte „xxxvij“. Obsahem položka patří k listu 38, poznámku
  jsem ponechal.
- **124r, lxv ř. lv „ch'egli era“**: přiřazení zůstává nevyřešené. Na 65 v kolem ř. 25 nic takového není a 65 r má
  „mentre ch'egli era“ zhruba na ř. 19 bez chyby.
- **092v „uittorioso/uittoriose“**: čtení se v obou kopiích liší, ale v RAH je jen na hranici čitelnosti. Možná jde o opravu
  za tisku (stop-press), možná jen o slabý otisk.
- **103v „anchora laro“**: tisk má snad „laro“ (= loro). Ponecháno „loro“, ověřit.
- **113r „è, possibile o, no“, „due o, tre“**: čárky v tisku skutečně jsou. Akcenty tam jsou nezřetelné, ponecháno.
- **123v**, list 32 „ch'egli imparino“: v obou kopiích snad „ch'egli'imparino“ (apostrof navíc), ponecháno.

## Pro koordinátora / úsek A
- **012v (mimo můj rozsah, nic jsem neměnil):** tisk na 12 v, ř. 25 má podle BNCF „**allegaste** me“ a Errata opravují na
  „**allegasti**“. Na straně je to obráceně: `de` má „allegasti“, poznámka „Tisk má allegasti; Errata opravují na allegaste“.
  Navrhuji v `de` „allegaste“ a poznámku „opraveno v Errata (123 v): ‚allegasti‘ (= uvedl jste)“.
- 064r a 092v ukazují, že dřívější přepis podle RAH místy přebíral znění moderního vydání. Celoplošnou kolaci jsem
  nedělal, opravy výše vyplynuly z ověřování sporných míst a z jejich okolí.

## Rozdíly exemplářů
- V BNCF je na začátcích knih (např. 61 v) a na 115 v **přeškrtnuto jméno Niccolò Machiavelli** – dobová cenzura vlastníka
  exempláře. Do edice to nepatří.
- Exemplář BNCF má složku i (listy 65–72) svázanou dvakrát (viz README).
- Rozdíl v tisku je možný jen na 92 v („uittoriose“ × „uittorioso“, poznámka na straně). Jinde se ve všech ověřovaných
  místech čtení RAH a BNCF shodují, včetně tiskových chyb (Capidieri, Huomeni, t'mipedisca, sobuenire).

## Návrhy do glosáře
Žádné nové. Tvar „Capidieri“ (115 v) je tisková chyba a odkaz zůstává {Capidieci}.
