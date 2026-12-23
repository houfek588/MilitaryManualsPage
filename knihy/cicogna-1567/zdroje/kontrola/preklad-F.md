# Zpráva o překladu – dávka F (034r–041v)

Stav: všech 16 stran `prelozeno`; `over_strany.py --prisne` 0 chyb, 0 varování; `over_glosar_odkazy.py` nehlásí v dávce žádný nefunkční odkaz.
Text je přepsán ze skenu 1567 (036v, 037v, 038v z vydání 1583) a na závěr strojově porovnán s OCR; žádné vynechané slovo.
Výřezy: `obrazec-034r.jpg`, `035v`, `037v` (ze skenu 1583), `039r`, `040v`; všechny otevřeny a zkontrolovány.

## Obsah
- 034r–035r Violův had (600): spirála ze sta řad po třech a pět křídel 10 × 6; historka o vzniku názvu v domě doktora Violy.
- 035v–037r lilie (650): obhajoba neobvyklých tvarů, výcvik benátské domobrany, pocta rodu s lilií v erbu, návod.
- 037v–038v čtyřúhelník (700): čtyři manipuly 16 × 8 složené jako větrník, čtyři křídla na rozích, 28 mužů kolem prostranství.
- 039r–040r trojúhelník (750): tři manipuly 25 × 10 řazené šikmo, v rozích přesah šesti řad.
- 040v–041v vidlice (800): čtyři manipuly 20 × 10, dva napříč a dva jako ramena.

## Chybějící strany a foliace
- Návaznost ověřena: 036r má kustodu „che“ a 036v začíná „che uiene“; 036v končí „una fila di“ a 037r začíná „dieci soldati“ (kustoda „dieci“ v 1583 a prosvítá i v 1567).
  037r má kustodu „Battaglia“ (nadpis 037v), 037v kustodu „Dichia-“; 038r „cipio“ → 038v „cipio dell'ordinanza“; pod 038r prosvítá kustoda „Battaglia“ (039r).
- Obrazec na 037v prosvítá i na skenu 037r prvního vydání: stejné rozložení (čtverec, rohy 5 × 8, prostranství s prapory). Nadpis 037v ani čísla v něm se z prosvítání přečíst nedají.
- Foliace v tisku: 036r má 35 (správně 36), 039r má 40 (správně 39); u 037r je vidět jen „3“, roh listu je poškozen. Listy 34, 35, 38, 40, 41 souhlasí. Souhlasí s `kniha.yaml`.

## Nesrovnalosti v počtech (vše v poznámkách)
| Strana | Tisk | Zjištění |
|---|---|---|
| 034r | 600 mužů | spočítáno: spirála 100 řad × 3 + 5 × 60 = 600, souhlasí |
| 035v | 650 mužů | v obrazci 649; v poslední řadě pravého dolního manipulu chybí jeden kroužek, stejně v 1583; errata to neuvádějí |
| 037r | „insino a uno“ | 10 + 8 + 6 + 5 + 4 = 33, v obrazci dvě řady po jednom, tedy 35 |
| 037v | nadpis 600 | obrazec, výklad 038r i obsah knihy mají 700; nadpis známe jen z vydání 1583 |
| 037v | 1400 stop = 200 kroků | při pěti stopách na krok má být 280 |
| 039r, 040v | 750 a 800 mužů | obrazce souhlasí; 900/180 a 1340/268 také |
| 041v | křídla k druhé řadě části „dinanzi le insegne“ | v obrazci sahají ke druhému muži zadního manipulu |

## Sporná místa
- 040r „Di maniera che sarà un triangolo come sono gli altri tre fianchi a tutte tre le faccie della battaglia“ → „Vznikne tedy trojúhelník, [a stejné] jsou i tři boky na všech třech stranách šiku“. Věta je syntakticky nejasná; „fianchi“ tu jsou šestiřadé přesahy v rozích. Poznámka.
- 041v „agguagliando la prima fila di questa, alla seconda fila della battaglia, cioè di quella parte che è dinanzi le insegne“ → přeloženo doslova, obrazci neodpovídá. Poznámka.
- 038r „giustando la sua fila prima dinanzi, con quella che è di dietro“ → „jeho první řada vpředu se srovná s tou, která je vzadu“. Není řečeno, čeho „vzadu“; výsledek podle obrazce je větrník.
- 039v „per dargli la sua gratia giusta“ → „aby měl správný tvar“ (doslova „svůj správný půvab“).
- 035r „attaccata con l'altro cerchio di dentro uia“ → „zůstal zevnitř připojen k sousednímu kruhu“.
- 040r „nelle battaglie“ → „v bitvách“ (může být i „v šicích“).
- 036r „nel mio libro“ → „v mé knize“; míní nejspíš tuto knihu.

## Osoby a fakta
- 034v kapitán Giovanni Spinelli (pisatel dopisu na začátku knihy), messer Pietro Viola z Vicenzy – jinak neurčen. Errata: doktor medicíny, ne obojího práva; 1583 chybu opakuje. Errata odkazují na list 30, místo je však na listu 34 v.
- 036r „serenissima insegna della illustrissima famiglia“ – autor rod nejmenuje; ztotožnění s Farnesy (modré lilie ve zlatém poli) je úsudek, v poznámce „patrně“.
- 036r „cernide, come sul stato Venetiano si chiamano“ – poznámka o venkovské domobraně je z obecné znalosti, ne z knihy.
- Pro rejstřík: Giovanni Spinelli, Pietro Viola, Vicenza, benátský stát, Farnesové.

## Přepis
- Ponechané tiskové chyby (obrácené u/n, s poznámkou): 036r „cinqne“, 038r „qnale“, „Fiualmente“, 039v „bnona“. 034v má v tisku zdvojené „& &“ na přelomu řádku; ponecháno bez poznámky.
- Mlčky opraveno: 038r „scaramuecie“, 040r „scaramuceie“ → scaramuccie (záměna c/e), 041r „metrerla coti“ → metterla cosi (nezřetelné t/r a poškozené ſ).
- 037r: okraj listu a střed jsou poškozené; „sopra di“ a „fare, hauer l'occhio“ doplněno podle vydání 1583.
- 1583 čísluje lilii chybně jako kapitolu LII (1567 správně LIII); jiné významové rozdíly jsem při porovnání s jeho OCR nenašel (celé vydání 1583 na skenu porovnáno nebylo).

## Návrhy do glosáře
- Nové heslo: id `domobrana`, cs „domobrana“, tvary [cernide], kategorie sluzba, pozn „Cernide – venkovská domobrana Benátské republiky, odvedení poddaní cvičení k obraně země.“ Dnes `{cernide}` vede na heslo „odvod“, které význam vystihuje jen zčásti.
- Pro tuto knihu vynechat tvar `modelli` u hesla „stroj (model)“ (zde „vzory šiků“) a `campagna` u hesla „předpolí“ (zde „v poli“); v dávce je proto do `{}` nedávám.
