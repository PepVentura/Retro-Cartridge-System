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
