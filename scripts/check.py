"""Check the published pages, sample bundles, and sandboxed exercises."""
from html.parser import HTMLParser
from pathlib import Path
import os
import subprocess
import sys
import tempfile
from urllib.parse import urlsplit

import demo

os.chdir(demo.BASE)


class Links(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(page.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        props = dict(attrs)
        if "id" in props:
            assert props["id"] not in self.ids, props["id"]
            self.ids.add(props["id"])
        for key in ("src", "href"):
            if key in props:
                self.links.append(props[key])


def check_links():
    pages = {page: Links(page) for page in Path(".").glob("*.html")}
    assert len(list(Path(".").glob("lesson-*.html"))) == 15
    for path, page in pages.items():
        for link in page.links:
            u = urlsplit(link)
            if u.scheme:
                continue
            other = Path(u.path) if u.path else path
            assert other.is_file(), (path, link)
            if u.fragment:
                fragment = u.fragment
                if other.name == "lab.html" and fragment.startswith("file-"):
                    fragment = "src-" + fragment[5:]
                assert fragment in pages[other].ids, (path, link)
    print(f"{len(pages)} pages, {sum(len(p.links) for p in pages.values())} links checked")


def run(*args, expected=0):
    result = subprocess.run([sys.executable, *args], capture_output=True, encoding="utf-8")
    assert result.returncode == expected, (args, result.stdout, result.stderr)
    return result.stdout


def validate(root):
    return run("third_party/okf/validate.py", root, "--strict", "--now", "2026-04-10T15:00:00Z")


def check_exercises():
    for root in (demo.SAMPLE, Path("examples/retry")):
        print(validate(root).strip())
    docs = demo.read_bundle(demo.SAMPLE)
    assert len(docs) == 5 and len(demo.graph(demo.SAMPLE, docs)) == 8
    assert demo.trust(docs["metrics/net-sales"][0]) == "human-reviewed"
    with tempfile.TemporaryDirectory() as temp:
        demo.OUTPUT = Path(temp) / "answer"
        demo.produce()
        print(validate(demo.OUTPUT).strip())
        assert len(demo.graph(demo.OUTPUT, demo.read_bundle(demo.OUTPUT))) == 10
    runner = "examples/aoba/tools/run.py"
    assert "1,700 円" in run(runner, "2026-04-10")
    assert " 0 円" in run(runner, "2026-04-11")
    for mode in ("sql", "result"):
        assert "照合失敗" in run(runner, "2026-04-10", "--demo", mode, expected=1)
    print("All exercises passed")


if __name__ == "__main__":
    check_links()
    check_exercises()
