"""Animated koi pond SVGs for the GitHub profile README.
GitHub shows SVGs as images, so motion is SMIL only and fonts are embedded as data URIs."""
import base64, os, sys
from xml.sax.saxutils import escape

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "node_modules", "@fontsource")

def font(rel):
    with open(os.path.join(FONTS, rel), "rb") as f:
        return base64.b64encode(f.read()).decode()

FONT_CSS = (
    "@font-face{font-family:Mont;font-weight:500;src:url(data:font/woff2;base64,%s) format('woff2')}"
    "@font-face{font-family:Mont;font-weight:700;src:url(data:font/woff2;base64,%s) format('woff2')}"
    "@font-face{font-family:Serif;font-style:italic;src:url(data:font/woff2;base64,%s) format('woff2')}"
) % (font("montserrat/files/montserrat-latin-500-normal.woff2"),
     font("montserrat/files/montserrat-latin-700-normal.woff2"),
     font("dm-serif-display/files/dm-serif-display-latin-400-italic.woff2"))

SANS = "Mont, Montserrat, 'Segoe UI', Arial, sans-serif"
SERIF = "Serif, 'DM Serif Display', Georgia, serif"
BODY = "M30,28 C46,17 78,11 104,13 C122,15 134,22 134,28 C134,34 122,41 104,43 C78,45 46,39 30,28 Z"
FINS = "M98,15 C102,4 112,1 117,2 C113,8 109,13 104,17 Z M98,41 C102,52 112,55 117,54 C113,48 109,43 104,39 Z"
TAIL = "M34,28 C22,16 10,6 2,3 C7,14 10,21 9,28 C10,35 7,42 2,53 C10,50 22,40 34,28 Z"
EYES = '<circle cx="124" cy="23.5" r="1.4" fill="#1d1d1d"/><circle cx="124" cy="32.5" r="1.4" fill="#1d1d1d"/>'

def koi_def(name, body, fin, inner=""):
    return (f'<g id="{name}"><path d="{FINS}" fill="{fin}" fill-opacity="0.85"/><path d="{BODY}" fill="{body}"/>'
            f'{inner}<path d="{BODY}" fill="url(#koiShade)"/>{EYES}</g>')

