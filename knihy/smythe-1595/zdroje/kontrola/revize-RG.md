# Revize RG – Smythe 1595, str. 153–187 (sken 176–210)

Všech 35 stran jsem porovnal se skenem (IIIF archive.org) a s TCP a všechny mají `stav: zkontrolovano`.
Žádná strana v dávce neměla `overeno_clovekem: true`.
Výsledek validace: `over_strany.py 153…187 --prisne` hlásí 0 chyb a 0 varování, `over_glosar_odkazy.py` 0 nefunkčních odkazů.

## Přehled oprav podle druhu (přibližně)

| Druh | Počet | Poznámka |
|---|---|---|
| Opravy `de` podle skenu | 2 | 175 „enemies; and that“, 179 „And therfore I say“ |
| Opravy YAML | 1 | 156, pozn. 4 nebyla zapsaná jako blok `\|-` a soubor proto nešel načíst – opraveno a ověřeno přes `yaml.safe_load` |
| Věcné opravy a zpřesnění `cs` | asi 25 | 153 (8 řad do hloubky), 155, 156, 158, 163 (zdvojení řad), 171, 172 (100 řad po 2 → 2 řady po 100), 176, 182 (obě podmínky, ne „jedna z“), 183, 184 (předloketnice se „uzavřou“, ne „sevřou“) aj. |
| Sjednocení terminologie | asi 60 značek | `{dimilaunces}`/polokopiníci, šik pik `{piques}` × pikenýři `{piquers}`, `{paces}`, bubeník `{drommers/drummers}`, trubač `{trompettor(s)}`, setniny `{bands and companies}`, „srovnat a sevřít“ (místo „zúžit“), „jednoduchý sled“, generálporučík bez „lord“ |
| Odstraněné nefunkční nebo nadbytečné `{…}` | 4 | 163 `{broade square}`, 170 `{trumpetor}`, 165 duplicitní `{Ensignes}`, 183 `{common wealth}`; 174 termíny přesunuty do nadpisu jako první výskyt |
| Poznámky (nové, přepsané, zrušené) | asi 20 | 156 (errata „motion“, Currier), 158 (Lord Lieutenant generall), 159 (crosbowes/crosbowers v nadpisu), 159/160 zrušeny duplicitní pozn. o dimilaunces, 162, 169 (dvacítky = 240/300 kroků), 171, 174, 176, 180, 183, 185, 186 |
| Párování | 0 změn | bloky odpovídají odstavcům tisku; návaznost 159→160, 180→181, 181→182 („wea-|pons“) a 187→188 je v pořádku |

## Tabulka stran

| Strana | Zásadní změny |
|---|---|
| 153 | „z 8 řad do hloubky v boku {flankes}“; závěr věty o účinku |
| 154 | „v polních bojích“ |
| 155 | Přeformulována věta o malém odporu mušket proti šípům |
| 156 | Odkaz na errata (ř. 17 „motion“) u správného místa; pozn. 4 Currier přepsána (a opravena kvůli YAML) |
| 157 | Jen stav |
| 158 | Generálporučík `{Lieutenant generals}` + vysvětlující poznámka (jednou v dávce); `{Coronels}`, `{drummers}`, `{trompettors}` |
| 159 | Nadpis: „crosbowes on horsebacke“ (TCP čte „crosbowers“) – poznámka; „polokopiníci {dimilaunces}“ |
| 160 | Přečíslovány poznámky; návaznost na 159 ověřena |
| 161–162 | „šik pik {piques}“ × „šik pikenýrů {piquers}“; 162 pozn. o čtenářsky přeškrtnutých číslech 100/5 |
| 163 | Zdvojení řad (6→12) přeformulováno; `{broade square}` odstraněno |
| 164–168 | „srovnat a sevřít“, „jednoduchý sled“, `{paces}`, `{dimilaunces}`; 165 „ŷ“ = that (ověřeno na skenu) |
| 169 | „12 nebo 15 dvacítek [kroků]“ + přepočet v poznámce |
| 170 | „full carrire“ ověřeno na skenu; nefunkční `{trumpetor}` odstraněno |
| 171 | Opraven odkaz na rukopis z r. 1585 (str. 175) |
| 172–173 | Opravena logika přestavby (2 řady po 100) |
| 174 | Termíny jízdních střelců v nadpisu; přepsána pozn. o výbojích Arabů, Turků a Tatarů |
| 175 | `de` „enemies; and that“ |
| 176–178 | Rejtaři `{Reistres}`, setniny `{bands and companies}`, přehlídky `{mustering}` |
| 179 | Nadpis úrovně 1 (začátek druhé části) ověřen; `de` „therfore“ |
| 180–181 | Stylistika; pozn. 2 na 180 přepsána (zákony z r. 1558) |
| 182 | „aby splňovali obě výše zmíněné podmínky“ (dřív chybně „jednu z“) |
| 183 | „vůči státu“; `{dimilaunces}`; poznámka o Tilbury zpřesněna, zrušena duplicitní glosa |
| 184 | Předloketnice „se daly kolem paže snadno uzavřít“ |
| 185 | Pozn. o „Ilet holed doublets“ označena jako nejistá |
| 186 | `{drommers}`; pozn. 5 (fencers/alehouse fashion) bez nedoložené citace z Certain Discourses |
| 187 | Ověřeno se skenem, bez změn textu |

