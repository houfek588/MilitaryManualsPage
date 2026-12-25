# Zpráva o překladu – dávka S1 (023v–025v)

Všech 5 stran (`023v`, `024r`, `024v`, `025r`, `025v`) přepsáno, přeloženo a nastaveno na `stav: prelozeno` (`overeno_clovekem: false`).
- `over_strany.py knihy/whitehorne-1573 023v 024r 024v 025r 025v --prisne`: **5 stran, 0 chyb, 0 varování**.
- `over_glosar_odkazy.py knihy/whitehorne-1573`: v dávce S1 hlásí pouze 2 navrhované tvary do stávajících hesel glosáře (`{Gonpoulder}` na `023v`, `{Saltepeter}` na `025r` a `025v`).
- Text byl přepsán ze snímků PDF (`p/<id>_1..3.jpg`) a nejasná či drobná písmena byla ověřena v IIIF (`tmp/S1/<id>.jpg`, šířka 1600 px; u `025r` je IIIF lehce rozostřený, takže rozhodující byly ostré PDF pruhy).

## Obsah a předloha
- `023v`: hranatý nadpis úrovně 1 `[Of Saltpeter and Gunpouder]` / `[Ledek a střelný prach]`, nadpis kapitoly bez čísla (sladěn s obsahem na `051r`), rozprava o povaze ledku v rámci nauky o čtyřech živlech (lékaři, střelný prach, chlazení vína v Itálii, pálení se sírou).
- `024r`: antické *nitro* (Plinius, kniha XXXI), přírodní vs. umělý ledek, výběr a zrání hnojné země, zkouška chutí, základní vybavení a zázemí (kotle, pece, kádě, dřevo, vápno, dubový popel, budova u vody).
- `024v`–`025r`: usazení kádí na trámy, otvory a filtrování (plátno, metla, sláma), míchání či vrstvení země se směsí nehašeného vápna a dubového popela, louhování vodou ve třech proplachovacích fázích a třídění výluhů podle chuti.
- `025v`: soustředění výluhu, první zavařování v mosazných kotlích na třetinu, usazování v obručové nádobě, druhé vaření a přidávání vody z popela, vápna a skalního kamence (*roche Alum*) proti vzkypění pěny.
- Celý úsek 023v–025v je anglickým převodem Vannoccia Biringuccia (*De la pirotechnia*, Benátky 1540, kniha X, kap. 1), nikoli Tartaglii (Tartagliovy listy `037r`–`038v` pojednávají o historii a úloze tří složek prachu). Uvedeno jednou poznámkou na `023v`.

## Hranice stran (`024v → 025r` a `025v → 026r`)
- **`024v → 025r`**: přes hranici je rozděleno slovo `thicke-` | `nes` (kustoda `nes`). Podle pravidel bylo slovo `thickenes` přesunuto celé na začátek `025r` (`024v` končí `… you maie put firste a spanne`, `025r` začíná `thickenes of yearth in the bottome of the tubbe …`). Český překlad je rozdělen ve stejném místě věty (`… můžeš dát nejprve na píď` | `tlustou vrstvu země na dno kádě …`).
- **`025v → 026r`**: ověřeno na `025v_3.jpg`, `025v.jpg` (IIIF) a `026r_1.jpg`. Přes tuto hranici **není rozdělené žádné slovo**: `025v` končí `… whiche in a little while you shall see it alaie, bothe clere` (kustoda `and`), `026r` začíná `and faire, and of an azur colour:`. Česká návaznost na `026r.yaml` byla ověřena: `025v` končí `… a za malou chvíli uvidíš, že opadne, čirá`, na což `026r.yaml` plynule navazuje `a pěkná, azurové barvy.`

