import runpy
import tempfile
import unittest
from pathlib import Path


CHECK = runpy.run_path(str(Path(__file__).resolve().parents[1] / "check-skill-checklists.py"))["file_errors"]
HEADER = "## Quand utiliser\nTest\n## Checklist\n"
ITEM = "- [ ] Vérifier\n"


class ChecklistTests(unittest.TestCase):
    def errors(self, body):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "SKILL.md"
            path.write_text(HEADER + body, encoding="utf-8")
            return CHECK(path, Path(tmp))

    def test_sections(self):
        self.assertFalse(self.errors(ITEM + "## Checklist conditionnelle\n### API\n" + ITEM
                                     + "## Checklist optionnelle\n" + ITEM))

    def test_invalid(self):
        for body in ("## Checklist optionnelle\n" + ITEM, "## Renvois\n" + ITEM,
                     "```md\n" + ITEM + "```", "~~~~\n~~~\n" + ITEM + "~~~~",
                     ITEM + "## Checklist\n" + ITEM, ITEM + "## Checklist optionnelle\n",
                     ITEM + "## Checklist facultative\n" + ITEM, "- [ ]   ",
                     ITEM + "## Checklist optionnelle\n" + ITEM + "## Checklist conditionnelle\n" + ITEM):
            with self.subTest(body=body):
                self.assertTrue(self.errors(body))
