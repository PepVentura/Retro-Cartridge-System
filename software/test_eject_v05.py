import unittest
from eject_v05 import absent, unmounted_disk, MESSAGES

class EjectTests(unittest.TestCase):
    def setUp(self):
        self.part=dict(name="sda1",path="/dev/sda1",type="part",tran=None,uuid="abc",mountpoints=["/mnt"],**{"maj:min":"8:1"})
        self.disk=dict(name="sda",path="/dev/sda",type="disk",tran="usb",uuid=None,mountpoints=[],children=[self.part],**{"maj:min":"8:0"})
    def test_unmounted(self):
        d=dict(self.disk,children=[dict(self.part,mountpoints=[])])
        self.assertEqual(unmounted_disk([d],self.disk,self.part),d)
    def test_mounted(self):
        with self.assertRaises(ValueError):
            unmounted_disk([self.disk],self.disk,self.part)
    def test_changed_uuid(self):
        d=dict(self.disk,children=[dict(self.part,uuid="other",mountpoints=[])])
        with self.assertRaises(ValueError):
            unmounted_disk([d],self.disk,self.part)
    def test_extra_partition(self):
        d=dict(self.disk,children=[self.part,self.part])
        with self.assertRaises(ValueError):
            unmounted_disk([d],self.disk,self.part)
    def test_absent(self):
        self.assertTrue(absent([],self.disk,self.part))
    def test_present(self):
        self.assertFalse(absent([self.disk],self.disk,self.part))
    def test_reused_number(self):
        self.assertFalse(absent([dict(self.disk,name="sdb")],self.disk,self.part))
    def test_spanish(self):
        self.assertEqual(MESSAGES["SAFE_TO_REMOVE"],("Retirada segura","Retire cartucho"))
        self.assertEqual(MESSAGES["EJECT_BLOCKED"][0],"No retirar")

class UsbTests(unittest.TestCase):
    def setUp(self):
        from tempfile import TemporaryDirectory
        from pathlib import Path
        self.tmp=TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.usb=self.root/"1-2.1"
        self.usb.mkdir()
        (self.usb/"bDeviceClass").write_text("00")
        self.interface=self.usb/"1-2.1:1.0"
        self.interface.mkdir()
        (self.interface/"bInterfaceClass").write_text("08")
    def test_storage_leaf(self):
        from eject_v05 import validate_leaf
        validate_leaf(self.usb)
    def test_composite(self):
        from eject_v05 import validate_leaf
        (self.interface/"bInterfaceClass").write_text("03")
        with self.assertRaises(ValueError):
            validate_leaf(self.usb)
    def test_hub(self):
        from eject_v05 import validate_leaf
        (self.usb/"bDeviceClass").write_text("09")
        with self.assertRaises(ValueError):
            validate_leaf(self.usb)
    def test_no_interfaces(self):
        from eject_v05 import validate_leaf
        (self.interface/"bInterfaceClass").unlink()
        self.interface.rmdir()
        with self.assertRaises(ValueError):
            validate_leaf(self.usb)
    def test_peers(self):
        from eject_v05 import usb_peers
        peer=self.root/"1-2"
        peer.mkdir()
        for k,v in zip(("idVendor","idProduct","busnum","devnum","bDeviceClass"),("2109","2822","1","3","09")):
            (peer/k).write_text(v)
        self.assertEqual(usb_peers(self.usb,self.root),{str(peer):("2109","2822","1","3","09")})
    def test_peer_change(self):
        from unittest.mock import patch
        from eject_v05 import verify_peers
        with patch("eject_v05.usb_peers",return_value={"other":("changed",)}):
            with self.assertRaises(ValueError):
                verify_peers(self.usb,{"other":("original",)})
