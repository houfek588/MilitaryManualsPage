"""Stáhne text (OCR) jednotlivých stran z e-rara.ch podle IIIF manifestu a uloží ho po skenech.

Číslo skenu = pořadí plátna (canvas) v manifestu; id strany e-rara se bere z obrázkové služby plátna (čísla stran
nejsou souvislá). Text se stahuje z `https://www.e-rara.ch/<portal>/download/fulltext/plain/<id>`.

Použití: python -I nastroje/stahni_ocr_erara.py knihy/<kniha> <titleinfo-id> [portal] [cilova-slozka]
  portal = část adresy e-rara (zut = ETH-Bibliothek, bes_1 = UB Bern …), výchozí zut
Výstup: zdroje/manifest_<id>.json, zdroje/<cilova-slozka>/NNNN.txt (výchozí ocr_erara) a zdroje/<…>/ids.tsv
(sken → id strany e-rara → štítek plátna).
"""
import json, sys, time, pathlib, urllib.request

kniha = pathlib.Path(sys.argv[1])
tid = sys.argv[2]
portal = sys.argv[3] if len(sys.argv) > 3 else 'zut'
out = kniha / 'zdroje' / (sys.argv[4] if len(sys.argv) > 4 else 'ocr_erara')
out.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding='utf-8')


def stahni(url):
    for pokus in range(4):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (edice; skript)'})
            return urllib.request.urlopen(req, timeout=60).read()
        except Exception as e:
            print('chyba', url, e); time.sleep(3 * (pokus + 1))
    return None


mf = kniha / 'zdroje' / f'manifest_{tid}.json'
if not mf.exists():
    mf.write_bytes(stahni(f'https://www.e-rara.ch/i3f/v20/{tid}/manifest'))
man = json.loads(mf.read_text(encoding='utf-8'))
radky = []
for i, c in enumerate(man['sequences'][0]['canvases'], 1):
    pid = c['images'][0]['resource']['service']['@id'].rstrip('/').rsplit('/', 1)[-1]
    radky.append(f"{i}\t{pid}\t{c.get('label', '')}")
    f = out / f'{i:04d}.txt'
    if f.exists():
        continue
    b = stahni(f'https://www.e-rara.ch/{portal}/download/fulltext/plain/{pid}')
    if b is None:
        continue
    f.write_text(b.decode('utf-8', errors='replace').strip(), encoding='utf-8')
    time.sleep(0.3)
(out / 'ids.tsv').write_text('sken\tid\tstitek\n' + '\n'.join(radky) + '\n', encoding='utf-8')
print('hotovo', len(radky), 'skenů →', out)
