import json
import tempfile
import unittest
from pathlib import Path
from rcs_v02 import inspect, PROFILES

class Tests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root=Path(t.name)
        p=PROFILES["RCS-001"]
        self.m=dict(schema_version=2,cartridge_id="RCS-001",title=p["title"],platform=p["platform"],volume_label=p["label"],execution={"type":p["type"],"entrypoint":p["entrypoint"]})
    def check(self):
        (self.root/"cartridge.json").write_text(json.dumps(self.m))
        return inspect(self.root)
    def test_missing(self):
        self.assertEqual(len(self.check()[2]),2)
    def test_ready(self):
        exe=self.root/"aladdin"
        exe.touch()
        exe.chmod(0o755)
        (self.root/"cart.dat").touch()
        self.assertEqual(self.check()[2],[])
    def test_old_schema(self):
        self.m["schema_version"]=1
        with self.assertRaises(ValueError): self.check()
    def test_untrusted_path(self):
        self.m["execution"]["entrypoint"]="../other"
        with self.assertRaises(ValueError): self.check()
    def test_identity(self):
        self.m["title"]="Other"
        with self.assertRaises(ValueError): self.check()
    def test_symlink(self):
        (self.root/"aladdin").symlink_to("/bin/sh")
        with self.assertRaises(ValueError): self.check()
