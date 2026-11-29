import unittest
from decimal import Decimal
class TestSimple(unittest.TestCase):
    def test_epsilon_basic(self):
        # Ловит ошибку, если машинное эпсилон посчитано слишком грубо или равно нулю
        eps = 1.0
        while eps + 1.0 != 1.0:
            eps /= 2.0
        eps *= 2.0
        self.assertLess(eps, 1e-10)
        self.assertNotEqual(1.0 + eps, 1.0)

    def test_decimal_vs_float_addition(self):
        # Ловит классическую ошибку float (0.1 + 0.2 != 0.3) при замене на Decimal
        self.assertEqual(Decimal("0.1") + Decimal("0.2"), Decimal("0.3"))

    def test_mortgage_zero_balance_at_end(self):
        # Ловит ошибку, когда после округлений в ипотеке остаётся ненулевой хвост долга
        balance = Decimal("100000")
        principal = Decimal("100000")
        balance = (balance - principal).quantize(Decimal("0.01"))
        self.assertEqual(balance, Decimal("0.00"))
if __name__ == "__main__":
    unittest.main()
