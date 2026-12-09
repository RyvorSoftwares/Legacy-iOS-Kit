import pathlib
import plistlib
import struct
import sys
import unittest
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from verify_package import verify_macho

class ContractTests(unittest.TestCase):
    def test_version(self):
        version = (ROOT / "VERSION").read_text().strip()
        self.assertIn('@"' + version + '"', (ROOT / "src/LIKCore.m").read_text())
        self.assertIn("Version: " + version, (ROOT / "example/control").read_text())
        with (ROOT / "example/Resources/Info.plist").open("rb") as f:
            self.assertEqual(plistlib.load(f)["CFBundleShortVersionString"], version)

    def test_module_pairs(self):
        for name in ["Core", "Network", "Secrets", "UI", "Discovery"]:
            self.assertTrue((ROOT / "include" / ("LIK" + name + ".h")).is_file())
            self.assertTrue((ROOT / "src" / ("LIK" + name + ".m")).is_file())

    def fixture(self, cpu=12, minimum=0x90000, signature=0xfade0cc0):
        header = struct.pack("<7I", 0xfeedface, cpu, 9, 2, 2, 32, 0)
        commands = struct.pack("<8I", 0x25, 16, minimum, 0x90300, 0x1d, 16, 60, 12)
        return header + commands + struct.pack(">3I", signature, 12, 0)

    def test_macho_valid(self):
        verify_macho(self.fixture())

    def test_macho_invalid(self):
        for data in [b"", self.fixture(cpu=0x100000c), self.fixture(minimum=0xb0000), self.fixture(signature=0), self.fixture()[:-1]]:
            with self.subTest(data=data), self.assertRaises(SystemExit):
                verify_macho(data)

if __name__ == "__main__":
    unittest.main()
