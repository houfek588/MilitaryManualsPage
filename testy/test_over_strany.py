"""Jednotkové testy pro nastroje/over_strany.py."""
import pathlib
import sys
import tempfile
import unittest

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))

from nastroje import over_strany


class TestOverStrany(unittest.TestCase):
    def _zaklad(self, root):
        k = root / 'kniha'
        (k / 'strany').mkdir(parents=True)
        (k / 'obrazky').mkdir(parents=True)
        (k / 'kniha.yaml').write_text('id: kniha\njazyk: de\n', encoding='utf-8')
        (k / 'glosar.yaml').write_text('hesla: []\n', encoding='utf-8')
        return k

    def test_chybejici_drevorez_varuje_a_v_prisnem_selze(self):
        with tempfile.TemporaryDirectory() as td:
            k = self._zaklad(pathlib.Path(td))
            (k / 'strany' / '001r.yaml').write_text(
                'id: 001r\n'
                'sken: 1\n'
                'stav: prelozeno\n'
                'overeno_clovekem: false\n'
                'bloky:\n'
                '  - typ: obrazek\n'
                '    soubor: drevorez-1.jpg\n'
                '    popis: "Ukázka"\n',
                encoding='utf-8',
            )
            _, err_norm, warn_norm, _ = over_strany.zkontroluj_knihu(k, prisne=False)
            self.assertEqual(err_norm, 0)
            self.assertGreaterEqual(warn_norm, 1)

            _, err_prisne, _, zpravy = over_strany.zkontroluj_knihu(k, prisne=True)
            self.assertEqual(err_prisne, 1)
            self.assertTrue(any('drevorez-1.jpg' in z and 'CHYBA' in z for z in zpravy))

    def test_neplatny_odkaz_a_poznamka(self):
        with tempfile.TemporaryDirectory() as td:
            k = self._zaklad(pathlib.Path(td))
            (k / 'strany' / '001r.yaml').write_text(
                'id: 001r\n'
                'sken: 1\n'
                'stav: zkontrolovano\n'
                'overeno_clovekem: false\n'
                'bloky:\n'
                '  - typ: odstavec\n'
                '    de: "Text"\n'
                '    cs: "Viz [[neexistuje|zde]][^9]"\n',
                encoding='utf-8',
            )
            _, err, _, zpravy = over_strany.zkontroluj_knihu(k, prisne=True)
            self.assertEqual(err, 2)
            self.assertTrue(any('neexistující stranu' in z for z in zpravy))
            self.assertTrue(any('neexistující poznámku' in z for z in zpravy))


if __name__ == '__main__':
    unittest.main()
