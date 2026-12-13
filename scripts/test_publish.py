"""python3 -m unittest discover -s scripts -p 'test_*.py'"""
import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import publish  # noqa: E402

NOTE = "---\ntype: note\ntitle: {t}\npublic: {p}\n---\n{body}\n"


class PublishPlanTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.vault, self.content, self.manifest = root / "vault", root / "content", root / "manifest.json"
        (self.vault / "wiki/notes").mkdir(parents=True)
        (self.vault / "_attachments").mkdir()
        self.content.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def note(self, name, public="true", body="본문"):
        (self.vault / "wiki/notes" / name).write_text(NOTE.format(t=name, p=public, body=body))

    def plan(self):
        return publish.build_plan(self.vault, self.content, self.manifest)

    def run_main(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        orig = publish.build_plan
        publish.build_plan = lambda v: orig(v, self.content, self.manifest)
        try:
            with redirect_stdout(out), redirect_stderr(err):
                code = publish.main(["--vault", str(self.vault), *argv])
        finally:
            publish.build_plan = orig
        return code, out.getvalue() + err.getvalue()

    def test_apply_needs_matching_code(self):
        self.note("a.md")
        self.note("hidden.md", public="false")
        code, out = self.run_main()
        self.assertEqual(code, 0)
        self.assertIn("NEW 새로 나갈 것: 1", out)
        self.assertFalse((self.content / "wiki").exists())          # preview writes nothing
        approve = self.plan()["code"]
        self.assertEqual(self.run_main("--apply")[0], 2)              # no code
        self.assertEqual(self.run_main("--apply", "--approve", "deadbeef00")[0], 2)
        self.assertFalse((self.content / "wiki").exists())
        code, out = self.run_main("--apply", "--approve", approve)
        self.assertEqual(code, 0, out)
        self.assertTrue((self.content / "wiki/notes/a.md").exists())
        self.assertFalse((self.content / "wiki/notes/hidden.md").exists())
        self.assertIsNone(self.plan()["code"])                        # nothing left to do

    def test_code_changes_when_content_changes_after_preview(self):
        self.note("a.md")
        old_code = self.plan()["code"]
        self.note("a.md", body="미리보기 뒤에 고친 본문")
        code, out = self.run_main("--apply", "--approve", old_code)
        self.assertEqual(code, 2)
        self.assertIn("미리보기 뒤에 내용이 바뀌었다", out)

    def test_changed_removed_and_blocked(self):
        self.note("a.md")
        self.note("b.md")
        publish.apply(self.plan())
        self.note("a.md", body="고침")
        self.note("b.md", public="false")
        self.note("c.md", body="경로 /home/pi/x")
        p = self.plan()
        self.assertEqual(p["changed"], ["wiki/notes/a.md"])
        self.assertEqual(p["removed"], ["wiki/notes/b.md"])
        self.assertEqual([k for k, _ in p["blocked"]], ["wiki/notes/c.md"])
        self.assertNotIn("wiki/notes/c.md", p["outputs"])
        out = io.StringIO()
        publish.print_preview(p, show_diff=True, out=out)
        self.assertIn("wiki/notes/a.md  (+1 -1)", out.getvalue())
        self.assertIn("+고침", out.getvalue())

    def test_attachments_follow_notes(self):
        (self.vault / "_attachments/x.png").write_bytes(b"png")
        self.note("a.md", body="![[x.png]]")
        p = self.plan()
        self.assertIn("attachments/x.png", p["new"])
        publish.apply(p)
        self.assertIn("![[attachments/x.png]]", (self.content / "wiki/notes/a.md").read_text())
        self.note("a.md", public="false")
        self.assertEqual(sorted(self.plan()["removed"]), ["attachments/x.png", "wiki/notes/a.md"])


if __name__ == "__main__":
    unittest.main()
