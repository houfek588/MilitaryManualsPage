# Překlad, dávka A – úvodní texty obou knih (Ferretti 1577)

Strany: titul, verse, venovani-1–4, ctenari-1–4, obsah-1–2, ctenari2-1–3, venovani2-1–3 (18 stran, `stav: prelozeno`).
Text každé strany byl přečten na snímku celé strany v plném rozlišení; sporná místa ve zvětšených výřezech.
`over_strany.py --prisne`: 0 chyb, 0 varování.

## Obsah
- **Titul:** M. D. LXXVII. (1577), bratři Camillo a Rutilio Borgominieri, U znamení svatého Jiří, s privilegiem. Ověřeno na skenu.
- **Verše:** deset latinských veršů (elegická disticha) Mariana Bucchii k autorovi: korunuje ho Viktorie i Kalliopé, je milý Martovi i Apollónovi.
- **První věnování** Francescu I. Medicejskému: první vydání bylo věnováno Cosimovi, po turecké válce autor dílo víc než zdvojnásobil. Bez data.
- **První list čtenářům:** chvála vojenského povolání, vznik knihy na přání hraběte Landriana, omluva slohu.
- **Obsah:** 21 položek; položka ke straně 70 přechází z obsah-1 na obsah-2 a je v tabulce rozdělena.
- **Druhý list čtenářům:** přechod od rozprav k úvahám, památka hraběte Landriana a vévody Guidobalda II.
- **Druhé věnování:** datováno „D'Ancona Alli X. Giugno 1576.“ (Ancona, 10. června 1576). Ověřeno na skenu.

## Zjištění k prověření tím, kdo vede knihu
- **Číslo na ctenari2-2 je podle zvětšeného výřezu 59, ne 89.** Tmavé tahy první číslice tvoří pětku; levou část „osmičky“ dělá
  prosvítající 8 z čísla 58 na rubu (ctenari2-3). Čísla jsou tedy 58, 59, 58. V `kniha.yaml` (`strany_poznamka`) stojí „89“ – navrhuji opravit.
- Titulek díla: `titul` má „O vojenských zásadách dvě knihy kapitána …“ (podle `nazev`), v textu se dílo jmenuje *Vojenské zásady* (podle zadání a strany 001).

## Nejistá čtení
- ctenari2-1: „fe. me.“ rozepsáno jako „felice memoria“.
- ctenari2-2: „la virtù“ – nad *a* je stopa, kterou OCR četlo jako přízvuk (*là*); patrně průsvit. „si perche“ je bez přízvuku.
- ctenari-3: „ne' fatti“ – znaménko lze číst i jako přízvuk (*né*); smysl je „nei fatti“.
- obsah-1: „auuentenze“ (= auuertenze) je tisková chyba, ověřeno výřezem, ponechána bez poznámky.
- ctenari-2: „continuamante“, ctenari-1: „soprema“ – podle tisku.
- verse: *ę* (prępes, Palmę, Phębi, prę) ponecháno podle tisku.

## Sporná místa (IT – CS – důvod)
- verse, v. 7: „duplicem Diademate frontem“ – „tvé čelo dvojím diadémem“ – smysl žádá *duplici*; v poznámce.
- venovani-3: „ne aggiugne anco tante, che sono come io dico delle presenti mie Osseruanze“ – „přidává ještě tolik, že je to s nimi tak, jak říkám o těchto svých Zásadách“ – vykládám jako odkaz na větu, že přidaných zásad je víc než původních; v poznámce.
- venovani2-2: „costantemente conseruare in seruitio del suo Signore“ – „vytrvale [získané] uchovával“ – sloveso je bez předmětu.
- venovani2-2: „per legge già era obligato ciascuno di se render conto“ – poznámka o Amasisovi a Solónovi je jen pravděpodobný výklad („patrně“).
- ctenari2-2: „nell'vnico bisogno di lei“ – „ve chvíli, kdy ho válka jedinečně potřebuje“ – význam *vnico* nejistý; v poznámce.
- ctenari2-2/3: „confortati … per le tante graui cagioni, & importanti difficoltà, non che dal fine …“ – „povzbudilo tolik vážných příčin a důležitých nesnází, nemluvě především o cíli …“ – *per* by mohlo znamenat i „navzdory“.
- ctenari2-3: „quelli, che considerando … & discorrendo … andrà … sopportandone“ – porušená věta, vyrovnána podle smyslu; v poznámce.
- obsah-1: tisk má jen „Mastro di Campo“ a „Capitano dell'Artigliaria“, nadpisy kapitol „generální“; doplněno jako [generálního].

## Osoby a fakta
- **Marianus Bucchia:** verše jsou určeny Ferrettimu. Autora blíže neznám; souvislost s kotorským rodem Bucchia (Buća) je úsudek z příjmení a z Ferrettiho služby v Kotoru (s. 29), v poznámce „patrně“.
- **Antonio Landriano (Landriani) della Rovere:** hrabě, popud ke knize, při psaní už mrtev; přízeň vévody urbinského. Víc než z textu o něm nevím. Není totožný s Giuseppem Francescem Landrianem della Rovere (s. 57, 63, 75); příbuznost je úsudek. Na s. 57 a v rejstříku stojí i samotné „Conte Landriano“, tam je třeba určit, o kterého jde.
- **Vévoda urbinský:** Guidobaldo II. della Rovere (1514–1574), v tisku „II. Feltrio della Rouere, IIII. Duca d'Vrbino“; pořadí čtvrtého sedí.
- Francesco I. ve Španělsku 1562–1563, řád svatého Štěpána 1562, Cosimo velkovévodou 1569: ze znalostí, bez ověření v pramenu.
- Výrok „Ecclesiastica“ (Sírachovec) „la gloria se acquista con i fatti“: verš neurčen.

## Návrhy do glosáře
- nové heslo `panovnik`: cs „panovník“, tvary *Prencipe, Prencipi, Principe, Principi*, kategorie podle ostatních hesel hodností; pozn.: „Prencipe – svrchovaný vládce, v jehož službě voják je; u konkrétní osoby kníže.“ (použito venovani-2, ctenari-2; jinde 108, 112)
- nové heslo `vojevudce`: cs „vojevůdce“, tvary *Capitani d'Esserciti, Capitano d'Esserciti* (ctenari-1)

Rejstřík osob: Francesco I. Medicejský, Cosimo I. Medicejský, Antonio Landriano della Rovere, Guidobaldo II. della Rovere, Marianus Bucchia, Camillo a Rutilio Borgominieri. Místa: Ancona, Benátky, Florencie, Pisa, Španělsko.
