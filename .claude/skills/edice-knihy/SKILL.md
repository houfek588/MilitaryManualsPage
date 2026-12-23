---
name: edice-knihy
description: Přidání, přepis, překlad a revize historické knihy v této dvojjazyčné edici (knihy/<kniha>/strany/*.yaml, glosář, zadání agentům, build webu). Použij vždy, když uživatel chce přidat novou knihu nebo spis (odkaz na digitalizaci, PDF v raw/, název díla), přepsat, přeložit, zrevidovat, opravit nebo sjednotit strany existující knihy, doplnit glosář či terminologii, připravit dávky pro agenty nebo dokončit rozpracovanou knihu – i když skill nejmenuje („přidej knihu, odkaz je zde“, „přelož zbytek“, „projdi překlad“, „proč je tu jiný termín“). Pro agenty prepisovac, prekladatel a kontrola-prekladu je to společný základ práce. Nepoužívej pro čisté úpravy kódu, vzhledu nebo nasazení webu.
argument-hint: "[odkaz na sken | PDF | id knihy] [strany]"
---

# Edice knihy

Skill je rozcestník a výtah. Závazné znění pravidel je v kořeni projektu a při rozporu platí ono; pravidlo se mění tam,
ne tady, jinak se obě verze rozejdou.

| Soubor | Co v něm je |
|---|---|
| `PRAVIDLA_PREKLADU.md` | formát stran, párování, přepis, překlad, poznámky, stavy |
| `PRIDANI_KNIHY.md` | postup přidání knihy, pole `kniha.yaml`, kontrolní seznam |
| `PROFIL_OBORU.md` | jazyky originálu, typické chyby OCR, výchozí terminologie, míry a reálie |
| `GLOSAR.md` | tři vrstvy glosáře, kolize tvarů, zákazy |
| `KNIHY.md` | katalog knih a zvláštnosti jejich skenů, zdroje a licence |

Přednost: zadání knihy (`kniha.yaml` → `poznamky_k_prekladu`, `zdroje/ZADANI_*.md`) → glosář → `PROFIL_OBORU.md` →
`PRAVIDLA_PREKLADU.md`.

## Jaká je tvoje role

- **Pracuješ na přidělené dávce stran** (agent `prepisovac`, `prekladatel`, `kontrola-prekladu`): drž se své definice
  a oddílů níže. Soubory v `references/` a `assets/` nepotřebuješ a další agenty nespouštěj.
- **Vedeš celou knihu** (hlavní relace: nová kniha, dokončení, celková revize): přečti
  [references/vedeni-knihy.md](references/vedeni-knihy.md) a postupuj podle něj. Zadání agentům piš ze šablon v `assets/`.
- **Opravuješ jednotlivá místa** (uživatel ukázal na větu nebo termín): uprav stranu podle oddílů níže, ověř ji a tím skonči.
  Jde-li o termín, zkontroluj jeho výskyty v celé knize, aby oprava nezavedla druhou variantu.

## Co musí platit pro každou stranu

1. **Zrcadlení 1 : 1.** Jeden odstavec tisku = jeden blok s `de` a odpovídajícím `cs`; nadpis je vždy samostatný blok.
   Web staví sloupce vedle sebe, takže jediný posun rozjede celou stranu.
2. **`de` je originál v jakémkoli jazyce**, i italský, latinský nebo staročeský (název pole je historický). Drží pravopis tisku.
   Chyby OCR se opravují, tiskové a početní chyby předlohy zůstávají a vysvětlí je poznámka.
3. **Hranice stran.** Rozdělené slovo patří na stranu, kde končí. Kustoda (slovo pod sazbou, které opakuje začátek
   další strany), záhlaví, číslo strany a signatura nejsou text. Pokračující odstavec má `pokracovani: true`, bez „…“.
4. **Překlad je úplný a přirozený.** Nic nevypadne ani nepřibude; doplněk nutný pro smysl je v `[hranatých závorkách]`.
   Plynulost „středně“: dělit souvětí a měnit slovosled ano, převyprávět ne.
5. **Termín podle glosáře**, při prvním výskytu na straně s tvarem z tisku: `profous {Profoß}`. Tvar v `{}` opiš z `de` téže
   strany, web podle něj hledá heslo rejstříku. Vlastní jména do `{}` nedávej; původní podobu jména uveď v poznámce.
6. **Nejistota je vidět.** Nečitelné místo je `[nečitelné]`, sporný výklad má poznámku a záznam ve zprávě. Hladká věta, za níž
   je odhad, je horší než přiznaná mezera, protože ji už nikdo neprověří.
7. **`overeno_clovekem: true` = strana je zamčená.** Nedotýkej se jí ani polí `overeno_*`; návrh opravy napiš do zprávy.
   Hlídá to otisk obsahu a změna shodí kontrolu v CI.

Ukázka bloku s termínem, doplňkem a poznámkou:

```yaml
- typ: odstavec
  de: |-
    Pět set konj takto máš ssikowati: … w haufě 350 konj …
  cs: |-
    Pět set koní máš šikovat takto: … v houfu {haufě} [ať je] 350 koní …[^1]
poznamky:
- n: 1
  text: Součet je 510, o deset víc než udaných pět set; chyba je v předloze.
```

## Práce se skenem

Text ověřuj na skenu, ne podle toho, co by v něm mělo stát: čísla, jména, nadpisy a první i poslední řádek strany vždy.
Celá strana v jednom obrázku se při čtení zmenší a drobné písmo splyne; rozřež ji na 2–3 vodorovné pruhy s překryvem nebo
stáhni výřez. Adresa skenu je v `kniha.yaml` → `sken.url_obrazek`. Dočasné obrázky patří do vlastní podsložky
scratchpadu, nikdy do repozitáře.

Když server odpoví ochranou proti robotům (CAPTCHA, „not a bot“, 403/429), neobcházej ji. Zapiš to a použij jiný zdroj nebo
podklad od uživatele. E-mail ani jméno uživatele neposílej v hlavičkách ani v adresách.

## Příkazy

Python vždy s `-I`; na Windows nastav `PYTHONIOENCODING=utf-8`.

```bash
python -I nastroje/glosar_io.py knihy/<kniha>                       # závazná terminologie (✗ = zakázané varianty)
python -I nastroje/over_strany.py knihy/<kniha> <id …> --prisne     # formát, poznámky, zakázané termíny
python -I nastroje/over_glosar_odkazy.py knihy/<kniha>              # {termíny}, které nevedou na heslo
```

Strana je hotová, když má cílový stav, `over_strany.py --prisne` hlásí 0 chyb a každé varování máš opravené nebo zdůvodněné ve
zprávě. Samotných 0 chyb nestačí: prázdnou stranu validátor propustí. Jediná chyba, kterou necháš být, je chybějící soubor
`drevorez-*.jpg` (výřez doplňuje ten, kdo vede knihu) – uveď ji ve zprávě.

## Hranice

- Agent v dávce mění jen své strany a svou zprávu. Glosář, `kniha.yaml` a cizí strany upravuje jen ten, kdo vede knihu –
  souběžné dávky by si je přepisovaly.
- Ukládej po každé straně. Po přerušení se pokračuje od první strany, která nemá cílový stav.
- Necommituj a nepushuj, pokud o to uživatel výslovně nepožádá.
- Do zprávy piš, co je ověřené na skenu a co je úsudek. „Zkontrolováno“ znamená, že jsi stranu opravdu porovnal.