## Sporná místa k rozhodnutí

1. **Currier** (156): „Curriers“ = „currier“ (OED: „a kind of light musket or harquebus“). Zpráva A9 (str. 191) ho však popisuje jako těžší ručnici. Návrh: v textu ponechat „currier“ a ve všech poznámkách v knize uvést totéž vysvětlení, tj. že přesný rozdíl od kalivru a arkebuzy není znám.
2. **forren inuasion** (178, 179): přeloženo jako „výprava do ciziny“, ale v kontextu domobrany může jít o „vpád nepřítele (z ciziny)“. Je potřeba rozhodnout jednotně za celou knihu.
3. **troupe = oddíl** (zadání) v pasážích, kde Smythe myslí jízdní „houf“ (A8). Ponechal jsem „oddíl“.
4. **Vzdálenosti útoku** (167 a 169): na 167 je 8–10 kroků cvalem a 15–20 tryskem, na 169 celkem 30 kroků (20 cvalem a 10 tryskem). Rozpor je u samotného Smytha, překlad ho věrně přebírá. Případně by šlo doplnit poznámku.
5. **Lord Marshall**: strana 152 (mimo dávku) má v marginálii „polní maršálek“, v dávce jsem ho neměnil. Zadání říká „polní maršálek“, tento tvar ale v glosáři není (proto ho nepíšu v `{}`).
6. **Sergeant trompettor / drummer Maior** (158): přeloženo jako „hlavní trubač“ a „hlavní bubeník“. Jiné hodnosti nejsou v glosáři.
7. **Ilet holed doublets** (185) a **milde or burnished white** (186, „milde“ = milled?): výklad v poznámkách je jen pravděpodobný.
8. **Sir John Peters** (187): ztotožněn se sirem Johnem Petrem (1549–1613, pozdější baron Petre) jen jako „patrně“.

## Návrhy do glosáře (glosář jsem neměnil)

- Doplnit tvary ke stávajícím heslům: `trumpetor` → trubač; `broade square`/`broad square` → široký šik; `dimilances` (tvar bez „u“) → polokopiník; `common wealth` → obec/stát (nové heslo?).
- Nová hesla:
  - `guidon` (Guidon, Guidons, guydon; praporec lehké jízdy)
  - `trysk` (Carrire, full carrire)
  - `opěrka kopí` (restes; pozor na kolizi s vidlicí)
  - `zagaj` (zagaias, Launcezagaias)
  - `vůdce` (Conductor)
  - `chránič předloktí` (bracer, bracers)
  - `gregesky` (Greygescoes)
  - `barchet` (Fustian)
  - `kabátec` (doublet, doublets, arming doublet)
  - `ocelová čepice` (steele cap)
  - `hlavní trubač` / `hlavní bubeník` (trompettor Maior, Sergeant drummer)
  - `polní maršálek` (Lord Marshall, Lord high Marshall)
  - `generálporučík` (Lord Lieutenant generall)
  - `currier`
  - `hrabství` (shieres, Shieres)
- Do rejstříku osob a míst:
  - Tilbury (ležení 1588)
  - Brentwood
  - Essex, Great Baddow
  - sir John Petre
  - hrabě z Leicesteru
  - Alžběta I.
  - Turci, Tataři, Arabové
  - Smythův rukopis z r. 1585
