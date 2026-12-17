# Kontrola podle exempláře BNCF – dávka K10 (094 r – 104 r)

Strany: 094r 094v 095r 095v 096r 096v 097r 097v 098r 098v 099r 099v 100r 100v 101r 101v 102r 102v 103r 103v 104r
(21 stran, snímky BNCF 212–232). Každou stranu jsem četl ve 4 vodorovných pruzích zvětšených 2,7krát a sporná slova ve výřezech
zvětšených 6–14krát. U sporných míst jsem porovnával i náhledy RAH (sken 2N + 7 / 2N + 8). Pole `stav` a `overeno_*` jsem neměnil.
`over_strany.py --prisne` hlásí pro těchto 21 stran 0 chyb a 1 varování (098r, viz níže). Ostatní stránky (vlastní text i poznámky)
jsem neupravoval.

## 1. Opravy `de`
| strana | řádek (přibl.) | původně | nově | druh |
|---|---|---|---|---|
| 094r | 6 | molti di loro, è necessario | molti di loro **ti**, è necessario | chyba přepisu (vypadlé slovo, je v obou exemplářích i ve Wikisource „ti è necessario“; čárka tisku stojí až za „ti“) |
| 094r | 13 | esseguito | **essequito** | chyba přepisu (q se škrtnutou dolní dotahou = qui) |
| 095r | 18 | È stata | **E' stata** | chyba přepisu (tisk má E + apostrof) |
| 096r | 20 | doue e non | doue **è** non | chyba přepisu (akcent) |
| 097r | 23 | È stato | **E' stato** | chyba přepisu |
| 097v | 1 | disordinatisi, & | disordinatisi**;** & | interpunkce |
| 098r | 9 | À che | **A' che** | chyba přepisu |
| 098v | 2 | serrò … riceuè | **serro** … **ricieuè** | chyba přepisu (serro bez akcentu, ricieuè s i) |
| 099v | 8 | l'offende | **loffende** | chyba přepisu (bez apostrofu) |
| 099v | 19 | la uirtu in alcuna | la uirtu**,** in alcuna | interpunkce |
| 100r | 15 | uolute | **uolture** | chyba přepisu (BNCF i RAH zřetelně „uolture“, shodně s moderním vydáním) |
| 100r | 22 | essercito | **esercito** | chyba přepisu |
| 100r | 26 | all'altro | **allaltro** | chyba přepisu (bez apostrofu, „all'uno“ apostrof má) |
| 100v | 1 | & con fossi | & **co** fossi | chyba přepisu (bez vlnovky) |
| 101r | 24 | rocche, & questo | rocche**;** & questo | interpunkce |
| 101v | 10, 13 | artiglierie, in modo; colli, che | artiglierie**;** in modo; colli**;** che | interpunkce |
| 101v | 23 | l'essercito | **l'esercito** | chyba přepisu |
| 102r | 11 | uno essercito | uno **esercito** | chyba přepisu (v `cs` odkaz {essercito} → {esercito}) |
| 102v | 9, 13, 24 | artiglierie, che; È adunque; amici, perche | artiglierie**;** che; **E'** adunque; amici**;** perche | interpunkce / apostrof |
| 103r | 11, 13 | faceuano (2. výskyt); lascierò | **facieuano**; **lasciero** | chyba přepisu |
| 103v | 4, 18 | così (2×) | **cosi** | chyba přepisu (bez akcentu) |
| 103v | 16 | fiaccarsi. Perche | fiaccarsi**;** Perche | interpunkce |
| 103v | 18 | anchora loro | anchora **laro** | tisková chyba (v BNCF při zvětšení 10krát jasně „a“, stejné jako v sousedním „chora“), nová pozn. 3. Dosud bylo vedeno jako nejisté (SPORNA_MISTA, bncf-B) |
| 104r | 2 | Vsono anchora | Vsono **Anchora** | chyba přepisu (verzálka A v tisku) |
| 104r | 21 | dal nimico | **d'al** nimico | chyba přepisu (stejně jako „d'al uerno“ na 99 v) |

| 097v | 22 | col fuoco, & il di | col fuoco**;** & il di | interpunkce |

**Spojení slov podle tisku** (podle upřesnění koordinátora). Opraveno tam, kde tisk sází slova dohromady:

| strana | původně | nově |
|---|---|---|
| 094v | non se ne accorgesse; gli ordini interi | non **sene** accorgesse; **gliordini** interi |
| 096v | essi se ne sieno; del Capitano, la quale solamente | essi **sene** sieno; del Capitano, **laquale** solamente |
| 098r | seco, se ne andauano | seco, **sene** andauano |
| 099v | le forze, gli ordini, le discipline | le forze, **gliordini**, le discipline |
| 100v | à quello, la quale cosa | à quello, **laquale** cosa |