DEFS = f"""<defs><style>{FONT_CSS}</style>
<linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c3238"/><stop offset="1" stop-color="#08262b"/></linearGradient>
<radialGradient id="deep" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="#165a60" stop-opacity="0.6"/><stop offset="1" stop-color="#165a60" stop-opacity="0"/></radialGradient>
<radialGradient id="koiShade" cx="70%" cy="35%" r="75%"><stop offset="0" stop-color="#fff" stop-opacity="0.35"/><stop offset="1" stop-color="#000" stop-opacity="0.15"/></radialGradient>
<radialGradient id="rockFill" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#ebe6db"/><stop offset="0.55" stop-color="#b9b3a4"/><stop offset="1" stop-color="#77736a"/></radialGradient>
<radialGradient id="padFill" cx="45%" cy="40%" r="65%"><stop offset="0" stop-color="#b6d98f"/><stop offset="0.7" stop-color="#6fa957"/><stop offset="1" stop-color="#4c8340"/></radialGradient>
<radialGradient id="padGlow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#eef6df" stop-opacity="0.8"/><stop offset="1" stop-color="#eef6df" stop-opacity="0"/></radialGradient>
<linearGradient id="stoneFill" x1="0" y1="0" x2="0.4" y2="1"><stop offset="0" stop-color="#f1ede5"/><stop offset="1" stop-color="#d6cfc0"/></linearGradient>
<clipPath id="koiClip"><path d="{BODY}"/></clipPath>
<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="8" stdDeviation="8" flood-color="#02100f" flood-opacity="0.5"/></filter>
<path id="tailW" d="{TAIL}" fill="#f7f2ea" fill-opacity="0.8"/>
<path id="tailO" d="{TAIL}" fill="#f8a066" fill-opacity="0.85"/>
<path id="tailG" d="{TAIL}" fill="#f9d27a" fill-opacity="0.85"/>
{koi_def("kohaku", "#f7f2ea", "#f7f2ea", '<g clip-path="url(#koiClip)" fill="#e0442a"><path d="M106,13 C120,13 130,21 127,29 C122,35 112,34 107,29 C102,24 101,16 106,13 Z"/><path d="M62,10 C76,8 88,14 85,26 C80,34 68,32 61,25 C56,19 57,12 62,10 Z"/><path d="M40,25 C45,19 54,21 54,28 C53,34 45,35 40,30 Z"/></g>')}
{koi_def("orange", "#f0641e", "#f8a066")}
{koi_def("gold", "#f5b331", "#f9d27a")}
{koi_def("tancho", "#faf6ef", "#f7f2ea", '<circle cx="115" cy="28" r="7.5" fill="#e0442a"/>')}
{koi_def("sanke", "#f7f2ea", "#f7f2ea", '<g clip-path="url(#koiClip)"><path d="M92,9 C108,9 116,18 112,30 C105,37 93,33 88,26 C85,18 86,11 92,9 Z" fill="#e0442a"/><path d="M50,14 C62,11 72,18 67,28 C60,34 50,30 48,23 Z" fill="#e0442a"/><circle cx="78" cy="33" r="4.5" fill="#1d1d1d"/><circle cx="44" cy="30" r="3" fill="#1d1d1d"/></g>')}
{koi_def("kujaku", "#f7f2ea", "#f8a066", '<g clip-path="url(#koiClip)"><path d="M28,28 C40,12 70,6 98,10 C96,22 96,34 98,46 C70,50 40,44 28,28 Z" fill="#f0641e"/></g>')}
<g id="rockA"><path d="M8,44 C4,22 26,6 50,8 C76,10 96,26 92,48 C88,70 62,78 40,74 C20,70 10,62 8,44 Z" fill="url(#rockFill)"/><path d="M24,30 C34,18 52,16 62,20" stroke="#fff" stroke-opacity="0.4" stroke-width="3" fill="none" stroke-linecap="round"/></g>
<g id="rockB"><path d="M6,50 C2,30 18,12 42,10 C70,8 98,20 94,42 C92,64 70,76 44,74 C24,72 9,66 6,50 Z" fill="url(#rockFill)"/></g>
<g id="leaves"><g fill="#4f8a3e"><path d="M50,50 C40,30 42,10 50,0 C58,10 60,30 50,50 Z"/><path d="M50,50 C30,46 14,34 8,22 C22,22 40,32 50,50 Z"/><path d="M50,50 C70,46 86,34 92,22 C78,22 60,32 50,50 Z"/></g><g fill="#6fa957"><path d="M50,55 C34,62 20,76 16,90 C30,86 44,72 50,55 Z"/><path d="M50,55 C66,62 80,76 84,90 C70,86 56,72 50,55 Z"/></g></g>
<g id="pad"><path d="M174.6,160.4 L146.7,146.7 L160.4,174.6 A96,96 0 1 1 174.6,160.4 Z" fill="url(#padFill)"/><path d="M100,100 L4,100 M100,100 L30,32 M100,100 L100,196 M100,100 L196,92 M100,100 L32,168 M100,100 L170,30 M100,100 L100,4" stroke="#3f6f33" stroke-opacity="0.3" stroke-width="1.1" fill="none"/><ellipse cx="100" cy="100" rx="74" ry="62" fill="url(#padGlow)"/></g>
<g id="lotus"><g fill="#f2b1c1" stroke="#c96f88" stroke-width="0.8"><path d="M60,78 C30,76 8,62 4,46 C22,48 42,58 60,78 Z"/><path d="M60,78 C90,76 112,62 116,46 C98,48 78,58 60,78 Z"/><path d="M60,78 C38,64 26,40 30,20 C46,32 58,54 60,78 Z"/><path d="M60,78 C82,64 94,40 90,20 C74,32 62,54 60,78 Z"/><path d="M60,78 C50,58 50,26 60,6 C70,26 70,58 60,78 Z" fill="#f8d3dc"/></g><ellipse cx="60" cy="70" rx="12" ry="5" fill="#f5b331"/></g>
</defs>"""

TAILS = {"kohaku": "tailW", "tancho": "tailW", "sanke": "tailW", "orange": "tailO", "kujaku": "tailO", "gold": "tailG"}

