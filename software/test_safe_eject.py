import unittest
from unittest.mock import patch
from pathlib import Path
import tempfile
import json
from safe_eject import select_disk, pending

class EjectTests(unittest.TestCase):
    def setUp(self):
        self.key = ("sda1", "abc", "/media/cart")
        self.part = {"name":"sda1","uuid":"abc","type":"part","mountpoints":["/media/cart"]}
        self.disk = {"type":"disk","tran":"usb","children":[self.part]}

    def test_single_usb(self):
        self.assertEqual(select_disk([self.disk], self.key), (self.disk,self.part))

    def test_internal_disk(self):
        self.disk["tran"] = "nvme"
        with self.assertRaises(ValueError):
            select_disk([self.disk], self.key)

    def test_multiple_partitions(self):
        self.disk["children"].append({"name":"sda2"})
        with self.assertRaises(ValueError):
            select_disk([self.disk], self.key)

    def test_multiple_mounts(self):
        self.part["mountpoints"].append("/other")
        with self.assertRaises(ValueError):
            select_disk([self.disk], self.key)

    def test_pending_unknown_and_returned(self):
        with tempfile.TemporaryDirectory() as tmp, patch("safe_eject.RUNTIME", Path(tmp)):
            root = Path(tmp)
            self.assertIsNone(pending())
            token = "a"*32
            (root/"request.json").write_text(json.dumps({"token":token}))
            with self.assertRaises(ValueError):
                pending()
            status = root/(token+".json")
            status.write_text(json.dumps({"state":"RUNNING"}))
            with self.assertRaises(ValueError):
                pending()
            status.write_text(json.dumps({"state":"RETURNED","code":-11}))
            self.assertEqual(pending()[2], -11)
