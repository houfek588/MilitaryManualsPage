# 3. revize – Solms 1559, dávka K3E (`3-055v`–`3-067r`, 24 stran)

Strany: `3-055v 3-056r 3-056v 3-057r 3-057v 3-058r 3-058v 3-059r 3-059v 3-060r 3-060v 3-061r 3-061v 3-062r 3-062v 3-063r 3-063v 3-064r 3-064v 3-065r 3-065v 3-066r 3-066v 3-067r` (konec Třetí knihy: recepty na prach, ledek, síra, uhlí, milíř).
Sousedé `3-055r` a `4-erb-solms` jen čteny; návaznost sedí. Pracováno jen s `de` v YAML; `de`, struktura, `stav` a `overeno_clovekem` beze změny.

Kontrola: `over_strany.py … --prisne` → 24 stran, 0 chyb, 1 varování (`3-059v` blok 2: skutečné *fein* „jemný“, falešně pozitivní);
`over_glosar_odkazy.py` → 0 nefunkčních odkazů.

## Přehled změn po stranách

| Strana | Změny |
|---|---|
| `3-055v` | doplněn `{finger}` (prst – míra). |
| `3-056r` | odstraněn duplicitní `{Büchsen Puluer}` (heslo prach už odkázáno `{Puluer}`); pozn. 3 (*Zendel*) zkrácena. |
| `3-056v` | věta o zkoušce prachu přestavěna podle smyslu: „Nebyla-li hmota správně odvážena … a chceš-li to zkusit, zapal“ → „Chceš-li zjistit, zda hmota nebyla špatně odvážena a zda v ní není příliš mnoho …, zapal prach na kameni“; odstraněn duplicitní `{Puluer}`. |
| `3-057r` | *wenn es daruff regnet / so brennt es fast* „a když na něj zaprší, hoří prudce“ → „a i když na něj prší, hoří prudce“ (recept na prach odolný dešti); „3 feniky váhy kafru“ → „kafru na váhu 3 feniků“ (jako 055v); odstraněn duplicitní `{quertlin}` (heslo čtvrtka už odkázáno `{vierling}`). |
| `3-057v` | nadpis *ein Puluer zu dem stein* „ke kamenné kouli“ → „k dělovému kameni {stein}“ (heslo `kamenna-koule`); interpunkce „;[^3] Kdo“ → „.[^3] Kdo“; odstraněn duplicitní `{Büchsen Puluer}`; „jak je níže dále psáno“ → „jak je popsáno dále“. |
| `3-058r` | „dej do děla a pevně je nabij“ → „a pevně nabij“ (nejednoznačné zájmeno). |
| `3-058v` | „vtlač jej do hrnců“ → „nasyp“ (*rür es in … häfen*); *zeug* „ta látka“ → „hmota“ (jednotně v dávce). |
| `3-059r` | odstraněn duplicitní `{Büchsen Puluer}`; pozn. 1 (*sack vnder ein sauber geschirr*) přepsána stručně. |
| `3-059v` | drobná interpunkce. |
| `3-060r` | nadpis „Jinak jak čistit ledek jiným způsobem“ (zdvojené) → „Ještě jiný způsob, jak čistit ledek“; „nebyl vyčištěn dostatečně na náležitý stav“ → „není vyčištěn tak, jak má být“. |
| `3-061r` | dlouhé souvětí rozděleno; „nech vychladnout, a ledek se srazí“ → „nech vychladnout a ledek ztuhne“. |
| `3-061v` | souvětí rozděleno. |
| `3-062r` | doplněn `{finger}`; pozn. 3: z *Vitriolum Romanum* odstraněno nejisté „(zelená skalice)“ – „římská skalice“ bývá v pramenech i skalice modrá. |
| `3-062v` | *Sal siluestrum* „skalní sůl“ → „divoká sůl“ (doslovně, v souladu s pozn. 1); „ochutnej ji ústy“ → „ochutnej ji“. |
| `3-063r` | *dauon … steht geschriben* „Proto je níže i výše psáno“ → „O tom je níže i výše psáno“ (*Proto* v tisku není); nadpis „jenž přece není na patřičný stav přečištěn“ → „který však není přečištěn a oddělen, jak má být“. |
| `3-063v` | doplněn `{finger}`; pozn. 1 zkrácena (zrušeny nesmyslné alternativy čtení); **nová pozn. 6**: *drei pfundt Salarmoniac* na 1 libru ledku – v obměně receptu na [[3-064r]] *drei lot* (pravděpodobnější). |
| `3-064r` | doplněn `{finger}`; „1 lot na 30 liber [prachu]“ → „[hmoty]“ (jako 063v *zeugs*). |
| `3-064v` | nadpis *harthebig* „nepoddajný“ → „tvrdý (*harthebig*)“ (postup shodný s *hartzepffig* na 059v); „řeřavý uhel“ → „žhavý uhel“ (jednotně). |
| `3-065r` | nadpis *mit einander sieden* „vcelku vařit“ → „vařit … spolu [s přísadami]“; „bílé skalice“ → „skalice“ (jednotně, druh nejistý); gramatika „ledek ubyl“ → „ledku ubylo“; *das er bloß vber den salpeter gehe* „aby ledek sotva zakrýval“ (chybný podmět) → „aby ledek jen tak zakrýval“ [ocet]; „ledek oddělený v tekutině“ → „ve vodě“ (*in dem wasser*). |
| `3-065v` | „sotva zakrýval“ → „jen tak zakrýval“ (*bloß bedeckt*). |
| `3-066v` | doplněn `{Daumen}` (palec). |
| `3-067r` | *eins hoch kürtzer oder lenger* „jedno kratší či delší“ → „všechna stejně dlouhá, ať kratší, či delší“; **nová pozn. 2** k nadpisu *zu molen vnd zu weissen* (snad *reissen* „kreslit“), poznámky přečíslovány. |
| beze změny | `3-066r` (verše i recepty v pořádku). |

