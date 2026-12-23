# Společné zadání pro agenty – Jacob de Gheyn, Waffenhandlung (Haag 1608)

Kniha `knihy/gheyn-1608`. Nejdřív přečti `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` § 2, `kniha.yaml` (`poznamky_k_prekladu`)
a přehled glosáře `python -I nastroje/glosar_io.py knihy/gheyn-1608 --pozn`. Vzory hotových stran:
`strany/vyklad-rucnice-1.yaml` (výklad) a `strany/rucnice-01.yaml` (rytina).

## Předloha
- **Text:** jen sken, OCR archivu je u švabachu nepoužitelné. Tisk je velmi dobře čitelný.
- **Sken:** `curl -sL -o s.jpg "https://iiif.archive.org/iiif/ned-kbn-all-00001253-001%24<sken>/full/1700,/0/default.jpg"`;
  výřez po pásech: místo `full` dej `pct:0,10,100,25` (x, y, šířka, výška v procentech).
- **Převod:** `sken` je v souboru strany; `id`, `list`, `strana`, `sken` neměň.
- **Obrázky rytin:** `obrazky/rucnice-NN.jpg`, `musketa-NN.jpg`, `pika-NN.jpg` – kolorovaný otisk nizozemského vydání 1607
  z Rijksmusea; kresba je stejná jako ve skenu, liší se jen barvami a tím, že číslo je připsané rukou.

## Přepis (`de`)
- Švabach, latinská a cizí slova antikvou. ſ → s, uͤ/oͤ/aͤ → ü/ö/ä, zkratky rozepiš (wegē → wegen, od̕ → oder, vñ → vnd), virgule
  „/“ s mezerou za ní, `ß`, u/v, i/j a vnnd/vnd podle tisku. Vynech kustody a signatury (A, B, D) u paty strany.
- Německý text je překlad z nizozemštiny: tvary jako *Lonten*, *Forcket*, *niet*, *Rhor* i kolísání (*Musquet / Musquett*, *Spies / Spieß*)
  jsou v pořádku. Zřejmé tiskové chyby ponech a vysvětli poznámkou.
- Pokračování odstavce z předchozí strany: `pokracovani: true`. Slovo rozdělené přes hranici strany patří celé na stranu, kde končí.

## Struktura výkladu
- Úroveň 1 = „Kurtzer bericht …“ (dlouhou větu nadpisu rozděl na nadpis a úvodní odstavec jako u ručnice), 2 = MVSQVETTEN / SPIESS,
  „Die wörter deß befehlichs“, „Generall Befehlich / Gebott“, „Wörter deß befehlichs ohne die terminen“, privilegium, pokyn knihaři;
  3 = skupinové nadpisy mezi povely píky.
- „Zum 5. wie er …“ = samostatný odstavec; v `cs` začíná odkazem na rytinu téhož čísla: `[[musketa-05|Za páté]], jak má …`.
  Vazba „wie er … soll“ zůstává vedlejší větou („jak má …“).
- Povely: blok `seznam`, položka i s číslem (`1. Auff ewer Schulter …`); v `cs` číslo odkazem na rytinu:
  `[[rucnice-01|1.]] Ručnici držte dobře na rameni a pochodujte.` Povely překládej stručně, rozkazem ve 2. osobě množného čísla.
  Kde má píka jeden povel pro tři tempa (svorka „den ersten / den anderen / den dritten Termin“), je skupinový povel nadpis úrovně 3 a pod
  ním seznam `2. den ersten Termin` … Sloupce čti shora dolů, nejdřív levý, pak pravý.

## Strany rytin (`rucnice-NN`, `musketa-NN`, `pika-NN`)
- `nadpis`: `de` = jen vyryté číslo, `cs` = `NN. [povel]`, tj. číslo a v hranatých závorkách český povel z tvého seznamu (přesně stejné znění;
  u píky skupinový povel a tempo, např. `3. [Píku neste vzhůru – druhé tempo]`).
- `popis` (česky, 2–4 věty), nad stávající řádek „Otisk na obrázku: …“, který nech beze změny:
  1. věta začíná `Povel: *německé znění*.` (u figur bez vlastního povelu to napiš); 2. co voják přesně dělá – která ruka kde drží,
  poloha zbraně, doutnáku, vidlice, prachovnice, postoj; 3. nápadný detail výstroje nebo oděvu užitečný pro reenactment, liší-li se od předchozích
  figur. Na konci odkaz na výklad `Viz [[vyklad-musketa-2|výklad]].` (strana, kde je odstavec s tímto číslem).
- **Každý obrázek si opravdu otevři** (Read) a popisuj, co na něm je, ne co by podle textu být mělo. Pravá a levá ruka = z pohledu vojáka.
  Když se obraz s výkladem rozchází, napiš to do popisu i do zprávy. Barvy zmiňuj nejvýš výjimečně: jsou jen v kolorovaném otisku.
- V `popis` termíny do `{}` nedávej.

## Terminologie této knihy
- *Rohr, Rhor* = ručnice (nikdy hlaveň); *Lauff* = hlaveň; *Musquet* = mušketa; *Spieß* = píka; *Schütz* = střelec; *Spießer* = pikenýr.
- *Lonte* = doutnák, *Han* = kohout, *Pfanne* = pánvička (*Pfannendeckel* = víčko pánvičky), *Schlüssel* = spoušť, *Lade* = pažba, *Ladstecken* = nabiják.
- *Puluerflasche, Flasche* = prachovnice; *Fläschlein, Ladfläschlein* = prachovnička; *Maß, Ladungsmaß* = odměrka; *Bandelier* = bandalír; *Kugel* = koule.
- *Forcket, Gabel* = vidlice (obojí); *Schiltwacht* = hlídka; *Capitein, Hauptman* = hejtman; *Befehlhaber* = velitel; *Gesell* = druh.
- *Termin* = tempo; *Erfassung* = úchop; *Spieß fellen* = sklopit píku, *niederstellen / herstellen* = postavit píku [k zemi],
  *auff die Schulter legen* = položit na rameno, *schleyffen* = vléct, *durch die Pforten* = branou.
- *mit Vorteil* = s výhodou; *im Gewicht halten* = držet v rovnováze; *der ander / zweyte Finger* = druhý prst (ukazovák, počítá se od palce);
  *die Lonten versuchen, probieren* = doutnák vyzkoušet; *abblasen* = ofouknout; *ansetzen, anlegen* = přiložit [ke střelbě].

## Výstup
- `stav`: překladatel `prelozeno`, revizor `zkontrolovano`; `overeno_clovekem` zůstává `false`.
- `python -I nastroje/over_strany.py knihy/gheyn-1608 <id …> --prisne` (0 chyb) a `python -I nastroje/over_glosar_odkazy.py knihy/gheyn-1608`.
- Zpráva `zdroje/kontrola/<preklad|revize>-<dávka>.md`: nejistá čtení, sporná místa (originál + překlad + důvod), rozpory obrazu
  a textu, návrhy hesel (id, cs, tvary, kategorie, pozn).

| Dávka | Strany | Obsah |
|---|---|---|
| A | vyklad-rucnice-2 až 4, rucnice-01 až 42 | ručnice (první strana výkladu je hotová) |
| B | vyklad-musketa-1 až 4, musketa-01 až 43 | mušketa |
| C | vyklad-pika-1 až 4, pika-01 až 32 | píka, privilegium, pokyn knihaři |
