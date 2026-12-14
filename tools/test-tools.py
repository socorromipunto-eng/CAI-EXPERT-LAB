"""Standard-library regression tests of tooling decisions; all fixtures temporary."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


mutation = load("mutation-check")
publication = load("build_publication")


class ToolTests(unittest.TestCase):
    def test_classification(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "result.xml"
            self.assertEqual(mutation.classify(1, p), "ERROR")
            for code, case, expected in [
                (1, "<failure/>", "KILLED"),
                (0, "", "SURVIVED"),
                (0, "<skipped/>", "ERROR"),
                (1, "<error/>", "ERROR"),
                (2, "<failure/>", "ERROR"),
                (5, "", "ERROR"),
                (0, "<failure/>", "ERROR"),
            ]:
                p.write_text(f"<testsuite><testcase>{case}</testcase></testsuite>")
                self.assertEqual(mutation.classify(code, p), expected)
            p.write_text("bad xml")
            self.assertEqual(mutation.classify(1, p), "ERROR")

    def test_patterns(self):
        impl = HERE.parent / "CAI-Engine/implementation/cai_engine"
        for name, file, old, new in mutation.MUTANTS:
            with self.subTest(name=name):
                original = (impl / file).read_text(encoding="utf-8")
                self.assertEqual(original.count(old), 1)
                compile(original.replace(old, new), file, "exec")

    def test_local_resource_boundary(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / "diagram.svg").write_text("<svg/>")
            (root / "docs").mkdir()
            source = root / "docs" / "page.md"
            self.assertEqual(publication.local_path(root, source, "../diagram.svg"), root / "diagram.svg")
            for target in ("../../outside.svg", "missing.svg", "https://example.org/image.svg", "//host/file.svg"):
                with self.subTest(target=target), self.assertRaises(ValueError):
                    publication.local_path(root, source, target)


if __name__ == "__main__":
    unittest.main(verbosity=2)
