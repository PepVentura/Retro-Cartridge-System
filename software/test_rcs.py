import unittest
import tempfile
import json
from pathlib import Path
from rcs import validate, packet

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.m=dict(schema_version=1,cartridge_id="RCS-001",title="Demo",platform="PC",category="Classic",storage_class="Premium",version="0.1",execution={"type":"pending"})
    def check(self):
        (self.root/"cartridge.json").write_text(json.dumps(self.m))
        return validate(self.root)
    def test_valid(self):
        self.assertEqual(self.check()["title"],"Demo")
    def test_version(self):
        self.m["schema_version"]=2
        with self.assertRaises(ValueError): self.check()
    def test_escape(self):
        self.m["execution"]["entrypoint"]="../outside"
        with self.assertRaises(ValueError): self.check()
    def test_missing(self):
        self.m["execution"]={"type":"native","entrypoint":"game/missing"}
        with self.assertRaises(ValueError): self.check()
    def test_packet(self):
        self.assertTrue(json.loads(packet("READY"))["simulation"])
    def test_state(self):
        with self.assertRaises(ValueError): packet("UNKNOWN")

if __name__=="__main__": unittest.main()
