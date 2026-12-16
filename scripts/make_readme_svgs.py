"""Generate animated SVGs for the GitHub profile README (koi pond theme).
GitHub renders SVG through <img>, so animation uses SMIL and CSS only, no JS."""
import os, sys
from xml.sax.saxutils import escape

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

SERIF = "Georgia, 'Times New Roman', serif"
SANS = "'Segoe UI', Helvetica, Arial, sans-serif"

BODY = "M26,24 C42,15 70,9 92,11 C108,13 117,19 117,24 C117,29 108,35 92,37 C70,39 42,33 26,24 Z"

DEFS = f"""
<defs>
  <linearGradient id="water" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#174539"/><stop offset="0.5" stop-color="#0b241f"/><stop offset="1" stop-color="#071a16"/>
  </linearGradient>
  <radialGradient id="glowA" cx="20%" cy="25%" r="45%"><stop offset="0" stop-color="#3f8f78" stop-opacity="0.45"/><stop offset="1" stop-color="#3f8f78" stop-opacity="0"/></radialGradient>
  <radialGradient id="glowB" cx="80%" cy="70%" r="45%"><stop offset="0" stop-color="#1f5a4b" stop-opacity="0.7"/><stop offset="1" stop-color="#1f5a4b" stop-opacity="0"/></radialGradient>
  <radialGradient id="padFill" cx="45%" cy="40%" r="65%"><stop offset="0" stop-color="#a9c886"/><stop offset="0.7" stop-color="#6f9a55"/><stop offset="1" stop-color="#4f7a3f"/></radialGradient>
  <radialGradient id="padGlow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#d9e8c2" stop-opacity="0.6"/><stop offset="1" stop-color="#d9e8c2" stop-opacity="0"/></radialGradient>
  <radialGradient id="koiShade" cx="70%" cy="40%" r="70%"><stop offset="0" stop-color="#fff" stop-opacity="0.35"/><stop offset="1" stop-color="#000" stop-opacity="0.12"/></radialGradient>
  <radialGradient id="stoneFill" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#f4ecdc"/><stop offset="1" stop-color="#d4c19c"/></radialGradient>
  <clipPath id="koiClip"><path d="{BODY}"/></clipPath>
  <filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="9" flood-color="#030e0b" flood-opacity="0.55"/></filter>

  <g id="tail">
    <path d="M30,24 C18,14 8,4 1,2 C6,12 8,18 7,24 C8,30 6,36 1,46 C8,44 18,34 30,24 Z" fill="#f6efe3" fill-opacity="0.75"/>
  </g>
  <g id="fins">
    <path d="M86,13 C90,4 98,2 102,3 C99,8 96,12 92,15 Z" fill="#f6efe3" fill-opacity="0.7"/>
    <path d="M86,35 C90,44 98,46 102,45 C99,40 96,36 92,33 Z" fill="#f6efe3" fill-opacity="0.7"/>
  </g>
  <g id="eyes"><circle cx="108" cy="19.5" r="1.2" fill="#1b1b1b"/><circle cx="108" cy="28.5" r="1.2" fill="#1b1b1b"/></g>
  <g id="kohaku">
    <use href="#fins"/><path d="{BODY}" fill="#f6efe3"/>
    <g clip-path="url(#koiClip)" fill="#d8452b">
      <path d="M94,12 C104,12 112,18 110,25 C106,30 98,30 94,26 C90,22 90,15 94,12 Z"/>
      <path d="M56,10 C66,8 76,12 74,22 C70,30 60,28 54,22 C50,17 51,12 56,10 Z"/>
      <path d="M36,22 C40,17 48,18 48,24 C47,30 40,31 36,26 Z"/>
    </g>
    <path d="{BODY}" fill="url(#koiShade)"/><use href="#eyes"/>
  </g>
  <g id="ogon">
    <use href="#fins"/><path d="{BODY}" fill="#e8742f"/><path d="{BODY}" fill="url(#koiShade)"/><use href="#eyes"/>
  </g>
  <g id="tancho">
    <use href="#fins"/><path d="{BODY}" fill="#f8f3ea"/><circle cx="100" cy="24" r="6.5" fill="#d8452b"/><path d="{BODY}" fill="url(#koiShade)"/><use href="#eyes"/>
  </g>
  <g id="sanke">
    <use href="#fins"/><path d="{BODY}" fill="#f6efe3"/>
    <g clip-path="url(#koiClip)">
      <path d="M80,8 C92,8 100,16 96,26 C90,32 80,28 76,22 C73,16 74,10 80,8 Z" fill="#d8452b"/>
      <path d="M44,12 C54,10 62,16 58,24 C52,30 44,26 42,20 Z" fill="#d8452b"/>
      <circle cx="66" cy="28" r="4" fill="#1f1d1b"/><circle cx="38" cy="26" r="2.5" fill="#1f1d1b"/>
    </g>
    <path d="{BODY}" fill="url(#koiShade)"/><use href="#eyes"/>
  </g>

  <g id="pad">
    <path d="M174.6,160.4 L146.7,146.7 L160.4,174.6 A96,96 0 1 1 174.6,160.4 Z" fill="url(#padFill)"/>
    <path d="M100,100 L4,100 M100,100 L30,32 M100,100 L100,196 M100,100 L196,92 M100,100 L32,168 M100,100 L170,30 M100,100 L100,4" stroke="#3f6431" stroke-opacity="0.35" stroke-width="1.1" fill="none"/>
    <ellipse cx="100" cy="100" rx="70" ry="58" fill="url(#padGlow)"/>
    <ellipse cx="58" cy="52" rx="22" ry="8" fill="#fff" fill-opacity="0.14" transform="rotate(-35 58 52)"/>
  </g>
  <g id="lotus">
    <g fill="#e9a3b5" stroke="#c96f88" stroke-width="0.8">
      <path d="M60,78 C30,76 8,62 4,46 C22,48 42,58 60,78 Z"/><path d="M60,78 C90,76 112,62 116,46 C98,48 78,58 60,78 Z"/>
      <path d="M60,78 C38,64 26,40 30,20 C46,32 58,54 60,78 Z"/><path d="M60,78 C82,64 94,40 90,20 C74,32 62,54 60,78 Z"/>
      <path d="M60,78 C50,58 50,26 60,6 C70,26 70,58 60,78 Z" fill="#f2c2cf"/>
    </g>
    <ellipse cx="60" cy="70" rx="12" ry="5" fill="#e2b04a"/>
  </g>
</defs>"""

