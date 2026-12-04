# Zapracování oprav do Solmse – Devátá kniha (podle francouzské předlohy)

Zdroj návrhů: sekce `## Opravy pro Solmse` ve zprávách `solms-1.md` až `solms-5.md`. Kontext: `knihy/cleve-1558/POROVNANI_SOLMS.md`.
Zapracovány návrhy označené [jisté], [pravděpodobné] a [nová poznámka]. Návrhy [ke zvážení] zapracovány nejsou.
Na Klevského se v poznámkách odkazuje prostým textem: „francouzská předloha (Filip Klevský, Paříž 1558, str. N)“.

Žádná z dotčených stran neměla `overeno_clovekem: true`. Pole `de` ani `stav` se neměnila.
Kontroly:
- `over_strany.py … --prisne` (34 stran): 0 chyb, 0 varování.
- `over_glosar_odkazy.py knihy/solms-1559`: 584 nefunkčních odkazů před úpravami i po nich. Celkový počet odkazů klesl
  z 6339 na 6335, protože se odstranily odkazy `{Oberster}`, `{leuttenant}`, `{Leutenant}` a `{Leuttenant}`.
- Pořadí značek `[^n]` a položek `poznamky` je v celé Deváté knize souvislé.
- Konce řádků zůstaly CRLF jako v původních souborech.

## Zapracované (34 stran)

