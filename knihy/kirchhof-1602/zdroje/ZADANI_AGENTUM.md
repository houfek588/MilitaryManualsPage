# Společné zadání pro agenty – Hans Wilhelm Kirchhof, Militaris disciplina (Frankfurt n. M. 1602)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8, YAML přes `nastroje/yaml_io.py`
`dump(obj, pathlib.Path(...))` – nikdy neotvírej soubor pro zápis předem). Kniha: `knihy/kirchhof-1602`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md` a `knihy/kirchhof-1602/kniha.yaml` (hlavně `poznamky_k_prekladu` – zdroj,
struktura, terminologie). Glosář: `python -I nastroje/glosar_io.py knihy/kirchhof-1602` (závazný; hesla
s „✗ nepoužívat“ dodržuj). Vzory hotových stran: text `knihy/schwendi-1593/strany/120.yaml`, rejstřík
`knihy/schwendi-1593/strany/rejstrik-1.yaml`, věnování `knihy/schwendi-1593/strany/venovani-1.yaml`.

## Tisk a skeny
Herzog August Bibliothek Wolfenbüttel, 240.30 Quod. (2), Frankfurt nad Mohanem 1602, 4°, švabach s marginálními
poznámkami. **OCR NEEXISTUJE – celý německý text přepisuješ ze skenu.** Strany jsou už založené
(`strany/<id>.yaml`, `stav: chybi_original`, pole `sken` = číslo snímku HAB; strana N = sken N + 12).

**Výřez skenu** (plné rozlišení 2000 px, bez výřezu písmo spolehlivě nepřečteš; `<NNNNN>` = sken na 5 číslic).
Sken stáhni jednou do vlastní podsložky scratchpadu a pásy z něj vyřezávej (čísla v `v` = x0, y0, x1, y1 v procentech):

```bash
curl -s -o sNNN.jpg "https://diglib.hab.de/drucke/240-30-quod-2s/max/<NNNNN>.jpg"
python -I -c "from PIL import Image; i=Image.open('sNNN.jpg'); w,h=i.size; v=(0,0,100,25); i.crop((w*v[0]//100,h*v[1]//100,w*v[2]//100,h*v[3]//100)).save('sNNN_a.jpg')"
```

Výřez čti nástrojem Read. Stranu čti po pásech asi 20–25 % výšky (s malým překryvem); sazba zabírá zhruba x 25–95 %
(verso) nebo 5–80 % (recto) – nejdřív si stranu prohlédni celou a pak čti pásy jen přes sazbu, marginálie zvlášť.
Skeny a výřezy po dokončení strany smaž.

## Přepis (pole `de`)
- Pravopis tisku zachovej (vnd/vnnd, auff, Kriegsleut, Obrist, Fähnlein), ſ → s, ß ponech, u/v a i/j podle tisku,
  zkratky rozepiš (vñ → vnnd, ē/ū → en/un, ꝛc. → etc., dz → das), iniciálu doplň do slova. Vynech živé záhlaví
  („MILITARIS DISCIPLINÆ: oder“, „Kriegshandlungen / Erster Theil.“), čísla stran, signatury (A ij) a kustody.
- Rozlišuj pečlivě e/n/r, c/t, f/ſ, v/w, nn/m/ui a číslice. **Čísla, letopočty, počty a jména ověř dvakrát.**
  Slova nedomýšlej podle smyslu bez opory ve skenu; nejisté čtení uveď v poznámce a ve zprávě. Nečitelné = „[…]“.
- Odstavce 1 : 1 podle tisku; odstavec pokračující z předchozí strany má `pokracovani: true`; slovo rozdělené přes
  hranici stran patří celé na stranu, kde končí. Kapitoly jsou číslované (např. „II. / Vrsach deß Kriegs.“) – číslo
  a název kapitoly = jeden nadpis úrovně 2 („II. Vrsach deß Kriegs.“). Verše: odstavec = sloka, verše oddělené `\n`.
- Marginálie (okrajové poznámky, často latinské citace a odkazy na autory) přepiš do `poznamky` s umístěním
  („Marginálie: …“) a v `cs` k nim dej `[^n]` na místo, kam se vztahují.

## Překlad (pole `cs`) – stav `chybi_original` → `prelozeno`
- Věrný a čtivý (plynulost „středně“): dlouhá souvětí lze rozdělit, Kirchhofův vyprávěcí tón a příklady z dějin
  zachovej. Latinské citace v textu přelož do češtiny (originál zůstává v `de`).
- Terminologie podle glosáře a kniha.yaml; `{Termín z tisku}` jen u termínů, které glosář zná (ověř výpisem
  glosar_io.py), při prvním výskytu na stránce, tvar přesně podle `de`. Běžná slova do `{}` nedávej.
- Vlastní jména v ustálené české podobě (Julius Caesar, Hannibal, Scipio, Karel V.), méně známá podle tisku.
- Poznámky `[^n]` (jen v `cs`, text v `poznamky`): krátké a věcné – osoby, bitvy, míry, nejasné pojmy, nejistá
  čtení, marginálie. Poznámky obsahující „: “ piš jako blok `|-`.
- Rejstřík (rejstrik-*): seznam položek s čísly stran; v `cs` odkaz `[[NNN|položka]]` na stranu (id 3 číslice,
  např. [[096|…]]); ověř, že id existuje.

## Výstup
- Edituj jen strany své dávky; stranu před a za dávkou jen čti (návaznost vět). Po každé straně ulož – při přerušení
  limitem se pokračuje od první strany, která ještě nemá `stav: prelozeno`.
- Po dokončení: `python -I nastroje/over_strany.py knihy/kirchhof-1602 <id …> --prisne` – 0 chyb, žádná „poznámka
  bez odkazu“; `python -I nastroje/over_glosar_odkazy.py knihy/kirchhof-1602` – nefunkční odkazy ve své dávce oprav
  na známý tvar, nebo `{}` odstraň (glosář needituj).
- Zpráva `zdroje/kontrola/preklad-<dávka>.md`: nejistá čtení (de + důvod), terminologická rozhodnutí, termíny,
  které glosář nezná (návrh: tvar → český termín), osoby a místa, stav hranic dávky (věta přes hranici stran).
- Do odpovědi shrnutí do 10 řádků.
