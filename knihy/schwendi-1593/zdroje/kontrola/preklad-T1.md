# Překlad – dávka T1 (titul, portret, verse, venovani-1–4, str. 1–13)

Všech 20 stran má `stav: prelozeno`, `overeno_clovekem: false`. `over_strany.py --prisne`: 0 chyb, 0 varování;
`over_glosar_odkazy.py`: v dávce žádný nefunkční odkaz. Originál přepsán z OCR BSB a každá strana porovnána se
skenem (skeny 3–9, 11–23; sken 4 jen přes `obrazky/portret-4.jpg`).

## Obsah
- **titul** (sken 3): titul „Kriegs Discurs / Von Bestellung deß gantzen Kriegswesens …“, Schwendiho tituly,
  komu je kniha určena, impresum (Frankfurt, dědicové Wechelovi, Claude de Marne a Johann Aubry 1593) a privilegium.
  Tiskařský signet zmíněn jen v poznámce.
- **portret** (sken 4): blok `obrazek` s popisem dřevořezu (Schwendi v polovičním obrnění s okružím, v průhledu
  jezdecká bitva a opevněné ležení s prapory s ondřejským křížem).
- **verse** (sken 5): latinská báseň „In imaginem Baronis Suendii“ (20 jambických senárů) – Apellés nedokázal
  zachytit ducha, památku Schwendiho uchovají Karel V., Maxmilián II., řeky jeho bojišť a Múzy. Podpis I. L. A. A.
- **venovani-1–4** (skeny 6–9): Löwenklauovo věnování Karlu st. ze Žerotína. Řekové, Římané a Byzantinci
  (Lev VI., Konstantin VII., Nikeforos II.) i současní Italové, Španělé a Francouzi (du Bellay, La Noue) mají válečné
  knihy, Němci žádné. Proto vydává Schwendiho rozpravu, aby vyhověl zájemcům a předešel padělku. Datováno ve Vídni
  7. 3. 1593. Celé věnování je v tisku jediný odstavec (venovani-2–4 mají `pokracovani: true`).
- **001–013**: hlavní nadpis „Kriegs Discurs.“ a kapitola **Vom Krieg vnd Kriegsherrn**. Rozum a čas řídí lidské
  věci a dobré i zlé vlády jsou dílem prozřetelnosti. Spravedlivé války jsou obranné (zvláště proti nevěřícím,
  úkol rakouských knížat), války o znovudobytí zemí a odčinění křivdy, pomoc spojencům a preventivní válka.
  Dále opatrnost před válkou (výčet podmínek na str. 8), rádci a jejich pohnutky, výhody velkých a malých států
  a průpovědi o štěstí a hře, míru a připravenosti. Rady k válce proti Turkům: nevystavovat se sultánovu
  hlavnímu tažení v poli, stavět pevnosti u průsmyků, válčit v zimě a pustošit pohraničí. Na konci jsou rady
  o výzbroji, péči o válečný lid, kázni a náboženství. Kapitola pokračuje na str. 14.

## Sporná čtení a rozhodnutí
- **verse**: kurzivní koncové *a* s kličkou je v tisku ligatura *æ*. Přepsáno *heroicæ, Musæ, nesciæ, hæ, sæcli*
  podle mluvnice (*Quas … hæ* vyžaduje plurál) a podle srovnání glyfů s *Sommia* (prosté *a*). Slovo *fœdere*
  přepsáno s *œ*, v tisku je stejný glyf jako *æ*. *Gradiuo* (OCR „Gradino“) potvrzeno skenem.
- **verse, *Arnates***: ztotožněn s Hornádem (Hernád) v Horních Uhrách. Je to pravděpodobné, ne jisté
  (poznámka to říká).
- **verse, šifra I. L. A. A.**: nejspíš Ioannes Leunclavius Amelburnus. Význam čtvrtého písmene nevím, v poznámce
  je to uvedeno jako nejisté.
- **titul**: tisk *Kilchoffen* a *Driberg* (kniha.yaml má *Kilchhoffen*, *Triberg*); v `de` ponechán tisk.
  *Andreæ* (Andree s ligaturou) čteno ze skenu.
- **venovani**: živé záhlaví „Vorred vber den / Kriegs Discurs.“ vynecháno jako záhlaví a zmíněno v poznámce.
  Nadpis úrovně 1 tvoří adresa „DEm Wolgebornen Herrn …“. *Lumnitz* jsem vyložil jako „nejspíš Lomnice
  u Tišnova“, ověřit. *nachzusetzen* (OCR „nachzusehen“) potvrzeno skenem.