def water(w, h, rx=0):
    return f'<rect width="{w}" height="{h}" rx="{rx}" fill="url(#water)"/><rect width="{w}" height="{h}" rx="{rx}" fill="url(#deep)"/>'

def koi(kind, path, dur, begin, scale):
    """A koi swimming a loop slowly, tail flicking."""
    return (f'<g><animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" rotate="auto" path="{path}"/>'
            f'<g transform="scale({scale}) translate(-70,-28)">'
            f'<g><animateTransform attributeName="transform" type="rotate" values="-14 34 28;14 34 28;-14 34 28" dur="1.1s" repeatCount="indefinite"/><use href="#{TAILS[kind]}"/></g>'
            f'<use href="#{kind}"/></g></g>')

def ripple(cx, cy, begin, r=50, every=7):
    return (f'<circle cx="{cx}" cy="{cy}" r="0" fill="none" stroke="#d8eeea" stroke-width="1.4" opacity="0">'
            f'<animate attributeName="r" values="0;{r};{r}" keyTimes="0;0.35;1" dur="{every}s" begin="{begin}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.6;0;0" keyTimes="0;0.35;1" dur="{every}s" begin="{begin}s" repeatCount="indefinite"/></circle>')

def rocks(w, h, s=1.0, left=True, right=True):
    out, i, y = [], 0, -30
    while y < h + 40:
        size = (118 + (i * 37) % 34) * s
        rot = ((i * 53) % 60) - 30
        if left:
            x = ((i * 29) % 40 - 15) * s
            out.append(f'<use href="#{"rockA" if i % 2 else "rockB"}" transform="translate({x - size/2:.0f},{y - size*0.4:.0f}) rotate({rot} {size/2:.0f} {size*0.4:.0f}) scale({size/100:.2f})"/>')
        if right:
            x = w - ((i * 31) % 40 - 15) * s
            out.append(f'<use href="#{"rockB" if i % 2 else "rockA"}" transform="translate({x - size/2:.0f},{y + 40*s - size*0.4:.0f}) rotate({-rot} {size/2:.0f} {size*0.4:.0f}) scale({size/100:.2f})"/>')
        y += 92 * s; i += 1
    return "".join(out)

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(title)}">'
            f'<title>{escape(title)}</title>{DEFS}{body}</svg>')

def save(name, content):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(content)

# ---------------- Banner ----------------
W, H = 1200, 440
b = [water(W, H)]
school = [
    ("kohaku", "M760,90 C980,60 1080,200 980,320 S700,380 640,260 S620,110 760,90 Z", 38, 0, 0.8),
    ("orange", "M900,360 C1060,340 1100,200 1000,130 S760,120 740,230 S780,380 900,360 Z", 34, -9, 0.75),
    ("gold", "M680,180 C760,60 960,80 1000,190 S900,390 760,350 S600,300 680,180 Z", 42, -16, 0.65),
    ("kujaku", "M1040,250 C1060,120 900,70 820,140 S760,330 880,350 S1020,370 1040,250 Z", 36, -5, 0.7),
    ("sanke", "M700,330 C620,240 700,110 840,120 S1060,230 980,330 S780,420 700,330 Z", 40, -22, 0.6),
    ("tancho", "M820,220 C860,120 1000,140 1010,230 S900,360 840,320 S800,260 820,220 Z", 30, -12, 0.55),
    ("orange", "M640,120 C700,60 820,70 860,140 S800,260 720,240 S600,180 640,120 Z", 28, -3, 0.5),
]
for k in school: b.append(koi(*k))
b.append(ripple(900, 230, 0, 46, 8))
b.append(ripple(760, 330, 3.5, 36, 8))
b.append(rocks(W, H, 0.8, left=False))
b.append('<use href="#leaves" transform="translate(1100,40) scale(1.1)"/><use href="#leaves" transform="translate(1110,300) scale(0.95)"/>')
b.append('<rect x="40" y="58" width="560" height="324" rx="28" fill="#061d21" fill-opacity="0.78"/>')
b.append(f'<text x="80" y="122" fill="#a9d6d0" font-family="{SANS}" font-weight="700" font-size="18">bioinformatics · genomics · clinical data</text>')
b.append(f'<text x="76" y="200" fill="#f1ede5" font-family="{SERIF}" font-style="italic" font-size="68">Khadeeja</text>')
b.append(f'<text x="76" y="270" fill="#f5b331" font-family="{SERIF}" font-style="italic" font-size="68">Bandukwala</text>')
b.append(f'<text x="80" y="320" fill="#f1ede5" font-family="{SANS}" font-weight="500" font-size="19">Incoming Bioinformatics M.S. student</text>')
b.append(f'<text x="80" y="348" fill="#f1ede5" font-family="{SANS}" font-weight="500" font-size="19">@ Georgetown University</text>')
save("pond-banner.svg", svg(W, H, "".join(b), "Koi pond banner: Khadeeja Bandukwala, incoming Bioinformatics M.S. student at Georgetown University"))

