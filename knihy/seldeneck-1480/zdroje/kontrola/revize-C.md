# Revize – dávka C (fol. 101r–108v, sken 215–230)

Všech 16 stran (`101r` … `108v`) prošlo revizí a má `stav: zkontrolovano` (`overeno_clovekem: false`).
- `python -I nastroje/over_strany.py knihy/seldeneck-1480 101r … 108v --prisne`: 0 chyb, 0 varování.
- `python -I nastroje/over_glosar_odkazy.py knihy/seldeneck-1480`: OK, 0 nefunkčních odkazů.

## Přepis (`de`) proti Neubauerovi a rukopisu
- Všech 16 stran jsem porovnal se snímky `n100`–`n114` celé (ne jen namátkově), včetně nadepsaných písmen (`oͤrtterer`,
  `angaͤtt`, `wörde`) a hranic stran. **Pole `de` jsem neměnil**, protože jsem nenašel žádnou odchylku od edice.
- **102v/103r:** ověřeno v rukopisu (IIIF 2055393/2055394). Fol. 102v končí „…So orden yn den grest hauffen“, 103r
  začíná „zu dem erst[en] yglichem noch seiner zall…“. Hranice v datech („hauffen“ | „zu dem ersten“) je správná.
  Neubauer zde má marginálii „103r“ bez značky `//`.
- **108v/109r:** ověřeno v rukopisu (IIIF 2055405/2055406). 108v končí „hott jderman vff sich selbert so vill“, 109r
  začíná „acht vnd mit jme zu schaffen“. Souhlasí s daty.
- Snímky jsem po použití smazal.

## Opravy překladu (`cs`)
| Strana | Změna |
|---|---|
| 101r | „voj docela vytáhne“ → „voj celý vytáhne“; „Des wer jch euch verbonden“ nyní v podmiňovacím způsobu: „K tomu bych vám byl zavázán“. |
| 101v | „Abych tomu předešel a se o to postaral“ → „Abychom tomu předešli a byli na to připraveni“ (verkomen / versehen). |
| 102r | Napojení na 101v: „proti nepřátelům \| podnikat“ (dříve „jednat“, sjednoceno se 101r). „nechali v dobrém stát“ → „po dobrém nechali být“. „vyjel [z řady]“ → „vyjel [vpřed]“ (ausrucken – vyjet před ostatní, kteří se řadí „vedle vás a před vás“). |
| 102v | „Můžeš ji…“ → „Lze ji…“ (Man mags). Doplněn odkaz `{knecht}` (první výskyt na straně). **Napojení na 103r:** „seřaď jim jako první největší houf“ → „seřaď jim největší houf“; „jako první“ přesunuto na 103r, kde stojí „zu dem ersten“. |
| 103r | Začátek „jako první a každý [další] podle jeho počtu…“. „jemuž chceš“ → „komu chceš“. Odkaz `{knecht}` přesunut na první výskyt (`{knechten}`). „za houfem“ → „u houfu“ (an den hauffen). „pachole způsobí útěk, nejsou-li u nich“ → „pacholata dají podnět k útěku, nejsou-li u nich“ (shoda čísla). Poznámka 1 přepsána: druhá „alternativa“ byla ve skutečnosti další část věty. Poznámka 2 opravena: nejde o „hejtmany“, ale o povolané střelce a jejich pacholky. |
| 103v | „Potom mluv nahlas, ale takto“ → „A potom promluv nahlas, znovu takto“ (aber = opět, srov. 102v, 107v, 108v). Doplněn odkaz `{oberstenn hauptmans}`. „je-li houf či lidí mnoho“ → „je-li houf velký či lidí mnoho“. |
| 104r | „dát heslo“ → „ustanovit heslo“ (ein losung machen). |
| 104v | Slovosled na hranici stran; „a ti mají také dávat pozor“ → „a ať také dávají pozor“ (podmět není v `de` vyjádřen). |
| 105r | „jak se má zařídit, aby se dávala společná kořist“ → „jak se má ustanovit společná kořist“; „voj vydržuje“ → „vydržoval“ (geliffertt hott). |
| 106r | **„gegenn dem dorff“ přeloženo „k vesnici“** místo Neubauerova „od vesnice pryč“ (viz sporná místa); věta přestavěna („dává se jedna kráva tomu, kdo…“), poznámka 2 přepsána. „musíš se tam naučit“ → „můžeš se tam dobře naučit“. |
| 106v | „zařiď se statečnými lidmi …, aby byl nepřítel obhlédnut“ → „dej ho obhlédnout statečnými lidmi – nebo to udělej sám –“. |
| 108v | „a mohl-li by to odvrátit“ → „a kde by to mohl odvrátit“; „velká nepřístojnost“ → „velký nepořádek“ (vnfug); věta „Aby pak tentýž pán…“ (osamocená vedlejší věta) → „Tentýž pán … má pak pro ně poslat…“. **Napojení na 109r:** „má každý sám se sebou tolik“ → „má každý tolik“, protože 109r (dávka D) pokračuje „pozornosti a práce sám se sebou“ a dvojí „sám se sebou“ se opakovalo. |