def water_bg(w, h):
    return (f'<rect width="{w}" height="{h}" fill="url(#water)"/>'
            f'<rect width="{w}" height="{h}" fill="url(#glowA)"/>'
            f'<rect width="{w}" height="{h}" fill="url(#glowB)"/>')

def koi(kind, path, dur, begin, scale=1.0):
    """A koi swimming a path, tail flicking. Centered on its own origin."""
    return f"""
  <g>
    <animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" rotate="auto" path="{path}"/>
    <g transform="scale({scale}) translate(-60,-24)">
      <g><animateTransform attributeName="transform" type="rotate" values="-14 30 24;14 30 24;-14 30 24" dur="0.9s" repeatCount="indefinite"/><use href="#tail"/></g>
      <use href="#{kind}"/>
    </g>
  </g>"""

def ripple(cx, cy, begin, max_r=70, dur=4):
    rings = []
    for k in range(3):
        b = begin + k * 0.5
        rings.append(f"""<ellipse cx="{cx}" cy="{cy}" rx="0" ry="0" fill="none" stroke="#efe5d1" stroke-width="1.4" opacity="0">
      <animate attributeName="rx" values="0;{max_r}" dur="{dur}s" begin="{b}s" repeatCount="indefinite"/>
      <animate attributeName="ry" values="0;{max_r*0.4:.0f}" dur="{dur}s" begin="{b}s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.7;0" dur="{dur}s" begin="{b}s" repeatCount="indefinite"/>
    </ellipse>""")
    return "\n".join(rings)