Čísla a míry přepočteny: poměr dělení na vahách (058v, 4 : 1 : 1) sedí s poznámkou; ostatní recepty jen přepisují údaje tisku.

## Rozhodnutá stará sporná místa (revize2-kniha3-E)
1. **3-057r znaky ℥** – ponechány jako unce (paralela 055v, pozn. 2).
2. **3-053v/057r/058v *Salpartica/Salpratica/salpentica*** – v dávce (057r, 058v) dál nepřeloženo s poznámkou; bez skenu a dalšího výskytu nelze rozhodnout lépe.
3. **3-062r *gůt schwartz*** – ponecháno „sytě černý“ s pozn. 2 (čtení *schnell/starck* je jen domněnka).
4. **3-063r *gůt Essig*** – ponecháno „dobrá hmota“ s pozn. 1.
5. **3-066v/3-056r *Albran/Albram/Alber*** = topol – potvrzeno, sjednoceno (056r, 056v, 058r, 066v).

## Sporná místa k rozhodnutí
1. **3-062r *Camil*** – nepřeloženo (heřmánek? vápno?); přenášeno.
2. **3-062v** první odstavec (*als Sal siluestrum / salunien zeucht zu jm … so mann jn meret*) – v tisku porušený; přeloženo doslovně s pozn. 1. *so mann jn meret* „když se ho přidává“ – může jít i o rozmnožování ledku.
3. **3-055v** *Ich nim aber Zündtpuluer / vnnd netz das … mach … laß … leg* – CS celé v 1. osobě („navlhčím, udělám, nechám“); tvary mohou být i rozkazovací („navlhči…“). Ponecháno.
4. **3-061v × 3-065r** – týž postup: 061v *salarmoniac / vnd 6. pfundt Grünspan*, 065r *1. pfundt Salarmoniac / vnd 6. lot Spangrün* (na cent ledku). Rozdíl libra/lot ponechán podle tisku, bez poznámky – zvážit poznámku.
5. **3-065v** *leutter das gar wol* (o alembiku) – přeloženo „utěsni“ (alchymické *lutieren*), doslova „přečisti“.
6. **3-067r** *eins hoch kürtzer oder lenger* – nově „všechna stejně dlouhá, ať kratší, či delší“; jiné čtení „[na výšku] jednoho [muže]“.
7. **3-058v pozn. 5** – burel (*braunstein*) „užívaný mečíři při leštění“ – tvrzení nepodložené, zvážit zkrácení.

## Podezřelá místa přepisu
- `3-056v` *ein gepreste schwer* – smysl *ein gebresten wer*; pozn. 1.
- `3-057r` *den 12. ij. theil Kols* – zkomolené číslo; pozn. 3.
- `3-058r` *Quecksiber*, *geleschten Kalch* (smysl *vngeleschten*); pozn. 3, 4.
- `3-058v` *je 30. züge* (= *je zu 30. pfundt zeugs*); pozn. 4.
- `3-059v` *seige … den wein oder Essig aber das wasser* – *aber* za *oder*; pozn. 1.
- `3-060v` *werden dan die tropffen heiß* – paralela 060r *hart*; pozn. 2.
- `3-061v` *rechten Salpeter* – snad *rohen*; pozn. 1. *etli Centner* (*etlich*); pozn. 3.
- `3-062v` *er treugt* – snad *taugt*; pozn. 2.
- `3-063r` *gůt Essig* – snad *zeug*; pozn. 1. *Kauffleutch* za *Kauffleut* (bez poznámky).
- `3-063v` *drei pfundt Salarmoniac* (064r *drei lot*); pozn. 6. *Hafen sen* (= *aussen*); pozn. 4.
- `3-065r` *Klach* (*Kalch*), *nach* (*noch*), *Glaritzenstein*; pozn. 1, 3.
- `3-065v` *vndereinder*; pozn. 3.
- `3-067r` *zu weissen* (snad *reissen*), *zubrenneu*; pozn. 2, 3.

## Chyby struktury
Nenalezeny.

## Návrhy do glosáře
Chemická hesla z revize2-kniha3-E (salmiak, měděnka, skalice, kamenec, olověný klejt, sublimát, kafr, sanýtr, štetit, milíř) v glosáři dosud nejsou – návrh trvá. Navíc:

| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| `prst` (doplnit de) | prst (míra) | + `zwerchfinger` | miry | 065r *ein zwerchfinger* (dnes neodkazovatelné). |
| `hmozdir` (nové) nebo `bez_odkazu` | hmoždíř | Mörser (u lékárnického hmoždíře) | ostatni | *Mörser* dnes vede na `moždíř` (dělo) – homonymum ve 3. knize (056v, 057r, 057v, 058v, 066r); odkazy se proto nedávají. |
| `auripigment` (nové) | auripigment | Auripigmentum, Opriment | delostrelectvo | Žlutý sulfid arsenitý, přísada do trhacího prachu (055v, 057v). |
| `arzenik` (nové) | arzenik | Arsenicum, Arsenico, Arsenicum Album | delostrelectvo | 056v, 057r, 058r, 058v. |
| `atrament` (nebo do `skalice`) | atrament (skalice) | Atrament, Atrimentum | delostrelectvo | Konzervační přísada uhlí (066v, 067r). |
