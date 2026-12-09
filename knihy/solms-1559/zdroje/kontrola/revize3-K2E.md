# 3. revize – Solms 1559, dávka K2E (`059v`–`075r`, 27 stran)

Strany: `059v 060r 060v 061r 061v 062r 062v 064r 064v 065r 065v 066r 066v 067r 067v 069r 069v 070v 071r 071v 072r 072v 073r 073v 074r 074v 075r`.
Sousedé `059r` a `075v` jen čteny; návaznost `059r → 059v` („bosé | chodit“) a `075r → 075v` sedí.
Pracováno jen s `de` v YAML (bez skenů a OCR), `de`, struktura, `stav` ani `overeno_clovekem` se neměnily.

Kontrola: `over_strany.py … --prisne` → 27 stran, 0 chyb, 1 varování (`065v` blok 5: falešný poplach – text obsahuje
*Oberst Feldhauptman* i samotné *Feldhauptman*, obojí přeloženo správně); `over_glosar_odkazy.py` → 0 nefunkčních odkazů.

## Přehled změn po stranách

| Strana | Změny |
|---|---|
| `059v` | *Fendrich* u jízdy „praporečník“ → **„korouhevník“** (zadání 3. revize); odstraněn duplicitní `{bestelbreiff}` (heslo služební list už odkázáno `{bestallung}`); pozn. 3 doplněna o odkaz [[024r]] (závěr úřadu nejvyššího polního hejtmana o svěřování korouhve). |
| `060r` | „praporečník“ → „korouhevník“ (3×); odstraněny chybné odkazy `{Artickel}` (heslo *artikulní list*, zde „článek“) a `{knecht}` (heslo pěší žoldnéř, zde čeledín jezdce). |
| `060v` | „korouhevník“ (6×); odstraněny `{Knechten}` (čeledín) a `{Artickel}`; „dobře jízdních a vystrojených čeledínů“ → „dobře vystrojených čeledínů na dobrých koních“; *Kriegserfaren* „válečně zkušení muži“ → „ve válce zkušení muži“ (jednotně s 065v a dávkou F); **gramatická oprava** „aby je [= místo] … dokázal opět najít“ → „aby své místo … dokázal opět najít“. |
| `061r` | `{Artickels}` (článek) → „v 21. článku [úřadu] polního maršálka“; doplněn `{auffrůr}` (vzpoura). |
| `061v` | odstraněn `{knecht}` (čeledín); *billich gebraucht* „má se jí po právu použít“ → „je správné ji použít“. |
| `062r` | „korouhevník“ (9×); duplicitní `{Fenderich}` odstraněn; „Jakmile jich bude mít, kolik potřebuje, v slušném počtu“ → „Jakmile jich bude mít slušný počet“; doplněn `{Lermen platz}` (poplachové shromaždiště). |
| `062v` | „korouhevník“ (4×); *zu grund geht* „Padne-li“ (zdvojené po „padne-li znamení“) → „Zahyne-li“. |
| `064v` | doplněny `{Metzlern}` (řezník), `{marcatanten}` (markytán), `{lauffenden Hauffen}` (běžící houf); *nach gelegenheit der Knecht* „podle počtu knechtů“ → „podle stavu knechtů“. |
| `065r` | odkaz `{Wachtmeister}` neodpovídal tisku (*Wacht vnd Quartiermeister*) → ponechán jen `{Quartiermeister}`; „císaři, králi či jiným válečníky“ (dvojznačné) → „císaři, králi či jinému [pánovi] válečníky“. |
| `065v` | *Kriegserfarnen* → „ve válce zkušenými muži“. |
| `066r` | *vnder disem Obersten* „od tohoto pluku“ → „od lidí tohoto plukovníka“; poslední odstavec: *besatzung* „obléhané místo“ → „[obléhaná] posádka {besatzung}“ (český tvar podle hesla), „úměrně síle obležených“; doplněn `{Feldhauptman}`; pozn. 1 „šikem“ → „houfem“. |
| `067r` | doplněny `{metzlern}`, `{Marcatanten}`. |
| `069r` | *billich* „po právu“ → „jak se sluší“ / „Tlumočníka je v cizí zemi namístě vydržovat“. |
| `071r` | *billich* „po právu“ → „je náležité, aby plukovník nesvěřoval praporec nikomu, kdo…“; pozn. 1 k *daran riet haben* přepsána (viz rozhodnutá místa). |
| `073r` | *vor einer besatzung* „před obléhaným místem“ → „před [nepřátelskou] posádkou {besatzung}“; *schildwachten* „stálé stráže“ → „hlídky“ (heslo `hlídka`). |
| `074r` | *verstendigen des kriegs* „znalce války“ → „znalce válečnictví“ (glosář). |
| beze změny | `064r` (rozpis žoldů přepočítán, sedí s `de`), `066v`, `067v`, `069v`, `070v`, `071v`, `072r`, `072v`, `073v`, `074v`, `075r` (text i popisy dřevořezů v pořádku). |

