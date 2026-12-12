# Revize – dávka J (str. 161–179, skeny 173–191)

Všech 19 stran má přepis zkontrolovaný proti skenu HAB (celá sazba v rozlišení 2000 px, sporná místa ve zvětšených
výřezech) a prošlé `cs`, terminologii, poznámky a nadpisy. Všechny mají `stav: zkontrolovano` a `overeno_clovekem: false`.
`over_strany.py … --prisne`: 19 stran, 0 chyb, 2 varování (172 „fein auffrichtig“, 174 „fein ordentlich“ – správné
čtení, nejde o chybu OCR). `over_glosar_odkazy.py`: v dávce 0 nefunkčních odkazů (3 nefunkční jsou na str. 129, 135
a 188 v jiných dávkách).

## Opravy přepisu `de`
| strana | bylo | nyní | pozn. |
|---|---|---|---|
| 165 | Nun sage / was achtet man | Nun sagt / … | tisk má „sagt“ (zvětšený výřez); cs „Řekněte nyní“ |
| 167 | Reissig vnd andere; Schiessens vnd Schadens | … vnnd … | tisk má zkratku vñ → vnnd |
| 168 | in das Wasser / vnd drüber | … vnnd drüber | vñ |
| 170 | Zerschellung / vnd Rissz; das Ort vnd der Grab | … vnnd … | vñ |
| 171 | Orten vnd Vortheilen; tieff vnd breyt | … vnnd … | vñ |
| 173 | breyt vnd weyt | breyt vnnd weyt | vñ |
| 174 | Blendung / vnd zugleich; versamlet | vnnd zugleich; versammlet | vñ; „versam̃let“ s nadtržením |
| 175 | tragen vnd machen; vnd darauff lange Balcken | vnnd … | vñ |
| 178 | sprengen / vnd dieselbige | … vnnd … | vñ |
| 179 | vergleytet / vnd gehalten | … vnnd … | vñ |

Ostatní přepis odpovídá skenu: letopočty Anno 49 (171, 173, 177) a 52 (175), „Schatteau Conte“ (antikva),
marginálie (Gemeiner Knecht Verschwerung, Nohtwendigst …, Wasser kan man nicht entrahten, Mangel an Wasser …,
Brunnen abgraben, Wassergraben außlassen, Fliessende Wasser abzuwenden, Mercke, Blendung wie zu machen, Nota ×2,
Was ein Schantz sey, Schantzkörbe, Heymlich Gesicht …, Trommeter …, Gefangenen …). Ověřil jsem i odstavce
a hranice stran: 162/163 („zu geben.“ je dvouslovná kustoda, text patří na 163), 165/166 („an-|ders“ celé na 166),
169/170 („Schies-|sen“), 172/173 („nachge-|setzter“), 176/177, 178/179 – všude v pořádku.

## Opravy překladu `cs` (příklady)
- **Hauffen = vojsko** (podle zadání): 161 nadpis „Trén poraženého **vojska**“, „v nepřátelském **vojsku**“; 163 „obou **vojsk**“.
- **Wehr/Wehren = hradby** (bez odkazu), dříve „obranná díla“: 169 (poznámka o Wehren zrušena), 170, 174 (nadpis
  „Střelba na hradby a stavění kavalírů“), 175, 176, 177, 173 („aby to z nepřátelských hradeb nebylo poznat“).
- **Kundtschafft = vyzvědy** (170): „střelba, která se opírá o dobré vyzvědy, jak jsou uvnitř postaveny hradby“.
- **Lauffschantzen = přibližovací zákopy {Lauffschantzen}** (170, 172 včetně nadpisu LXXXII, 178), vlastní poznámky
  s výkladem zrušeny (vysvětluje heslo aproše).
- Nové odkazy do glosáře: {Trossz} 161, {Ranzonen} v nadpisu 161, {Belägerung} a {Pässz} 166, {Mauwerbrecher}
  a {Artalarey} 170, {Artalarey} 171, {Wollnsack} 172, {Trommenschläger} a {Ranzion} 179; {Graben} na 166 přesunut
  k prvnímu výskytu.
- Odkazy na chybějící vyobrazení (171, 172, 173) mají jednotnou poznámku „Tisk zde odkazuje na vyobrazení, které
  v exempláři HAB (240.30 Quod. (2)) není.“
- 161 „opatrováni lépe než ostatní“ → „těší lepšímu zacházení“; „K tomu je často jeden od druhého odkoupí“ →
  „Navíc je často jeden od druhého odkupuje“.
- 162 nadpis „Jak zůstat ležet na bojišti …“ → „Setrvat na bojišti, obvázat raněné a pohřbít mrtvé“; doplněno
  „[vyčkat], dokud nebudou pohřbeni mrtví“ a „[mělce]“ (mehrer Zeit also, daß … herauß kratzen).
- 166 „vodovody“ → „prameny svedené do města nebo pevnosti“ (Brunnen, so zur Statt … geleytet); „vodu nepotřebnou“ →
  „nepoužitelnou“ (vnnütz).
- 167 „Jako s tímto prvním, tak se … odvádí voda“ → „Jako tímto prvním, tak stejně i druhým, třetím atd. novým
  příkopem se má odvádět voda“.
- 168 rozbitá věta „tam, kde na to nepřítel musí nechat [vodu] být“ → „a to tam, kde to nepřítel musí nechat být“.
- 173 „nemohli si na něj z pušek počíhat“ → „nemohli po něm z pušek vystřelit“ (mit Rohren darnach pirssen).
- 176 „co jí bylo vykonáno“ → „co způsobila“; poznámka „kurtz hievor“ zpřesněna (s. 168).
- 178 „her her“ přeloženo jako útočný pokřik „Vpřed, vpřed!“ místo „[poplachem], jako by se blížilo vojsko“ (viz
  sporná místa).

