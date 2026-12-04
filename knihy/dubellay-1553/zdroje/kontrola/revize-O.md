# Du Bellay 1553 – revize dávky O (177v–190r)

26 stran (sken 353–378), všechny teď `stav: zkontrolovano`, `overeno_clovekem: false` beze změny.
`over_strany.py … --prisne`: 26 stran, 0 chyb, 0 varování. Odkazy do glosáře na stranách dávky: 109, všechny se napojí na heslo (ověřeno
funkcemi `over_glosar_odkazy.py`. Celý skript teď padá na `164r.yaml`, YAML chyba na ř. 16, cizí dávka, kterou upravuje někdo jiný).

## Originál (`de`)
- Všechny strany jsem porovnal slovo po slovu s OCR e-rara a rozdíly ověřil ve skenu (179r, 188v celé). Přepis od překladatele je správný. OCR
  má na mnoha místech „à“, ale tisk má „a“ bez přízvuku, takže `de` správně píše „a“. Text chybí jen tam, kde má být: živé záhlaví,
  signatury a kustody. Slova přes hranici stran jsou na správných stranách.
- Párování: tisk neodsazuje odstavce, proto má každá strana jeden blok s `pokracovani: true`. Výjimka je 179r: nadpis kap. VII (úroveň 2)
  a pak odstavec s iniciálou „QViconque“. Bez změn.
- Návaznost: 177r (dávka N) končí „…že si“, 177v začíná „nepovšimli“, takže to sedí. 190r končí „neměli mít“, 190v začíná „trpělivost“.