Strany 105v, 107r, 107v a 108r jsem prošel větu po větě a nenašel jsem nic k opravě, takže jsem změnil jen stav.

## Terminologie a odkazy
- Kopí u jízdy (`spis`) je všude bez `{}`. `glenn` se v dávce nevyskytuje. `knecht` je všude přeložen jako pacholek a `knabe` jako pachole/pacholata. `zeuck`/`zeug` je voj bez `{}`. `banner` je korouhev, `fenlein` praporec, `rennfelein`/`renfelein` předvojová korouhev, `glid*` řada, `spicz` špice a `hauffen*` houf.
- „Jtem“ se překládá jako „Dále“. Vynechal jsem ho jen u krátkých výčtových odstavců (105v krávy, 106v čest a velení, 107v počty), což zadání povoluje.
- Falešné shody (thon, halten, schlagen, mitteln, basten, gesellen…) nemají odkaz.
- Oslovení syna je v tykání. Ve skupinových řečech se vyká podle `de`, s výjimkou „Du finst…“ na 102r, kde tyká i `de`.

## Sporná místa (k rozhodnutí člověkem)
- **106r** „so man die hertt kwe der hirt **gegenn dem dorff** vor den feinden jn die flucht bringt; vnd der die kwe … am
  ersten furrenndt, das sie nit in das dorff komen“. Neubauer to vykládá jako „vom Dorf weg“. Souvislost (jezdec stádo
  předjede, *aby se nedostalo do vesnice*) však ukazuje na „k vesnici“. Nyní je v CS: „když pastýři ženou stádo krav před
  nepřáteli na útěk k vesnici, dává se jedna kráva tomu, kdo krávy a stádo první předjede, aby se nedostaly do vesnice“.
  Pokud by se měl dodržet Neubauer, stačí v textu napsat „od vesnice“ a upravit poznámku 2.
- **103v** „Vnd rede alßdann lautt, **aber** also“. Překládám „znovu takto“ (aber = opět). Možné je i „ale takto“ ve
  významu „ovšem tímto způsobem“.
- **102r** „bis jnn jglichs wider gewarsam“ – „dokud nebude každý zase v bezpečí“ (s poznámkou). Smysl zůstává nejistý.
- **105r** „deß der rutt vnd die sach jst“ – „komu náleží velení i věc“ (s poznámkou o prutu jako odznaku moci).
  Výklad je nejistý a stálo by za to ověřit ho v Neubauerově glosáři.
- **106r** „danidenn jm land“ – „tam dole v té zemi“, v poznámce výklad „patrně Nizozemí“ (srov. 101r).
- **107r–107v** počty: 1000 koní = 7 ve špici a 7 řad před korouhví, 200 koní = 5 a 4, 100 koní = 3 a 4. Text neuvádí
  součty. Řady, které se rozšiřují o dva, dávají před korouhví jen asi 100 jezdců, zbytek jízdy se řadí za korouhví
  („glider-weiß“). Nic jsem nepřepočítával.

## Nejistá čtení
Nová nejsou. Místa uvedená ve zprávě přepisu („wörde“, „aht“ = číslice 8, „uns“ na 103v, „soll“ na 105r) jsem na
snímcích Neubauera ověřil a ponechal podle edice.

## Návrhy do glosáře (glosář jsem needitoval)
| id | cs | tvary (de) | kategorie | pozn. |
|---|---|---|---|---|
| palicsky-praporec | paličský praporec | doplnit **brennfelein** | útvar | 102v; teď je bez odkazu |
| predni-jezdec (nové) | přední jezdec | **vortraber** | služba | hlídka před vojem (104v); `nochtraber` vede na „zadní voj“, což je k obsahu jen přibližné – zvážit samostatné heslo „zadní jezdec“ |
| krajni-jezdec (nové) | krajní jezdec | **oͤrtterer** | služba | jezdci kryjící boky pochodujícího voje (104v) |
| heslo | heslo | doplnit **heimlich losung, heimliche losung** (tajné heslo) | služba | 104r |
| pokrik (nové) | válečný pokřik | **geschrey** (jen ve významu pokřik) | služba | 104r „Burgunde“; jinde geschrey = křik |
| rennkwe (nové) | předjezdecká kráva | **rennkwe** | kořist | 105v–106r; vysvětlení je teď v poznámce na 106r |
| zaopatreni (nové) | zaopatření | **lifferung, geliffertt** | zásobování | 105r, 106r |
| hejtmanstvi | hejtmanství | **hauptmanschafft** | hodnost | 103r, 106v (teď bez odkazu) |

## Osoby a místa pro rejstřík
Friedrich ze Seldenecku (101r, adresát), Hans ze Seldenecku (101r „dein bruder“, podle Neubauera), Nizozemí (101r; snad
106r), Vlašsko (106r), Burgundsko (pokřik 104r), sv. Jiří (104v, 105r), Panna Marie (104r, 104v, 105r), Říše (105v).
