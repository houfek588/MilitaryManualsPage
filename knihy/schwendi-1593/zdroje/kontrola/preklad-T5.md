# Překlad – dávka T5 (str. 74–93, skeny 84–103)

Stav: všech 20 stran `prelozeno`, `overeno_clovekem: false`. `over_strany.py --prisne`: 0 chyb, 0 varování;
`over_glosar_odkazy.py`: 0 nefunkčních odkazů. Každá strana byla porovnána se skenem BSB (1200 px), OCR opraveno podle skenu.

## Obsah
- **74–75** (konec kap. *Von besatzung vnd fürsehung eines Platzes*): obranná válka proti Turkovi – pevnosti v průsmycích,
  zemská hotovost z vlastních poddaných (Auffbott, první–třetí), šlechta a měšťané povinni chovat koně, sruby a šance
  v průsmycích, poplachová znamení.
- **75** *Des Feldtherrn Leutenant*: poručík polního hejtmana zastupuje vojevůdce, velí pochodům a strážím; když není,
  zastává to polní maršálek.
- **75–82** *Von des Feldtmarschalcks Ampt*: plukovník nad jízdou, jezdecký soud podle špýrského výnosu 1570, spory,
  zajatci, policie a tržní řád v ležení, předvojová korouhev (Rennfahn), pochody, rozbíjení ležení, stráže, pícovací
  řád, přechody řek a lodní mosty, šikování k bitvě, kořist, obléhání (berennen), zvědové a průvodci, kontrola stavů
  podle přehlídkových seznamů, přejímání vzdaných měst, jeho „Gerechtigkeit“.
- **82–83** *Vom Vntermarschalck*: zástupce maršálka, stížnosti venkovanů, heslo, proviantní tržiště; maršálkův profous.
- **83** *Rumormeister*: jízdní hlídky proti výtržnostem a „vymetání truhel“, vztah ke kapitánu justice.
- **83–88** *Oberster Zeugmeister*: dělostřelectvo s vlastním profousem a azylem, šancmistři, šancíři, mostmistři, lodní
  most (i z kožených člunů), puškaři, havíři a horní mistři na podkopy, cestmistři, dělostřelečtí koně (8½ zl.), vozkové a
  zvedači, jednotné ráže, kartuše, pytle s vlnou, zbraně a prach, ohňostroje a moždíře, nárok na děla a zvony, návrh
  na zvláštní pluky „pracovních“ knechtů (4 zl., hákovničáři +½ zl., příplatek 2 bacny = 6 kr. denně).
- **88–89** *Wagenburgmeister / oberster Wagenmeister*: bojové vozy s dvojitými hákovnicemi ve vozové hradbě,
  falkonetky, pořadí vozů po plucích, zařazování opozdilců.
- **90–93** *Der oberst Proviantmeister*: komis vs. svobodný přísun, sazby dodávek městům, skladiště, pece a pivovary,
  propočet (100 000 úst × 3 libry denně; 2000 centů chleba denně, 1000 vozů na 10 dní – výpočet sedí), ochrana
  markytánů, nákup obilí od vojáků, ruční mlýnky, příděly (1 libra masa, 2–3 libry chleba, ½–1 máz vína), zásoby pro
  tažení nepřátelskou zemí (pražený oves, suchary). Kapitola pokračuje na str. 94.

## Sporná místa
1. **081** „Man wolle sich dann gemeyner Beuten gebrauchen / oder jeder was er kriegt / behalten.“ → „leda by se
   rozhodlo, že kořist bude společná, nebo že si každý ponechá, co ukořistí“ (s poznámkou). Smysl „es sei denn“ není jistý.
2. **081** „verhelt den Sturm mit den Reisigen … daß sie abstanden / vnd mit Stürmen“ → „při útoku zajišťuje okolí jízdou …
   aby sesedli a útočili s ostatními“ (verhalten = hlídat, zadržovat; abstanden = absteigen).
3. **086** „ein Schneller vnnd zween Knecht“ (na 8 koní na vozku) – ve skenu jasně *Schneller* (OCR „Schweller“); přeloženo
   podle glosáře „zvedač“, i když zde jde spíš o pomocníka u povozu.
4. **092** „nach eim sondern künstlichen Muster / so mit Gewicht zugericht“ (ruční mlýnky) → „opatřených závažím“ +
   poznámka; význam nejistý (pohon závažím, nebo přesně stanovená váha).
5. **089** „sonderlich auff den Capitan der Justicien bescheiden ist / wie oben vermeldet“ – kapitola o kapitánu justice
   je až na str. 94; „oben“ se patrně vztahuje k str. 77 (kde jsou mistři vozové hradby podřízeni maršálkovi). Ponecháno
   bez poznámky.
6. **085** „mit neundthalben Gülden besoldt“ – 8½ zl., poznámka uvádí „zřejmě měsíčně za koně“ (nejisté).
7. **076** „vnd für sich Forderung der Parteyen“ → „když si strany předvolá před sebe“.