def bob(inner, cx, cy, amp=4, dur=4.0, rot=2):
    return f"""<g><animateTransform attributeName="transform" type="translate" values="0 0;0 {amp};0 0" dur="{dur}s" repeatCount="indefinite"/>
  <g><animateTransform attributeName="transform" type="rotate" values="-{rot} {cx} {cy};{rot} {cx} {cy};-{rot} {cx} {cy}" dur="{dur*1.3:.1f}s" repeatCount="indefinite"/>{inner}</g></g>"""

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(title)}">'
            f'<title>{escape(title)}</title>{DEFS}{body}</svg>')

def save(name, content):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(content)

# ---------------- Banner ----------------
W, H = 1200, 420
banner = [water_bg(W, H)]
banner.append('<g stroke="#9cc9b6" stroke-opacity="0.12" fill="none" stroke-width="2"><ellipse cx="980" cy="300" rx="190" ry="58"/><ellipse cx="980" cy="300" rx="120" ry="36"/></g>')
banner.append(koi("kohaku", "M-120,330 C200,270 380,390 640,320 S1000,180 1320,250", 22, 0, 1.15))
banner.append(koi("ogon", "M1320,120 C1050,170 900,60 640,120 S250,220 -120,150", 26, -8, 1.0))
banner.append(koi("sanke", "M-120,390 C260,410 520,330 800,390 S1100,420 1320,370", 30, -14, 0.95))
banner.append(koi("tancho", "M1320,300 C1080,250 960,360 700,280 S260,250 -120,330", 24, -4, 1.0))
banner.append(ripple(830, 110, 0, 80))
banner.append(ripple(300, 350, 1.8, 60))
banner.append(ripple(1080, 330, 3.2, 70))
banner.append(bob('<use href="#pad" transform="translate(930,40) scale(0.85)"/>', 1015, 125, 4, 4.5))
banner.append(bob('<use href="#pad" transform="translate(1075,150) scale(0.5) rotate(40 100 100)"/>', 1125, 200, 3, 3.8))
banner.append(bob('<use href="#pad" transform="translate(600,290) scale(0.6) rotate(-20 100 100)"/>', 660, 350, 4, 5))
banner.append(bob('<use href="#lotus" transform="translate(622,278) scale(0.8)"/>', 670, 310, 3, 5))
banner.append(f'''
<text x="80" y="140" fill="#9cc9b6" font-family="{SANS}" font-size="15" letter-spacing="5">BIOINFORMATICS · GENOMICS · CLINICAL DATA</text>
<text x="76" y="212" fill="#efe5d1" font-family="{SERIF}" font-size="72" font-weight="bold">Khadeeja</text>
<text x="76" y="284" fill="#e9a3b5" font-family="{SERIF}" font-size="72" font-style="italic">Bandukwala</text>
<text x="80" y="326" fill="#efe5d1" fill-opacity="0.85" font-family="{SANS}" font-size="19">Bioinformatics M.S. candidate @ Georgetown University</text>''')
save("pond-banner.svg", svg(W, H, "\n".join(banner), "Koi pond banner: Khadeeja Bandukwala, Bioinformatics M.S. candidate at Georgetown University"))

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

