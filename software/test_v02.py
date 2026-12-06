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

    def test_mario_kart_real_layout(self):
        p=PROFILES["RCS-006"]
        self.m=dict(schema_version=2,cartridge_id="RCS-006",title="Mario Kart 64",platform="N64",volume_label="CART_MK64",execution={"type":"appimage","entrypoint":"juegos-nativos/spaghettikart/spaghettiappimage"})
        exe=self.root/self.m["execution"]["entrypoint"]
        exe.parent.mkdir(parents=True)
        exe.touch()
        exe.chmod(0o755)
        self.assertEqual(self.check()[2],["mk64.o2r"])
        (exe.parent/"mk64.o2r").touch()
        self.assertTrue(p["launch_enabled"])
        self.assertEqual(self.check()[2],[])

    def test_pokopia_real_layout(self):
        p=PROFILES["RCS-004"]
        self.m=dict(schema_version=2,cartridge_id="RCS-004",title="Pokémon Pokopia",platform="Switch 2",volume_label="CART_POKOPIA",execution={"type":"native","entrypoint":"PokopiaRecomp-0.16.0/pkp"})
        exe=self.root/self.m["execution"]["entrypoint"]
        exe.parent.mkdir()
        exe.touch()
        exe.chmod(0o755)
        self.assertEqual(self.check()[2],["libpkp_rt.so"])
        (exe.parent/"libpkp_rt.so").touch()
        self.assertTrue(p["launch_enabled"])
        self.assertEqual(self.check()[2],[])

    def test_pokopia_old_manifest_rejected(self):
        p=PROFILES["RCS-004"]
        self.m=dict(schema_version=2,cartridge_id="RCS-004",title=p["title"],platform=p["platform"],volume_label=p["label"],execution={"type":"pending","entrypoint":None})
        with self.assertRaises(ValueError): self.check()
