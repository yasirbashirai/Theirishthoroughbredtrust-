"""Build the static site: inject shared components into each page in src/pages/ and write to public/.
Usage: python3 src/build.py
"""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
comp = {n: (root / "components" / f"{n}.html").read_text() for n in ("head", "header", "footer", "ireland", "scripts")}
for page in sorted((root / "src" / "pages").glob("*.html")):
    html = page.read_text()
    name = page.stem
    header = comp["header"]
    html = html.replace("<!-- HEAD -->", comp["head"]).replace("<!-- HEADER -->", header).replace("<!-- FOOTER -->", comp["footer"]).replace("<!-- IRELAND -->", comp["ireland"] + comp["scripts"])
    (root / "public" / page.name).write_text(html)
    print("built", page.name)
