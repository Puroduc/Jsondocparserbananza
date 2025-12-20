import unittest
from main import nameandidcheck, sexcheck, expirationcheck


class messageTest(unittest.TestCase):
    def test_nameandidpassed(self):
        self.assertTrue(nameandidcheck(["manualpass1.json", "manualperm1.json", "manualvac1.json"]))

    def test_nameandidfailed(self):
        self.assertFalse(nameandidcheck(["manualpass2.json", "manualperm1.json", "manualvac1.json"]))

    def test_sexcheckpassed(self):
        self.assertTrue(sexcheck(["manualpass1.json", "manualperm1.json", "manualvac1.json"]))

    def test_sexcheckfailed(self):
        self.assertFalse(sexcheck(["manualpass2.json", "manualperm1.json", "manualvac1.json"]))

    def test_expirationcheckpassed(self):
        self.assertTrue(expirationcheck(["manualpass1.json", "manualperm1.json", "manualvac1.json"]))

    def test_expirationcheckfailed(self):
        self.assertFalse(expirationcheck(["manualpass2.json", "manualperm1.json", "manualvac1.json"]))
        
if __name__ == "__main__":
    unittest.main()