def pad_card(fname, kicker, title, blurb, tags, delay, koi_kind):
    w, h = 340, 340
    cx = cy = 170
    t_lines = wrap(title, 18)
    b_lines = wrap(blurb, 30)
    y = cy - 52 - (len(t_lines) - 1) * 13
    parts = [f'<text x="{cx}" y="{y}" text-anchor="middle" fill="#174539" font-family="{SANS}" font-size="9.5" letter-spacing="1.6">{escape(kicker.upper())}</text>']
    y += 30
    for ln in t_lines:
        parts.append(f'<text x="{cx}" y="{y}" text-anchor="middle" fill="#0b241f" font-family="{SERIF}" font-size="25" font-weight="bold">{escape(ln)}</text>'); y += 28
    y += 2
    for ln in b_lines:
        parts.append(f'<text x="{cx}" y="{y}" text-anchor="middle" fill="#11342c" font-family="{SANS}" font-size="13">{escape(ln)}</text>'); y += 18
    y += 6
    parts.append(f'<text x="{cx}" y="{y}" text-anchor="middle" fill="#0b241f" font-family="{SANS}" font-size="12" font-weight="bold">{escape(tags)}</text>')
    pad = f'<g filter="url(#soft)"><use href="#pad" transform="translate(20,20) scale(1.5)"/></g>' + "".join(parts)
    body = [
        f'<rect width="{w}" height="{h}" rx="28" fill="url(#water)"/><rect width="{w}" height="{h}" rx="28" fill="url(#glowA)"/>',
        f'<g>{koi(koi_kind, "M-80,300 C60,340 160,250 260,320 S380,330 440,280", 14, -delay * 3, 0.55)}</g>',
        ripple(cx, cy, delay, 175, 5),
        bob(pad, cx, cy, 5, 4 + delay * 0.4, 2),
    ]
    save(fname, svg(w, h, "\n".join(body), f"Lily pad: {title}. {blurb}"))

pad_card("pad-glp1r.svg", "BNFO 420 Capstone", "GLP-1R & GIPR Signaling", "Bulk RNA-seq of 60 mouse samples with limma differential expression", "R · limma · Quarto", 0, "kohaku")
pad_card("pad-trialmate.svg", "BNFOthon 2024 · Award", "TrialMate", "NLP chatbot matching patients to ClinicalTrials.gov trials", "Python · NLP · private repo", 1, "ogon")
pad_card("pad-insurance.svg", "STAT 421", "Insurance Charge Prediction", "Linear regression vs. XGBoost with cross-validation", "Python · statsmodels · scikit-learn", 2, "sanke")
pad_card("pad-masjid.svg", "Side project", "Masjid 3D Model", "Interactive 3D model built from architectural floor plans", "JavaScript · 3D", 3, "tancho")
pad_card("pad-hifz.svg", "Side project", "Hifz Journey Tracker", "Offline habit tracker web app for Quran memorization", "HTML · JavaScript", 4, "kohaku")

# ---------------- Skills: lotus bed ----------------
skills = [
    ("Languages", ["Python", "R", "SQL", "SAS"]),
    ("Data & ML", ["pandas", "scikit-learn", "Statistical modeling", "Feature selection"]),
    ("Bioinformatics", ["limma", "BLAST", "Phamerator", "PECAAN", "HPRED"]),
    ("Workflows", ["Git", "Reproducible pipelines", "Missing data", "Outlier detection"]),
    ("Visualization", ["ggplot2", "Quarto", "Clinical reporting"]),
]
W, H = 1200, 400
sk = [f'<rect width="{W}" height="{H}" rx="18" fill="#0b241f"/>',
      f'<rect width="{W}" height="{H}" rx="18" fill="url(#glowA)"/>',
      f'<text x="40" y="52" fill="#9cc9b6" font-family="{SANS}" font-size="13" letter-spacing="4">TECHNICAL SKILLS</text>',
      f'<text x="40" y="96" fill="#efe5d1" font-family="{SERIF}" font-size="38" font-weight="bold">What blooms here.</text>']
