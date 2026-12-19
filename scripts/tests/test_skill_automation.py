import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2] / "skills/fr-gov"
PINS = ROOT / "devops/fr-gov-set-up-github-actions-ci/scripts/check-pins.py"
ADR = ROOT / "code/write-adr/scripts/next-adr.py"
PROJECT = ROOT / "code/fr-gov-project-conventions/scripts/check-project.sh"


class Automation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="skill test ")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def check(self, script, *args, valid=True):
        cmd = "bash" if script.suffix == ".sh" else sys.executable
        proc = subprocess.run([cmd, script, *args], cwd=self.root, capture_output=True, text=True)
        self.assertEqual(proc.returncode == 0, valid, proc.stdout + proc.stderr)
        return proc.stdout.strip()

    def test_project(self):
        self.check(PROJECT, "feat/valid#12")
        self.check(PROJECT, "feat/valid", valid=False)
        self.check(PROJECT, "feat/valid#extra#12", valid=False)
        (self.root / "README.md").touch()
        (self.root / "App.vue").touch()
        self.check(PROJECT, "feat/valid#12")
        component = self.root / "Card.vue"
        component.touch()
        self.check(PROJECT, "feat/valid#12", valid=False)
        component.rename(self.root / "CardHeader.vue")
        self.check(PROJECT, "feat/valid#12")
        (self.root / "Bad_File.ts").touch()
        self.check(PROJECT, "feat/valid#12", valid=False)

    def test_adr(self):
        self.assertEqual(self.check(ADR, "."), "ADR-0001")
        (self.root / "adr-0012-feature.md").touch()
        self.assertEqual(self.check(ADR, "."), "ADR-0013")
        (self.root / "0012-other.md").touch()
        self.check(ADR, ".", valid=False)

    def test_pins(self):
        self.check(PINS, valid=False)
        folder = self.root / ".github/workflows"
        folder.mkdir(parents=True)
        action = folder / "ci.yml"
        uses = "jobs:\n  test:\n    steps:\n      - uses: actions/checkout@"
        action.write_text(uses + "v4")
        self.check(PINS, valid=False)
        action.write_text(uses + "a" * 40 + "\n      - uses: ./local")
        fab = "jobs:\n  call:\n    uses: dnum-mi/fabnum-cicd/.github/workflows/test.yml@"
        release = folder / "release.yaml"
        release.write_text(fab + "v0")
        self.check(PINS, valid=False)
        release.write_text(fab + "v0.1.2")
        self.check(PINS)
        (folder / "other.yml").write_text(fab + "v0.1.3")
        self.check(PINS, valid=False)
        release.write_text("jobs: [")
        self.check(PINS, valid=False)