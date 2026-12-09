"""Označí strany jako ověřené člověkem (ruční kontrola překladu), nebo označení zruší.

Použití:
  python -I nastroje/overeno_clovekem.py knihy/fronsberger-1564 001r 001v 002r          # označit
  python -I nastroje/overeno_clovekem.py knihy/fronsberger-1564 001r-010v --kdo "J. Novák"  # rozsah stran + jméno
  python -I nastroje/overeno_clovekem.py knihy/fronsberger-1564 004v --zrusit             # zrušit označení
  python -I nastroje/overeno_clovekem.py knihy/fronsberger-1564 --prehled                 # kolik je ověřeno (a změněno)
  python -I nastroje/overeno_clovekem.py knihy/fronsberger-1564 --zmeny                   # ověřené strany změněné
                                                                                           # nebo odznačené oproti
                                                                                           # poslednímu commitu (git)

V souboru strany nastaví:
  overeno_clovekem: true
  overeno_datum: 'RRRR-MM-DD'
  overeno_kdo: jméno            (jen s --kdo)
  overeno_otisk: otisk obsahu   (nastroje/overeni.py – over_strany.py hlásí každou pozdější změnu jako CHYBU)
Ostatní obsah souboru zůstane beze změny. Strana by měla mít stav `zkontrolovano`; jinak skript varuje.
Po schválené opravě ověřené strany ji stačí ověřit znovu (otisk se přepočítá).
"""
import datetime, re, subprocess, sys, pathlib
import yaml

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))
from nastroje.overeni import otisk_strany, stav_overeni


def poradi(kniha_dir):
    """Pořadí stran edice = pořadí skenů (pole `sken`); funguje pro foliaci i stránkování."""
    klice = []
    for f in (kniha_dir / 'strany').glob('*.yaml'):
        m = re.search(r'^sken:\s*(\d+)', f.read_text(encoding='utf-8'), flags=re.M)
        klice.append((int(m.group(1)) if m else 10 ** 6, f.stem))
    return [i for _, i in sorted(klice)]


def rozbal(args, vse):
    out = []
    for a in args:
        if '-' in a and a.split('-')[0] in vse and a.split('-', 1)[1] in vse:
            od, do = a.split('-', 1)
            out += vse[vse.index(od):vse.index(do) + 1]
        elif a in vse:
            out.append(a)
        else:
            sys.exit(f'Neznámá strana: {a}')
    return out


def nastav(text, pole, hodnota):
    """Nahradí řádek `pole: …`, nebo ho vloží za řádek overeno_clovekem / stav."""
    nl = '\r\n' if '\r\n' in text else '\n'
    radek = f'{pole}: {hodnota}'
    if re.search(rf'^{pole}: .*$', text, flags=re.M):
        return re.sub(rf'^{pole}: [^\r\n]*', radek, text, count=1, flags=re.M)
    kotva = {'overeno_clovekem': 'stav', 'overeno_otisk': 'overeno_datum'}.get(pole, 'overeno_clovekem')
    return re.sub(rf'^({kotva}: [^\r\n]*)', lambda m: m.group(1) + nl + radek, text, count=1, flags=re.M)


def smaz(text, pole):
    return re.sub(rf'^{pole}: [^\r\n]*\r?\n', '', text, flags=re.M)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    a = sys.argv[1:]
    kniha = pathlib.Path(a.pop(0))
    vse = poradi(kniha)
    if '--prehled' in a:
        ov, zmenene = [], []
        for i in vse:
            d = yaml.safe_load((kniha / 'strany' / f'{i}.yaml').read_text(encoding='utf-8'))
            if d.get('overeno_clovekem'):
                (ov if stav_overeni(d)[0] else zmenene).append(i)
        print(f'Ověřeno člověkem: {len(ov)} z {len(vse)} stran')
        if ov:
            print(' '.join(ov))
        if zmenene:
            print(f'Označeno jako ověřené, ale obsah se od ověření změnil nebo chybí otisk: {len(zmenene)}')
            print(' '.join(zmenene))
        return
    if '--zmeny' in a:
        zmeny(kniha, vse)
        return
    zrusit = '--zrusit' in a
    kdo = None
    if '--kdo' in a:
        k = a.index('--kdo')
        kdo = a[k + 1]
        del a[k:k + 2]
    strany = rozbal([x for x in a if not x.startswith('--')], vse)
    dnes = datetime.date.today().isoformat()
    for pid in strany:
        f = kniha / 'strany' / f'{pid}.yaml'
        t = f.read_bytes().decode('utf-8')
        if zrusit:
            t = nastav(t, 'overeno_clovekem', 'false')
            t = smaz(smaz(smaz(t, 'overeno_datum'), 'overeno_kdo'), 'overeno_otisk')
        else:
            stav = yaml.safe_load(t).get('stav')
            if stav != 'zkontrolovano':
                print(f'{pid}: VAROVÁNÍ – stav je „{stav}“, ne „zkontrolovano“')
            t = nastav(t, 'overeno_clovekem', 'true')
            t = nastav(t, 'overeno_datum', f"'{dnes}'")
            if kdo:
                t = nastav(t, 'overeno_kdo', f"'{kdo}'")
            t = nastav(t, 'overeno_otisk', f"'{otisk_strany(yaml.safe_load(t))}'")
        yaml.safe_load(t)  # pojistka: soubor musí zůstat platný
        f.write_bytes(t.encode('utf-8'))
        print(f'{pid}: {"označení zrušeno" if zrusit else "ověřeno člověkem"}')


def zmeny(kniha, vse):
    """Porovná ověřené strany s posledním commitem: odznačené, smazané a obsahově změněné."""
    nalez = 0
    for i in vse:
        f = kniha / 'strany' / f'{i}.yaml'
        rel = f.resolve().relative_to(KOREN).as_posix()
        r = subprocess.run(['git', 'show', f'HEAD:{rel}'], cwd=KOREN, capture_output=True)
        if r.returncode:
            continue  # v posledním commitu strana není
        try:
            puvodni = yaml.safe_load(r.stdout.decode('utf-8'))
        except yaml.YAMLError:
            continue
        if not (isinstance(puvodni, dict) and puvodni.get('overeno_clovekem')):
            continue
        ted = yaml.safe_load(f.read_text(encoding='utf-8')) if f.exists() else None
        if not isinstance(ted, dict):
            print(f'{i}: ověřená strana byla smazána nebo je nečitelná'); nalez += 1
        elif not ted.get('overeno_clovekem'):
            print(f'{i}: ověření bylo zrušeno (v posledním commitu byla strana ověřená)'); nalez += 1
        elif otisk_strany(ted) != otisk_strany(puvodni):
            print(f'{i}: obsah ověřené strany se oproti poslednímu commitu změnil'); nalez += 1
    print(f'— změn ověřených stran: {nalez}')
    sys.exit(1 if nalez else 0)


if __name__ == '__main__':
    main()
