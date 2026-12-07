# Revize – dávka D (058r–076v, sken 60–79)

Všech 38 stran je ve stavu `zkontrolovano`, `overeno_clovekem` zůstalo `false` (žádná strana neměla `true`).

Kontroly:
- `python -I nastroje/over_strany.py knihy/vega-1569 058r … 076v --prisne`: 0 chyb, 6 varování. Varování „nepoměr délek CS/DE“ na 061r, 063r, 066r, 066v, 067r a 069r jsou v pořádku: jde o krátké bloky, kde tisk píše čísla slovy a překlad číslicemi.
- `python -I nastroje/over_glosar_odkazy.py knihy/vega-1569`: 0 nefunkčních odkazů z 555.

## Přepis (`de`) proti skenu
Všechny strany jsem prošel proti skenům 60–79. Úplně jsem přečetl text kap. 47, všechny marginálie a čísla, rozdělená slova a čísla na hranicích stran, iniciály a obsah.
- Proti skenu jsem nenašel žádnou chybu, `de` jsem neměnil.
- Ve skenu jsem ověřil tyto údaje:
  - chybějící marginálie „pi. 31“ (063r);
  - tiskové chyby „arcazuzeros“ (063r), „quarenra“ (066v), „de de“ (069r), „dexatia“ (070r) a „dafecto“ (074r);
  - prohozenou foliaci: na 069r je vytištěno „71.“, na 071r „69“.
- U marginálie 066r „38[7?]“ je třetí číslice skutečně setřená a čtení [7?] zůstává. Marginálie „43“ je slabá, ale čitelná.

## Překlad – hlavní opravy
| strany | změna |
|---|---|
| 059v–069v (kap. 47) | **hilera = řada**: všechny výskyty „zástup“ v textu, marginálních vysvětlivkách i poznámkách s výpočty jsem převedl na „řada“. Vzory: „připadá na řadu {hilera} 23 [mužů]“, „po pěti v řadě“. `{hilera}` je při prvním výskytu na každé stránce. U pikenýrských odstavců jsem jednotně doplnil „[mužů]“. |
| 060v pozn. 1 | Výklad marginálií jsem přepsal pro řady. Pikenýři tvoří čtverec n × n. Arkebuzíři stojí na obou bocích po 3, resp. 5 mužích u každé z n řad a v týlu ve 3, resp. 5 řadách po n mužích: 3 × 3 × n = 9n, 3 × 5 × n = 15n, rohy se nepočítají. |
| 059v pozn. 1–2 | Odstranil jsem výklad „zástup × řada“. Nově zní: „kolik mužů v řadě, tolik řad“; „23 řad / 55 řad“. |
| 061v, 063v, 064r | Poznámky k početním chybám mají nově znění „pro šik o 25 / 31 / 35 řadách je třeba …“. |
| kap. 47 | „yra la orden / en la orden / por orden“ jsem přeložil „půjde sestava / v sestavě“ místo dřívějšího „v pořadí“. „Pořadí“ označuje sled, ne sestavu. |
| 059v | Opravil jsem „que huuiesse algunos mas …“ na „pak i kdyby jich bylo o něco více nebo méně“ (dříve souřadné „a bude-li jich“). Dále „como aqui va dicho“ = „jak je zde uvedeno“. |
| 061r | „los mandara ordenar al capitan“: [nejvyšší šikovatel] dá kapitánovi či praporečníkovi rozkaz, aby je tak sešikoval. Původní věta byla nejasná. |
| 058r | Doplnil jsem chybějící sloveso a uhladil větu: „Potom [půjde] každé tercio {tercio} zvlášť, prapory … pohromadě a s nimi vojáci …“. Doplnil jsem `{arcabuzeria}` a `{tercio}`. |
| 070v | „aby ho mohl nejvyšší šikovatel využít tak, že počet zaokrouhlí k nejbližšímu [uvedenému stavu]“ (dříve „těžit“). V nadpisu kap. 50 je doplněno `{bastimentos}`. |
| 071r | „vando general“ = „vyhláška pro celé vojsko“ (dříve „obecná vyhláška“). Doplnil jsem `{bastimentos}` a `{tercios}` a zkrátil poznámku o vando. |
| 071v–072r | **camarada = kamarádstvo** (dříve „družstvo“). **esquadra = desátka** (dříve „desátnický oddíl“), s `{esquadras}` a `{cabos de esquadras}` v tvaru podle `de`. Z poznámky jsem odstranil neověřený odkaz „srov. kap. 12“. „su principe“ = „panovníka“, „jornada“ = „tažení“. |
| 072v | Opravil jsem posun smyslu: „si no fuere a los que muy aficionados estan … les dara poco gusto“ = „komu nejde příliš o vojenské řemeslo, tomu bude toto pojednání málo po chuti“. Dříve stálo „kromě těch … málokomu“. |
| 073r | „es mas dado a dar orden como se ha de obrar con las armas“ = „spočívá spíše v udílení rozkazů, jak se má zbraněmi jednat, a v šikování pěchoty“. Dříve chybělo „dar orden“. „ingenios quales yo conozco“ = „nadaní lidé – a já takové znám –“. |
| 074v–076v (Tabla) | Všech 48 položek obsahu jsem sjednotil s aktuálními nadpisy kapitol (011v–070v). Všechny strany A–C měly už stav `zkontrolovano`. Shodu jsem ověřil skriptem: po odstranění `{}` a `[^n]` se liší 0 položek. Odkazy `{…}` jsem přeložil podle `de` obsahu, vždy při prvním výskytu na stránce. Nově je například `{guardia}`, `{posadas}`, `{tercio(s)}`, `{hileras}`, `{arcabuzeria}`, `{bastimentos}`. Zalomení položek 22, 33 a 44 přes hranici stran odpovídá tisku. Poznámky k tiskovým chybám obsahu zůstaly. |

