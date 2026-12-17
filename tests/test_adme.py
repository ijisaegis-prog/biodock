import unittest
from biodock.adme import lipinski_pass


class TestBioDock(unittest.TestCase):
    def test_lipinski(self):
        self.assertTrue(lipinski_pass(320.0, 2.5, 2, 4)["drug_like"])
        self.assertFalse(lipinski_pass(650.0, 6.2, 7, 12)["drug_like"])


if __name__ == "__main__":
    unittest.main()