## Změny podle stran
| strana | změna |
|---|---|
| 177v | tranchees = zákopy {tranchees} (dřív příkopy) |
| 178r | vrchní vojevůdce → nejvyšší hejtman {chef general}; trén → zavazadla {bagage}; „velmi dobrý počet“ → „hojný počet“ |
| 179r | stylistika („mimo nebezpečí ze strany nepřátel“, „Dnes máme ve zvyku“) |
| 180r | bašty {bastions} a zákopy {tranchees} |
| 181r | trén → zavazadla {bagage}; vrchní vojevůdce → nejvyšší hejtman {chef general} vojska |
| 181v | malý příkop → zákop {tranchee}; „druhé [jízdní] roty“ |
| 182r | „svého vojevůdce“ (leur general) → nejvyššího hejtmana {general}; zákop {tranchee}, val {rampar}, bašty {bastions} |
| 182v | velitel dělostřelectva → **zbrojmistr** {maistre de l'artillerie}, nová pozn. 4 (velmistr dělostřelectva Francie); dělostřelci → puškaři {canonniers}; šancíři {pionniers}; příkopy → zákopy |
| 183r | „trubačů zmíněného vojevůdce“ → zmíněného generálního místodržitele („dudict general“ odkazuje na lieutenant general ve stejné větě) |
| 183v | příkopy → zákopy {tranchees} |
| 184r | zákopy {tranchees}, bašta {bastion}; nová pozn. 1 „flancs“ (boky bašt) |
| 184v | nejvyšší polní hejtman → nejvyšší hejtman {capitaine general}; velitel dělostřelectva → zbrojmistr {maistre d'artillerie}; vrchní správce financí {general des finances} |
| 185r | francouzští maršálové → maršálové Francie |
| 186r | vrchní vojevůdce → nejvyšší hejtman {chef general} [vojska]; „un tresbon chef general“ (obecně) → velmi dobrý vojevůdce; „tento hejtman“ → tento nejvyšší hejtman; pozn. 1 přepsána (bez „vrchního vojevůdce“) |
| 186v | **nejvyšší vachmistr → nejvyšší šikovatel** {sergens maieurs}; úsloví „faire le fault“ přeloženo znovu („Tak pro ně pak nikdy nebude nic příliš tvrdé, i kdyby šlo o nevyhnutelnou nutnost“), pozn. 3 zpřesněna |
| 187v | královský místodržitel {lieutenant du Roy} (podle glosáře totéž heslo jako generální místodržitel, `{}` jen u prvního výskytu) |
| 188r, 188v | „vojevůdce“ (le general, velitel francouzského vojska) → nejvyšší hejtman {general} |
| 189r | velitel dělostřelectva → zbrojmistr; dělostřelci → puškaři {canonniers}; šancíři {pionniers}; „bombardovat“ → ostřelovat |
| 189v | úřad velitele dělostřelectva → zbrojmistra {maistre d'artillerie}; vrchní správce financí {general des finances} |
| 190r | šancíři {pionniers} |
| ostatní | 178v, 179v, 180v, 185v, 187r: věcně v pořádku, beze změn textu (jen stav) |

## Rozhodnutí
- **Velitelé:** „chef general / capitaine general (de l'ost)“ a „general“ jako velitel francouzského vojska = nejvyšší hejtman. Obecný výrok
  (179r „l'industrie du general“, 186r „un tresbon chef general“) = vojevůdce. „general / chef general / capitaine general des pietons /
  de la cheualerie“ = nejvyšší hejtman pěších / jízdy. Odkaz `{}` dávám jen tam, kde tvar zná glosář.
- **maistre de l'artillerie = zbrojmistr** podle ZADANI_REVIZE (dávka P má na 197v totéž). Vysvětluje to poznámka na 182v.
- **tranchee = zákop** stejně jako v revidované knize I (057r–059r). fossez (179r) zůstávají příkopy.
- **quartier = čtvrť** (bez `{}`) stejně jako v revidovaných 057v–059r. Glosář má ale quartier = kvartýr (viz návrhy).
- Sporná místa z preklad-O.md: „en default de leur chef“ (186r) přeloženo „protože nad sebou nemají jiného velitele“, poznámka zůstává.
  „sans bouger le pied hors de France“ (188r) beru jako správné. Brignoles, Simon Romain, kancléř a velký štolba zůstávají v opatrných
  poznámkách.

## Dál sporné (k rozhodnutí člověkem)
- **177r (dávka N, needitováno):** v `cs` zůstává zakázané „vrchní velitel“ za „un chef general (s'il est des moyennement bons)“. Jde o obecný
  výrok, proto navrhuji „vojevůdce“.
- 179r „quelques **baricanes** & fossez“: „strže“ s poznámkou (Machiavelli „grotte“). Možná je i „barikády“, ale přirozenou hradbu dává
  smysl spíš terén.
- 186v „iacoit que ce feust un faire le fault“: nové čtení se opírá o zpodstatnělé „il le faut faire“. Ověřit.
- 188v „monseigneur le Chancellier qui est auiourdhuy“: François Olivier (od 1545) je nejistý. Za válek 1542–1544 byli strážci pečeti
  Montholon a Errault. Poznámka to uvádí.
- 189v „le grand Escuyer, qui est du iourdhuy“: Galiot de Genouillac († 1546) je jen pravděpodobný.
- Tiskové zvláštnosti ponechané v `de`: 184r „susdistes“, „ses rues“; 184v „se seront“; 187v „qu'elle pourroyent“, „ains que toutes choses
  tellement conduictes“ (chybí sloveso); 189r „plusieurs bon canonniers“; 189v „moyennent“.

## Návrhy do glosáře
| id | cs | fr tvary | kategorie | pozn |
|---|---|---|---|---|
| nejvyssi-hejtman (doplnit tvary) | nejvyšší hejtman | + chef general des pietons, general des pietons, general de la cheualerie, chef general de la cheualerie, capitaine general de l'ost | hodnosti | Tvary z 181r–186v. |
| kvartyr / ctvrt | čtvrť (ležení) | quartier, quartiers | ležení | Kniha I (057v–059r) i dávka O mají pro oddíl ležení „čtvrť“. Glosář má „kvartýr“. Sjednotit buď cs hesla na „čtvrť“, nebo text na „kvartýr“. |
| zbrojmistr (pozn.) | zbrojmistr | maistre de l'artillerie | hodnosti | Doplnit pozn.: u Du Bellaye velmistr dělostřelectva Francie, jeden ze čtyř hlavních úředníků vojska. |
| prisedici | přísedící | assesseur | úřady | Právník „dlouhého roucha“ při nejvyšším hejtmanovi: soud, edikty, korespondence, zásobování. |
| marsal-francie | maršál Francie | mareschal de France, mareschaulx de France | hodnosti | Podle ZADANI_REVIZE bez `{}`; heslo jen pro rejstřík. |
| bok-basty | bok (flanka) bašty | flanc, flancs | opevnění | 184r. |

## Osoby a místa pro rejstřík
- Osoby: Odet de Foix, vikomt de Lautrec (183v, 188v); Simone Romano „Simon Romain“ (178v); Pedro Navarro, hrabě z Oliveta (189v); Charles
  de Coucys, pán z Burie (189v); kancléř Francie (188v) a velký štolba (189v), nejmenovaní; František I. (185v).
- Místa: Brignoles, Kalábrie (178v); Neapol (183v, 188v); Pavia (185v).
