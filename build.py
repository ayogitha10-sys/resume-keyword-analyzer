from pathlib import Path
root = Path(__file__).parent
source = "\n".join((root / file).read_text(encoding="utf-8-sig")
                   for file in ["analyzer.py", "ui.py"])
page = (root / "layout.html").read_text(encoding="utf-8-sig")
(root / "docs/index.html").write_text(page.replace("PYTHON_SOURCE", source), encoding="utf8")
