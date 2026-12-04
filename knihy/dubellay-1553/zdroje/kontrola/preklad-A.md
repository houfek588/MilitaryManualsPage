# Překlad – dávka A (titul, 002r–011v)

Strany: titul, 002r, 002v, 003r, 003v, 004r, 004v, 005r … 011v (21 stran), všechny `stav: prelozeno`,
`overeno_clovekem: false`. `over_strany.py --prisne`: 0 chyb, 0 varování. Originál přepsán z OCR e-rara,
**každá strana porovnána se skenem** (sken 9, 11–30; 31 jen kvůli návaznosti).

## Obsah
- **titul** (sken 9) – titul, impresum Vascosan, Paříž 1553, privilegium. Bez dřevořezu (jen slabé prosvítající razítko).
- **002r–003v – obsah (Table)**: nadpis „S'ensuyuent les chapitres …“ (úroveň 1), „Ceulx du premier liure“ /
  „Les chapitres du second / tiers liure“ (úroveň 2) a seznamy: kniha I 13 kapitol, kniha II 7, kniha III 5.
  Tisk neuvádí čísla listů. Položky Chap. VII (kniha I) a Chap. VI (kniha II) přecházejí přes hranici stran
  (seznam na 002v a 003v má `pokracovani: true`).
- **004r–004v – předmluva vydavatele** (podpis A. D. R.): smrt Guillauma du Bellay, jeho knihovna, latinské dějiny
  Francouzů a toto pojednání; opis předán tiskaři bez jména autora.
- **005r–011v – Proeme de l'autheur**: zda je křesťanům dovoleno válčit; obranná válka a odvod z rozkazu knížete
  (arrière-ban), válka křesťanů mezi sebou jako „vzpoura“, turecké nebezpečí (Řekové, Uhři, Poláci, Češi, Němci),
  válka proti Turkům jako nejspravedlivější, právo knížete vymáhat zbraní své; poddaní nejsou vinni, viní král;
  kníže má mít dobré a mravné vojáky; rozvržení díla do tří knih; přednost antické kázni před dnešní.
  Proeme pokračuje na 012r („peussent auoir obuié …“) – navazuje na již přeloženou 012r (cs „mohli zabránit …“).

## Rozhodnutí a sporná místa
1. **Předmluva vydavatele bez nadpisu.** Zadání ji řadí jako nadpis úrovně 1, ale v tisku (4 r) žádný nadpis není –
   text začíná rovnou „QVAND Messire Guillaume …“. Nadpis jsem nevymýšlel (blok `de` by neměl originál).
   Pokud web potřebuje kotvu v obsahu, navrhuji redakční nadpis řešit v buildu, nebo rozhodnutím správce.
2. **Členění Proeme na odstavce.** Tisk odsazuje odstavce jen málo; jediné jasné odsazení je „Ie diray d'aduantage“
   (9 v) – tam nový blok. Začátky stran „Et pour cecy“ (9 r) a „Pareillement“ (9 v) nejsou odsazené, proto
   `pokracovani: true`. Velká mezera v řádku „conseillent.   Pour iouer donques au seur“ (10 r) a „La seconde“
   na začátku řádku (11 r) ponechány uvnitř odstavce.
3. **Římská čísla kapitol v obsahu**: „Chap. IIII.“ → cs „Kap. IV.“ (moderní zápis), „Chapitre I.“ → „Kapitola I.“,
   „Chap.“ → „Kap.“ – sjednotit s nadpisy kapitol v dalších dávkách (012r má „Kapitola I.“).
4. **general / chef general / Capitaine general** → „vojevůdce“ / „vrchní vojevůdce“ (002v, 003r, 003v, 011r; poznámka
   na 002v a 011r). „Capitaine general“ (11 r) záměrně ne „hejtman“ – jde o velitele celého vojska. Ke sjednocení.
5. **bataille** jako část šiku: „partir chacun bataillon en trois batailles“ → „rozdělit každý šik na tři voje“
   (002v, poznámka). „ranger … en bataille“ → „sešikovat k bitvě“. „bataille fainte“ → „smyšlená bitva“.
6. **Lieutenant du Roy à Turin** (004r) → „královský místodržitel“, ne „poručík“ (glosář lieutenant = poručík platí
   pro hodnost). Bez `{}`, aby web neodkazoval na „poručík“.
