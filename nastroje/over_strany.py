"""Kontrola datových souborů stran (struktura, párování, poznámky, terminologie).

Použití:
  python -I nastroje/over_strany.py knihy/fronsberger-1564            # všechny strany
  python -I nastroje/over_strany.py knihy/fronsberger-1564 018r 018v  # vybrané
  … --prisne   # u stran se stavem prelozeno/zkontrolovano hlásí i varování terminologie
Terminologie: zakázaný výraz (`nepouzivat`) se hlásí jen v bloku, jehož originál obsahuje tvar téhož hesla
(nebo na heslo ukazuje {Termín}) – „desátník“ je chyba u Rottmeister (rotmistr), ne u Corporal (desátník).
Ověřené strany (overeno_clovekem: true) jsou chráněné otiskem obsahu (overeno_otisk, nastroje/overeni.py):
každá změna textu, poznámek nebo obrázků ověřené strany je CHYBA, dokud ji člověk znovu neověří.
Výstup: CHYBA = musí se opravit; VAROVÁNÍ = zkontroluj.
"""
import re, sys, pathlib
import yaml

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))
from nastroje import build, glosar_io
from nastroje.overeni import stav_overeni

TYPY = {'nadpis', 'odstavec', 'seznam', 'verse', 'obrazek', 'tabulka'}
STAVY = {'chybi_original', 'chybi_preklad', 'castecne', 'prelozeno', 'zkontrolovano'}
MAX_OBRAZEK_KB = 500


def text_of(v):
    if v is None:
        return ''
    if isinstance(v, list):
        return ' '.join(text_of(x) for x in v)
    return str(v)


