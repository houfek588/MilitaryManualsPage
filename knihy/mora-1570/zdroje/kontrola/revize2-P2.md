# Revize, druhé kolo, dávka P2 – strany 013–042

Hotovo: 013 014 015 016 017 018 019 020 021 022 023 024 025 026 027 028 029 030 031 032 033 034 035 036 037 038 039 040 041 042

`over_strany.py --prisne`: 30 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních odkazů v celé knize.

## Co je ověřené
- `cs` celé dávky přečteno nejdřív samostatně, potom větu po větě proti `de`.
- **Na skenu:** první a poslední řádky všech 30 stran, všechny nadpisy (016, 021, 028, 032, 035, 038, 041), letopočty „54.“ a „35.“ (019), odkaz „nel terzo cap.“ (028), celé strany 033 a 034, sporné věty na 026, 040 a 042. Beze změny `de`.
  Zbytek stran jsem proti skenu řádek po řádku nečetl (udělalo to první kolo).
- **V prameni:** Federico Grisone, *Ordini di cavalcare*, první kniha, výklad o srsti a bílých znacích: OCR vydání 1550 a 1571 v Internet Archive (`gli-ordini-di-cavalcare-1550`, `ordinidicavalcar00gris`). Četl jsem OCR, ne snímky.

## Počty oprav
| Druh | Počet |
|---|---|
| přepis `de` | 0 |
| význam a vazby `cs` | 4 (022, 026, 035, 036) |
| čeština | 1 (030) |
| sjednocení titulu | 2 (021, 028) |
| poznámky nové | 2 (016, 040) |
| poznámky přepsané | 6 (026, 033 dvakrát, 034, 040, 042) |

## Věcné opravy
| Str. | Před → po | Důvod |
|---|---|---|
| 021, 028 | „přejasných“ Benátčanů, „přejasný“ milánský senát → „nejjasnějších“, „nejjasnější“ | *illustrissimo* je jinde v knize „nejjasnější“ |
| 022 | „Těmi provádějí rozvážné rady a válečné akce“ → „Těmito činy uvádějí ve skutek rozvážné rady a provádějí válečné akce“ | rady se neprovádějí; „těmi“ nemělo jasný vztah |
| 026 | „Vojáci přirozeně touží po kořisti; … vrhnout síly na zavazadla“ → „To proto, že vojáci přirozeně touží po kořisti: … vrhnout síly na tyto boky“ | ztratil se účel (*accioche*); *in essi* = *fianchi* |
| 030 | „jak čteme, že se … koně učili“, „že tedy není divu, je-li“ → dvě souvislé věty | vyšinutá vazba |
| 035 | „ukázal by se jako člověk nízkého ducha“ → „ukázal by se poručík jako …“ | podmětem se zdál být generál |
| 036 | „panovníci … právem nezdráhají nazývat rytíři“ → „nezdráhají, a to právem, nazývat sami sebe rytíři“ | šlo číst, že tak nazývají jiné |

## Zvlášť zadané body
- **Spor zbraní a věd (013–016, 028–029):** mluvčí i zápory souhlasí. Námitky odpůrců (014 vojáci táhnou jen loupit, 015 jsou zloději a vrazi) jsou oddělené od Morových odpovědí. Na 028 je spor „obecně nerozhodnut“, rozhodli ho jen jednotlivci (Savojsko, Milán);
  na 029 Mora odkládá jinou otázku, zda je čestnější jezdec, nebo pěšák. Beze změny.
- **Příprava války (016–020):** tři duchovní, tři starší a tři mladší kapitáni, potraviny na dva roky; úřadů na 020 je 14 v `de` i v `cs`. Počty mužů, koní ani výši žoldu Mora v dávce neuvádí.
- **Velitelé (020–040):** guvernér má pod sebou generály jízdy, pěchoty a dělostřelectva; generál jízdy má generálního poručíka, plukovníky, kapitány, korouhevníka a furýra; kapitán poručíka, praporečníka, trubače a furýra. Tituly i podřízenost souhlasí.
- **Koně (032–034):** živly, barvy, strany nohou i hodnocení souhlasí s tiskem a až na dvě místa i s Grisonem: „baio rotato“ místo *liardo rotato* (033) a první dvojice bílých nohou (034).

## Sporná místa
**Rozhodnutá** (lze vyškrtnout ze `SPORNA_MISTA.md`):
- **034** dvojice bílých nohou uvedená dvakrát: chyba tisku nebo opisu. Grisone má na prvním místě „della man della lancia, & del pie destro … pericoloso, & da farne poca stima“, tedy pravou přední a pravou zadní. Text ponechán podle tisku, poznámka to vysvětluje.
- **026** kdo vrhá síly: nepřátelé, a to na boky ze zavazadel (*eglino abbottinano, assalendogli*; *essi* je mužský rod, *bagaglie* i *artiglierie* ženský).
- **042** *i cui membri*: opevnění (*anch'essi* navazuje na *anch'esso* o dělostřelectvu; *assicurarsi con loro*).
- **040** *seruire … per ponti*: „místo mostů“, jezdci převážejí pěšáky za sebou (cvik ve větě předtím, arkebuzíři na zádech koní níže). Jde o výklad ze souvislosti.

**Zbylá:**
- **016** *scritture noue & antiche*: spíš Nový a Starý zákon; nově poznámka.
- **019** porušená věta o starých strojích a dělech: beze změny, poznámka stačí.
- **033** *uago & di uita*: „pěkný a plný života“, nebo „urostlý“ (*uita* = tělo jako na 034 *destri della uita*). Grisone tu nepomůže.
- **037** *mercatura*: kupčení s úřady zůstává odhadem.
- **040** *pagato à proportione per caualliere*: podle počtu jezdců je pravděpodobnější (*per* = na každého, jako 024 *per ogni colonnello*), jisté to není. *Lacciargli*: spoutat, nebo podvázat žíly; nově poznámka.

## Nejednotnosti přesahující dávku
- *illustrissimo*: po opravě 021 a 028 je „přejasný“ v knize odstraněno. Zda má být „nejosvícenější“, rozhodne autor projektu.
- *quartiere* na **039** je ubytování houfu na pochodu, proto „kvartýr“ bez `{…}`; glosář tvar vede na „čtvrť (ležení)“, což tu nesedí.
- *bracciali* = v knize „pažní pláty“ (039, 073), odkaz vede na „předloketnice“ (upozornila už revize D).

## Návrhy hesel
Nic nového. Neověřená fakta v poznámkách zůstávají podle zpráv revize C a D.
