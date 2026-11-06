import sys, os
out = sys.argv[1]
PURPLE="#4E1B5E"; GREEN="#1F5A32"; LEAF="#3E8E41"; CREAM="#FBF8F2"
# Original stylised racehorse head (facing right), 200x200 box
HORSE=("M116 6 C122 16 126 26 128 36 C160 52 205 76 238 94 C248 100 252 110 247 118 "
       "C243 123 236 124 230 122 C226 124 222 126 216 126 C208 127 202 122 196 119 "
       "C182 114 170 112 162 116 C150 122 144 132 140 142 C132 160 126 178 124 198 "
       "C100 190 66 190 40 198 C46 140 66 82 100 44 C104 34 108 20 116 6 Z")
# Mane swooshes (flowing behind the neck)
MANE=["M100 44 C80 44 56 52 30 72 C56 64 74 64 90 68 Z",
      "M84 76 C62 80 40 94 18 116 C44 104 62 102 76 104 Z",
      "M70 112 C50 118 30 134 16 156 C38 144 54 140 64 140 Z"]
# Island of Ireland (whole island), 100x125 box
LL=[(-7.37,55.38),(-6.95,55.2),(-7.1,55.07),(-6.65,55.2),(-6.15,55.22),(-5.8,54.85),(-5.9,54.65),(-5.43,54.4),(-5.55,54.3),(-5.66,54.22),(-6.2,54.05),(-6.35,53.98),(-6.22,53.8),(-6.05,53.37),(-6.2,53.33),(-6.1,53.27),(-6.0,52.97),(-6.15,52.8),(-6.2,52.55),(-6.37,52.33),(-6.36,52.17),(-6.93,52.12),(-7.6,52.08),(-7.85,51.95),(-8.3,51.8),(-8.5,51.65),(-8.95,51.53),(-9.82,51.45),(-9.5,51.68),(-9.85,51.55),(-10.15,51.6),(-9.6,51.85),(-10.35,51.78),(-10.35,51.92),(-9.9,52.1),(-10.5,52.1),(-10.2,52.27),(-9.8,52.27),(-9.95,52.4),(-9.4,52.6),(-9.93,52.56),(-9.45,52.85),(-9.27,53.15),(-9.05,53.27),(-9.3,53.24),(-10.2,53.4),(-9.85,53.62),(-9.6,53.8),(-10.25,53.97),(-10.1,54.3),(-9.9,54.25),(-9.35,54.33),(-9.2,54.2),(-8.55,54.3),(-8.45,54.47),(-8.2,54.62),(-8.45,54.57),(-8.78,54.63),(-8.8,54.68),(-8.75,54.75),(-8.55,54.82),(-8.32,55.15),(-7.98,55.2),(-7.65,55.27),(-7.55,55.05),(-7.5,55.28)]
PTS=[(round((lo+10.6)*0.595*32.3,1),round((55.45-la)*32.3,1)) for lo,la in LL]
IRE="M"+" L".join(f"{x} {y}" for x,y in PTS)+" Z"
def horse(fill, detail="#fff"):
    m="".join(f'<path d="{d}" fill="{fill}"/>' for d in MANE)
    return (f'{m}<path d="{HORSE}" fill="{fill}"/>'
            f'<path d="M150 62 C178 72 184 98 170 113" fill="none" stroke="{detail}" stroke-width="3.2" stroke-linecap="round"/>'
            f'<path d="M160 58 q9 -6 18 1 q-9 5 -18 -1 z" fill="{detail}"/>'
            f'<path d="M234 104 q6 2 7 8" fill="none" stroke="{detail}" stroke-width="2.8" stroke-linecap="round"/>')
FONT='<style>@import url("https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&amp;family=Montserrat:wght@500;600&amp;display=swap");</style>'
SERIF="font-family:Georgia,'Times New Roman',serif"; SANS="font-family:Montserrat,Arial,sans-serif"