Poplachové shromaždiště: v dávce všude „poplachové shromaždiště“ (varianta „poplachové místo“ z 2. revize je v glosáři ✗).

## Rozhodnutá stará sporná místa
1. **`060r` *neben denselben*** (revize2-E, bod 3): ponecháno „vezme“ (= *nemen*) s pozn. 2 – bez slovesa věta *Er soll einn … Kriegsman* nedává smysl.
2. **`071r` *daß sie daran riet haben*** (revize2-E, bod 5): ponechán smysl „váhá“; potvrzuje ho navazující *gleicher gestalt … wann das Kriegsuolck stutzt*. Pozn. 1 upravena.
3. **Knecht ve významu sluhy** (revize2-E, bod 6): v dávce „čeledín“ bez odkazu `{Knecht}` (heslo `knecht` = pěší žoldnéř je homonymum) – odstraněno na `060r`, `060v`, `061v`. Na `062r` (*Reutter vnd Knecht* u poplachového shromaždiště) ponecháno „jezdci a knechti {Knecht}“ – v ležení lze číst i pěší.
4. **`061v` *erste*** (revize2-E, bod 4): překlad „Spatří-li“ s pozn. 1 ponechán.

## Sporná místa k rozhodnutí
1. **Korouhevník u jízdy v sousední dávce** – `059r` (dávka K2D) má u hejtmana jízdy stále „praporečník {Fendrich}“ a „praporečníkovo“; v K2E je od `059v` „korouhevník“. Doporučuji sjednotit na `059r` (a v celé jezdecké části 2. knihy).
2. **`064r` *hat er doch sein eigen Regiment*** (a `066r` *wie in seinem anfang gemelt / sein eigen Regiment*) – přeloženo „pluk“; možné i „vlastní správu / velení“ (homonymum *Regiment*). Navazující rozpis štábu podporuje „pluk“, ponecháno.
3. **`061v` *Lieben Herren, Junckern vnd Gesellen*** – `{Gesellen}` vede na heslo `rotní druh`, zde obecně „druhové“. Ponecháno; případně odkaz zrušit.

## Podezřelá místa přepisu
- `059v` *nider ligen lassen* – smysl *lösen* (vykoupit); stávající pozn. 2.
- `060r` *neben denselben* – smysl *nemen* (vzít); pozn. 2.
- `060v` *Hat auch der Hautptman an Fürsten zuordnen* – *Hauptman*, *einn Fürsten*; pozn. 1.
- `061r` *sonst ist es jenen Herren schedtlich* – snad *jren Herren*; přeloženo „pánům“ (bez poznámky).
- `061v` *vortheil erste* – *ersicht*; pozn. 1.
- `064v` *wen er leut im Leger hett* – *wann/ob*; přeloženo „zda“ (bez poznámky).
- `071r` *daß sie daran riet haben* – nejasné, snad porušené; pozn. 1.
- `073r` *straffpar erfarend oder finden* – *erfaren*; přeloženo podle smyslu.

## Chyby struktury
Nenalezeny.

## Návrhy do glosáře

| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| `prapornik` (doplnit pozn.) | praporečník / u jízdy korouhevník | Fendrich, Fenderich | velitele | Rozšířit poznámku: u jízdy celé Druhé knihy (059r–062v) i v knihách 6–9 „korouhevník“. Případně přidat `de` k heslu `korouhevnik` (dnes jen francouzské *porte-guidon*) a vést jezdecké výskyty tam. |
| `vachmistr` (doplnit de) | vachmistr | + `Wacht vnd Quartiermeister` | velitele | Tvar z 065r (dnes jen *Wacht vnnd Quartiermeyster*). |
| `glejt` (doplnit de) | glejt / průvodní list | + `Compaßbrieffe` | sluzba | 064v (*potenten oder Compaßbrieffe*). |
| `clanek` (nové) | článek | Artickel, Artickels | pravo | Článek služebního listu nebo úřadu (*im 16. Artickel*); dnes *Artickel* vede na `artikulní list` – homonymum. Alternativa: dát *Artickel* do `bez_odkazu`. |
| `knecht` (doplnit pozn.) | knecht / čeledín | Knecht | jednotky | U jízdy (*Knecht vnd Pferde*, *wolberiten knecht*) = čeledín/sluha jezdce, bez odkazu na heslo. |
| `ve-valce-zkuseni` (nové, viz revize2-F) | ve válce zkušení muži | Kriegserfaren, Kriegserfarnen | velitele | 060v, 065v. |
| `pistec` (nové) | pištec | Pfeiffer | sluzba | V rozpisu žoldů (064r) vede *Pfeiffer* / *Tromenschläger* na souhrnné heslo `hudba`; zvážit samostatná hesla pištec / bubeník. |
