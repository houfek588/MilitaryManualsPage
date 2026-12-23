# Zadání revize – Václav Vlček z Čenova, Naučení

Platí `ZADANI_AGENTUM.md`. Strany jsou přepsané a převedené (`stav: prelozeno`) jedním člověkem/agentem; revize má být
nezávislá – ověřuj, nepředpokládej, že výklad je správný.

1. **Přepis `de` proti skenu celý, slovo po slově** (text je krátký): písmena, délky (á/a, ú/u, ě/e, j/i), interpunkce, čísla,
   vynechaná slova, hranice odstavců a stran.
2. **Převod `cs` větu po větě:** falešní přátelé staré češtiny (wždy, ztepete, třieti, zisstný, trefně, chutně, prawě,
   wogsko, puška, wozník, hledati, požiti), zápor, podmět, čísla, vynechávky. Kde je smysl nejistý, má to být znát
   z poznámky; nic nepřidávat bez [ ].
3. **Terminologie** podle glosáře (`python -I nastroje/glosar_io.py knihy/vlcek-1490`), první výskyt na straně s `{tvarem}`
   přesně podle `de`.
4. **Poznámky:** věcná správnost, stručnost; nejisté určení výslovně jako nejisté.
5. Na konci `stav: zkontrolovano` (`overeno_clovekem` zůstává `false`), `over_strany.py knihy/vlcek-1490 <id …> --prisne`
   a `over_glosar_odkazy.py knihy/vlcek-1490` bez chyb.
6. Zpráva `zdroje/kontrola/revize-<dávka>.md`: opravy (strana, před → po, důvod), sporná místa, návrhy hesel. Glosář needituj.

| Dávka | Strany |
|---|---|
| A | titul, 003–011, 025–028 (Palackého úvod, listy) |
| B | 012–024 (Naučení) |