## Sporná místa (k rozhodnutí)
| strana | originál | současné řešení | návrh / pozn. |
|---|---|---|---|
| 178 | „mit einem neuwen vnnd frischen **her her** / wann sie kaum einen vorüber meynen“ | „novým a čerstvým pokřikem ‚Vpřed, vpřed!‘, právě když se obránci domnívají, že jeden [poplach] sotva přešel“ + poznámka | Druhé písmeno prvního „her“ je ve skenu poškozené, ale slovo je zjevně „her“. Výklad jako pokřik „her her“ (sem, sem = do útoku) opírám o „so her jr lieben Brüder“ na s. 160. Starší výklad „Heer her“ (vojsko sem) uvádím v poznámce jako méně pravděpodobný. |
| 166, 172, 173, 178 | **Schar** („hinder der Schar“, „auff die Schar vnd Stattgraben“, „längst der Schar hin“) | „okraj příkopu“ + poznámka (výklad nejistý) | Pravděpodobně dolnoněmecké *Schar/Schaar* = břeh, okraj (srov. angl. shore), tedy vnější břeh příkopu (kontreskarpa). Ponechat, případně ověřit v DWB. |
| 161 | „**Den alten** war gebräuchlich / sich lösen mit seiner Besoldung“ | „U starých bylo zvykem …“ + poznámka | Na 180 stojí „Die gewöhnliche Ranzion war in Vorzeiten eines Monatliche Besoldung“. „Den alten“ tedy znamená „za dřívějších časů“, ne „staří lancknechti“. Navrhuji „Dříve bývalo zvykem …“ a poznámku zkrátit s odkazem na [[180]]. |
| 165 | „käme einen auch der Mangel sänffter an / da nicht das / so man gern hett / sondern der Brauch mangelt.“ | řečnická otázka + poznámka | ponechat |
| 175 | „Anno 52. … **Schatteau Conte**“ | poznámka: pevnost neztotožněna | Číslice 5 má tvar ſ, ale čtení „52“ je jisté. Pevnost ověřit (kandidáti na francouzsko-nizozemském pomezí 1552). |
| 176 | „hinder den Blendungen **Rast schlagen**“ | „bubnuje ‚na odpočinek‘“ + poznámka (výklad nejistý) | ponechat |
| 177 | „wider zu **vertarssen**“ | „zasypat zeminou“ + poznámka | ponechat (čtení jisté) |
| 179/180 | konec 179: „… nesmějí – i když jim žold s každým měsícem přesto dál běží –“; 180: „konat žádné tažení {Zug} ani stráž“ | věta navazuje | Hranice je v pořádku. „gehet /“ je na 179 jen kustoda, v `de` na 180 správně. |

## Nejistá čtení
- 178 „her her“ – poškozené písmeno v prvním slově (viz výše).
- 186/174 „vnd freyer“ (pod iniciálou D) – nadtržení nad „vn“ není vidět, ponecháno „vnd“.
- 175 „Anno 52“ – tvar číslice 5 (jisté).

## Hranice dávky
- Začátek: str. 160 (jiná dávka) končí kapitolou LXXI, str. 161 začíná nadpisem LXXII – bez přechodu, v pořádku.
- Konec: 179 končí „… mit dem Monadt fort“ (kustoda „gehet/“), 180 začíná „gehet / keinen Zug noch Wacht thun.“
  Česky 179 „… i když jim žold {Besoldung} s každým měsícem přesto dál běží –“ → 180 „konat žádné tažení {Zug} ani
  stráž {Wacht}“. Navazuje.

## Návrhy do glosáře (knihy/kirchhof-1602/glosar.yaml)
| id | cs | de (tvary) | kategorie | pozn |
|---|---|---|---|---|
| okraj příkopu | okraj příkopu (kontreskarpa) | Schar | opevnění | 166, 172, 173, 178; výklad ověřit |
| kavalír | kavalír | + Katzen (výjimka pro kap. LXXXIV–LXXXVII) | opevnění | {Katzen} dnes vede na „kočka“, proto u Katzen odkaz chybí |
| trojlístek | trojlístek (sestava šancovních košů) | Kleeblat, Kleeblettern | opevnění | 171 |
| šancíř | šancíř | + Schantzbäwerlein | tvar | 171 (zdrobnělina) |
| průlom ve zdi | průlom ve zdi | Mauwerbruch, Mauwrenbrüch, Mawrenbruch | opevnění | 175–177 |
| bílá hůlka | bílá hůlka | weisse Stäblein | reálie | 161; pozor, „Stäblein“ v glosáři vede na „soudní hůl“, proto bez odkazu |
| slavnostní salva | slavnostní salva | Frewdenschüß | reálie | 162 |
| ranhojič | nejvyšší ranhojič | Oberste Feldtscherer | hodnost | 164 |
| buben | (přejmenovat) | Trommenschlaher | – | heslo „buben“ má tvar bubeníka, zvážit sloučení s „bubeník“ |

## Osoby a místa (rejstřík)
- Boulogne-sur-Mer (Bolonien, Bolonia), obléhání 1549: s. 171, 177
- Pourtoul am Meer (pravděpodobně Le Portel), „ob Cales“ (Calais), 1549: s. 173
- Schatteau Conte, pevnost na flanderském pomezí, 1552: s. 175
- Francouzi (přibližovací zákopy): s. 173
