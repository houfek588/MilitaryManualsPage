# Zadání revize – Jacques Chantereau, Le miroir des armes militaires (rukopis, kolem 1540)

Projekt `C:\Projects\RT\MilitaryManuals` (Python `python -I`, `sys.stdout.reconfigure(encoding='utf-8')`, UTF-8).
Kniha `knihy/chantareau-1540`. Všechny strany jsou přeložené (`stav: prelozeno`). Tvým úkolem je odborná korektura
své dávky: věrnost originálu, plynulost češtiny, terminologie, přepis `de` proti snímku, popisy obrazců, poznámky.

Nejdřív přečti: `zdroje/ZADANI_AGENTUM.md` (pravidla přepisu, bloků a obrázků platí dál – zvlášť snímky jen
z PDF, strana PDF = sken + 2), `kniha.yaml`, zprávu překladatele své dávky `zdroje/kontrola/preklad-<dávka>.md`,
oddíl „Sjednocení“ níže a přehled glosáře `python -I nastroje/glosar_io.py knihy/chantareau-1540`.
**Disk C: je skoro plný** – dočasné obrázky po použití mazej (jen ve své podsložce scratchpadu).

## Sjednocení napříč knihou (závazné)
- **Legenda obrazců** (fol. 13 r): kosočtvereček ◇ = obrnění (pikenýři v půlzbroji, „gens armez“), p = pikenýři,
  a = halapartníci, o = arkebuzíři, A = prapor. Popisy obrazců s tím musí souhlasit.
- **Termíny:** bataillon = šik; limasson = šnek (heslo šnek); sergent(s) de bataille(s) = šikovatel bitvy (heslo
  šikovatel bitvy); sergent de bande = šikovatel; capitaine / cappitaine = hejtman; lieutenant = poručík; enseigne
  = prapor (osoba praporečník); cap d'esquadre = velitel družstva; esquadre = družstvo; appoinctez = dvojžoldnéři
  (heslo dvojžoldnéř, poznámka jednou v dávce: vojáci s vyšším žoldem); tabourin = buben / bubeník podle smyslu;
  phifre = pištec; centenelle = hlídka; corps du guet = hlavní stráž; mot du guet = heslo; contrerolleur =
  kontrolor; monstre / reueue = přehlídka; reng / rang = řada; file = zástup; fronc = čelo; helle / aesle = křídlo;
  flanc / flan = bok; „armer de …“ (obložit střelci) = obložit / krýt; „armez“ o mužích = obrnění; aduenue =
  přístup (bez `{}`); ambuscade / embusche = záloha.
- **Přepis:** kapitály podle rukopisu (V i za U: AV, VOVS, LIEVTENANS); akcenty, které rukopis skutečně má
  (druhý písař od fol. 3 r píše -é), ponech, nedoplňuj chybějící; zkratky rozepsané.
- **Počty mužů:** text a kresba se často rozcházejí. V `de` nic neopravuj; poznámka má stručně říct, co uvádí text,
  co ukazuje kresba (spočítané) a jaký je správný součin. Nepočítej znovu, co už je spočítané, jen namátkou ověř.
- `{Termín}` jen u tvarů, které glosář zná (glosář byl po překladu doplněn – kde termín nemá odkaz, doplň ho při
  prvním výskytu na stránce, tvar přesně podle `de`). Glosář needituj. Nefunkční odkazy své dávky najdeš přes
  `python -I nastroje/over_glosar_odkazy.py knihy/chantareau-1540` – u svých stran je odstraň (`{…}` smaž) nebo
  oprav tvar; obecná slova bez odkazu.

## Postup
1. Pro každou stranu: porovnej `de` se snímkem (celé – text je krátký), `cs` s `de` větu po větě, oprav
   terminologii podle výše uvedeného, uhlaď češtinu, zkontroluj poznámky a popisy obrazců (obrázek otevři Readem:
   obsahuje celý obrazec? popis odpovídá?). Špatný výřez nahraď (stejné jméno souboru).
2. Na konci nastav `stav: zkontrolovano` (`overeno_clovekem` zůstává `false`).
3. `python -I nastroje/over_strany.py knihy/chantareau-1540 <id …> --prisne` – 0 chyb.
4. Zpráva `knihy/chantareau-1540/zdroje/kontrola/revize-<dávka>.md`: přehled oprav (typ a počet), **sporná místa
   k rozhodnutí člověkem** (FR + CS + důvod), nejistá čtení, návrhy hesel. Do odpovědi shrnutí do 10 řádků.

Edituj jen strany a obrázky své dávky; sousední strany jen čti. Ukládej stranu po straně.