# ---------------- Lily pad projects ----------------
def wrap(text, n):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        if len(cur) + len(w_) + 1 > n and cur:
            lines.append(cur); cur = w_
        else:
            cur = (cur + " " + w_).strip()
    if cur: lines.append(cur)
    return lines

def pad_card(fname, kicker, title, blurb, tags, delay, kind):
    w = h = 340; c = 170
    t_lines, b_lines = wrap(title, 16), wrap(blurb, 24)
    y = c - 46 - (len(t_lines) - 1) * 14 - (len(b_lines) - 2) * 9
    parts = [f'<text x="{c}" y="{y}" text-anchor="middle" fill="#0f3b42" font-family="{SANS}" font-weight="700" font-size="12" letter-spacing="1">{escape(kicker.upper())}</text>']
    y += 34
    for ln in t_lines:
        parts.append(f'<text x="{c}" y="{y}" text-anchor="middle" fill="#061d21" font-family="{SERIF}" font-style="italic" font-size="28">{escape(ln)}</text>'); y += 30
    y += 2
    for ln in b_lines:
        parts.append(f'<text x="{c}" y="{y}" text-anchor="middle" fill="#0c3238" font-family="{SANS}" font-weight="500" font-size="15">{escape(ln)}</text>'); y += 20
    y += 6
    parts.append(f'<text x="{c}" y="{y}" text-anchor="middle" fill="#061d21" font-family="{SANS}" font-weight="700" font-size="13">{escape(tags)}</text>')
    body = [water(w, h, 28),
            koi(kind, "M-90,300 C40,330 160,270 260,320 S380,320 450,290", 16, -delay * 3, 0.5),
            ripple(60, 70, delay, 30, 9),
            f'<g filter="url(#soft)"><use href="#pad" transform="translate(16,16) scale(1.54)"/></g>', "".join(parts)]
    save(fname, svg(w, h, "".join(body), f"Lily pad: {title}. {blurb}"))

pad_card("pad-glp1r.svg", "BNFO 420 Capstone", "GLP-1R & GIPR Signaling", "Bulk RNA-seq of 60 mouse samples with limma", "R · limma · Quarto", 0, "kohaku")
pad_card("pad-trialmate.svg", "BNFOthon 2024 award", "TrialMate", "NLP chatbot matching patients to clinical trials", "Python · NLP · private repo", 1, "orange")
pad_card("pad-insurance.svg", "STAT 421", "Insurance Charge Prediction", "Linear regression vs. XGBoost", "Python · statsmodels", 2, "sanke")
pad_card("pad-masjid.svg", "Side project", "Masjid 3D Model", "Interactive model built from floor plans", "JavaScript · 3D", 3, "gold")
pad_card("pad-hifz.svg", "Side project", "Hifz Journey Tracker", "Offline habit tracker web app", "HTML · JavaScript", 4, "kujaku")

# ---------------- Skills ----------------
skills = [
    ("Languages", ["Python", "R", "SQL", "SAS"]),
    ("Data & ML", ["pandas", "scikit-learn", "Statistical modeling", "Feature selection"]),
    ("Bioinformatics", ["limma", "BLAST", "Phamerator", "PECAAN", "HPRED"]),
    ("Workflows", ["Git", "Reproducible pipelines", "Missing data", "Outlier detection"]),
    ("Visualization", ["ggplot2", "Quarto", "Clinical reporting"]),
]
W, H = 1200, 430
sk = [water(W, H, 20),
      f'<text x="44" y="58" fill="#a9d6d0" font-family="{SANS}" font-weight="700" font-size="15" letter-spacing="2">TECHNICAL SKILLS</text>',
      f'<text x="44" y="106" fill="#f1ede5" font-family="{SERIF}" font-style="italic" font-size="42">What blooms here.</text>']
