# Mora 1570 – druhé kolo revize, dávka P3 (strany 043–070)

Hotovo: 043 044 045 046 047 048 049 050 051 052 053 054 055 056 057 058 059 060 061 062 063 064 065 066 067 068 069 070

`over_strany.py --prisne`: 28 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních odkazů v celé knize.

**Co je ověřené:** `cs` celé dávky přečteno v kuse a pak větu po větě proti `de`. Na skenu: nadpisy, první a poslední řádky všech 28 stran, všechna čísla a věky,
všechna místa ze seznamu chyb (046, 047, 049, 051 dvakrát, 056 dvakrát), celé strany 046 a 062 a větší části 049, 050, 051, 054, 056, 061, 067, 070. Chyba přepisu se nenašla,
ostatní strany jsem proto celé znovu nečetl.

## Počty oprav
| Druh | Počet | Strany |
|---|---|---|
| přepis `de` | 0 | – |
| význam a jednoznačnost `cs` | 9 | 043, 049, 051, 054, 056, 058, 059, 067, 068 |
| čeština | 1 | 060 |
| poznámky | 2 | 046, 050 |

Beze změny: 044, 045, 047, 048, 052, 053, 055, 057, 061–066, 069, 070.

## Věcné opravy
| Strana | Před → po | Důvod |
|---|---|---|
| 043 | „Ví-li však, co je třeba“ → „Ví-li proto sám, co je třeba“ | *però* = proto; věta je důsledek předchozí, ne protiklad |
| 046 (pozn. 3) | podobná lest: Livius (I, 27) o Tullu Hostiliovi → Frontinus (*Strategemata* II, 7) o Tullu Hostiliovi a o Sullovi | u Frontina oba příběhy těsně za sebou; Sullův velitel jízdy přešel přímo k nepříteli, u Tulla Albané jen odešli stranou |
| 049/050 | „Bude si je vyzvedávat … je změní“ → „Heslo si bude vyzvedávat … je změní“; poznámka přepsána | *ripigliarlo, lo muterà* je v jednotném čísle, míní *nome* (rozkazy jsou v množném) |
| 051 | zavazadel využít „ke zřízení zákopů“ → „jako zákopů“ | *di quelle ualere … per far trinciere*; stejně na 123 (*seruendo … per trincera*) |
| 054 | „zamotat větší počet vojáků“ → „zamotat vojáky“ | *un numero de soldati*; „větší“ v originále není |
| 056 | „Mají mu přiznat“ → „Mají jim přiznat“ | *ad essa* = umění a zkušenosti vojáků; „mu“ nemělo k čemu patřit |
| 058 | u dvora nesmí být „urážlivý“ → „nedůtklivý“ | *sdegnoso*; výklad pak radí, aby odbytí nebral jako urážku |
| 059 | „zákona se netýká ani žádná jejich drzost“ → „nespadá pod zákon [cti] ani žádná jejich drzost“ | *non ha legge alcuna insolenza*; o zákonech cti mluví táž strana níže |
| 067 | hlídky mají poplach „potichu poslat na strážnici“ → „potichu poslat zprávu na strážnici“ | *con silentio lo mandino*; poplach se neposílá, ohlašuje se |
| 068 | „Uvádí na to, že“ → „Dokládá to tím, že“ | *allegando* |

## Zvlášť prověřené body
- **Hodnosti a povinnosti (046–067):** kdo komu velí, hlásí a trestá, souhlasí s originálem. Generální poručík: trestá sám a hlásí guvernérovi (049), heslo bere od guvernéra (049–050).
  Kapitán posílá pro heslo šikovatele ke svému generálovi (060); šikovatel je dává důstojníkovi, který má stráž, ten svým podřízeným a ti hlídkám (061–062). Kompanie: poručík, praporečník, šikovatel,
  3 desátníci, 9 lance spezzate, furýr = 16. Šikovatel poslouchá nejvyššího šikovatele, kapitána, poručíka a praporečníka (066).
- **Termíny hodností** jsou v dávce i v celé knize jednotné (prohledáno podle `{…}`). *Sargente generale* (053–054) i *Sargente maggiore* (020, 066, 152, 162) = nejvyšší šikovatel.
- **Místa ze seznamu chyb:** přepis na všech sedmi místech odpovídá tisku, poznámky seznamu na `obsah-3`, překlad se řídí opravou.
- **Příběh 046–047:** Datames je dobře doložený. Podle Nepota (*Datames* 6, text ověřen) přešel k Pisidům jeho tchán Mithrobarzanes, Datames rozhlásil, že na jeho rozkaz, nepřátelé přeběhlíky
  pokládali za zrádce a Datames zvítězil proti přesile. Mora děj zkracuje a jméno neuvádí, „patrně“ proto zůstává. Frontinus II, 7 je také ověřen v latinském textu.

## Sporná místa
**Rozhodnutá**
- **050** co se mění „dvakrát“: heslo (viz výše). Otevřené zůstává jen to, zda dvakrát za jednu noc; říká to poznámka.
- **051** *per far trinciere & fianchi*: hradba ze zavazadel, ne kopané zákopy.
- **054** *suoi sargenti*: „jeho“ (nejvyššího šikovatele); na 066 je šikovatel podřízen „svému nejvyššímu šikovateli“.

**Zbylá**
- **054** *ingannato da qualche suo nemico*: protivník v boji, nebo osobní nepřítel; z textu rozhodnout nelze (poznámka na straně).
- **060** *prigioni*: zajatci, nebo vězni (poznámka na straně).
- **066** *bagaglio*: zavazadlové zvíře, nebo zavazadla (poznámka na straně).
- **068** *sauonisti*: „mydláři“, slovo jinde nedoloženo (v poznámce „patrně“).

## Přesahy mimo dávku
- V `SPORNA_MISTA.md` lze škrtnout položku 050 a u odkazu na Nepota (046) poznamenat, že je ověřen.
- *Trinciera* je „zákop“, jen na 043 „násep“ (koule proniká hlínou); má poznámku a je to záměr.
- Furýr celého vojska: *forier maggiore* je „nejvyšší furýr“ (020, 159), *forier generale* „generální furýr“ (031, 161, 163, 228). U šikovatele se *generale* i *maggiore* překládá „nejvyšší“;
  zvážit totéž u furýra. Na 063 je opsán jako „důstojník celého vojska“, tam se nic nemění.
- Do glosáře nic nenavrhuji.
