import unittest


def divide(a, b):
    return a / b


# PasclCase UpperCamelCase
class TestDivide(unittest.TestCase):
    def test_divide(self):
        self.assertEqual(divide(10, 5), 2)


if __name__ == '__main__':
    unittest.main()
