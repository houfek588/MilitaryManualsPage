# Zadání revize – Francisco de Valdés, Espeio y deceplina militar (Brusel 1589)

Platí vše ze `zdroje/ZADANI_AGENTUM.md` (přepis, bloky, marginálie, rozhodnutí po přepisu, překlad, výstup) – přečti
ho celé. Navíc přečti zprávy své dávky `zdroje/kontrola/prepis-<dávka>.md` a `preklad-<dávka>.md` (sporná místa,
tiskové chyby, terminologická rozhodnutí).

## Úkol
Strana po straně: (1) přepis `de` proti skenu (`obrazky/sken-NNNN.jpg`; namátkově celé odstavce, vždy místa
`[?]` a místa ze zpráv; čísla a marginálie vždy), (2) věrnost a úplnost `cs` proti `de`, (3) plynulost češtiny,
(4) terminologie a odkazy podle tohoto zadání, (5) poznámky a marginálie (překlad marginálií, umístění značky
`[^n]`, číslování popořadě, věcná správnost, výpočty). Opravy dělej přímo; po revizi strany nastav
`stav: zkontrolovano` (`overeno_clovekem` zůstává `false`). Ukládej stranu po straně.

## Závazné sjednocení (rozhodnuto po překladu všech dávek)
- **Mluvčí:** v `cs` vždy „Londoño:“ / „Vargas:“ na začátku odstavce (zkratky L., Lond., V., Varg. zůstávají
  v `de`); oslovení „Señor Vargas“ = „pane Vargasi“, „Señor Londoño“ = „pane Londoño“.
- **Maestre de campo general** = **generální mistr ležení** (jako u Londoña; odkaz `{Maestre de campo general}` –
  heslo mistr ležení). Dávka C má „polní maršálek“ – převeď a uprav poznámku (Barret ho nazývá „Campe-master
  generall“, smí zůstat zmínka).
- **trinchea / trinchera** = šanec (odkaz, heslo šanec); **fosso / foso** = příkop; **cauallero** (v opevnění,
  17 v) = kavalír (odkaz `{cauallero}` – knižní tvar); **cortina** = kurtina.
- **plaça / placa de armas** = poplachové shromaždiště (při prvním výskytu na straně celé, dál smí být
  „shromaždiště“), odkaz `{plaça de armas}`.
- **orden / ordenes** (pochodová či nástupní sestava) = sestava (bez `{}`); **hilera** = řada; **esquadron** = šik;
  **guarnicion / guarnecer** (střelci po bocích šiku) = obložení / obložit (bez `{}`), odlišuj od **manga** = rukáv.
- **quadro de gente / quadro de terreno** = šik čtvercový co do mužstva / co do plochy (odkazy `{quadro de gente}`,
  `{quadro de terreno}`); „čtverec co do mužstva“ v běžném textu smí zůstat; **prolongado** = protáhlý šik.
- **capitan de campaña / Capitan de la campaña** = polní kapitán (odkaz – heslo barachel); **atambor mayor** =
  vrchní bubeník (odkaz `{atambor mayor}`); **furiel mayor** = vrchní furýr (odkaz); **ayudante** = pobočník (odkaz);
  **gastadores** = šancíři (odkaz); **adalid(es)** = adalid (znalec cest, bez `{}`, poznámka).
- **sobreronda** = kontrolní obchůzka, **contraronda** = protiobchůzka, **ronda** = obchůzka, **posta** = stanoviště,
  **quartel** = čtvrť (ležení) / úsek (hradby) podle smyslu, **garita** = strážní budka, **centinela** = hlídka,
  **cuerpo de guardia** = hlavní stráž, **nombre** = heslo, **contraseño** = znamení (bez `{}`) – vše s odkazy, kde
  je heslo.
- **espunton** = espuntón; **gineta / ginetilla** = jineta; **morrion** = morion; **mosquete / moxquetero** =
  mušketa / mušketýr; **presidio** = posádka (pevnost s posádkou) – odkazy.
- **Generál, kapitán, praporečník, šikovatel, desátník, desátka, nejvyšší šikovatel (sargento major / Sarg.
  mayor), mistr ležení (Maistre del campo)** podle glosáře; zkratky typu „Sarg. ma.“ v `de` bez `{}`.
- **bagaje** = zavazadla / soumaři podle smyslu; **campo** = vojsko / ležení podle smyslu, bez `{}`;
  **capitanes** ve smyslu vojevůdců = vojevůdci, bez `{}`.
- **Marginálie:** „Marginálie: *…* – překlad.“ – kurzíva přesně podle `de` marginálie z přepisu, bez umístění
  v hranaté závorce; značka v `cs` u slova, k němuž patří; čísla poznámek popořadě. Opravy marginálií (citace
  Cicerona, Vegetia apod.) jen stručně za překladem.
- **Nové odkazy:** glosář teď zná tvary sobreronda, contraronda, posta(s), quartel(es), garita(s), espunton(es),
  ayudante(s), gastador(es), cortina(s), quadro de gente / de terreno, maistre del campo, maestre / maestro de
  campo general, sargento major, uanguardia, phalange(s), atambor mayor, furiel mayor, capitan de (la) campaña,
  placa / plaça de armas, trinchea / trinchera, fosso(s), morrion, mosquete, moxquetero(s), gineta, ginetilla,
  presidio(s), camarada(s), auditor(es), veedor(es), cauallero (jen 17 v). Doplň `{tvar}` při prvním výskytu na
  stránce, kde chybí (tvar přesně podle `de`).
- 17 v „tal la caualleria“: podle skenu rozhodni, zda tisk má „talla“ (pak v `de` „talla“ podle tisku a poznámka
  „patrně za tanta“).

## Odkazy do glosáře
Po revizi spusť `python -I nastroje/over_glosar_odkazy.py knihy/valdes-1589` a nefunkční odkazy **ve své dávce**
buď oprav na známý tvar, nebo `{}` odstraň (glosář needituj; chybějící důležitý pojem navrhni ve zprávě). Tvar v `{}`
musí přesně odpovídat textu `de` dané strany.

## Výstup
`python -I nastroje/over_strany.py knihy/valdes-1589 <id …> --prisne` – 0 chyb, žádná „poznámka bez odkazu“.
Zpráva `zdroje/kontrola/revize-<dávka>.md`: co bylo opraveno (přepis / překlad / terminologie / poznámky /
marginálie, s příklady), co zůstává sporné (ES + CS + důvod), nejistá čtení. Do odpovědi shrnutí do 10 řádků.
Pracovní soubory jen ve své podsložce scratchpadu; výřezy po použití mazat (disk C: má málo místa).
