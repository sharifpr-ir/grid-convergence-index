import math
import unittest

from gci import cell_size, gci


def sizes(cells, dim=2):
    return [cell_size(n, dim) for n in cells]


class PublishedValues(unittest.TestCase):
    """The three sample columns of Celik et al. (2008), Table 1."""

    def check(self, phi, cells, order, phi_ext, gci_percent, kind):
        r = gci(phi, sizes(cells))
        self.assertAlmostEqual(r.order, order, delta=0.01)
        self.assertAlmostEqual(r.phi_ext, phi_ext, delta=1e-3)
        self.assertAlmostEqual(100 * r.gci_fine, gci_percent, delta=0.05)
        self.assertEqual(r.kind, kind)

    def test_columns(self):
        self.check([6.063, 5.972, 5.863], [18000, 8000, 4500], 1.53, 6.1685, 2.2, "monotonic")
        self.check([10.7880, 10.7250, 10.6050], [18000, 4500, 980], 0.75, 10.8801, 1.1, "monotonic")
        self.check([6.0042, 5.9624, 6.0909], [18000, 4500, 980], 1.51, 6.0269, 0.5, "oscillatory")


class KnownOrder(unittest.TestCase):
    def test_trapezoid_rule_is_second_order(self):
        def integral(n):
            return math.pi / n * sum(math.sin(math.pi * i / n) for i in range(1, n))

        r = gci([integral(n) for n in (40, 20, 10)], sizes((40, 20, 10), dim=1))
        self.assertAlmostEqual(r.order, 2, delta=0.02)
        self.assertAlmostEqual(r.phi_ext, 2, delta=1e-4)
        self.assertGreater(r.gci_fine, abs(integral(40) - 2) / 2)


class BadInput(unittest.TestCase):
    def test_stops_with_an_error(self):
        for phi, h in (([1, 1, 2], [1, 2, 4]), ([1, 2, 3], [4, 2, 1]), ([1, 2], [1, 2])):
            with self.assertRaises(ValueError):
                gci(phi, h)


if __name__ == "__main__":
    unittest.main()
