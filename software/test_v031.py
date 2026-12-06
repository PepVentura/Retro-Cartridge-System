import unittest
from unittest.mock import patch
from rcs_v031 import eligible, identity

class TrustTests(unittest.TestCase):
    def test_exact_identity(self):
        with patch("rcs_v031.identity",return_value=["uuid","game","hash"]):
            self.assertTrue(eligible(None,None,[["uuid","game","hash"]]))
            self.assertFalse(eligible(None,None,[["uuid","game","other"]]))
            self.assertFalse(eligible(None,None,[]))
    def test_missing_uuid(self):
        with self.assertRaises(ValueError):
            identity(("sda1",None,"/mnt"),None)