## Terminologická rozhodnutí
- **Feldtherr** = „vojevůdce“ podle kniha.yaml, **bez `{}`**: glosář řadí tvar *Feldherr* pod „válečný pán“, ale Schwendi
  oba pojmy odlišuje („auff den Kriegsherrn / vnd sein Feldtherrn“, str. 75). Doporučuji v knižním glosáři oddělit
  *Feldtherr/Feldherr* → „vojevůdce“ (nebo dát *Feldherr* do `bez_odkazu` pro tuto knihu).
- **Kriegsrähte / Kriegsraht** (rada jako sbor) – glosář má jen „válečný rada“ (osoba); přeloženo „válečná rada“ bez `{}`.
- **Paß** u řek = „přechod“ bez `{}` (glosář: průsmyk); u zemských průsmyků (74–75, 80) `{Pässen}`, `{Päß}`.
- **Führer** (str. 81) = průvodci znalí cest, ne hodnost „vůdce“ – bez `{}`.
- **Kundtschafft** (80, zprávy) bez `{}` (glosář: svědectví); *Kundschafften* (81, zvědové) → `{}` zvěd.
- **Hauffen** – kde jde o šik/houf `{Hauffen}` = šiky; kde o vojsko obecně („nach anzahl deß Hauffens“) bez `{}`.
- **Bestallung** ve smyslu výše žoldu (88) bez `{}`; **Ladungen** (nálože), **Model** (vzor), **Freyheit** (azyl) bez `{}` –
  glosářová hesla mají jiný význam (odměrka nálože, licí forma, výsada).
- **Junckern** = „junkři“ (glosář junkr).

## Návrhy do glosáře (tvar → český termín)
| tvar | cs | kategorie | pozn |
|---|---|---|---|
| Feldtoberst, Feldtobersten | polní hejtman | velení | doplnit tvary s *dt* |
| Feldtherr, Feldtherrn, Feldtherre (jen schwendi) | vojevůdce | velení | odlišit od *Kriegsherr* |
| Capitan der Justicien, Capitan de Iusticia | kapitán justice | soudnictvi | nové tvary |
| Auffbott | zemská hotovost | organizace | Aufgebot, postupné svolávání („das erst, das ander, das dritt“) |
| Defensiffkrieg | obranná válka | strategie | |
| Landtvolck, Landtvolcks | zemský lid | organizace | tvar s *dt* |
| Mercatanter, Mercatantern, Mercatander | markytán | tren | nové tvary |
| Prouiand, Prouiandplatz, Prouiandplätzen | proviant / proviantní tržiště | proviant | tvary s *d* |
| Schantzbauren | šancíř | delostrelectvo | tvar s *-bauren* |
| Falckonetlin | falkonet | delostrelectvo | tvar s *ck* |
| Haggenschützen, Hakenschützen | hákovničář | zbrane | |
| Verstrickung | vazba na slovo | soudnictvi | zákaz opustit místo pod přísahou |
| Gelübd / in gelübd nemmen | slib | soudnictvi | propuštění na čestné slovo |
| Standgelt | stánkové | trh | poplatek za místo na tržišti |
| Streyffende Rott | výzvědná rota | pruzkum | |
| Vntergeschirrmeister | podvozmistr | tren | |
| Wegmeister, oberster Wegmeister | cestmistr | zenijni | |
| Brückmeister | mostmistr | zenijni | |
| Bergmeister | horní mistr | zenijni | vede podkopy |
| Muster Rodell | přehlídkový seznam | prehlidka | Musterrolle |
| Commißdiener, Vnterprouiantmeister | komisní služebník, podproviantmistr | proviant | |
| Lohsung | heslo | straz | tvar s *h* |
| Biscotten | suchar | proviant | |
| Kistenfegen | vymetání truhel | — | už je, jen ověřeno |

## Osoby a místa pro rejstřík
- Turci („Türcken“, str. 74) – obranná válka proti nim.
- Špýr – špýrský říšský výnos 1570 (str. 76, odkaz na řád jízdy od str. 119).
- „Welschen“ – Vlaši/Italové (str. 79); „die Alten“ – Římané (str. 79, poznámka o vyměřovačích ležení).

## Vady tisku/skenu
Žádné chybějící ani zdvojené strany. Kustody a signatury (K ij, K iij, L ij, L iij, M, M ij, M iij) vynechány; slova
přes hranici stran přesunuta: *sonder|lich* (73/74), *nech|sten* (74/75), *sonder|lich* (88/89), *Knech|ten* (93/94 –
patří na str. 94). Zjevné tiskové nepravidelnosti ponechány (*Des Feldtherrn* v nadpisu × *Deß* v rejstříku, *daß Läger*
str. 78, *Daß gebeuttet Viehe* str. 93).
