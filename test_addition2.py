import unittest
from addition1 import add

class TestAddition(unittest.TestCase):
    def test_sum(self):
        self.assertEqual(add(10, 20), 30)

if __name__ == '__main__':
    unittest.main()