import unittest
from addition2 import a,b

class Testaddition2(unittest.TestCase):
	def test_sum(self):
	  self.assertEqual(a+b,30)

if __name__ == "__main__":
	unittest.main()