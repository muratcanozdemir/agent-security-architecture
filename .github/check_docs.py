"""Check the Markdown: relative links, table shape and Mermaid diagrams."""

import html
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []


def cells(line):
    return len(re.split(r"(?<!\\)\|", line.strip().strip("|")))


head = (ROOT / "_includes/head-custom.html").read_text()
mermaid_tag = re.search(r'<script defer src="https://cdn\.jsdelivr\.net/npm/mermaid.*?</script>', head, re.S)
if not mermaid_tag:
    sys.exit("Mermaid script tag not found in _includes/head-custom.html")
chrome = shutil.which("google-chrome")
if not chrome:
    sys.exit("google-chrome not found")

for path in sorted(ROOT.rglob("*.md")):
    name = path.relative_to(ROOT)
    text = path.read_text()

    for block in re.findall(r"^```mermaid\n(.*?)^```", text, re.M | re.S):
        page = (
            '<!doctype html><meta charset="utf-8"><pre class="mermaid">'
            + html.escape(block)
            + "</pre>"
            + mermaid_tag.group(0).replace("<script defer", "<script")
            + '<script>mermaid.run().then(()=>document.body.dataset.r="ok",'
            + '()=>document.body.dataset.r="failed")</script>'
        )
        with tempfile.TemporaryDirectory() as tmp:
            file = pathlib.Path(tmp, "d.html")
            file.write_text(page)
            dom = subprocess.run(
                [chrome, "--headless=new", "--disable-gpu", "--virtual-time-budget=20000", "--dump-dom", file.as_uri()],
                capture_output=True,
                text=True,
                timeout=120,
            ).stdout
        if 'data-r="ok"' not in dom:
            errors.append(f"{name}: a Mermaid diagram does not render")

    prose = re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)

    for target in re.findall(r"\]\(([^)\s]+)\)", prose):
        if re.match(r"[a-z]+:|#", target):
            continue
        if not (path.parent / target.split("#")[0]).exists():
            errors.append(f"{name}: broken link {target}")

    width = 0
    for number, line in enumerate(prose.splitlines(), 1):
        if not line.startswith("|"):
            width = 0
        elif not width:
            width = cells(line)
        elif cells(line) != width:
            errors.append(f"{name}: table row has {cells(line)} cells, header has {width}: {line[:60]}")

print("\n".join(errors) or "docs ok")
sys.exit(1 if errors else 0)