- **str. 1**: nadpis úrovně 1 „Herrn Lazarussen von Schwendi / Freyherrn zu hohen Landssperg / etc. Kriegs Discurs.“
  sloučen do jednoho bloku, kapitola „Vom Krieg vnd Kriegsherrn.“ je úroveň 2. Odstavec na str. 2 začíná bez
  odsazení, proto je to `pokracovani`.
- **str. 4 a 5**: marginálie *1.* a *2.* (číslování druhů spravedlivé války) převedeny na poznámky. Podtržení na
  str. 4 a 6 i hvězdičky na okraji str. 9 jsou pozdější přípisky čtenáře a v textu nejsou.
- **str. 8**: „daß er jhme in die leng außharren möge“ – OCR „jhme“, sken spíš „jhnie“ (zkomolené m). Přepsáno
  *jhme*, přeloženo „takže ho dokáže při dlouhé válce přetrvat“ (podmětem je nepřítel).
- **str. 11**: „dest mehr“ – tisk má zkrácené *deſt*, ponecháno.
- **str. 12**: *vbergweltigen* je tisková chyba za *vberweltigen* (ponecháno, poznámka). „weil sie vnerbawen“
  přeloženo „protože nejsou pevně vystavěné“; možné je i „dokud nejsou vystavěné“ (poznámka). „der Feind Hilff“
  přeloženo doslova „pomoci nepřátel“ s výkladem v poznámce.
- **str. 13**: tisk *Krigsherr* (chyba) ponechán. „Kriegs vnd Feldtherr“ přeloženo „válečný a polní pán“, protože
  glosář vede *Feldherr* pod „válečný pán“, kdežto kniha.yaml má „vojevůdce“; vysvětleno v poznámce.
- **Regiment** v této kapitole skoro všude znamená vládu nebo stát (ne pluk). Překládám podle smyslu
  (vláda, stát, kázeň) a bez `{}`, protože odkaz by vedl na heslo „pluk“; vysvětleno poznámkou na str. 1.
  Obdobně *Häupter* = vůdcové, *Regenten* = vladaři, *das gemein Wesen* = obecná věc (res publica).

## Návrhy do glosáře
| tvar v tisku | český termín | heslo / pozn. |
|---|---|---|
| Feldtobersten | polní hejtman | doplnit tvar k heslu „polní hejtman“ (titul; nyní bez `{}`) |
| Frontier | pohraničí, hranice | nové heslo (z franc. *frontière*, opevněné pohraničí; str. 7, 12) |
| Entsatzung | vyproštění | doplnit tvar k heslu „vyproštění“ (str. 12) |
| Befehlsleut, Befehlhaber | velitelé | doplnit tvary k heslu „velitelé“ (str. 13; nefunkční i na str. 17 jiné dávky) |
| Praticken, practicieren | úklady | doplnit tvary k heslu „úklady“ (str. 8, 12) |
| Feldtherr / Kriegs vnd Feldtherr | vojevůdce | sjednotit glosář a kniha.yaml (glosář: válečný pán, kniha.yaml: vojevůdce) |
| Schlacht, Feldtschlacht | bitva, polní bitva | heslo chybí (kniha.yaml uvádí Schlacht = bitva) |
| Feind, Feindt | nepřítel | heslo chybí (kniha.yaml ho uvádí) |
| Schantz | vrh, šance (ve hře) | volitelně, str. 10 (poznámka na stránce) |

## Osoby a místa pro rejstřík
Osoby: Lazarus von Schwendi; Karel starší ze Žerotína; Hans Löwenklau (Johannes Leunclavius); Andreas Wechel
(dědicové), Claude de Marne, Johann Aubry; Apellés; Achatés; Karel V.; Maxmilián II.; Aelianus Tacticus; Polyainos;
Frontinus; Vegetius; Lev VI. Moudrý; Basileios I.; Konstantin VII.; Nikeforos II. Fokas; Guillaume du Bellay,
pán z Langey; François de La Noue; Pallas, Múzy, Mars (Gradivus).
Místa: Hohenlandsberg, Kirchhofen, Burkheim, Triberg, Kaysersberg; Horní Uhry; Frankfurt nad Mohanem; Vídeň;
Konstantinopol; Heidelberg (Bibliotheca Palatina); Náměšť, Rosice, Lomnice, Brandýs; řeky Šelda, Máza, Mosela,
Somma, Dunaj, Hornád, Someš, Tisa.

## Nejisté poznámky (k ověření)
- titul, pozn. 1: Schwendiho uherské výboje (Tokaj, Sátmár 1565) a lokalizace statků.
- verse, pozn. 3: Schwendiho účast na tažení na Sommu 1557 (Saint-Quentin).
- venovani-1: lokalizace Lumnitz = Lomnice u Tišnova.
- venovani-4: životopisné údaje o Leunclaviovi (Amelsbüren jako původ přídomku, smrt ve Vídni 1594).
