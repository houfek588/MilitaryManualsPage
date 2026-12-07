# Zadání revize – Diego de Salazar, Tratado de re militari (Alcalá 1536)

Platí vše ze `zdroje/ZADANI_AGENTUM.md` (přepis, bloky, obrazce, výstup) – přečti ho celé. Navíc přečti zprávu
překladatele své dávky `zdroje/kontrola/preklad-<dávka>.md` (sporná místa, nejistá čtení) a legendu značek ve
`zdroje/kontrola/preklad-B.md` (oddíl „Legenda značek“).

## Úkol
Strana po straně: (1) přepis `de` proti skenu (namátkově celé odstavce, vždy místa označená `[…]`, `[?]` a místa ze
zprávy překladatele; chybějící / přebývající slova, rozepsání zkratek, pravopis tisku), (2) věrnost a úplnost `cs`
proti `de`, (3) plynulost češtiny, (4) terminologie a odkazy podle tohoto zadání, (5) poznámky (věcná správnost,
stručnost), (6) obrazce: výřez je celý a popis odpovídá textu a legendě. Opravy dělej přímo; po revizi strany nastav
`stav: zkontrolovano` (`overeno_clovekem` zůstává `false`). Ukládej stranu po straně.

## Závazné sjednocení (rozhodnuto po překladu všech dávek)
- **Mluvčí:** blok promluvy začíná v `de` vždy **„(El duque.)“** nebo **„(Gran capitan.)“** (rozepsáno a sjednoceno bez
  ohledu na zkratku tisku – `(Duq.)`, `(Grã cap.)` …; skutečnou zkratku tisku do poznámky nepiš), v `cs` **„Vévoda:“**
  / **„Velký kapitán:“**. Dávky D a F mají „Duque. / Gran Capitan.“ bez závorek – převeď.
- **¶** do `de` nepiš (nový odstavec stačí); závěrečné řádky „Fin del libro …“ zůstávají samostatným odstavcem bez ¶.
- **Hodnosti:** capitan general = **generální kapitán** (ne „nejvyšší kapitán“); coronel (del batallon) = plukovník
  (bataillonu); cabo de batalla = **velitel oddílu** (ne „velitel bataillonu“); cabo de diez / cabo de esquadra =
  desátník; maestre / maestro de campo = **mistr ležení**; sargento general = **nejvyšší šikovatel**; barichelo =
  profous; alcayde = kastelán; alferez = praporečník.
- **Útvary:** capitania i compañia = **setnina**; batallon = bataillon; esquadron = šik; batalla = šik / hlavní voj /
  bitva podle smyslu (**bez `{}`**); cuerno / ala = **křídlo** (ne „roh“); auanguarda = předvoj; retaguarda /
  retoguarda = **zadní voj** – jde-li o zadní řady jednoho šiku, přelož „týl“ a `{}` vynech; fila / hila = řada;
  infante = pěšák, infanteria = pěchota; gente de armas / hombre de armas = kyrysník(ci); ordenança = **domobrana**
  tam, kde jde o Machiavelliho vojsko z vlastních poddaných; ve smyslu „řád, šik, sestava“ nebo o francouzských
  ordonančních setninách přelož podle smyslu **bez `{}`**; picas ordinarias / estraordinarias = řádné / mimořádné
  píky (bez `{}`); orden = sestava / řád (bez `{}`); carruajes = vozy (bez `{}`).
- **Zbroj a zbraně:** coselete = **půlzbroj** (ne „korzet“); celada = přilba; coraça = pancíř; gola / gorjal =
  nákrčník; braçales = **předloketnice**; greuas = holenice; arnes = zbroj; dardo = oštěp; lança / lançon = kopí;
  vallesta / ballesta = kuše; rodela = okrouhlý štít, rodelero / enrodelados / escudados = štítonoši (bez `{}`);
  pieça = dělo; cañon, serpentina, pedrero, colobrina, sacre, falconete = kanon, serpentina, kamenné dělo,
  kolubrina, sakr, falkonet.
- **Hudba a znamení:** atambor = buben / bubeník; pifaro = pištec; trompeta = trubka / trubač; vandera = prapor;
  estandarte, guyon = korouhev (guyon del general = generálova korouhev).
- **Opevnění:** caua / foso = **příkop** (ne mina!); muro / muralla = hradba; reparo = val; bestion / baluarte =
  bašta; reuellino = ravelin; torre / torrion = věž; casa mata = kasemata; sarrazinesca = padací mříž; estacada =
  palisáda; tronera / saetera = střílna; puente leuadiza = zdvíhací most; valladar = násep; recurso = retranšement
  (vnitřní ústupové opevnění – v `cs` „ústupové místo“ smí zůstat, s odkazem); mina / contra mina = mina / protimina;
  bateria = ostřelování (odkaz na baterie).
- **Míry:** legua = míle (poznámkou jednou: kastilská legua asi 5,5 km); braço = loket.
- **Obrazce:** písmeno P ve skupinách CPS / SPC legenda nevysvětluje – v popisu jednotně „P (legenda ho nevysvětluje,
  podle textu 19 v snad pištec nebo prapor)“. Značky, které v legendě chybějí (kyrysník, lehký jezdec, kušiník – „B“,
  „ll“, gotické „A“ apod.), uveď jako výklad podle textu s „patrně“.
- **Oslovení:** vuestra señoria, vuestra merced = Vaše Milost; vuestra magnificencia = Vaše Velkomožnost.
- Plukovník / kapitán apod. v `cs` malým písmenem, jména mluvčích „Velký kapitán“, „Vévoda“ velkým.

## Odkazy do glosáře
`{tvar}` jen u tvarů, které glosář zná – po revizi spusť
`python -I nastroje/over_glosar_odkazy.py knihy/salazar-1536` a nefunkční odkazy **ve své dávce** buď oprav na
známý tvar, nebo `{}` odstraň (glosář needituj; chybějící důležitý pojem navrhni ve zprávě). Tvar v `{}` musí
přesně odpovídat textu `de` dané strany.

## Výstup
`python -I nastroje/over_strany.py knihy/salazar-1536 <id …> --prisne` – 0 chyb. Zpráva
`zdroje/kontrola/revize-<dávka>.md`: co bylo opraveno (přepis / překlad / terminologie / poznámky, s příklady),
co zůstává sporné (ES + CS + důvod), nejistá čtení, která nešlo rozhodnout. Do odpovědi shrnutí do 10 řádků.
Pracovní soubory a obrázky jen ve své podsložce scratchpadu; po použití mazat (disk je skoro plný).