# ---------- Option 1: Modern badge ----------
o1=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500" width="500" height="500">
<defs><path id="top" d="M 60 250 A 190 190 0 0 1 440 250"/><path id="bot" d="M 30 250 A 220 220 0 0 0 470 250"/></defs>
<circle cx="250" cy="250" r="246" fill="{PURPLE}"/>
<circle cx="250" cy="250" r="238" fill="{GREEN}"/>
<circle cx="250" cy="250" r="172" fill="{CREAM}" stroke="{PURPLE}" stroke-width="5"/>
<text style="{SERIF};font-weight:700;font-size:34px;letter-spacing:4px" fill="#fff" text-anchor="middle"><textPath href="#top" startOffset="50%">IRISH THOROUGHBRED</textPath></text>
<text style="{SERIF};font-weight:700;font-size:36px;letter-spacing:14px" fill="#fff" text-anchor="middle"><textPath href="#bot" startOffset="50%">TRUST</textPath></text>
<path d="M42 250 l8 -8 l8 8 l-8 8 z M442 250 l8 -8 l8 8 l-8 8 z" fill="#fff"/>
<g transform="translate(300 206) scale(0.92)"><path d="{IRE}" fill="{LEAF}"/></g>
<g transform="translate(96 118) scale(0.95)"><g stroke="{CREAM}" stroke-width="9" stroke-linejoin="round">{horse(CREAM,CREAM)}</g>{horse(PURPLE, CREAM)}</g>
<path d="M140 352 C215 330 295 334 362 352" fill="none" stroke="{GREEN}" stroke-width="4" stroke-linecap="round"/>
<text x="250" y="390" text-anchor="middle" style="{SANS};font-weight:600;font-size:13px;letter-spacing:4px" fill="{PURPLE}">EST. IRELAND</text>
</svg>'''

# ---------- Option 2: Horse + island lockup (horizontal) ----------
o2=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 320" width="1000" height="320">
<rect width="1000" height="320" fill="#fff"/>
<g transform="translate(150 14) scale(2.2)"><path d="{IRE}" fill="{LEAF}"/></g>
<g transform="translate(10 70) scale(1.12)"><g stroke="#fff" stroke-width="9" stroke-linejoin="round">{horse("#fff","#fff")}</g>{horse(PURPLE)}</g>
<line x1="400" y1="70" x2="400" y2="250" stroke="#E4DCE8" stroke-width="2"/>
<text x="432" y="146" textLength="540" lengthAdjust="spacingAndGlyphs" style="{SERIF};font-weight:700;font-size:54px" fill="{PURPLE}">IRISH THOROUGHBRED</text>
<text x="432" y="212" textLength="250" style="{SERIF};font-weight:700;font-size:56px" fill="{GREEN}">TRUST</text>
<text x="434" y="252" style="{SANS};font-weight:500;font-size:16px;letter-spacing:4px" fill="#6B6170">CARING FOR IRELAND'S RACEHORSES</text>
</svg>'''

# ---------- Option 3: Horse inside the island (icon + stacked wordmark) ----------
o3=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 580" width="500" height="580">
<defs><clipPath id="isl"><path d="{IRE}" transform="translate(140 42) scale(2.2)"/></clipPath></defs>
<rect width="500" height="580" fill="#fff"/>
<circle cx="250" cy="186" r="172" fill="{PURPLE}"/>
<path d="{IRE}" transform="translate(140 42) scale(2.2)" fill="{LEAF}"/>
<g transform="translate(150 118) scale(0.62)">{horse("#fff", LEAF)}</g>
<text x="250" y="420" text-anchor="middle" textLength="430" lengthAdjust="spacingAndGlyphs" style="{SERIF};font-weight:700;font-size:40px" fill="{PURPLE}">IRISH THOROUGHBRED</text>
<text x="250" y="478" text-anchor="middle" textLength="220" style="{SERIF};font-weight:700;font-size:50px" fill="{GREEN}">TRUST</text>
<text x="250" y="518" text-anchor="middle" style="{SANS};font-weight:500;font-size:14px;letter-spacing:4px" fill="#6B6170">CARING FOR IRELAND'S RACEHORSES</text>
</svg>'''

for n,s in [("option-1-modern-badge",o1),("option-2-horse-island-lockup",o2),("option-3-horse-in-island",o3)]:
    open(os.path.join(out,n+".svg"),"w").write(s)
html=f'''<!doctype html><html><head><meta charset="utf-8"><title>ITT Logo Options</title>
<style>body{{margin:0;background:#F3EFF5;font-family:Arial;padding:40px}} .row{{display:flex;gap:30px;flex-wrap:wrap;align-items:flex-start}}
.card{{background:#fff;border-radius:18px;padding:24px;box-shadow:0 4px 20px rgba(0,0,0,.06)}} h2{{margin:0 0 12px;color:{PURPLE};font-size:18px}}</style></head><body>
<div class="row"><div class="card"><h2>Option 1 · Modern badge</h2><img src="option-1-modern-badge.svg" width="420"></div>
<div class="card"><h2>Option 3 · Horse inside the island</h2><img src="option-3-horse-in-island.svg" width="380"></div></div>
<div class="row" style="margin-top:30px"><div class="card"><h2>Option 2 · Horse + island lockup</h2><img src="option-2-horse-island-lockup.svg" width="900"></div></div>
</body></html>'''
open(os.path.join(out,"preview.html"),"w").write(html)