7. **camp** ve významu „vojsko v poli“ (011v „les œuures qu'un camp faict“) → „vojsko v poli“, bez `{}`, s poznámkou.
8. **Rierebans** (006r) → „lenní hotovost“ (poznámka) – není v glosáři, bez `{}`.
9. **„pende encores au cloud“** (005r) → „dosud zůstává odložena“ + poznámka s doslovným významem.
10. **„refusoit la lisse“** (010r) → „odmítla takové kolbiště“ + poznámka (obrazně řízení před rozhodčími). Výklad
    nejistý.
11. **„d'une sedition en hors nous, ne tumbons“** (007r) – nejasná syntax tisku (snad „en hors“ = navenek);
    přeloženo smyslem „abychom z vnitřního rozbroje neupadli do skutečné a kruté války“.
12. **„se sera son faix“** (010r) – tisk „se“ místo „ce“, ponecháno v `de`.
13. **„Mahommet“** (8 v) – tisk „Mahõmet“, rozepsáno jako „Mahommet“.

## Místa ověřená ve skenu (opravy OCR)
- 002r „la facon“ (bez cedilly, výřez), „a tout la force“ (bez akcentu); 2 v „ordonnance“ (OCR ordonnãce).
- 003v „LES CHAPITRES DV TIERS LIVRE“ (OCR „VIERS“), „legions“, „concernans“, „assiet“ (ß).
- 004r „Langeay“, „uray“, „cueilly“ (OCR „oneilly“), „noblesse“; 4 v „rien“ (OCR „rie“), „homes“.
- 005r iniciála C → „COmbien“, „a cause“, „sortir“ (OCR „fortir“); 5 v „Car ie“ (OCR „Carie“), „user“, „glayue“.
- 006r „doyue“, „i'entend“; 6 v „ayans“, „Tant y a“; 7 r „mutineries“ (OCR „mutines“), „tumbons“, „portons“.
- 007v „esteindre“ (OCR „estendre“), „Hongres“ (OCR „Honres“), „pource“ (OCR „pauree“); kustoda „longue-“ vynechána.
- 008r „uoyla“ (výřez; OCR „noyla“), „en ca“, „courses“ (OCR „causes“), „ueu“, „tyrannisent“ (OCR „tyranny“).
- 008v „parens“, „ouyr uent“, „assez“, „honte“, „mescreants“.
- 009r „intention“, „Eglises“, „usurpent“; 9 v „s'enquerir“; 10 r „bien dire“ (OCR „biën die die“), „doyuent“,
  „conclud“, „bons“; 10 v „feussent“, „monstrer“, „i'ay“; slovo „telle-|ment“ přesunuto celé na 11 r.
- 011r „ains ie m'atten“ (OCR „ainsie“), „range“; 11 v „adiouste“, „en user“.
- Vynechána živá záhlaví (PREMIER LIVRE DE LA / DISCIPLINE MILITAIRE / SECOND LIVRE / LES CHAPITRES DV),
  čísla listů, signatury (A ij, A iij, A iiij, B, B ij, B iij) a kustody.
- Vady skenu: žádné (listy navazují, nic nechybí ani se neopakuje).

## Návrhy do glosáře (glosar/jazyky/fr.yaml nebo knižní)
| id | cs | tvary FR | kategorie | pozn |
|---|---|---|---|---|
| vojevudce | vojevůdce | general, chef general, capitaine general | hodnost | velitel celého vojska (Machiavelliho „capitano“); „chef general“ = vrchní vojevůdce |
| voj | voj | bataille, batailles | útvar | část vojska nebo šiku (předvoj, hlavní voj, zadní voj); jinak „bitva“ |
| lenni-hotovost | lenní hotovost | rierebans, arriereban, ban & arriereban | útvar | feudální hotovost povolávaná králem k obraně země |
| straz | stráž | guet, guets | služba | noční a polní stráže v ležení |
| odvod | odvod | leuee | správa | odvod mužů z rozkazu knížete (proti dobrovolnému najímání) |
| vojak | voják | soldat, soldart, soldars | hodnost | obecně voják (pěšák) |

## Osoby a místa pro rejstřík
- Osoby: Guillaume du Bellay, pán z Langey; Raymond de Beccarie de Pavie, pán z Fourquevaux (v poznámce);
  František I. („le feu Roy“); Michel de Vascosan (tiskař); Polybios; Frontinus; Vegetius; Antonio Cornazzano;
  Niccolò Machiavelli; Ježíš Kristus a apoštolové; Mohamed; „A. D. R.“ (neidentifikovaný vydavatel);
  v poznámkách Ludvík Jagellonský, Chajruddín Barbarossa, Martin du Bellay, Platón.
- Místa a národy: Paříž (rue Saint-Jacques), Turín, Francie, Itálie, Španělsko, Uhry, Řecko, Asie; Řekové, Turci,
  Uhři, Poláci, Češi, Němci.
