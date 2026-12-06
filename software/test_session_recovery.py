import unittest
from unittest.mock import patch
from session_recovery import classify
from session_identity import active, identity
import os

class RecoveryTests(unittest.TestCase):
    def test_legacy(self):
        self.assertEqual(classify({"state":"RUNNING"}), "LEGACY_OR_INCOMPLETE")

    def test_live(self):
        with self.assertRaises(ValueError):
            classify({"state":"RUNNING","runner":identity(os.getpid())})

    def test_pid_reuse(self):
        record = identity(os.getpid())
        record["start_ticks"] += 1
        self.assertFalse(active(record))

    def test_missing_processes(self):
        record = {"pid":123,"start_ticks":1,"boot_id":"old"}
        with patch("session_identity.identity", return_value=None):
            self.assertEqual(classify({"state":"RUNNING","runner":record,"child":record}),
                             "PROCESSES_NOT_FOUND")

    def test_returned_not_recovered(self):
        with self.assertRaises(ValueError):
            classify({"state":"RETURNED","code":0})

    def test_invalid_identity(self):
        with self.assertRaises(ValueError):
            classify({"state":"RUNNING","child":{"pid":1}})
