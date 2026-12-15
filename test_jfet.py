import unittest

from src.jfet_model import current, curve
from src.self_bias import solve


class JFETTests(unittest.TestCase):
    def test_transfer_j1_j2_j3(self):
        self.assertEqual(curve(8, -4, -4, 0)[::100], [(-4, 0), (-2, 2), (0, 8)])
        self.assertEqual(current(8, -4, -5), 0)

    def test_saturation_j4_j5(self):
        q = solve(8, -4, 15, 2, 1)
        self.assertEqual((q.id_ma, q.vgs, q.vds), (2, -2, 9))
        self.assertTrue(q.valid)
        self.assertTrue(solve(8, -4, 8, 2, 1).valid)
        self.assertFalse(solve(8, -4, 6, 2, 1).valid)

    def test_invalid_j6(self):
        for args in [(8, 0, -2), (8, -4, 1), (0, -4, -1), (8, -4, float("nan"))]:
            with self.assertRaises(ValueError):
                current(*args)
        with self.assertRaises(ValueError):
            solve(8, -4, 15, 2, 0)

    def test_non_integer_root(self):
        q = solve(12, -4, 15, 2, 0.75)
        self.assertTrue(-4 < q.vgs < 0)
        self.assertAlmostEqual(q.id_ma, current(12, -4, q.vgs))
        self.assertAlmostEqual(q.vgs, -0.75 * q.id_ma)
