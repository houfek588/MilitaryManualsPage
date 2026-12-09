# Překlad B04 – Albrecht, Kriegsordnung 1555, fol. 10 r – 18 v (skeny 65–82)

Všech 18 stran má `stav: prelozeno` a `overeno_clovekem: false`. Německý text jsem přepsal paleograficky ze skenu (výřezy ×2).
`over_strany.py --prisne`: 0 chyb, 1 varování (014v, blok 3 – krátký závěrečný řádek „Ende der besatzung“ s doplňkem v závorce,
tedy v pořádku). `over_glosar_odkazy.py`: ve stranách dávky nezůstal žádný nefunkční odkaz.

## Obsah
- **010r–010v** – Konec obrany hradu: smolné obruče proti otýpkám v příkopu, kůlový plot, slepé příkopy za průlomem, ježky, jámy
  před branami, průchody prorážené ve zdech. Závěrečná věta (010r→010v) vybízí, aby se postup řídil uvážením znalců.
- **010v** – Kapitola (úr. 2) „Wo man aus getrangter noth auff geben must …“: kdy smí posádka v nouzi společně odtáhnout, nejlépe v noci.
- **011r–013r** – Kapitola (úr. 2) „Wie man mit ehren abziehen soll …“: vyjednávání o vydání (volný odchod se zbraněmi, vrácení
  uschovaného majetku), nevydávat pána na milost a nemilost, rytířské zajetí, závazky zajatce a přemožitele, výkupné nejvýš
  třetina jmění, odvoz cenností pro válečného pána, zničení děl a prachu, tajný noční odchod s hesly, bubeníkem a praporečníkem.
- **013r–014v** – Kapitola (úr. 2) „Volget hernach der kriegsleuth proint [?] vnd freiheit“: útočný měsíc a měsíční žold, kořist,
  právo zbrojmistra na děla, prach a koule, výkup ukořistěného praporce, odměna posádce, která obléhání odolala, „zvonové právo“
  dělostřelců, privilegia válečného pána (výkup uschovaných statků za třetinu nebo pětinu hodnoty), mravní závěr o pořádku
  a kázni. Strana 014v končí řádkem „Ende der besatzung“.
- **015r** – Nadpis oddílu (úr. 1) „Stadt vnd Regiment der arclarey …“ a obsah oddílu (osm bodů: nejvyšší polní zbrojmistr,
  poručík, pokladník, úřady, profous, puškaři, náklady).
- **015v–017r** – Tři „regimenty“ (jízda, dělostřelectvo, pěchota) pod nejvyšším polním hejtmanem, polní maršálek a jízda, tři
  profousové a jejich pravomoci, rozdělování proviantu, proč tři složky potřebují jedna druhou.
- **017r–017v** – Kapitola (úr. 2) „Wie der Kriegsrath besetzt werden soll …“: složení válečné rady, náklady rozdělené na třetiny
  (třikrát 100 000 zl.), úvod k řádu dělostřelectva (patnáct druhů děl).
- **018r–018v** – Nadpis (úr. 2) „Nun volget hernach alles geschutz …“, podnadpisy (úr. 3) „Folgen die ersten acht geschlecht der
  mauerbrecherin“ a „Das erste geschlecht“: 8 šarfmecí (váha, potah, střelivo na 8 dní, vozy, koně, pacholci, puškaři,
  pomocníci, měsíční náklady, plocha k rozmístění).

## Hranice stran (věta přes hranici)
- 009v→010r: 009v končí celým odstavcem, 010r začíná novým (iniciála S).
- 010r→010v: věta pokračuje („… in ider besatzung / | so die noth voraugen …“), na 010v je `pokracovani: true`.
- 011v→012r („Soll derselbig vber tausent gulden | nit geschetzt werden“), 012v→013r („soll ie bey der weil | mit kleinen
  streichlen die trumel ruren“), 016v→017r („einen obersten | principal“), 017r→017v („sein zal / mass / vnd form / | haben“),
  018r→018v („vnd man gibt auff ein | pferdt des tags ein ort“) – všude `pokracovani: true`.
- 018v→019r: 018v končí celým odstavcem, 019r začíná nadpisem „Volget das ander geschlecht“. Doporučuji pro něj stejnou úroveň 3
  jako u „Das erste geschlecht“ (018r).

## Nejistá čtení (de + důvod)
- 010r „gestriffelten seilern“ – čtení i význam nejisté (rozcuchané, roztřepené provazy?); „hengt sich“ (spíše než „heugt“).
- 010r „in ein gewelb auf einen hauffen werffen“ – čtení „gewelb“ pravděpodobné, smysl stažený (uložit do zásoby v klenbě).
- 011v „nit verdeidingen mugen“ – „nit“ i „mit“ jsou paleograficky možné. Zvolil jsem „nit“ kvůli souběžnému „auch nit“
  v následující větě. „verdeidingen“ (= verteidingen, vyjednat) by se dalo číst i jako „verdridingen“.
- 012r „darob“ (může být i „daros“).
- 013r nadpis „der kriegsleuth proint [?] vnd freiheit“ – rukopis zřetelně „proint“ (či „preuit“). Podle 011v („die priuilegien
  vnd freiheit“) jde patrně o zkomoleninu slova „privilegia“. V de je proto „[?]“ a v cs „výsady“ s poznámkou.
