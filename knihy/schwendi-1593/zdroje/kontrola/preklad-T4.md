# Překlad – dávka T4 (str. 54–73, skeny 64–83)

Stav: všech 20 stran `prelozeno`, `overeno_clovekem: false`.
`over_strany.py … --prisne`: 0 chyb, 0 varování; `over_glosar_odkazy.py`: 0 nefunkčních odkazů.
Originál: OCR BSB, každá strana porovnaná s celým skenem (šířka 1200 px), sporná místa ve výřezech.

## Obsah
- **Von den Belägerungen der Stätt vnd Vestungen** (pokr. 54–63): kdy se do obléhání pouštět (ne v zimě, jen s dostatkem děl, munice a šancířů), oběhnutí a uzavření města, výzva ke vzdání, průzkum, stavba šancí a kavalírů, mosty přes vodu, rozmístění děl (bořiče hradeb, kartouny, jednotná ráže), ohňostroj z moždířů, boj o kontreskarpu, odvodnění a přemostění vodních příkopů, turecké „navršování“ násypu, podkopy a odstřely bašt, organizace útoků.
- **Von Ergebung der Plätz** (63–64): nabádání ke vzdání (listy, heroldi, uplácení), druhy kapitulací, plenění a jeho omezení, zacházení s dobytým městem.
- **Abziehen vor einer Vestung** (64): jak vést neúspěšný odchod od pevnosti.
- **Von den Beuten in Schlachten vnd Stürmen** (64–65): právo na kořist, podíly důstojníků, společná kořist, správci kořisti, co náleží válečnému pánovi a co vojevůdci.
- **Von Besatzung vnd Fürsehung eines Platzes / gegen der Belägerung** (65–73, pokračuje na 74): obrana místa – posádka, přísaha, měšťané, vypálení předměstí, proviant (chléb po 2 librách), puškaři, stráže losované na lístky, požární opatření, výpady, obrana příkopu a parkánu, odhalování podkopů, protiminy a kavalíry za baštami, přepažování průlomů; obranná válka jako výhoda slabšího.

## Terminologická rozhodnutí
- **Feldtherr = vojevůdce** (podle `kniha.yaml`), **bez `{}`**. Sloučený glosář má tvar *Feldherr* u hesla **válečný pán** – v Schwendim by to bylo věcně špatně, protože autor *Kriegsherr* (panovník) a *Feldtherr* (velitel v poli) důsledně rozlišuje („soll der Feldtherr … bey dem Kriegsherrn anhalten“, 54). Na str. 54 je k tomu poznámka. **Návrh:** v `knihy/schwendi-1593/glosar.yaml` přidat výjimku – *Feldtherr, Feldtherrn* → nové heslo „vojevůdce“ (nebo dát *Feldherr* pro tuto knihu do `bez_odkazu`).
- *Feldtoberst / Feldtobersten* = polní hejtman. Glosář zná jen *Feldoberst* (bez -dt-), proto jsou `{}` jen u tvaru *Feldoberst* (56).
- *Wehren* v opevňovacím smyslu = „obranná postavení“ (bez `{}`, protože glosář má *Wehren* → zbraň). Kde jde o zbraně (kapitulace, 63, 65, 66), je to „zbraně {Wehren}“.
- *Katzen* = kavalíry (vyvýšená dělová postavení; tisk 71: „Cauallieri oder Katzen“). Glosář má *Katzen* → kočka (obléhací stříška), *Katz* → kavalír. Proto bez `{}` a s poznámkou (56, 71).
- *Regiment* (64: „vnter den Bürgern das Regiment bestellen“) = správa, bez `{}` (glosář: pluk).
- *Hauffen* (62) = „šiky {Hauffen}“ podle glosáře; *Finantz* (67) = „finty“ podle glosáře.
- *Streych / Streychen / Streychwehren* = boční obrana / boční obranné stavby (glosář).
- *Entsatzung* = vyproštění (glosář zná jen *Entsatz*), na str. 56 ve smyslu „podpora, záloha šance“ (poznámka).

