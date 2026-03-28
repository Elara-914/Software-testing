import unittest
def my_sum(a, b):
    return a+b
class MyTest(unittest.TestCase):
    def test_sum(self):
        s = my_sum(1, 2)
        self.assertEquals(s, 3)