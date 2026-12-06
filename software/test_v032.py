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
    def test_gaming_session(self, run):
        run.side_effect = [Mock(stdout="active\n"), Mock(stdout="XDG_CURRENT_DESKTOP=gamescope\nDESKTOP_SESSION=gamescope-session-ogui-steam\n")]
        self.assertTrue(gaming_mode())
        self.assertIn("gamescope-session-plus@ogui-steam.service", run.call_args_list[0].args[0])

    @patch("steam_launcher.subprocess.run")
    def test_desktop_session(self, run):
        for state in ("inactive", "unknown"):
            run.side_effect = [Mock(stdout=state+"\n"), Mock(stdout="XDG_CURRENT_DESKTOP=KDE\nDESKTOP_SESSION=plasma\n")]
            self.assertFalse(gaming_mode())

    @patch("steam_launcher.subprocess.run")
    def test_unknown_session(self, run):
        for state, env in (("inactive", ""), ("active", "XDG_CURRENT_DESKTOP=KDE\nDESKTOP_SESSION=plasma"), ("inactive", "XDG_CURRENT_DESKTOP=gamescope\nDESKTOP_SESSION=gamescope-session-ogui-steam")):
            run.side_effect = [Mock(stdout=state), Mock(stdout=env)]
            with self.assertRaises(ValueError):
                gaming_mode()

    @patch("steam_launcher.subprocess.run")
    def test_forced_modes(self, run):
        self.assertTrue(gaming_mode("steam"))
        self.assertFalse(gaming_mode("desktop"))
        with self.assertRaises(ValueError):
            gaming_mode("invalid")
        run.assert_not_called()
