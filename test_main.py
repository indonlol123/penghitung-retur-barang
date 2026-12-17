import unittest
from main import retur
class T(unittest.TestCase):
    def test_retur(self): self.assertEqual(retur(5,20000,40),(100000,45))
if __name__=="__main__": unittest.main()
