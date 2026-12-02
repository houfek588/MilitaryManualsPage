"""Testy třívrstvého sdíleného glosáře (glosar/zaklad.yaml + glosar/jazyky/*.yaml + knihy/*/glosar.yaml)."""
import pathlib
import sys
import tempfile
import unittest
import yaml

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))

from nastroje import glosar_io

GLOSAR_DIR = KOREN / 'glosar'
KNIHY_DIR = KOREN / 'knihy'


class TestSdilenaStrukturaGlosare(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.zaklad = yaml.safe_load((GLOSAR_DIR / 'zaklad.yaml').read_text(encoding='utf-8'))
        cls.zaklad_ids = {h['id']: h for h in cls.zaklad['hesla']}

    def test_zaklad_bez_duplicit_a_platne_kategorie(self):
        kategorie = self.zaklad.get('kategorie') or {}
        self.assertGreater(len(kategorie), 0)
        videne = set()
        videne_cs = {}
        for h in self.zaklad['hesla']:
            hid = h['id']
            self.assertTrue(hid.isascii(), f'Ne-ASCII id v glosar/zaklad.yaml: {hid}')
            self.assertNotIn(hid, videne, f'Duplicitní id v glosar/zaklad.yaml: {hid}')
            videne.add(hid)
            cs = str(h.get('cs') or '').strip()
            self.assertTrue(cs, f'Chybí cs u {hid}')
            cs_k = cs.lower()
            self.assertNotIn(cs_k, videne_cs, f'Duplicitní české heslo „{cs}“ pod dvěma id: {videne_cs.get(cs_k)} a {hid}')
            videne_cs[cs_k] = hid
            self.assertIn(h.get('kategorie'), kategorie, f'Neznámá kategorie u {hid}: {h.get("kategorie")}')
            self.assertNotIn('de', h, f'Jazykové pole de nepatří do zaklad.yaml ({hid})')
            self.assertNotIn('tvary', h, f'Jazykové pole tvary nepatří do zaklad.yaml ({hid})')

        # Ověření sjednocených rozhodnutí z GLOSAR.md § 4
        self.assertEqual(self.zaklad_ids['basta']['cs'], 'bašta')
        self.assertEqual(self.zaklad_ids['most']['cs'], 'most')
        self.assertEqual(self.zaklad_ids['svah-hradba']['cs'], 'svah hradby / valu')
        self.assertNotIn('svah', self.zaklad_ids)
        self.assertEqual(self.zaklad_ids['slechtic-od-del']['cs'], 'šlechtic dělostřelectva')
        self.assertEqual(self.zaklad_ids['rota']['cs'], 'rota')
        self.assertEqual(self.zaklad_ids['rada']['cs'], 'řada')
        self.assertEqual(self.zaklad_ids['lecka']['cs'], 'léčka')
        self.assertEqual(self.zaklad_ids['pulmesic-sik']['cs'], 'půlměsíc (šik)')

    def test_jazykove_vrstvy_bez_osirelych_klicu(self):
        soubory = sorted((GLOSAR_DIR / 'jazyky').glob('*.yaml'))
        self.assertGreaterEqual(len(soubory), 2)
        for sf in soubory:
            data = yaml.safe_load(sf.read_text(encoding='utf-8')) or {}
            tvary = data.get('tvary') or {}
            self.assertGreater(len(tvary), 0, f'Prázdné tvary v {sf.name}')
            for hid, seznam in tvary.items():
                self.assertIn(hid, self.zaklad_ids, f'Osiřelé id „{hid}“ v {sf.name} (chybí v zaklad.yaml)')
                self.assertIsInstance(seznam, list)
                self.assertGreater(len(seznam), 0, f'Prázdný seznam tvarů pro {hid} v {sf.name}')

    def test_knizni_glosare_slouceni_a_bez_duplicit(self):
        for k in sorted(d for d in KNIHY_DIR.iterdir() if (d / 'kniha.yaml').exists()):
            with self.subTest(kniha=k.name):
                lok = yaml.safe_load((k / 'glosar.yaml').read_text(encoding='utf-8')) or {}
                lok_ids = [h['id'] for h in lok.get('hesla') or []]
                self.assertEqual(len(lok_ids), len(set(lok_ids)), f'Duplicitní id v {k.name}/glosar.yaml')

                slouc = glosar_io.nacti_glosar(k)
                kats = slouc['kategorie']
                for h in slouc['hesla']:
                    self.assertTrue(h.get('cs'), f'{k.name}: chybí cs u {h["id"]}')
                    self.assertIn(h.get('kategorie'), kats, f'{k.name}: neznámá kategorie u {h["id"]}')


class TestGlosarMergeLogika(unittest.TestCase):
    def test_trivrstve_slouceni_a_priorita_knihy(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            gdir = root / 'glosar'
            (gdir / 'jazyky').mkdir(parents=True)
            kdir = root / 'knihy' / 'demo-1600'
            kdir.mkdir(parents=True)

            (gdir / 'zaklad.yaml').write_text(
                'kategorie:\n  zbrane: Zbraně\n  delostrelectvo: Dělostřelectvo\n'
                'hesla:\n'
                '  - id: lafeta\n    cs: lafeta\n    kategorie: delostrelectvo\n    nepouzivat: [pažba]\n'
                '  - id: pazba\n    cs: pažba\n    kategorie: zbrane\n'
                '  - id: vyradit-me\n    cs: staré\n    kategorie: zbrane\n',
                encoding='utf-8',
            )
            (gdir / 'jazyky' / 'de.yaml').write_text(
                'bez_odkazu: [Massen]\n'
                'tvary:\n  lafeta: [Laden, Laffete]\n  pazba: [Schafft]\n',
                encoding='utf-8',
            )
            (kdir / 'kniha.yaml').write_text('id: demo-1600\njazyk: de\n', encoding='utf-8')
            (kdir / 'glosar.yaml').write_text(
                'bez_odkazu: [Zug]\n'
                'hesla:\n'
                '  - id: pazba\n    tvary: [Laden]\n'
                '  - id: vyradit-me\n    vynechat: true\n'
                '  - id: mistni-pan\n    cs: Místní pán\n    kategorie: zbrane\n    tvary: [Herr]\n',
                encoding='utf-8',
            )

            g = glosar_io.nacti_glosar(kdir, glosar_dir=gdir)
            self.assertEqual(g['bez_odkazu'], ['Massen', 'Zug'])
            poradi = [h['id'] for h in g['hesla']]
            self.assertNotIn('vyradit-me', poradi)
            # Knižní prioritní heslo pazba musí být před sdíleným lafeta (homonymum Laden)
            self.assertLess(poradi.index('pazba'), poradi.index('lafeta'))
            mapa = {h['id']: h for h in g['hesla']}
            self.assertEqual(mapa['pazba']['de'], ['Laden', 'Schafft'])
            self.assertEqual(mapa['mistni-pan']['de'], ['Herr'])

            # Neexistující jazykový soubor (fr.yaml) nesmí vyvolat chybu
            g_fr = glosar_io.nacti_glosar(kdir, jazyk='fr', glosar_dir=gdir)
            self.assertIn('pazba', {h['id'] for h in g_fr['hesla']})


if __name__ == '__main__':
    unittest.main()
