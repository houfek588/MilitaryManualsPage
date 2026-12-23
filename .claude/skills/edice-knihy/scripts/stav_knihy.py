"""Přehled rozpracovanosti knihy: stavy stran, chybějící soubory, záznam v KNIHY.md a podezřelé hranice stran.

Použití:  python -I .claude/skills/edice-knihy/scripts/stav_knihy.py knihy/<kniha>
Doplňuje over_strany.py (formát jednotlivých stran); nic nemění. Návratový kód 1 = něco chybí nebo není dokončeno.
Podezřelé hranice jsou jen upozornění k ověření na skenu, kód neovlivní.
"""
import re
import sys
from collections import Counter
from pathlib import Path

KOREN = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(KOREN / 'nastroje'))
from yaml_io import nacti  # noqa: E402

PRACE = {   # stav strany → co jí chybí (přepis a překlad je jiná práce než revize)
    'chybi_original': 'přepis, překlad i revize',
    'chybi_preklad': 'překlad a revize',
    'castecne': 'dokončení překladu a revize',
    'prelozeno': 'revize',
}
KONEC_VETY = re.compile(r'[.!?:;/)\]“"’»]$')


def text_bloku(blok):
    """Originál bloku jako jeden řetězec (seznamy a tabulky zploštěné)."""
    def slova(x):
        return ' '.join(slova(y) for y in x) if isinstance(x, list) else str(x or '')
    return slova(blok.get('de', blok.get('orig'))).strip()


def useky(strany, ids):
    """Souvislé úseky stran v pořadí skenů, např. „078r–128v, errata“."""
    vysledek, usek = [], []
    for s in strany + [{'id': None}]:
        if s['id'] in ids:
            usek.append(s['id'])
        elif usek:
            vysledek.append(usek[0] if len(usek) == 1 else f'{usek[0]}–{usek[-1]}')
            usek = []
    return ', '.join(vysledek)


def hranice(strany):
    """Dvojice sousedních stran, kde nejspíš chybí `pokracovani` nebo zůstala kustoda."""
    nalezy = []
    for a, b in zip(strany, strany[1:]):
        if not a.get('bloky') or not b.get('bloky'):
            continue
        posledni, prvni = a['bloky'][-1], b['bloky'][0]
        konec, zacatek = text_bloku(posledni).split(), text_bloku(prvni).split()
        if not konec or not zacatek or posledni.get('typ') != 'odstavec' or prvni.get('typ') != 'odstavec':
            continue
        if not prvni.get('pokracovani') and not KONEC_VETY.search(konec[-1]) and zacatek[0][0].islower():
            nalezy.append(f"{a['id']} → {b['id']}: věta nekončí, ale {b['id']} nemá pokracovani: true "
                          f"(„… {' '.join(konec[-3:])}“ | „{' '.join(zacatek[:3])} …“)")
        if len(konec[-1]) > 3 and konec[-1] == zacatek[0]:
            nalezy.append(f"{a['id']} → {b['id']}: stejné slovo na konci i na začátku, možná kustoda („{konec[-1]}“)")
    return nalezy


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) != 2 or sys.argv[1] in ('-h', '--help'):
        print(__doc__)
        return 2
    kniha = KOREN / 'knihy' / Path(sys.argv[1].rstrip('/\\')).name
    if not (kniha / 'kniha.yaml').is_file():
        print(f'CHYBÍ {kniha.relative_to(KOREN).as_posix()}/kniha.yaml – kniha není založená')
        return 1
    chybi = []
    strany = sorted((nacti(f) for f in (kniha / 'strany').glob('*.yaml')), key=lambda s: float(s.get('sken') or 0))
    stavy = Counter(s.get('stav') for s in strany)
    print(f"{kniha.name}: {len(strany)} stran, " + ', '.join(f'{k} {v}' for k, v in stavy.most_common())
          + f", ověřeno člověkem {sum(s.get('overeno_clovekem') is True for s in strany)}")
    if not strany:
        chybi.append('strany/*.yaml')
    for stav, prace in PRACE.items():
        ids = [s['id'] for s in strany if s.get('stav') == stav]
        if ids:
            chybi.append(f"{prace} u {len(ids)} stran ({stav}): {useky(strany, set(ids))}")
    for soubor in ('glosar.yaml', 'zdroje/ZADANI_AGENTUM.md', 'zdroje/ZADANI_REVIZE.md', 'SPORNA_MISTA.md'):
        if not (kniha / soubor).is_file():
            chybi.append(soubor)
    if not list((kniha / 'zdroje' / 'kontrola').glob('*.md')):
        chybi.append('zprávy v zdroje/kontrola/')
    for soubor in (kniha / 'zdroje').glob('ZADANI_*.md'):
        if '<Šablona' in soubor.read_text(encoding='utf-8'):
            chybi.append(f'vyplnění šablony {soubor.name}')
    if (kniha / 'glosar.yaml').is_file():
        ids = Counter(h['id'] for h in (nacti(kniha / 'glosar.yaml') or {}).get('hesla') or [])
        dvakrat = [i for i, n in ids.items() if n > 1]
        if dvakrat:
            chybi.append(f"sloučení zdvojených id v glosar.yaml: {', '.join(dvakrat)}")

    katalog, _, zdroje = (KOREN / 'KNIHY.md').read_text(encoding='utf-8').partition('\n## Zdroje')
    if f'`{kniha.name}`' not in katalog:
        chybi.append('záznam v KNIHY.md › Katalog')
    if f'`{kniha.name}`' not in zdroje:
        chybi.append('záznam v KNIHY.md › Zdroje')
    pocet = len(list((KOREN / 'knihy').glob('*/kniha.yaml')))
    uvedeno = re.search(r'\((\d+) knih', katalog)
    if uvedeno and int(uvedeno[1]) != pocet:
        chybi.append(f'počet knih v KNIHY.md (uvedeno {uvedeno[1]}, složek {pocet})')

    for x in chybi:
        print('CHYBÍ', x)
    for x in hranice(strany):
        print('OVĚŘ ', x)
    print('Nic nechybí.' if not chybi else f'Nedokončeno: {len(chybi)}')
    return 1 if chybi else 0


if __name__ == '__main__':
    sys.exit(main())
