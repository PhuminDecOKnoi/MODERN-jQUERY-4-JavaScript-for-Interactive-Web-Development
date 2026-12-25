from pathlib import Path
from html.parser import HTMLParser
import json, re, subprocess
from urllib.parse import unquote
ROOT = Path(__file__).resolve().parents[1]
lessons = sorted(ROOT.glob("lessons/*/README.md"))
assert len(lessons) == 20
assert [p.parent.name[:2] for p in lessons] == [f"{i:02}" for i in range(1, 21)]
for p in lessons:
    text = p.read_text(encoding="utf-8")
    assert "Technology Refresh v1.1.0" in text, p
    assert "jquery-4.0.0.min.js" not in text, p

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.duplicates, self.refs = set(), [], []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids:
                self.duplicates.append(a["id"])
            self.ids.add(a["id"])
        for key in ("href", "src"):
            if key in a:
                self.refs.append(a[key])

def check_link(path, link):
    if link.startswith(("https:", "http:", "mailto:", "#", "data:", "//")):
        return
    target = unquote(link.split("#", 1)[0].split("?", 1)[0])
    if target:
        assert (path.parent / target).exists(), (path, link)

pages = sorted(ROOT.glob("examples/*/index.html")) + sorted(ROOT.glob("projects/*/index.html")) + [ROOT / "index.html"]
assert len(pages) == 7
for p in pages:
    source = p.read_text(encoding="utf-8")
    assert re.search(r"<!doctype html>", source, re.I), p
    assert re.search(r"<html\s+[^>]*lang=", source, re.I), p
    assert re.search(r'<meta\s+charset=["\x27]utf-8["\x27]', source, re.I), p
    parser = Page()
    parser.feed(source)
    assert not parser.duplicates, (p, parser.duplicates)
    for link in parser.refs:
        check_link(p, link)
    if p != ROOT / "index.html":
        assert "https://code.jquery.com/jquery-4.1.0.min.js" in parser.refs, p
    assert "jquery-4.0.0" not in source, p

readme = ROOT / "README.md"
for link in re.findall(r"\]\(([^)\s]+)\)", readme.read_text(encoding="utf-8")):
    check_link(readme, link)
site = (ROOT / "assets/site.js").read_text(encoding="utf-8")
for lesson in lessons:
    assert f"lessons/{lesson.parent.name}/" in site, lesson

for p in (ROOT / "docs/Technology-Baseline.md", ROOT / "docs/Regression-Testing.md"):
    assert p.exists(), p
for p in ROOT.glob("**/data.json"):
    json.loads(p.read_text(encoding="utf-8"))
ajax = json.loads((ROOT / "examples/04-ajax-json-dashboard/data.json").read_text(encoding="utf-8"))
assert ajax["meta"]["records"] == len(ajax["data"]) == 6
capstone = json.loads((ROOT / "projects/interactive-audit-dashboard/data.json").read_text(encoding="utf-8"))
assert len(capstone["findings"]) == 5
assert len({x["id"] for x in capstone["findings"]}) == 5
scripts = sorted(ROOT.glob("examples/*/script.js")) + sorted(ROOT.glob("projects/*/script.js")) + [ROOT / "assets/site.js"]
assert len(scripts) == 7
for p in scripts:
    subprocess.run(["node", "--check", str(p)], check=True)
print("PASS: 20 lessons, 7 HTML pages, README and site links, 2 JSON fixtures, 7 JavaScript syntax checks.")