## Sporná místa a odchylky tisku
- 58: *Aber die die Feurkuglen* – zdvojený člen v tisku, ponecháno, poznámka.
- 58: *ein Krieges oder Feldtherre* – porušený tvar (asi *Kriegs- oder Feldtherr*), ponecháno, přeloženo „válečný pán nebo vojevůdce“, poznámka.
- 58: *Contrescarpey* (tisk), dál *Contrescarpen* – ponecháno, poznámka.
- 58: *mit Schlögen* – ve skenu ověřeno *Schlögen* (= Schlägen, výbušné nálože).
- 61: *die Währen* (sken) místo *Wehren* – ponecháno, poznámka.
- 64: *die Satt nicht anzuzünden* – tisková chyba za *Statt*, ponecháno, poznámka.
- 66: *Etwaun* (tisk) – ponecháno.
- 70: *wiewol zu Muht massen* (= zu Muthmaßen, „jak lze předpokládat“) – ponecháno ve dvou slovech jako v tisku.
- 60: *grünen Wällen* – přeloženo „zelené otýpky“ (*Wellen* = fašiny); možné je i „drny“ – poznámka. Ke kontrole.
- 59: *grosse Entschüttung vom Geschütz* – přeloženo „velká palebná podpora z děl“ (doslova „vyproštění“), poznámka.
- 70: *vmblauffende Wehr auff dem Graben* – „obíhající obranné postavení na okraji příkopu“ (předchůdce kryté cesty), poznámka. Ke kontrole.
- 71: *Becken … mit Nadlen an Seiten vberspannen … Trummen mit Würfflen* – způsoby, jak zjišťovat podkopy; výklad v poznámce.
- 63: *sondem* v tisku (sken) přepsáno *sondern* – zřejmě porušená ligatura.

## Ověřeno ve skenu (výřezy)
- 54: OCR „22.“ = *ꝛc.* → „etc.“; první řádek bez odsazení → `pokracovani`.
- 58: *versetzen* (OCR „verschen“), *Feldtherre*, *Contrescarpey*, *Schlögen*.
- 58/59: *zu ero-* dole na str. 58 je kustoda, text začíná na str. 59 slovy *zu erobern*.
- 61/62: *Et-|wan* – slovo přesunuto celé na str. 62; 73/74: *sonder-|lich* patří na str. 74 (není v dávce).
- Odstavce na stranách 64, 68, 71 a 72 navazují z předchozí strany (první řádek bez odsazení).
- Iniciály: *WAnn* (63), *DA* (64, 66), *MIt* (65).

## Návrhy do glosáře
| id | cs | de (tvary) | kategorie | pozn |
|---|---|---|---|---|
| vojevudce (výjimka knihy) | vojevůdce | Feldtherr, Feldtherrn | úřad | v Schwendim velitel v poli, odlišný od *Kriegsherr* |
| polni-hejtman (doplnit tvary) | polní hejtman | Feldtoberst, Feldtobersten | úřad | tvary s -dt- chybí |
| bocir-hradeb (doplnit tvar) | bořič hradeb | Maurbrecherin | dělo | tvar *Maurbrecherin* chybí |
| kavalir (doplnit tvary) | kavalír | Cauallieri, Katzen (jen v této knize) | opevnění | *Katzen* = kavalír, ne kočka |
| vyprosteni (doplnit tvary) | vyproštění | Entsatzung, Entsetzung | obléhání | |
| korist / spravce-koristi (doplnit tvar) | správce kořisti | Beuttmeister | úřad | |
| proviantmistr (doplnit tvar) | proviantmistr | Prouiandmeister | úřad | |
| proviant (doplnit tvar) | proviant | Prouiand | zásobování | |
| val (doplnit tvary) | val | Wahl, Wähl, Wählen, Wahll | opevnění | |
| podkopavani (doplnit tvar) | podkopávání | vntergraben | obléhání | |
| ochranny-stit (nové) | ochranný štít | Schirmmäntel, Schirmmänteln | obléhání | pohyblivá stříška/štít z prken či proutí |
| utocny-stit (nové) | útočný štít | Sturmmäntel, Sturmmäntelen | obléhání | rozložitelná stěna z prken opřená o val |
| obkladni-zed (nové) | obkladní zeď | Futtermaur | opevnění | |
| kasemata (nové) | kasemata | Casematten | opevnění | |
| obranna-valka (nové) | obranná válka | Defensiffkrieg | strategie | Schwendiho koncept pohraničních pevností |
| zatlouct (nové) | zatlouct dělo | vernaglen | dělostřelectvo | hřeb do zátravky |

## Osoby a místa pro rejstřík
Žádné jmenované osoby ani místa. Věcně: Turci (*Türck*, způsob obléhání – str. 54, 59, 63), vlašští stavitelé pevností (*Welsche Bawleut*, 70).
