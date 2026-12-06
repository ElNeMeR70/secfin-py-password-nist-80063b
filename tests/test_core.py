import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        self.assertTrue(core.check_nist('Correct-Horse-Battery-2026')['compliant'])
if __name__=='__main__': unittest.main()
