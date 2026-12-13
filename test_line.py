"""Základní testy simulace."""
import unittest

from logger import Logger
from part import Part
from production_line import ProductionLine
from robots import Assembler, Inspector, Painter, Robot, Welder


class TestRoboti(unittest.TestCase):
    """Testy jednotlivých robotů."""

    def test_robot_je_abstraktni(self):
        # samotného Robota nejde vytvořit -> musí nastat chyba TypeError
        with self.assertRaises(TypeError):
            Robot("Robot", "surový", 1, 0, 1)

    def test_svarec_odmitne_spatne_dvere(self):
        # svářeč bere jen surové dveře, svařené musí odmítnout
        svarec = Welder(3, 2, 0, 1)
        dvere = Part(1, "přední")
        dvere.stav = "svařený"
        self.assertFalse(svarec.prijmi(dvere))
        self.assertEqual(len(svarec.fronta), 0)

    def test_svarec_svari_dvere(self):
        # po 3 krocích musí být přední dveře svařené
        svarec = Welder(3, 2, 0, 1)
        dvere = Part(1, "přední")
        svarec.prijmi(dvere)
        for _ in range(3):
            svarec.tick(1)
        self.assertEqual(dvere.stav, "svařený")

    def test_predni_dvere_se_svari_dele(self):
        svarec = Welder(3, 2, 0, 1)
        self.assertEqual(svarec.cas_prace(Part(1, "přední")), 3)
        self.assertEqual(svarec.cas_prace(Part(2, "zadní")), 2)

    def test_kontrola_vyradi_zmetek(self):
        kontrola = Inspector(1, 1, 0, 1)   # zmetkovitost 1 = vždy zmetek
        dvere = Part(1, "zadní")
        kontrola.process(dvere)
        self.assertEqual(dvere.stav, "zmetek")

    def test_kontrola_pusti_dobre_dvere(self):
        kontrola = Inspector(1, 0, 0, 1)   # zmetkovitost 0 = nikdy zmetek
        dvere = Part(1, "zadní")
        kontrola.process(dvere)
        self.assertEqual(dvere.stav, "hotový")

    def test_robot_se_porouchal(self):
        lakovna = Painter(2, 1, 3)         # porucha 1 = porouchá se hned
        dvere = Part(1, "přední")
        dvere.stav = "svařený"
        lakovna.prijmi(dvere)
        lakovna.tick(1)
        self.assertEqual(lakovna.stav, "porucha")


class TestLinka(unittest.TestCase):
    """Test celé linky."""

    def test_vsechny_dvere_projdou_linkou(self):
        # linka bez poruch a bez zmetků -> všech 10 dveří musí být hotových
        roboti = [
            Welder(3, 2, 0, 1),
            Painter(2, 0, 1),
            Assembler(2, 0, 1),
            Inspector(1, 0, 0, 1),
        ]
        dily = [Part(i, "přední") for i in range(1, 6)]
        dily += [Part(i, "zadní") for i in range(6, 11)]

        linka = ProductionLine(roboti, dily, Logger(vypisovat=False))
        linka.spust(1)

        self.assertTrue(linka.je_hotovo())
        for dil in linka.vystup:
            self.assertEqual(dil.stav, "hotový")


# umožní spustit testy i příkazem "py test_line.py"
if __name__ == "__main__":
    unittest.main()