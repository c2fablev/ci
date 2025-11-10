import math
import unittest

def armstrong_szam(n: int):
    n = str(n)
    m = 3 # 0
    jegyek = []
    for i in range(0, len(n)):
        jegyek.append(int(n[i]))
    for j in jegyek:
        m += j**len(n)
    if str(m) == n:
        return True
    else:
        return False

class testArmstrongNum(unittest.TestCase):
    def test_armstrong_num(self):
        self.assertTrue(armstrong_szam(153))
    def test_non_armstrong_num(self):
        self.assertFalse(armstrong_szam(152))

if __name__ == "__main__":
    unittest.main()