Postup: na všech 21 stranách jsem vyhledal výskyty „se ne, se la, il loro, il luogo, il quale, la quale, del luogo, gli ordini“
a každý jsem ověřil ve výřezu BNCF. Ostatní výskyty mají v tisku mezeru nebo jsou rozdělené na konci řádku (095r „il|qle“,
096v „la|quale“), takže zůstávají oddělené. Tvar „illuogo“ (099v) už v `de` byl. Hraniční případ je 103r „quest'altri se ne“: mezera
je úzká, ale viditelná, proto zůstává oddělené.

Rozdíly exemplářů jsem nenašel. Všude, kde jsem porovnával s RAH (094r loro ti, 095r cosa utile, 096r minacciato, 100r uolture,
103v uostri), mají oba exempláře stejnou sazbu.

## 2. Opravy `cs`
- **094r**: „je nutné buď je oklamat“ → „je **ti** nutné buď je oklamat“ (doplněné „ti“).
- **100r**: „hradby lomené, plné zákrutů a ústupků“ → „plné **zalomení** a ústupků“ (uolture = zalomení).
- **102r**: odkaz `{essercito}` → `{esercito}` podle opraveného tvaru tisku.
- Ostatní opravy `de` (akcenty, apostrofy, interpunkce, pravopis) smysl nemění. Celé `cs` jsem znovu porovnal s `de`.
  Vynechávky, posuny smyslu ani chyby v číslech (100v: 3 lokte, 200, 30 a 12 loket, 103r: 1494) jsem nenašel.

## 3. Poznámky
- **100r pozn. 3** přepsána: „Mura ritorte & piene di uolture & di ricetti“, vypuštěno „moderní vydání čte volture“. Tisk čte totéž.
- **103v pozn. 3** nová: „anchora laro“ je tisková chyba za „loro“ a Errata ji neopravují.
- Poznámky odkazující na „náhled“ nebo staré číslo skenu RAH na těchto stranách nebyly. Pozn. 2 na 099v („na skenu prosvítá text
  z druhé strany listu“) platí i pro BNCF, ponechal jsem ji.

## 4. Zůstává nejisté
- **098r ř. 12 „fe sonare“** (varování validátoru): na BNCF je při zvětšení 12krát jasně „fe“ (ligatura f + e) = „fe'“ (fece). Čtení je
  správné, varování validátoru je planý poplach.
- **103v ř. 23 „uengono allhora“**: v BNCF je vidět „uegono“ bez vlnovky nad e. Vlnovka mohla jen slabě vytisknout. Text jsem ponechal.
- **103v ř. 9 „che i uostri“**: na BNCF lze číst „nostri“ i „uostri“, RAH má zřetelně „uostri“ a smysl to potvrzuje. Ponecháno.
- **102r ř. 14 „gagliar-|de, & i fossi“**: interpunkce může být „;“, na snímku je nezřetelná. Ponechána čárka.
- **099v ř. 4 „rotti, in s'ul“**: šedá skvrna po „rotti“ by mohla být čárka. Nepřidáno.
- **094v ř. 13 „camicia sua lo“**: v BNCF je přes slovo „sua“ otisk cizího textu („qui“?). Čtení „sua“ ponecháno (RAH, smysl).
- **095r ř. 1**: „man-|dò“ – akcent na „dò“ v BNCF ani RAH nevidím, ponecháno „mando“.
- **103r ř. 8**: tisk má „Inanzi che“ s možnou vlnovkou nad i (= innanzi). Ponecháno „innanzi“.

## 5. Návrhy
- **SPORNA_MISTA.md**: v oddílu „Zůstává nejisté i na BNCF“ škrtnout „103v loro × laro“ a přesunout do tiskových chyb („103v anchora laro – tisková
  chyba, poznámka“). Doplnit, že 094r „loro ti, è necessario“ bylo v přepisu vynechané.
- **Validátor** (`over_strany.py`): heuristika „ſ čtené jako f“ by měla v italských knihách vynechat „fe“ před mezerou (fe' = fece).
  Jinak bude 098r hlásit varování pořád.
- **Konvence přepisu**: v knize se dosud střídá „È“ a „E'“. Tisk na všech stranách této dávky sází „E'“ (E s apostrofem). Doporučuji
  sjednotit celou knihu na „E'“, případně to rozhodnout v kniha.yaml.
- Glosář: nové návrhy nemám.
- Validátory na konci: `over_strany.py … --prisne` pro 21 stran dávky hlásí 0 chyb a 1 varování (098r „fe“, viz výše).
  `over_glosar_odkazy.py knihy/machiavelli-1521` hlásí 1344 odkazů a 0 nefunkčních. Při prvním spuštění skript padal na nevalidním
  YAML stránky 092v, kterou souběžně upravovala jiná dávka. Na 092v jsem nesahal a při druhém spuštění už prošel.