def zkontroluj_knihu(kniha, ids=None, prisne=False):
    """Zkontroluje YAML strany knihy. Vrací (pocet_stran, pocet_chyb, pocet_varovani, zpravy)."""
    kniha = pathlib.Path(kniha)
    jazyk = (yaml.safe_load((kniha / 'kniha.yaml').read_text(encoding='utf-8')) or {}).get('jazyk', 'de')
    glos = glosar_io.nacti_glosar(kniha, jazyk=jazyk)
    zakaz = [(re.compile(r'\b' + re.escape(x) + r'\b', re.I), h['id'], h['cs'])
             for h in glos['hesla'] for x in h.get('nepouzivat', [])]
    ji = build.jazyk_info(jazyk)
    norm = ji['norm']
    de_map, _ = build.mapa_tvaru(glos, norm, ji['koncovky'])
    max_slov = max([len(re.findall(r'\w+', str(v))) for h in glos['hesla'] for v in h['de']] + [1])

    def pojmy_bloku(orig, cs):  # heslo → tvar z originálu (nebo {Termín}), k němuž se zákaz vztahuje
        pojmy = build.hesla_v_originalu(build.plain(orig), de_map, norm, max_slov)
        for m in re.finditer(r'\{([^}]*)\}', cs):
            hid = de_map.get(norm(m.group(1).split('/')[0])) or de_map.get(norm(m.group(1)))
            if hid:
                pojmy.setdefault(hid, m.group(1))
        return pojmy
    files = [kniha / 'strany' / f'{i}.yaml' for i in ids] if ids else sorted((kniha / 'strany').glob('*.yaml'))
    ocr = not (kniha / 'zdroje' / 'dta').exists()
    ids_stran = {x.stem for x in (kniha / 'strany').glob('*.yaml')}

    def odkazy(text):  # [[id strany|text]] – cíl musí existovat, text bez dalších značek
        chyby = []
        for m in re.finditer(r'\[\[([^|\]]*)\|([^\]]*)\]\]', text):
            if m.group(1) not in ids_stran:
                chyby.append(f'odkaz na neexistující stranu [[{m.group(1)}|…]]')
            if re.search(r'[{}]|\[\^', m.group(2)):
                chyby.append(f'v textu odkazu [[{m.group(1)}|…]] nesmí být {{Termín}} ani [^n]')
        if text.count('[[') != len(re.findall(r'\[\[[^|\]]*\|[^\]]*\]\]', text)):
            chyby.append('neúplná značka odkazu [[id|text]]')
        return chyby

    # u ručního přepisu (DTA) kontrola chyb OCR nedává smysl
    n_err = n_warn = 0
    zpravy = []
    for f in files:
        errs, warns = [], []
        try:
            d = yaml.safe_load(f.read_text(encoding='utf-8'))
        except Exception as e:
            zpravy.append(f'{f.stem}: CHYBA YAML: {e}')
            n_err += 1
            continue
        if not isinstance(d, dict):
            zpravy.append(f'{f.stem}: CHYBA YAML: prázdný nebo neplatný kořenový objekt')
            n_err += 1
            continue
        if d.get('id') != f.stem:
            errs.append(f'id {d.get("id")} ≠ název souboru')
        if d.get('stav') not in STAVY:
            errs.append(f'neznámý stav {d.get("stav")}')
        ov = d.get('overeno_clovekem')
        if ov not in (True, False):
            errs.append('chybí nebo je neplatné pole overeno_clovekem (true/false)')
        elif ov and d.get('stav') != 'zkontrolovano':
            warns.append(f'overeno_clovekem: true, ale stav je {d.get("stav")}')
        elif ov and not d.get('overeno_datum'):
            warns.append('overeno_clovekem: true bez overeno_datum')
        if ov is True:
            chyba_overeni = stav_overeni(d)[1]
            if chyba_overeni:
                errs.append(chyba_overeni)
        elif d.get('overeno_otisk') or d.get('overeno_datum'):
            warns.append('strana není ověřená, ale má zbylé overeno_otisk / overeno_datum – smaž je (overeno_clovekem.py --zrusit)')
        sj = d.get('sken_jinde')
        if sj is not None and not (isinstance(sj, dict) and all(sj.get(k) for k in ('obrazek', 'strana', 'popis'))
                                   and '{sirka}' in str(sj.get('obrazek'))):
            errs.append('sken_jinde musí mít obrazek (s {sirka}), strana a popis')
        hotovo = d.get('stav') in ('prelozeno', 'zkontrolovano')
        refs = set()
        for k, b in enumerate(d.get('bloky') or [], 1):
            t = b.get('typ')
            if t not in TYPY:
                errs.append(f'blok {k}: neznámý typ {t}')
                continue
            if t == 'obrazek':
                soubor = str(b.get('soubor') or '').strip()
                if not soubor:
                    errs.append(f'blok {k}: obrázek bez názvu souboru')
                else:
                    obr_cesta = kniha / 'obrazky' / soubor
                    if not obr_cesta.exists():
                        if soubor.startswith('drevorez-') and not prisne:
                            warns.append(f'blok {k}: obrázek {soubor} zatím neexistuje (dřevoryt k doplnění)')
                        else:
                            errs.append(f'blok {k}: obrázek {soubor} neexistuje')
                    elif obr_cesta.stat().st_size > MAX_OBRAZEK_KB * 1024:
                        kb = obr_cesta.stat().st_size // 1024
                        warns.append(f'blok {k}: obrázek {soubor} má {kb} kB (> {MAX_OBRAZEK_KB} kB – zvaž optimalizuj_obrazky.py)')
                errs += [f'blok {k}: {x}' for x in odkazy(text_of(b.get('popis')))]
                if hotovo and not b.get('popis'):
                    warns.append(f'blok {k}: obrázek bez popisu')
                continue
            de = b.get('orig') if b.get('orig') is not None else b.get('de')
            cs = b.get('cs')
            if b.get('zarovnat'):
                (errs if hotovo and d['stav'] == 'zkontrolovano' else warns).append(f'blok {k}: zarovnat: true (nespárováno)')
            if hotovo and not cs:
                errs.append(f'blok {k}: chybí cs')
            if not de and d.get('stav') != 'chybi_original':
                errs.append(f'blok {k}: chybí originál (de/orig)')
            if t == 'nadpis' and b.get('uroven') not in (1, 2, 3):
                errs.append(f'blok {k}: nadpis bez úrovně 1–3')
            if t in ('seznam', 'verse', 'tabulka'):
                if de is not None and not isinstance(de, list) or cs is not None and not isinstance(cs, list):
                    errs.append(f'blok {k}: {t} musí mít de i cs jako seznam')
                elif de and cs and len(de) != len(cs):
                    warns.append(f'blok {k}: {t} má DE {len(de)} a CS {len(cs)} položek')
            ct = text_of(cs)
            errs += [f'blok {k}: {x}' for x in odkazy(ct)]
            refs |= {int(x) for x in re.findall(r'\[\^(\d+)\]', ct)}
            if re.search(r'\}\*', ct):
                errs.append(f'blok {k}: nevyřešená značka {{…}}* (poznámka)')
            if '...' in ct or ct.strip().startswith('…') or ct.strip().endswith('…'):
                warns.append(f'blok {k}: „...“/„…“ na hranici – pokračování má být pokracovani: true')
            if re.search(r'[*\\]', text_of(de)):
                warns.append(f'blok {k}: v de zůstalo * nebo \\')
            if de and cs and t == 'odstavec':
                r = len(re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]', r'\1', ct)) / max(1, len(text_of(de)))
                if r < 0.55 or r > 1.9:
                    warns.append(f'blok {k}: nepoměr délek CS/DE {r:.2f} – chybí nebo přebývá text?')
            if hotovo and (prisne or d['stav'] == 'zkontrolovano'):
                ct_bez = re.sub(r'\{[^}]*\}', ' ', ct)
                nalez = [(m, hid, spr) for rx, hid, spr in zakaz for m in [rx.search(ct_bez)] if m]
                pojmy = pojmy_bloku(de, ct) if nalez else {}
                for m, hid, spr in nalez:
                    if hid in pojmy:
                        warns.append(f'blok {k}: „{m.group(0)}“ → podle glosáře „{spr}“ (v originálu „{pojmy[hid]}“)')
            if ocr and jazyk == 'de' and re.search(r'\bf(oll|ift|ein)\b', text_of(de)):
                warns.append(f'blok {k}: v de možná chyba OCR (foll/ift/fein)')
            if ocr and jazyk == 'it' and re.search(r'\bf(i|e|ono|opra|ua|ue|econdo)\b|ſ', text_of(de)):
                warns.append(f'blok {k}: v originále možná chyba OCR (ſ čtené jako f: fi/fe/fono/fopra/fua… nebo nepřevedené ſ)')
        for n in d.get('poznamky') or []:
            errs += [f'poznámka {n.get("n")}: {x}' for x in odkazy(str(n.get('text') or ''))]
        notes = {int(n['n']) for n in d.get('poznamky') or []}
        if refs - notes:
            errs.append(f'odkaz na neexistující poznámku {sorted(refs - notes)}')
        if notes - refs:
            warns.append(f'poznámka bez odkazu v textu {sorted(notes - refs)}')
        for e in errs:
            zpravy.append(f'{f.stem}: CHYBA {e}')
        for w in warns:
            zpravy.append(f'{f.stem}: VAROVÁNÍ {w}')
        n_err += len(errs)
        n_warn += len(warns)
    return len(files), n_err, n_warn, zpravy


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    prisne = '--prisne' in sys.argv
    sys.stdout.reconfigure(encoding='utf-8')
    n_files, n_err, n_warn, zpravy = zkontroluj_knihu(args[0], args[1:] or None, prisne=prisne)
    for z in zpravy:
        print(z)
    print(f'— {n_files} stran, {n_err} chyb, {n_warn} varování')
    sys.exit(1 if n_err else 0)


if __name__ == '__main__':
    main()
