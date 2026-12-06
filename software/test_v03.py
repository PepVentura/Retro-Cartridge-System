import tempfile
import unittest
from pathlib import Path
from rcs_v03 import discover, changes, validate

class MonitorTests(unittest.TestCase):
    def test_usb_partition(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d,"cartridge.json").touch()
            n={"name":"sda1","uuid":"test","mountpoints":[d]}
            self.assertEqual(len(discover({"blockdevices":[{"tran":"usb","children":[n]}]})),1)
            self.assertEqual(discover({"blockdevices":[{"tran":"nvme","children":[n]}]}),{})
    def test_changes(self):
        k=("sda1","uuid","/mnt/test")
        self.assertEqual(changes({}, {k:1}),([k],[]))
        self.assertEqual(changes({k:1},{k:1}),([],[]))
        self.assertEqual(changes({k:1},{}),([],[k]))
    def test_invalid(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(validate(Path(d))[0],"ERROR")
