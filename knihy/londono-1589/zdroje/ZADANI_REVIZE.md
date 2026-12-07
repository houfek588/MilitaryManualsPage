# Zadání revize – Sancho de Londoño, Discurso sobre la forma de reduzir la disciplina militar (1568/1589)

Platí vše ze `zdroje/ZADANI_AGENTUM.md` (přepis, bloky, rozhodnutí po přepisu, překlad, výstup) – přečti ho celé.
Navíc přečti zprávy své dávky `zdroje/kontrola/prepis-<dávka>.md` a `preklad-<dávka>.md` (sporná místa, tiskové
chyby, terminologická rozhodnutí).

## Úkol
Strana po straně: (1) přepis `de` proti skenu (`obrazky/sken-NNNN.jpg`; namátkově celé odstavce, vždy místa
`[?]` a místa ze zpráv; čísla vždy), (2) věrnost a úplnost `cs` proti `de`, (3) plynulost češtiny, (4) terminologie
a odkazy podle tohoto zadání, (5) poznámky (věcná správnost, stručnost, výpočty). Opravy dělej přímo; po revizi
strany nastav `stav: zkontrolovano` (`overeno_clovekem` zůstává `false`). Ukládej stranu po straně.

## Závazné sjednocení (rozhodnuto po překladu všech dávek)
- **Oslovení vévody:** „V. Excellentia Illustrissima“ = „Vaše Jasná Excelence“; samotné „V. Excellentia“ = „Vaše
  Excelence“. „Su Magestad“ = „Jeho Veličenstvo“.
- **entretenido(s)** = „vydržovaný / vydržovaní vojáci“ (placení i v míru, stálé vojsko – Londoño je srovnává
  s římskými legionáři); „gente legionaria o entretenida“ = „legionářský čili vydržovaný lid“; „auxiliar
  y conduzida“ = „pomocný a najatý“; **entretenimiento** = zvláštní služné. Dávka A (4 r „vojáci držení na stálém
  žoldu“) převede na „vydržovaní vojáci“ (vysvětlení „na stálém žoldu“ smí zůstat v poznámce).
- **barrachel** = **barachel** (v `cs` vždy s jedním r: barachel, barachelové, barachelech), odkaz `{barrachel}`
  / `{barracheles}`; **capitan de campaña** = „polní kapitán“ (odkaz `{capitan de campaña}` – heslo barachel).
- **official(es)** = důstojník(ci); **officiales del sueldo** = úředníci žoldu; **ministros** = činitelé;
  **ministros de justicia** = služebníci spravedlnosti; **veedor / vehedor** = veedor (vrchní dozorce, odkaz).
- **Generalissimo / el supremo** = nejvyšší velitel; **General** = generál; **Maestre de campo general** = generální
  mistr ležení (odkaz mistr ležení).
- **ordenança(s)** u Londoña (29 r – v) = sestavy, útvary – **bez `{}`** (glosář má domobranu).
- **plaça** podle smyslu (místo v soupisu, tržiště, prostranství) bez `{}`; jen **plaça de armas / de arma** =
  poplachové shromaždiště s odkazem.
- **escudo(s)** jako mince bez `{}`; **serpentina** (de golpe) = kohout zámku arkebuzy, bez `{}`;
  **bateria(s)** (11 v) = průlom / ostřelování, bez `{}`.
- **camarada(s)** = kamarádstvo (nově heslo – odkaz `{camaradas}`); **vando** = vyhláška (bez `{}`); **ventaja** =
  příplatek (bez `{}`); **arma / tocar arma / arma falsa** = poplach / vyhlásit poplach / planý poplach.
- Statuty: „Que ningun soldado …“ = „Žádný voják ať …“, „Otro si“ = „Dále:“, „so pena de la vida“ = „pod trestem
  smrti“, „castigo arbitrario“ = „trest podle uvážení“.
- **Nové odkazy:** glosář teď zná tvary, které překladatelé nechali bez `{}`: alpherez / alpherezes / alphereses /
  alpheres, maestre del campo, furrier / furrieres / furrier mayor, auditor(es), barrachel(es), capitan(es) de
  campaña, veedor(es) / vehedor(es), proueedor / prouehedor(es), mosquete(s), mosquetero(s) / moxqueteros, morrion,
  horquilla, peto(s), guardabraço(s), escarçela(s), trinchea, fosso(s), plaça de armas, presidio(s), motin(es),
  atambor(es) general(es), camarada(s), vanderado(s), barbero / baruero(s), ciruzano, gineta / ginetta, tribuno(s),
  escaramucha, escarmuça, cauallos legeros, castellanos (5 r, velitelé hradů). Doplň `{tvar}` při prvním výskytu
  na stránce, kde chybí (tvar přesně podle `de`).
- Poznámky k tiskovým chybám: jednou, stručně; přeloženo podle smyslu. Nejistá čtení `[?]` ověř ve skenu.

## Odkazy do glosáře
Po revizi spusť `python -I nastroje/over_glosar_odkazy.py knihy/londono-1589` a nefunkční odkazy **ve své dávce**
buď oprav na známý tvar, nebo `{}` odstraň (glosář needituj; chybějící důležitý pojem navrhni ve zprávě). Tvar v `{}`
musí přesně odpovídat textu `de` dané strany.

## Výstup
`python -I nastroje/over_strany.py knihy/londono-1589 <id …> --prisne` – 0 chyb. Zpráva
`zdroje/kontrola/revize-<dávka>.md`: co bylo opraveno (přepis / překlad / terminologie / poznámky, s příklady),
co zůstává sporné (ES + CS + důvod), nejistá čtení. Do odpovědi shrnutí do 10 řádků. Pracovní soubory jen ve své
podsložce scratchpadu; výřezy po použití mazat (disk C: má málo místa).
