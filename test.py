import unittest
from main import *


class Divider(unittest.TestCase):
    def test_divide(self):
        missing = [
            [],
            [],
            [],
            [],
            [],
            [],
            []
        ]
        weekend = True
        division = divide(missing, weekend)



if __name__ == '__main__':
    unittest.main()