colw = (W - 80) / 5
for i, (cat, tools) in enumerate(skills):
    x = 40 + colw * i + colw / 2
    lotus = f'<use href="#lotus" transform="translate({x-40:.0f},122) scale(0.67)"/>'
    sk.append(f'<g>{bob(lotus, x, 150, 2, 3 + i*0.4, 3)}</g>')
    sk.append(f'<text x="{x:.0f}" y="210" text-anchor="middle" fill="#e9a3b5" font-family="{SERIF}" font-size="24" font-weight="bold">{escape(cat)}</text>')
    yy = 240
    for t in tools:
        tw = 22 + len(t) * 7.9
        sk.append(f'<rect x="{x - tw/2:.0f}" y="{yy-16}" width="{tw:.0f}" height="25" rx="12.5" fill="#efe5d1" fill-opacity="0.92"/>')
        sk.append(f'<text x="{x:.0f}" y="{yy+1}" text-anchor="middle" fill="#0b241f" font-family="{SANS}" font-size="13">{escape(t)}</text>')
        yy += 32
save("skills-lotus.svg", svg(W, H, "\n".join(sk), "Technical skills: " + "; ".join(f"{c}: {', '.join(t)}" for c, t in skills)))

# ---------------- Education: stepping stones ----------------
W, H = 1200, 300
ed = [water_bg(W, H).replace('<rect width', f'<rect rx="18" width'),
      f'<text x="40" y="52" fill="#9cc9b6" font-family="{SANS}" font-size="13" letter-spacing="4">EDUCATION</text>',
      f'<text x="40" y="94" fill="#efe5d1" font-family="{SERIF}" font-size="38" font-weight="bold">Stepping stones.</text>',
      ripple(600, 200, 0.5, 90, 5)]
def stone(x, y, kicker, title, sub, d):
    shape = f'<path d="M{x},{y+60} C{x},{y+10} {x+80},{y-6} {x+250},{y} C{x+420},{y+6} {x+500},{y+40} {x+490},{y+80} C{x+480},{y+130} {x+380},{y+150} {x+230},{y+146} C{x+90},{y+142} {x},{y+115} {x},{y+60} Z" fill="url(#stoneFill)" filter="url(#soft)"/>'
    txt = (f'<text x="{x+50}" y="{y+48}" fill="#1f5a4b" font-family="{SANS}" font-size="11.5" letter-spacing="2.2">{escape(kicker.upper())}</text>'
           f'<text x="{x+50}" y="{y+86}" fill="#0b241f" font-family="{SERIF}" font-size="30" font-weight="bold">{escape(title)}</text>'
           f'<text x="{x+50}" y="{y+114}" fill="#11342c" font-family="{SANS}" font-size="15">{escape(sub)}</text>')
    return f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 3;0 0" dur="{d}s" repeatCount="indefinite"/>{shape}{txt}</g>'
ed.append(stone(60, 120, "Virginia Commonwealth University · Dec 2026", "B.S. Bioinformatics", "Genomic Sciences track · Minor in Biology · GPA 3.8", 5))
ed.append(stone(640, 120, "Georgetown University · Next", "M.S. Bioinformatics", "Candidate", 6))
save("education-stones.svg", svg(W, H, "\n".join(ed), "Education: B.S. Bioinformatics, Virginia Commonwealth University, Dec 2026, Genomic Sciences track, Minor in Biology, GPA 3.8. M.S. Bioinformatics candidate, Georgetown University."))

# ---------------- Divider: koi crossing ----------------
W, H = 1200, 90
dv = [f'<rect width="{W}" height="{H}" rx="14" fill="url(#water)"/>',
      koi("kohaku", "M-80,50 C300,30 600,70 900,45 S1150,40 1280,50", 18, 0, 0.7),
      koi("ogon", "M1280,40 C950,60 650,25 350,50 S100,55 -80,40", 22, -9, 0.6),
      ripple(420, 45, 0, 50, 4), ripple(980, 50, 2, 50, 4)]
save("koi-divider.svg", svg(W, H, "\n".join(dv), "Koi swimming across the pond"))
print("written:", sorted(os.listdir(OUT)))
