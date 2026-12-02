"""Paritní a logické testy JavaScriptu (nastroje/web/app.js) proti Pythonu (nastroje/build.py) přes Node.js."""
import json
import pathlib
import shutil
import subprocess
import sys
import unittest

KOREN = pathlib.Path(__file__).resolve().parent.parent
if str(KOREN) not in sys.path:
    sys.path.insert(0, str(KOREN))

from nastroje import build

APP_JS = KOREN / 'nastroje' / 'web' / 'app.js'


def _spust_node(skript, vstup):
    node = shutil.which('node')
    if not node:
        raise unittest.SkipTest('Node.js není dostupný v PATH')
    res = subprocess.run(
        [node, '-e', skript, str(APP_JS)],
        input=json.dumps(vstup, ensure_ascii=False),
        text=True,
        encoding='utf-8',
        capture_output=True,
        check=True,
    )
    return json.loads(res.stdout)


class TestParitaPyJs(unittest.TestCase):
    def test_norm_de_it_a_plain_shoda(self):
        de_vzorky = [
            'Oberst', 'Kriegßlewt', 'Zeügmaister', 'Veldtleger', 'Büchsenmeister',
            'Hauptmann', 'Fähnrich', 'Straff', 'Stadt', 'Freyheit', 'ſchützen', 'Růhr', 'Måss',
        ]
        it_vzorky = [
            'Artiglieria', 'Artiglierie', 'huomini', 'uomini', 'pezzo', 'pezzi',
            'ſoldati', 'città', 'giustizia', 'vffizio', 'y', 're', 'colubrina',
        ]
        obecne_vzorky = [
            'Cœur', 'œuvres', 'Siège', 'garçon', 'Præsidium', 'Æquus', 'ſoldats',
            'artillería', 'cañón', 'Bataillon', 'Veldtleger', 'Kriegßleut', 'van',
        ]
        plain_vzorky = [
            'Viz [[002r|tabule I]] a **velitel** *čety* {Oberst}[^1].',
            ['první *položka*', 'druhá {Landsknecht}*'],
            '',
            None,
        ]
        skript = (
            "const fs=require('fs');"
            "const api=require(process.argv[1]);"
            "const inp=JSON.parse(fs.readFileSync(0,'utf8'));"
            "console.log(JSON.stringify({"
            "de: inp.de.map(api.normNem),"
            "it: inp.it.map(api.normIt),"
            "obec: inp.obec.map(api.normObecna),"
            "frV: api.vyberNorm('fr')('Veldtleger'),"
            "laV: api.vyberNorm('la')('Præsidium'),"
            "lig: api.najdiPozici('Le cœur du régiment', 'coeur'),"
            "ss: api.najdiPozici('Die Kriegßleut ziehen', 'kriegssleut'),"
            "plain: inp.plain.map(api.plain)"
            "}));"
        )
        out = _spust_node(skript, {'de': de_vzorky, 'it': it_vzorky, 'obec': obecne_vzorky, 'plain': plain_vzorky})
        self.assertEqual(out['de'], [build.norm_de(s) for s in de_vzorky])
        self.assertEqual(out['it'], [build.norm_it(s) for s in it_vzorky])
        self.assertEqual(out['obec'], [build.norm_obecna(s) for s in obecne_vzorky])
        # FR nesmí použít německé v→f / dt→t!
        self.assertEqual(out['frV'], 'veldtleger')
        self.assertEqual(out['laV'], 'praesidium')
        self.assertEqual(out['lig'], {'od': 3, 'do': 7})
        self.assertEqual(out['ss'], {'od': 4, 'do': 14})
        self.assertEqual(out['plain'], [build.plain(s) for s in plain_vzorky])

    def test_najdi_heslo_shoda_s_odvod_tvar(self):
        presne_vse = {'oberst': 'oberst', 'mas': 'maz', 'reuter': 'jezdec'}
        de_map = {
            'oberst': 'oberst', 'obersten': 'oberst', 'oberste': 'oberst',
            'reuter': 'jezdec', 'reutern': 'jezdec',
            'mas': 'maz',  # 'masen' zakázáno (bez_odkazu)
        }
        presne, vyjimky = build.komprimuj_demap(presne_vse, de_map)
        poradi = {k: i for i, k in enumerate(presne)}
        dotazy = ['oberst', 'obersten', 'oberste', 'reuter', 'reutern', 'mas', 'masen', 'neznamy', '']
        skript = (
            "const fs=require('fs');"
            "const api=require(process.argv[1]);"
            "const inp=JSON.parse(fs.readFileSync(0,'utf8'));"
            "const najdi=api.vytvorNajdiHeslo(inp.demap, inp.demapx, inp.koncovky);"
            "console.log(JSON.stringify(inp.dotazy.map(najdi)));"
        )
        out = _spust_node(skript, {
            'demap': presne,
            'demapx': vyjimky,
            'koncovky': list(build.KONCOVKY),
            'dotazy': dotazy,
        })
        ocek = [vyjimky[k] or None if k in vyjimky else build.odvod_tvar(k, presne, poradi) for k in dotazy]
        self.assertEqual(out, ocek)

    def test_tisk_vyber_rozsahu_a_hledani_shod(self):
        # Regresní testy pro Fázi 1:
        # 1) Výběr rodiče v tisku musí zahrnout i jeho podkapitoly.
        # 2) Vyhledávání najde shodu v cs i de v témže bloku a správně namapuje pozici i s diakritikou.
        skript = (
            "const fs=require('fs');"
            "const api=require(process.argv[1]);"
            "const k1a={id:'k1a', u:2, od:2, do:4, rodic:'k1', deti:[]};"
            "const k1b={id:'k1b', u:2, od:4, do:6, rodic:'k1', deti:[]};"
            "const k1={id:'k1', u:1, od:0, do:6, rodic:null, deti:[k1a, k1b]};"
            "const k2={id:'k2', u:1, od:6, do:8, rodic:null, deti:[]};"
            "const oddily=[k1, k1a, k1b, k2];"
            "const pot = api.potomciOddilu(oddily, k1);"
            "const rozCely = api.slucTiskoveRozsahy(pot, 8);"
            "const rozNespoj = api.slucTiskoveRozsahy([k1a, k2], 8);"
            "const shoda = api.najdiPozici('Příliš žluťoučký kůň úpěl ďábelské ódy', 'zlutoucky');"
            "const shodaNfd = api.najdiPozici('P\\u0072\\u030ci\\u0301lis\\u030c z\\u030clut\\u030couc\\u030cky\\u0301', 'zlutoucky');"
            "console.log(JSON.stringify({pot: pot.map(x=>x.id), rozCely, rozNespoj, shoda, shodaNfd}));"
        )
        out = _spust_node(skript, {})
        self.assertEqual(out['pot'], ['k1', 'k1a', 'k1b'])
        self.assertEqual(out['rozCely'], [[0, 6]])
        self.assertEqual(out['rozNespoj'], [[2, 4], [6, 8]])
        self.assertEqual(out['shoda'], {'od': 7, 'do': 16})
        self.assertIsNotNone(out['shodaNfd'])
        self.assertEqual(out['shodaNfd']['od'], 10)

    def test_pozice_bubliny_preklapeni_a_okraje(self):
        skript = (
            "const api=require(process.argv[1]);"
            "const dole = api.vypoctiPoziciBubliny({left:100,top:100,bottom:120}, {w:300,h:120}, {w:800,h:600}, {x:0,y:50});"
            "const nahore = api.vypoctiPoziciBubliny({left:700,top:540,bottom:560}, {w:300,h:120}, {w:800,h:600}, {x:0,y:200});"
            "console.log(JSON.stringify({dole, nahore}));"
        )
        out = _spust_node(skript, {})
        self.assertFalse(out['dole']['nahore'])
        self.assertEqual(out['dole']['top'], 178)   # 50 + 120 + 8
        self.assertTrue(out['nahore']['nahore'])
        self.assertEqual(out['nahore']['top'], 612)  # 200 + 540 - 120 - 8
        self.assertEqual(out['nahore']['left'], 492)  # 800 - 300 - 8 (ořez pravého okraje)

    def test_casti_pro_rozsah(self):
        skript = (
            "const api=require(process.argv[1]);"
            "const casti=[{i:0,od:0,do:250},{i:1,od:250,do:500},{i:2,od:500,do:620}];"
            "console.log(JSON.stringify({"
            "jedna: api.castiProRozsah(casti, 260, 400).map(x=>x.i),"
            "pres: api.castiProRozsah(casti, 240, 260).map(x=>x.i),"
            "vse: api.castiProRozsah(casti, null, null).map(x=>x.i)"
            "}));"
        )
        out = _spust_node(skript, {})
        self.assertEqual(out['jedna'], [1])
        self.assertEqual(out['pres'], [0, 1])
        self.assertEqual(out['vse'], [0, 1, 2])


if __name__ == '__main__':
    unittest.main()
