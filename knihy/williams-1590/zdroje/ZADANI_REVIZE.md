# Zadání revize – Sir Roger Williams, A Briefe discourse of Warre (Londýn 1590)

Všechny strany jsou přeložené (`stav: prelozeno`). Úkol: nezávislá odborná korektura dávky – přepis `de` proti skenu,
věrnost a čeština `cs`, terminologie, poznámky. Pravidla přepisu, bloků, skenů a terminologie jsou
v `ZADANI_AGENTUM.md` a platí dál. Nejdřív si přečti i `kniha.yaml`, zprávu překladatele `zdroje/kontrola/preklad-*.md`
a přehled glosáře `python -I nastroje/glosar_io.py knihy/williams-1590`.

## Sjednocení napříč knihou (závazné)
- **Glosář byl po překladu doplněn** (tvary Lieftenant, Serieant, Curten, Culuering, Curaces, Cordigard, Hargabusher,
  Light Horsmen … a hesla štítonoš, voják s přídavkem k žoldu, dobrovolník, guidon, ordonanční kumpanie,
  nováček ← besonion, kastelán ← Castilian, bastila, ponton). Kde termín glosáře v `cs` nemá odkaz, doplň ho (první
  výskyt na straně, tvar přesně podle `de`).
- *Speare men / Northerne Speares* = **kopiníci** (severní kopiníci); *Launtiers* = **polokopiníci**.
- *men at Armes* = kyrysníci; *Curaces on horseback* = jezdci v kyrysech; *companies of Ordinances* = ordonanční
  kumpanie, jinak *companie / band* = setnina.
- *Prince of Parma* = princ z Parmy, *Duke of Parma* = vévoda z Parmy – podle tisku na daném místě (táž osoba, Alexandr
  Farnese; vysvětleno na str. 19). *Prince of Orange* = princ Oranžský.
- *Chiefe* = velitel; *great Captaine(s)* o vojevůdcích = vojevůdce, bez `{}`; *Generall* = generál.
- *the States* (nizozemské) = stavy; *Estate* = stav, postavení nebo stát podle smyslu.
- *score* = dvacet [kroků]. Pokud Williams udává dostřel, uveď poznámkou přepočet jen poprvé na straně.
- Oslovení a 1. osoba zůstávají; „they“ = Španělé doplněno v `[]` jen tam, kde by čtenář tápal.
- Významový rozdíl vydání: poznámka „Druhé vydání má …“. Překlad sleduje první vydání; je-li v něm zjevná tisková chyba,
  smí překlad sledovat správné znění a poznámka to řekne.

## Ověřená fakta (použij je, jsou dohledaná)
- Sluis: obléhání od 12. června 1587, kapitulace 4. (podle jiných 5.) srpna 1587 nového stylu.
- Bommenede padlo na podzim 1575 asi po dvaceti dnech; Zierikzee bylo obléháno od října 1575 do konce června nebo července
  1576 (prameny se v konci liší – piš jen roky).
- Barwick 1594 cituje Williamse podle stran tohoto prvního vydání (str. 16 tajemník s blankety, str. 38 polokopiníci).

## Postup
1. **`de` × sken řádek po řádku.** Strojové porovnání překladatelů hlídalo jen slova, ne drobný pravopis (bee/be, -ie/-y,
   ll/l, &/and, velká písmena) ani interpunkci. Čti ze skenu, ne z TCP. Tiskové chyby nech, vysvětli poznámkou jen ty,
   které matou.
2. **`cs` × `de` větu po větě:** vynechávky, zápor, podmět zájmen, čísla, falešní přátelé (*lightlie*, *let*, *without*,
   *presently*, *preuent*, *requires*). Pak čeština: přirozený slovosled, žádné anglicismy, úsečný vojenský tón.
   Neopravuj, co je správně, jen podle vkusu.
3. **Poznámky:** co nevíš jistě, označ „patrně/snad“ nebo škrtni; opakované výklady zkrať. Zkontroluj značky `[^n]`.
4. `stav: zkontrolovano`. Potom `over_strany.py … --prisne` (0 chyb) a `over_glosar_odkazy.py` (0 nefunkčních).
5. Zpráva `zdroje/kontrola/revize-<dávka>.md`: počty oprav podle druhu, důležité opravy, **sporná místa k rozhodnutí
   člověkem** (strana, EN + CS + důvod), nejistá čtení a fakta.

| Dávka | Strany |
|---|---|
| A | titul, venovani-1–2, ctenari-1–3, 001–011 |
| B | 012–028 |
| C | 029–045 |
| D | 046–062 |