colw = (W - 88) / 5
for i, (cat, tools) in enumerate(skills):
    x = 44 + colw * i + colw / 2
    sk.append(f'<rect x="{x - colw/2 + 8:.0f}" y="132" width="{colw - 16:.0f}" height="270" rx="22" fill="#061d21" fill-opacity="0.5"/>')
    sk.append(f'<use href="#lotus" transform="translate({x - 30:.0f},146) scale(0.5)"/>')
    sk.append(f'<text x="{x:.0f}" y="222" text-anchor="middle" fill="#f2b1c1" font-family="{SERIF}" font-style="italic" font-size="26">{escape(cat)}</text>')
    yy = 258
    for t in tools:
        tw = 26 + len(t) * 8.4
        sk.append(f'<rect x="{x - tw/2:.0f}" y="{yy - 18}" width="{tw:.0f}" height="27" rx="13.5" fill="#f1ede5"/>')
        sk.append(f'<text x="{x:.0f}" y="{yy}" text-anchor="middle" fill="#061d21" font-family="{SANS}" font-weight="700" font-size="13">{escape(t)}</text>')
        yy += 34
save("skills-lotus.svg", svg(W, H, "".join(sk), "Technical skills: " + "; ".join(f"{c}: {', '.join(t)}" for c, t in skills)))

# ---------------- Education ----------------
W, H = 1200, 344
ed = [water(W, H, 20),
      f'<text x="44" y="58" fill="#a9d6d0" font-family="{SANS}" font-weight="700" font-size="15" letter-spacing="2">EDUCATION</text>',
      f'<text x="44" y="106" fill="#f1ede5" font-family="{SERIF}" font-style="italic" font-size="42">Stepping stones.</text>']
def stone(x, y, kicker, title, subs):
    shape = f'<path d="M{x},{y+64} C{x},{y+12} {x+80},{y-4} {x+260},{y} C{x+440},{y+6} {x+520},{y+40} {x+510},{y+86} C{x+500},{y+160} {x+400},{y+184} {x+240},{y+180} C{x+90},{y+176} {x},{y+144} {x},{y+64} Z" fill="url(#stoneFill)" filter="url(#soft)"/>'
    return (shape + f'<text x="{x+50}" y="{y+50}" fill="#165a60" font-family="{SANS}" font-weight="700" font-size="13" letter-spacing="1">{escape(kicker.upper())}</text>'
            f'<text x="{x+50}" y="{y+92}" fill="#061d21" font-family="{SERIF}" font-style="italic" font-size="34">{escape(title)}</text>'
            + "".join(f'<text x="{x+50}" y="{y+118+i*22}" fill="#0c3238" font-family="{SANS}" font-weight="500" font-size="16">{escape(s)}</text>' for i, s in enumerate(subs)))
ed.append(stone(50, 136, "Virginia Commonwealth University · Dec 2026", "B.S. Bioinformatics", ["Genomic Sciences track · GPA 3.7", "Minors: Biology, Chemistry, Data Science"]))
ed.append(stone(630, 136, "Georgetown University · Starts Jan 2027", "M.S. Bioinformatics", ["Incoming master's student"]))
save("education-stones.svg", svg(W, H, "".join(ed), "Education: B.S. Bioinformatics, Virginia Commonwealth University, Dec 2026, Genomic Sciences track, GPA 3.7, minors in Biology, Chemistry and Data Science. M.S. Bioinformatics at Georgetown University, starting January 2027."))

# ---------------- Divider ----------------
W, H = 1200, 100
dv = [water(W, H, 16),
      koi("gold", "M-90,55 C300,35 600,75 900,50 S1150,45 1290,55", 30, 0, 0.55),
      koi("kohaku", "M1290,45 C950,65 650,30 350,55 S100,60 -90,45", 36, -15, 0.5),
      rocks(W, H, 0.45)]
save("koi-divider.svg", svg(W, H, "".join(dv), "Koi swimming across the pond"))
print("written:", sorted(os.listdir(OUT)))