| Strana | Změna | Zdroj |
|---|---|---|
| 9-003v | bl. 2 „spíše … než kvůli sobě“ → „i z podnětu … jiných lidí, nejen kvůli sobě samému“; pozn. 1 doplněna o FR *cinquante mil hommes* (str. 7) | solms-1 |
| 9-005r | bl. 3 „a [vy] se máte ve všech věcech řídit jeho radou“; nová pozn. 3 *par ordonnance* (str. 13); pozn. 4 (dříve 3) nahrazena výkladem *reserué … garde du prince* / *deux solz* (str. 14–15) | solms-1 |
| 9-005v | nová pozn. 2 (*tranchis* → *Teller*, str. 15) a nová pozn. 3 (*preuost des mareschaulx*, str. 18) | solms-1 |
| 9-006v | nová pozn. 1 (*demy ronds … faulcons*, str. 21); ostatní poznámky přečíslovány | solms-1 |
| 9-007r | nová pozn. 1 (korouhev kvartýrmistra, *guidon*, str. 23); bl. 2 „aby jeli napřed jako předjezdci“ a pozn. 2 přepsána (*auantcoureurs*, str. 24) – duplicitní návrh ze solms-1 a solms-2 zapracován jednou; nová pozn. 4 (*capitaines des pionniers*) | solms-1, 2 |
| 9-008r | „některé na vodě“ → „některé na sudech“; pozn. 3 upravena (tisková chyba, potvrzuje FR *sur tonneaulx*, str. 27) | solms-2 |
| 9-008v | „[Ti na druhém břehu]“ → „[Ti, kdo stojí u vody,]“; „jet napřed“ → „jet vedle sebe víc než jeden vůz“ | solms-2 |
| 9-009r | „pánovi nebo poručíkovi {leuttenant}“ → „pánovi nebo místodržiteli“ | solms-2 |
| 9-009v | „průsmyky {päß}“ → „přechody {päß}“ | solms-2 |
| 9-010r | „tento plukovník {Oberster}“ → „velitel této stráže“ a pozn. 1 přepsána (*le chief d'icelluy*, str. 35); věta o kvartýrmistrovi, furýřích a vachmistrech přestavěna („má jít … [rozdělit ubytování] …, kteří mají dostat první ubytování“) | solms-2 |
| 9-010v | „Plukovníkovi obchůzky“ → „Veliteli obchůzky“ | solms-2 |
| 9-011r | jen část týkající se *Leutenant*: „k poručíkovi {Leutenant}“ → „k místodržiteli“, „poručíka“ → „místodržitele“ (vrchní velitel ponechán, viz níže); bl. 5 „má postavit silnou obchůzku“ | solms-2 |
| 9-011v | „nemáte je hnát z jejich místa“ → „nemají se hnout ze svého místa“ | solms-2 |
| 9-012v | „Je-li to na nebezpečném místě, má jim [profous] dát“; „zlé pacholky, malomocné nebo ženy“ | solms-2 |
| 9-013v | „šancovní koše {Körb}“; nová pozn. 1 *sans plus de l'artillerie* (str. 49) | solms-2, 3 |
| 9-014r | pozn. 1 doplněna o *nuyre* (str. 50); nová pozn. 2 *rebouter* (str. 50); pozn. 3 (dříve 2) nahrazena výkladem *s'il n'a quelque fortune* (str. 51) | solms-2, 3 |
| 9-014v | nové pozn. 1 (*ne face rempars*) a 2 (*longue main*); pozn. 3 (dříve 1) nahrazena výkladem *gents à feu* (str. 52) | solms-2, 3 |
| 9-016r | „kteří tam kopou [pod hradbu]“; „přes vodu dostat“; „jsem však před několika lety prokopal skálu dál“ | solms-3 |
| 9-016v | pozn. 1 nahrazena výkladem: *Culffer vnd Naplos* = *chasteau de Luffe en Naples* (Castel dell'Ovo, str. 60). Celá poznámka přepsána, aby se informace neopakovaly. | solms-3 |
| 9-018r | nová pozn. 1 u „dvojžoldnéři“ (*double soulde*, str. 69) | solms-3 |
| 9-018v | nová pozn. 2 *saison* / *raison* (str. 70); stará pozn. 2 přečíslována na 3 | solms-3 |
| 9-019r | „Nyní jsme došli“ → „Nyní jste došli“; pozn. 1 (*Mais vous fault venir à l'ordre*, str. 73) | solms-3 |
| 9-020r | „A když [vaši] začnou postupovat, nemají střílet“; pozn. 1 nahrazena (*gents de traict*, str. 77); pozn. 2 doplněna (*demylances & coustelliers*, str. 78) | solms-3 |
| 9-020v | pozn. 1 nahrazena (*branlez*, str. 80); nová pozn. 2 „je-li léto“ (*s'il est en estre*, str. 84) – duplicita ze solms-3 a solms-4 zapracována jednou | solms-3, 4 |
| 9-022v | „a chodit k těm na bolverkách“ → „a dohlížet na ty na bolverkách“ | solms-4 |
| 9-023v | „hlavní šik“ → „hlavní houf {gewaltige hauff}“; nová pozn. 3 o venkovanech zahnaných do měst, kterou návrh doporučoval (str. 102) | solms-4 |
| 9-025v | bl. 3 podle znění ze solms-5: „odkud [mohou nepříteli škodit, když se přibližuje][^2]. [Mají-li kryté výpady,] mohou také, aniž otevřou nějakou bránu, nechat…“; pozn. 2 doplněna (str. 114) | solms-5 (duplicita v solms-4) |
| 9-026v | „na srub zaútočit“ → „na bolverk zaútočit“ | solms-5 |
| 9-027r | „uzavřeno“ → „rozstříleno[^1]“ + nová pozn. (*tant batue*, str. 122); „kapitánem/kapitánovi“ → „lodním mistrem/mistrovi“; pozn. *Patron* upravena (str. 126) | solms-5 |
| 9-028r | „že se přistává“ → „že se přirazí k nepřátelské lodi“; „že chcete k nepříteli přirazit nebo se s ním střetnout“ | solms-5 |
| 9-029r | „čtverhranný praporek“ → „čtyřhranný praporec“ (2×), „praporek/praporky“ → „praporec/praporce“ (bl. 6, 7); pozn. 2 *rauher* potvrzena (str. 142) | solms-5 |
| 9-029v | „praporky {Fendlin}“ → „praporci {Fendlin}“; „kapitán“ → „lodní mistr“ (2×); „jakou stráž“ → „jaké heslo stráže {wacht}“ | solms-5 |
| 9-030r | pozn. 1 doplněna: FR má skutečně tři lucerny (str. 147–148) | solms-5 |
| 9-030v | „jako váš poručík {Leuttenant}“ → „jako váš místodržitel“ | solms-5 |

## Vynechané podle zadání

- solms-4, 9-020v bl. 1: nová poznámka, že francouzský originál tvrdí opak (směr palby děl). Porovnání úseku 3 ukázalo,
  že Solms říká totéž co francouzština.
- Změny „vrchní velitel {Oberst/Obersten}“ → „nejvyšší [polní hejtman / velitel]“ na 9-005v bl. 2, 9-007v bl. 2
  a 9-011r bl. 3 (2×). „Vrchní velitel“ je v Deváté knize schválená výjimka. Na 9-011r se provedla jen záměna
  poručík → místodržitel.
- Všechny návrhy [ke zvážení] ze solms-1 až solms-5, například místodržitel místo poručíka na 9-003r, 9-004v, 9-005r,
  9-005v a 9-006r, korouhev → praporec na 9-007v, 9-009v a 9-010r, *Schloß* → „hrad“, *Heerbaucken* → „kotle“
  a poznámky k 9-021v, 9-024r a 9-027v.
- Dvě položky na konci solms-5 bez označení (Janov k pozn. 3 na 9-030v, komnaty v pozn. 2 na 9-027v) nemají
  schválenou kategorii, proto zapracovány nejsou.

## Nezapracovatelné / upravené při zapracování

- 9-016v pozn. 1: návrh měnil jen konec poznámky. Doslovné nahrazení by zopakovalo Castel dell'Ovo i Navarra,
  proto je poznámka přepsána celá a obsah návrhu je zachován.
- 9-010r pozn. 1: návrh obsahoval odkaz `[[cleve-1558/035|…]]` do jiné knihy. Nahrazen prostým textem (str. 35).
- 9-025v pozn. 3: doplnění „potvrzeno *des plus legiers*“ ze solms-4 se nezapracovalo, protože zadání určuje znění
  ze solms-5 a tam je tato úprava jen [ke zvážení].
- 9-029v: volitelná poznámka „Solms vynechává dotaz na kurz“ (v návrhu „lze doplnit“) se nepřidala.
- 9-027r, 9-029v: `{Patron}`/`{patron}` zůstává. V glosáři Solmse heslo *lodní mistr* zná jen tvar *Meisterman*,
  takže odkaz zůstává nefunkční jako dosud. Návrh do glosáře: přidat *Patron* k heslu lodní mistr.
- Ke sjednocení zbývá *Leutenant* jako zástupce knížete na 9-011r bl. 4 („vám nebo poručíkovi“), 9-009v bl. 3
  a 9-023v bl. 1. Tato místa nebyla v návrzích s označením [jisté] ani [pravděpodobné], proto zůstávají beze změny.