- 015r „Nemlich Schanzmeister“ – kaligrafické N připomíná R („Reuplich“), čtení „Nemlich“ dává smysl.
- 015v „dan er ist erblich einer der vordersten kriegs Reth“ – „erblich“ (dědičný maršálek) je pravděpodobné, alternativou je „ordenlich“.
- 016r „die soll der strauss [?] der Ritterschafft“ – rukopis má zřetelně „strauss“ (nebo „frauss“). Podle 015v jde o profousa
  rytířstva, nejspíš je to písařská chyba. V cs je „[profous] rytířstva“ s poznámkou.
- 016r – kulatá závorka otevřená před „Das doch ein ieder profos …“ se v rukopisu nezavírá (vyznačeno v poznámce).
- 012v „herr / herr / herr / stich todt“ – válečný pokřik, „herr“ chápu jako „her“ (sem), přeloženo „Sem, sem, sem!“ s poznámkou.

## Výpočty (018r–018v) – všechny ověřeny, souhlasí
- 33 + 6 = 39 koní na hlaveň a lafetu. 30 ran × 8 dní = 240 koulí. 240 : 16 = 15 vozů. 16 koulí × 100 lb = 16 c. 30 vozů × 4 = 120 koní.
  39 + 120 = 159 koní.
- 159 × ¼ zl. × 30 = 1192½ zl. 159/8 × 3 ≈ 60 pacholků × ¼ × 30 = 450 zl. 2 × 16 + 3 × ¼ × 30 = 54½ zl. Celkem 1697 zl. ✓
- 8 děl: 8 × 39 = 312 koní, 1920 koulí, 120 + 120 vozů, 960 koní, celkem 1272 koní, 16 puškařů, 24 pomocníků, 8 × 1697 = 13 576 zl. ✓
- Plocha: 7 × 7 prutů na dělo. Pro 8 děl čtverec o straně 2 „Sel“ (provazce = 10 prutů, chełmińská míra), tj. 400 proti 392
  čtverečním prutům, což je věcně konzistentní.
- Zkratky jednotek jsem ponechal v de jako „c.“ (Centner, psáno značkou) a „lb.“ (Pfund). V cs je „centů“ a „liber“.

## Terminologická rozhodnutí
- Regiment ve smyslu samostatné velitelské složky (jízda, dělostřelectvo, pěchota) překládám jako „zřízení“ bez odkazu
  (glosář má Regiment = pluk, a to tu nesedí). Poznámka je na 015v.
- Stadt (vnd Regiment) = „stav“ (glosář: stav ← Stadt).
- Kriegsrath jako sbor = „válečná rada“ (bez odkazu), členové kriegsrethe / kriegs Räthen = „váleční radové“.
- kriegsrecht (013r) = válečné právo / obyčej (nároky válečníků), proto ne „soud“ podle glosáře. Odkaz jsem nedal.
- Herr oder knecht (011v), knecht u koní (018v) = pacholek bez odkazu (glosář knecht = voják).
- Schafft praporce (013v) = žerď bez odkazu (glosář Schafft = lafeta/pažba).
- trumenschlager / tromenschlager = bubeník bez odkazu. Glosář řadí „trumenschlager“ pod heslo „buben“ a „Trommenschlager“
  pod „hudba“, což je pro osobu nevhodné (návrh níže).
- Ende der besatzung (014v) – závěrečný řádek oddílu jako `odstavec` (ne nadpis).
- 014v: pod textem je slabá kresba tužkou (snad postava nebo zvon), která zjevně nepatří k textu. Uvedl jsem ji jen v poznámce,
  blok `obrazek` jsem nezakládal.

## Odstraněné nefunkční odkazy → návrhy do glosáře (tvar → heslo)
Tyto tvary rukopisu glosář nezná, proto jsem `{}` odstranil. Po doplnění glosáře je lze vrátit.
- arclarey → dělostřelectvo (kniha.yaml ho uvádí jako závazný tvar, v dávce se vyskytuje 15×, nejdůležitější doplněk)
- schloss → hrad (heslo „hrad“ zřejmě chybí, viz kniha.yaml: Schloss = hrad)
- peuth → kořist; articelbrieff → artikulní list; schanz → šance; doppelsöldt → dvojitý žold
- Veldt marschalch, veldt marschalch, feldtmarschalch → polní maršálek; kriegs Reth, kriegsrethe → válečný rada
- obersten Veldtprofosen → profous; Stadthalter → místodržící; geschirmeister → vozmistr; Veldtwundtarzt → ranhojič
- schanzpauren hauptman → hejtman (resp. šancíř); Reisigen zeugk, reysigen zeugk → jízda; veldtzugk → tažení
- Scharffe metzen, scharffe metzen → šarfmece; mauerbrecherin → bořič hradeb; Ernholt → herold; Trumeter → trubač; malafiz → hrdelní věc
- blindt graben → příkop (nebo nové heslo „slepý příkop“)
- Nová hesla: handtlanger → **pomocník (puškařský)**, kat. osoby/dělostřelectvo, pozn. „pomocník puškaře u děla, placený
  denní mzdou (zde 1 ort denně)“; Reiffen (Feuerreifen) → **smolná obruč**, pozn. „obruč ovinutá koudelí a hadry napuštěnými
  smůlou a sírou, házená zapálená na útočníky“ (srov. smolný věnec); welholz / wellholz → **otýpka (fašina)**; Sel (Seil) →
  **provazec**, míra = 10 prutů; Rutte → **prut**; gestreiffelte seil (?) nenavrhuji.
- Úprava hesel: trumenschlager / tromenschlager / Trommenschlager přesunout pod nové heslo **bubeník** (místo „buben“ a „hudba“).

## Osoby a místa pro rejstřík
Žádné jmenované osoby ani místa v dávce nejsou (jen obecně „keyser, Konig, fursten“, „Got der almechtig“).
