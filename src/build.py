"""Build the static site: inject shared components into each page in src/pages/ and write to public/.
Usage: python3 src/build.py
"""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
comp = {n: (root / "components" / f"{n}.html").read_text() for n in ("head", "header", "footer", "ireland")}
for page in sorted((root / "src" / "pages").glob("*.html")):
    html = page.read_text()
    name = page.stem
    header = comp["header"].replace(f'data-nav="{name}" href', f'data-nav="{name}" aria-current="page" class="text-forest border-b-2 border-forest pb-1" href')
    # remove the default class on the active link (keeps first class attr only)
    header = re.sub(r'(aria-current="page" class="[^"]+" href="[^"]+") class="hover:text-forest"', r'\1', header)
    html = html.replace("<!-- HEAD -->", comp["head"]).replace("<!-- HEADER -->", header).replace("<!-- FOOTER -->", comp["footer"]).replace("<!-- IRELAND -->", comp["ireland"])
    (root / "public" / page.name).write_text(html)
    print("built", page.name)
