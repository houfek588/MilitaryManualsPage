"""Integrační kontrola invariantů vygenerovaného webu v docs/."""
import json
import pathlib
import re
import sys
import unittest

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))

DOCS = KOREN / 'docs'
KNIHY = KOREN / 'knihy'


def _nacti_edici(slug):
    cesta = DOCS / slug / 'data.js'
    raw = cesta.read_text(encoding='utf-8')
    data = json.loads(raw.removeprefix('window.EDICE = ').rstrip().rstrip(';'))
    if data.get('casti'):
        bloky = [None] * data['bloky_pocet']
        for c in data['casti']:
            soub = DOCS / slug / c['f'].split('?')[0]
            assert soub.exists(), f'Chybí část {soub}'
            craw = soub.read_text(encoding='utf-8').strip()
            prefix = f'window.EDICE_CAST({c["i"]},'
            assert craw.startswith(prefix) and craw.endswith(');'), f'Neplatný formát {soub}'
            arr = json.loads(craw[len(prefix):-2])
            assert len(arr) == c['do'] - c['od'], f'Nesedí počet bloků v {soub}'
            bloky[c['od']:c['do']] = arr
        assert all(b is not None for b in bloky), f'{slug}: mezery v částech bloků'
        data['bloky'] = bloky
    return data


class TestDataInvarianty(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.knihy = sorted(d.name for d in KNIHY.iterdir() if (d / 'kniha.yaml').exists())
        if not DOCS.exists():
            raise unittest.SkipTest('Složka docs/ neexistuje – spusť nejdřív python -I nastroje/build.py')

    def test_staticke_stranky_bez_nenahrazenych_placeholdu(self):
        for nazev in ('index.html', 'o-projektu.html'):
            cesta = DOCS / nazev
            self.assertTrue(cesta.exists(), f'Chybí {cesta}')
            html = cesta.read_text(encoding='utf-8')
            self.assertNotRegex(html, r'\{\{[A-Z0-9_]+\}\}', f'Nenahrazený placeholder v {nazev}')
        # o-projektu musí uvádět více zdrojů skenů než jen BSB
        o_proj = (DOCS / 'o-projektu.html').read_text(encoding='utf-8')
        self.assertIn('Bayerische Staatsbibliothek', o_proj)
        self.assertIn('Universitätsbibliothek Bern', o_proj)
        self.assertIn('Getty Research Institute', o_proj)
        # SEO: meta description, Open Graph, sitemap.xml a robots.txt
        for nazev in ('index.html', 'o-projektu.html'):
            html = (DOCS / nazev).read_text(encoding='utf-8')
            self.assertIn('<meta name="description"', html)
            self.assertIn('property="og:title"', html)
        self.assertTrue((DOCS / 'sitemap.xml').exists())
        self.assertTrue((DOCS / 'robots.txt').exists())
        sm = (DOCS / 'sitemap.xml').read_text(encoding='utf-8')
        for slug in self.knihy:
            self.assertIn(f'/{slug}/</loc>', sm)

    def test_vsechny_knihy_maji_platna_data_a_obrazky(self):
        self.assertGreaterEqual(len(self.knihy), 1)
        for slug in self.knihy:
            with self.subTest(kniha=slug):
                idx = DOCS / slug / 'index.html'
                self.assertTrue(idx.exists())
                self.assertNotRegex(idx.read_text(encoding='utf-8'), r'\{\{[A-Z0-9_]+\}\}')

                data = _nacti_edici(slug)
                stranky = data['stranky']
                bloky = data['bloky']
                oddily = data['oddily']
                self.assertGreater(len(stranky), 0)
                self.assertGreater(len(oddily), 0)

                oddil_ids = {s['id'] for s in oddily}
                for s in oddily:
                    self.assertGreaterEqual(s['od'], 0)
                    self.assertLessEqual(s['od'], s['do'])
                    self.assertLessEqual(s['do'], len(bloky))
                    self.assertGreaterEqual(s['p'], 0)
                    self.assertLess(s['p'], len(stranky))
                    if s.get('rodic') is not None:
                        self.assertIn(s['rodic'], oddil_ids)

                obr_dir = DOCS / slug / 'obrazky'
                if data.get('titul_zaloha'):
                    self.assertTrue((obr_dir / data['titul_zaloha']).exists())

                for bi, b in enumerate(bloky):
                    self.assertIsNotNone(b.get('s'), f'{slug} blok {bi} nemá oddíl')
                    self.assertIn(b['s'], oddil_ids)
                    self.assertGreaterEqual(b['p'], 0)
                    self.assertLess(b['p'], len(stranky))
                    if b.get('img'):
                        self.assertTrue((obr_dir / b['img']).exists(), f'{slug}: chybí obrázek {b["img"]}')

                for h in data['hesla']:
                    self.assertTrue(h.get('de'), f'{slug}: heslo {h["id"]} v rejstříku nemá cizojazyčný ekvivalent')
                    for bi, od, do_ in h['v']:
                        self.assertGreaterEqual(bi, 0)
                        self.assertLess(bi, len(bloky))
                        self.assertGreaterEqual(od, 0)
                        self.assertLess(od, do_)


if __name__ == '__main__':
    unittest.main()
