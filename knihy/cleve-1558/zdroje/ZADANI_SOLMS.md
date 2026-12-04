# Zadání – porovnání Filipa Klevského (francouzsky 1558) s Devátou knihou Solmse (německy 1559)

Projekt `C:\Projects\RT\MilitaryManuals` (Python `python -I`, `sys.stdout.reconfigure(encoding='utf-8')`, UTF-8).
Devátá kniha Solmse „Borgundische Kriegßordnung“ (`knihy/solms-1559/strany/9-001r` … `9-030v`; 9-001r–9-001v je
Solmsova předmluva o původu textu, od 9-002r „Aller gnedigster Herr / Ich Philippus Hertzog zů Cleue …“) je dobový
německý překlad (zkrácený a místy upravený) téhož textu, který v edici máme francouzsky jako `knihy/cleve-1558`
(„Instruction de toutes manieres de guerroyer“, strany `001` … `151`, úvod `titul`, `privilegium`, `obsah-1…6`).
Obě knihy mají v YAML pole `de` (originál – francouzský, resp. německý) a `cs` (náš český překlad) a `poznamky`.

**NIC NEEDITUJ** (ani strany, ani glosář) – jen čti a napiš zprávu. Pomocné soubory jen ve vlastní podsložce
scratchpadu.

## Úkol pro tvůj úsek
1. **Souběh stran:** urči přesně, které strany Cleve odpovídají kterým stranám Solmse (začátek a konec úseku si
   ověř podle textu – zadané hranice jsou jen odhad, překryv o stranu je v pořádku). Tabulka: Cleve str. ↔ Solms
   strana(y), u každého řádku krátce obsah.
2. **Terminologie FR ↔ DE:** všechny vojenské termíny (úřady a hodnosti, útvary, zbraně a děla, opevnění, ležení
   a stráže, obléhání, lodě a jejich části, signály) – francouzský tvar z `de` Cleve, německý tvar z `de` Solmse,
   náš český překlad v Cleve a náš český překlad v Solmsovi. Tabulka: `FR | DE | CS (Cleve) | CS (Solms) | strany |
   shoda?`. Označ, kde se české překlady obou knih rozcházejí, a doporuč jednotný termín (s ohledem na glosář
   `python -I nastroje/glosar_io.py knihy/cleve-1558` a `… knihy/solms-1559`).
3. **Sporná místa:** projdi `knihy/cleve-1558/SPORNA_MISTA.md` a zprávy `knihy/cleve-1558/zdroje/kontrola/
   preklad-*.md`, `revize-*.md` – vyber místa z tvého úseku stran a u každého uveď, co má Solms (německé znění
   + jeho český překlad) a zda to výklad v Cleve **potvrzuje, vyvrací, nebo nerozhoduje** (Solms může krátit,
   parafrázovat nebo sám chybovat). Navrhni řešení.
4. **Další rozdíly ve smyslu:** porovnej blok po bloku `cs` Cleve s německým `de` Solmse a najdi místa, kde
   náš překlad Cleve zřejmě chybuje (posun smyslu, zápor, podmět, číslo) a němčina ukazuje správný výklad –
   vždy ověř proti francouzskému `de`; francouzština je rozhodující. Naopak místa, kde **francouzština
   opravuje Solmse** (zkomolená jména – např. „Culffer“ = Castel dell'Ovo –, chybné čtení, nesprávný český
   překlad v Solmsovi), zapiš zvlášť jako návrhy pro Solmse.
5. Co Solms vynechává nebo přidává (stručně, po odstavcích).

## Výstup
Zpráva `knihy/cleve-1558/zdroje/kontrola/solms-<úsek>.md` se sekcemi:
`## Souběh stran`, `## Terminologie`, `## Sporná místa`, `## Opravy pro Cleve`, `## Opravy pro Solmse`,
`## Vynechávky a přídavky`.
V sekcích **Opravy pro Cleve / Opravy pro Solmse** každý návrh jako položka:
`- [jisté|pravděpodobné|ke zvážení] <kniha/strana> blok <n>: „<přesný úsek současného cs>“ → „<nové cs>“ – důvod (FR …, DE …)`
– přesný úsek musí být doslovná kopie z YAML (kvůli strojovému nahrazení), co nejkratší, ale jednoznačný na stránce.
„jisté“ jen tam, kde francouzský text jednoznačně ukazuje chybu. Do odpovědi vrať shrnutí do 10 řádků.