## Sporná místa (k rozhodnutí)
1. **060r** „no pudiendo faltar muchos, ni sobrar, por la tercia parte dicha, y siendo las compañias referidas a ellas.“ Překlad zní „…[zachová-li se] zmíněná třetina a odpovídají-li jí setniny“. Zájmeno „ellas“ je v množném čísle a není jasné, k čemu se vztahuje (k počtům? k třetinám?). Možná varianta: „a jsou-li k nim [tj. k těmto počtům] setniny přizpůsobeny“.
2. **070r–070v** „…y para que por ella se entienda lo mejor y se pueda aprouechar el sargento mayor, juntando el numero a lo mas cercano.“ Věta je eliptická. Doplněk „[výpočet je tu uveden]“ je výklad; „ella“ chápu jako „la cuenta“.
3. **Nadpis kap. 42 (052v, dávka C) a obsah 076r:** „se puede hazer vanguardia & retaguardia“ je přeloženo „udělat [z kterékoli strany] čelo i týl“, bez odkazu. Glosář vede vanguardia = předvoj a retaguardia = zadní voj. Obsah se řídí nadpisem. Pokud se nadpis změní na „předvoj i zadní voj {vanguardia} {retaguardia}“, je třeba upravit i 076r.
4. **Nadpis kap. 2 (012r, dávka A) a obsah 074v:** „De como se han de preuenir para ver los bagajes“ je přeloženo volně „Jak se mají předem postarat o soumary“. Doslova by znělo „Jak se mají připravit k prohlídce soumarů / zavazadel“. Obsah se řídí nadpisem.
5. **Kap. 47, „a cinco por hilera“ u arkebuzírů:** výklad „po pěti v řadě“ (tj. pás 5 mužů vedle sebe na každém boku, v týlu 5 řad) souhlasí s čísly 15n. Pro týl je to ovšem jen implicitní, tisk to výslovně neuvádí.

## Nejistá čtení
- 066r marginálie „38[7?]“: třetí číslice je setřená. Text na 066v i výpočet dávají 387.
- 074v obsah kap. 9 „yr [a?] hazer“: poškozené místo, ponecháno.

## Návrhy do glosáře
| id | cs | tvary (es) | kategorie | pozn |
|---|---|---|---|---|
| desatka (doplnit pozn.) | desátka | esquadra, esquadras | jednotky | Pozn. je dnes jen německá („Corporal“). Doplnit: ve španělské pěchotě oddíl pod cabo de esquadra, asi 25 mužů. Pak by šlo zrušit poznámku na 072r. |
| rada (doplnit pozn.) | řada | hilera, hileras | jednotky | U Vegy „n por hilera“ = n mužů vedle sebe. Čtvercový šik pikenýrů má n řad po n mužích (kap. 47). |
| kamaradstvo (volitelně) | kamarádstvo | camarada, camaradas | jednotky | Skupina vojáků se společným kvartýrem a stravou, nejmenší jednotka pro dělení proviantu (071v–072r). Podle zadání zatím bez `{}`. |
| generalni-proviantmistr | generální proviantmistr | proueedor general | úřady | Královský úředník pro nákup a vydávání proviantu (071r). |
| vyhlaska (volitelně) | vyhláška | vando, vando general | služba | Podle zadání bez `{}`. |
| priplatek (volitelně) | příplatek | ventaja, ventajas | žold | Podle zadání bez `{}`. |

## Osoby a místa
- Francisco del Canto, tiskař v Medině del Campo (tiráž 076v).
- Medina del Campo (076v).
- Němci („tudescos“), obsah kap. 26 (075v).
