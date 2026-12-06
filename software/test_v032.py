import unittest
from unittest.mock import patch, Mock
from steam_launcher import steam_url, gaming_mode

class SteamTests(unittest.TestCase):
    def test_url(self):
        self.assertEqual(steam_url("123456789"), "steam://rungameid/123456789")
    def test_invalid_id(self):
        for value in ("0", "abc", "1;echo", "18446744073709551616"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                steam_url(value)
    @patch("steam_launcher.subprocess.run")
    def test_session(self, run):
        for state, expected in (("active", True), ("inactive", False)):
            run.return_value = Mock(stdout=state+"\n")
            self.assertEqual(gaming_mode(), expected)
        run.return_value = Mock(stdout="unknown\n")
        with self.assertRaises(ValueError):
            gaming_mode()