## Nejistá čtení (ověřeno v PDF i IIIF)
- `023v`, nadpis: v tisku `hovve` → přepsáno `howe` dle pravidla `VV/vv → W/w`; pilcrow `¶` před nadpisem vynechán.
- `023v`, ř. 17: `sottill` – dlouhé `ſ` (bez příčky napravo, srov. `salte` a `finding` o řádek výš), nikoli `f`.
- `024v`, ř. 1: `Then` po dvojtečce `vse:` – první písmeno má poškozenou levou horní část, ale výškou a oblým tvarem odpovídá velkému švabachovému `T` (`Then`).
- `024v`, ř. 2 a 11: `soo` – zřetelná ligatura `ꝏ` (`ſꝏ`); naopak na ř. 9 `goe` jsou samostatná `o` + `e` (nikoli ligatura `ꝏ`).
- `024v`, ř. 5–6: `.50. or .60. or .100,` (za `100` je v tisku čárka místo tečky), `caul-dernes`, `capacetie` – potvrzeno v IIIF.
- `024v`, ř. 19: `clothe` – litera `t` je v tisku slabě otištěná a v PDF připomíná `i`, v IIIF je horní příčka patrná.
- `025r`, ř. 6: `rewe` (dobová varianta `row`, vrstva/řada) – na PDF pruhu `025r_1.jpg` zřetelně `rewe`.
- `025v`, ř. 9 a 15: `.ij.` (dvě) – římská číslice `ij` s tečkami před i za, potvrzeno v IIIF.
- `025v`, ř. 29: `remeedie` – zřetelná ligatura `æ` (`ee`), přepsáno `remeedie`.

## Tiskové chyby a omyly předlohy ponechané v `de`
- `024r` (živé záhlaví, mimo text): `Eol.24` místo `Fol.24`.
- `024r`, ř. 7: `the best is founde Macedonia:` – chybí předložka `in` (v `cs` přeloženo „v Makedonii“, vysvětleno v pozn. 2).
- `024r`, ř. 9: `minerable` – tisková chyba za `minerall` (v `cs` „nerostného původu“, pozn. 2).
- `024v`, ř. 28: `twoo pares` – tisková chyba za `twoo partes` (v `cs` „ze dvou dílů“, pozn. 1).
- `025r`, ř. 26: `finding the firste yearthe full of substaunce` – věcný omyl překladatele oproti souvislosti i italské předloze (*la prima acqua*, „první voda“). Ponecháno věrně v `de` i `cs` („první zemi“) s pozn. 1.

## Sporná místa
1. `023v`: `flower, that groweth oute of newe walles` → „z výkvětu, který vyrůstá z nových zdí“. Dobové *flower* označuje krystalický výkvět soli/ledku; slovo „výkvět“ je přesné i srozumitelné.
2. `023v`: `sottill sharpenesse` → „pronikavou ostrost“. Možné i „jemnou ostrost“ (lat. *subtilis* ve smyslu pronikavé jemnosti chuti).
3. `024r`: `a saye` (`To minde too haue a saye`) → „udělat zkoušku“ (elize z *assay*, zkouška).
4. `024v`: `ende of a brome` → „konec metly“ (mohlo by znamenat i větvičku janovce, angl. *broom*, it. u Biringuccia *scopa*, tedy metla/koště z proutí či vřesu; „metla“ odpovídá obojímu).
5. `025v`: `so that it haue aboute the .ij. third partes, and make it faire and softlie to boile so much till it come to one thirde part, or there aboutes:` → „tak aby sahala zhruba do dvou třetin [kotle], a nech ji zvolna a mírně vařit tak dlouho, až ubyde na jednu třetinu nebo přibližně tolik.“ Hranatá závorka `[kotle]` vyjasňuje elipsu originálu.
6. `025v`: `you muste take three partes of Oke asshes, and one of lime, and moreouer, in euerie hundrethe pounde waighte of water, there muste be dissolued fower pounde of roche Alum: and when the cauldron boileth, take of the sayde water` → v anglickém textu chybí mezikrok, že z popela a vápna se připraví louhová voda, v níž se rozpustí kamenec; přeloženo věrně podle Whitehorna a vysvětleno stručně v pozn. 1 (navazuje i na pozn. 1 na `026r` o *acqua maestra*).

## Návrhy do glosáře (doplnění tvarů v `en.yaml`)
| id | cs | tvary k doplnění | výskyt v S1 |
|---|---|---|---|
| `ledek` | ledek | `Saltepeter` | `024v`, `025r`, `025v` |
| `strelny_prach` | střelný prach | `Gonpoulder` | `023v` |

Nová hesla v dávce S1 nejsou nutná (pokud by se pro celou část o ledku a ohňových dílech zavádělo heslo `kamenec`, lze zvážit `roche Alum` z `025v` spolu s `allome` z `026r`).

Osoby a místa pro rejstřík: Plinius (`Plinie`, `024r`), Itálie (`Italye`, `023v`), Makedonie (`Macedonia`, `024r`).
