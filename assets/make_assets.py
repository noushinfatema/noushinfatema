"""Generate animated SVGs for Noushin Fatema's GitHub profile README.

Technique (same idea as other animated profile READMEs): hand-built SVGs
with SMIL <animate> elements, exported in light + dark variants and embedded
with <picture media="(prefers-color-scheme: dark)">.  GitHub keeps SMIL
animations in <img> SVGs, so the cards animate without any JavaScript.

Run:  python assets/make_assets.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent

THEMES = {
    "light": dict(bg="#FFFFFF", bg2="#EEF6FF", ink="#16233F", sub="#4B5B7A",
                  accent="#0E7C86", accent2="#6D28D9", accent3="#F59E0B",
                  card="#F4F8FE", line="#D8E4F5", chip="#E0F2F1"),
    "dark": dict(bg="#0D1526", bg2="#13203A", ink="#EDF2FF", sub="#A9BBD8",
                 accent="#2DD4BF", accent2="#A78BFA", accent3="#FBBF24",
                 card="#16233F", line="#26365C", chip="#123B3F"),
}
FONT = "Segoe UI, Arial, sans-serif"


def svg(w, h, t, body, title):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">
<title>{escape(title)}</title>
<defs>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="{t['accent']}"/><stop offset="0.55" stop-color="{t['accent2']}"/><stop offset="1" stop-color="{t['accent3']}"/>
</linearGradient>
</defs>
<rect width="{w}" height="{h}" rx="18" fill="{t['bg']}"/>
{body}
</svg>
'''


def pulse(cx, cy, r, color, dur="2.4s", begin=0):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-width="2" opacity="0.55">'
            f'<animate attributeName="r" values="{r};{r+14};{r}" dur="{dur}" begin="{begin}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.55;0.05;0.55" dur="{dur}" begin="{begin}s" repeatCount="indefinite"/></circle>')


def bob(dur="3s", dist=8, begin=0):
    return (f'<animateTransform attributeName="transform" type="translate" '
            f'values="0 0;0 -{dist};0 0" dur="{dur}" begin="{begin}s" repeatCount="indefinite"/>')


def wave_bars(x, y, color, n=16, hmax=52, dur="1.6s"):
    out = []
    for i in range(n):
        h = 12 + (hmax * ((i * 37) % 10)) // 10
        mid = y - h // 2
        out.append(
            f'<rect x="{x + i*22}" y="{mid}" width="10" height="{h}" rx="5" fill="{color}" opacity="0.9">'
            f'<animate attributeName="height" values="{h};{max(8,h//3)};{h}" dur="{dur}" begin="{i*0.09}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{mid};{y-max(8,h//3)//2};{mid}" dur="{dur}" begin="{i*0.09}s" repeatCount="indefinite"/></rect>')
    return "".join(out)


def header(t):
    body = f'''
<rect width="1200" height="280" rx="18" fill="url(#g)" opacity="0.14"/>
<circle cx="1050" cy="40" r="120" fill="{t['accent']}" opacity="0.14"><animate attributeName="r" values="120;136;120" dur="5s" repeatCount="indefinite"/></circle>
<circle cx="90" cy="250" r="90" fill="{t['accent2']}" opacity="0.14"><animate attributeName="r" values="90;104;90" dur="6s" repeatCount="indefinite"/></circle>
{pulse(1085, 215, 10, t['accent2'])}
<g font-family="{FONT}" fill="{t['ink']}">
<text x="64" y="92" font-size="24" font-weight="600" fill="{t['accent']}" letter-spacing="3">HELLO, I AM</text>
<text x="62" y="152" font-size="54" font-weight="800">Noushin Fatema</text>
<text x="64" y="196" font-size="23" fill="{t['sub']}" font-weight="600">Full-Stack Developer · Methodology-Focused Researcher</text>
<text x="64" y="230" font-size="17" fill="{t['sub']}">Secure &amp; transparent digital services · Audio deepfake detection · XAI · Cybersecurity</text>
</g>
<g opacity="0.95">{wave_bars(830, 120, t['accent'])}</g>
<g font-family="{FONT}" font-size="15" font-weight="700">
<rect x="838" y="168" width="150" height="34" rx="17" fill="{t['chip']}"/><text x="913" y="190" text-anchor="middle" fill="{t['accent']}">RESEARCH</text>
<rect x="1000" y="168" width="136" height="34" rx="17" fill="{t['chip']}"/><text x="1068" y="190" text-anchor="middle" fill="{t['accent2']}">BUILD</text>
</g>
'''
    return svg(1200, 280, t, body, "Noushin Fatema. Full-Stack Developer and methodology-focused researcher.")


def stats(t):
    items = [
        ("20+", "public repositories built\nand shipped", t['accent']),
        ("5", "featured full-stack\nprojects below", t['accent2']),
        ("1", "IEEE QPAIN 2026\npublication", t['accent3']),
        ("∞", "learning every day —\nbetter than yesterday", t['accent']),
    ]
    cards = ""
    for i, (big, label, col) in enumerate(items):
        x = 36 + i * 288
        lines = label.split("\n")
        cards += f'''
<g>
<rect x="{x}" y="34" width="264" height="122" rx="16" fill="{t['card']}" stroke="{t['line']}"/>
<rect x="{x}" y="34" width="264" height="6" rx="3" fill="{col}"><animate attributeName="width" values="264;264" dur="3s" repeatCount="indefinite"/></rect>
<text x="{x+132}" y="96" text-anchor="middle" font-family="{FONT}" font-size="40" font-weight="800" fill="{col}">{big}</text>
<text x="{x+132}" y="126" text-anchor="middle" font-family="{FONT}" font-size="15" fill="{t['sub']}">{lines[0]}</text>
<text x="{x+132}" y="146" text-anchor="middle" font-family="{FONT}" font-size="15" fill="{t['sub']}">{lines[1]}</text>
</g>'''
    return svg(1200, 190, t, cards, "20+ public repositories. 5 featured projects. 1 IEEE QPAIN 2026 publication. Learning every day.")


def fields(t):
    data = [
        ("Full-Stack Web", "React · Next.js · Express · MongoDB", t['accent']),
        ("Audio Deepfake Detection", "thesis + submitted manuscript", t['accent2']),
        ("NLP Research", "IEEE QPAIN 2026 · Bangla hate speech", t['accent3']),
        ("Cybersecurity", "Cisco-certified · still exploring", t['accent']),
        ("XAI & Transparency", "explainable, trustworthy services", t['accent2']),
        ("Methodology-First", "rigorous design, honest evaluation", t['accent3']),
    ]
    out = ""
    for i, (name, sub, col) in enumerate(data):
        x = 36 + (i % 3) * 392
        y = 28 + (i // 3) * 118
        out += f'''
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="{3 + i*0.4}s" begin="{i*0.25}s" repeatCount="indefinite"/>
<rect x="{x}" y="{y}" width="368" height="96" rx="16" fill="{t['card']}" stroke="{t['line']}"/>
<circle cx="{x+38}" cy="{y+48}" r="17" fill="{col}"><animate attributeName="r" values="17;19;17" dur="2.6s" begin="{i*0.3}s" repeatCount="indefinite"/></circle>
<text x="{x+68}" y="{y+44}" font-family="{FONT}" font-size="20" font-weight="700" fill="{t['ink']}">{escape(name)}</text>
<text x="{x+68}" y="{y+70}" font-family="{FONT}" font-size="15" fill="{t['sub']}">{escape(sub)}</text>
</g>'''
    return svg(1200, 272, t, out, "Areas: full-stack web, audio deepfake detection, NLP, cybersecurity, XAI and transparency, methodology-first research.")



# ---------------------------------------------------------------------------
# Project cards v2 — mock-UI cards in each app's own palette (Maisha-style):
# left = eyebrow / title / pitch / feature pills, right = a mini UI of the
# actual app (listing cards, menu + order tracker, book covers with live
# copy counts, price rows + ticker, workout dashboard), animated with SMIL.
# Mock figures are illustrative examples, labelled as such where they appear.
# ---------------------------------------------------------------------------

def _in(begin=0.0, dur="0.7s"):
    """Staggered fade/rise-in animation for a <g>."""
    return (f'<animate attributeName="opacity" values="0;1" dur="{dur}" begin="{begin}s" fill="freeze"/>'
            f'<animateTransform attributeName="transform" type="translate" values="0 10;0 0" dur="{dur}" begin="{begin}s" fill="freeze" additive="sum"/>')


def _bob(dur="3s"):
    return (f'<animateTransform attributeName="transform" type="translate" '
            f'values="0 0;0 -5;0 0" dur="{dur}" repeatCount="indefinite"/>')


# key -> theme -> palette taken from the app's own UI code
PCFG = {
    "reloop": {
        "light": dict(bg="#F7F1E8", panel="#FFFBF4", ink="#2B211C", sub="#7A6A5E", primary="#C0502A", secondary="#A47864", line="#EADCCE", card="#FFFFFF", chip="#F3E6D8"),
        "dark": dict(bg="#241A14", panel="#2E211A", ink="#FBF3E9", sub="#C4AC99", primary="#E07B54", secondary="#C9A186", line="#4A382C", card="#3A2B21", chip="#4A3527"),
    },
    "pizzahub": {
        "light": dict(bg="#FFF6E9", panel="#FFFDF6", ink="#33231A", sub="#8A7364", primary="#E63A22", secondary="#F7941E", line="#F6E3C8", card="#FFFFFF", chip="#FFE8CF"),
        "dark": dict(bg="#2A1810", panel="#38220F", ink="#FFF3E4", sub="#D8BBA3", primary="#FF6A4D", secondary="#F7941E", line="#5C3B22", card="#472B17", chip="#5C3B22"),
    },
    "booknook": {
        "light": dict(bg="#FAF4EF", panel="#FFFEFC", ink="#33161F", sub="#8A6D72", primary="#7A203B", secondary="#C85A32", line="#EEDDD6", card="#FFFFFF", chip="#F3E2DD"),
        "dark": dict(bg="#26121A", panel="#33161F", ink="#FBF0EC", sub="#CFA9B4", primary="#E58AA5", secondary="#E08A63", line="#552635", card="#40202C", chip="#552635"),
    },
    "grocery": {
        "light": dict(bg="#EFF7F0", panel="#FDFFFD", ink="#1D271F", sub="#64766A", primary="#05893E", secondary="#047233", line="#D8EAD9", card="#FFFFFF", chip="#DDF0E1"),
        "dark": dict(bg="#12211A", panel="#182B20", ink="#EAF6ED", sub="#A9C7B2", primary="#3ECF7E", secondary="#2FA85F", line="#294234", card="#213629", chip="#294234"),
    },
    "fitlog": {
        "light": dict(bg="#EEF1E8", panel="#0C0D10", ink="#14181F", sub="#5C6670", primary="#7FB800", secondary="#CCFF00", line="#15171D", card="#15171D", chip="#E4F5C8"),
        "dark": dict(bg="#12140F", panel="#0C0D10", ink="#F2F5EA", sub="#9CA3AF", primary="#CCFF00", secondary="#CCFF00", line="#222630", card="#15171D", chip="#2A3312"),
    },
}

# panel geometry (mock UI occupies this box on every card)
PX, PY, PW, PH = 652, 52, 500, 312


def _pill(x, y, text, c, fill=None, txt=None, size=14):
    fill = fill or c["chip"]
    txt = txt or c["primary"]
    w = 22 + len(text) * (size * 0.62)
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="32" rx="16" fill="{fill}"/>'
            f'<text x="{x + w/2:.0f}" y="{y + 21}" text-anchor="middle" font-family="{FONT}" font-size="{size}" font-weight="700" fill="{txt}">{escape(text)}</text>', w)


def mock_reloop(c):
    cards = ""
    items = [("Vintage chair", "BDT 1,250", "Like new", "#A47864"), ("Physics books ×4", "BDT 640", "Good", "#C0502A"), ("Headphones", "BDT 980", "Mint", "#7A6A5E")]
    for i, (name, price, cond, col) in enumerate(items):
        x = PX + 24 + i * 158
        cards += f'''
<g>{_in(0.3 + i * 0.25)}
<rect x="{x}" y="{PY+78}" width="142" height="168" rx="12" fill="{c['card']}" stroke="{c['line']}"/>
<rect x="{x+10}" y="{PY+88}" width="122" height="74" rx="8" fill="{col}" opacity="0.85"/>
<circle cx="{x+52}" cy="{PY+118}" r="17" fill="#FFFFFF" opacity="0.55"/><rect x="{x+82}" y="{PY+104}" width="34" height="44" rx="5" fill="#FFFFFF" opacity="0.45"/>
<text x="{x+12}" y="{PY+184}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{c['ink']}">{escape(name)}</text>
<text x="{x+12}" y="{PY+206}" font-family="{FONT}" font-size="15" font-weight="800" fill="{c['primary']}">{price}</text>
<rect x="{x+12}" y="{PY+214}" width="56" height="20" rx="10" fill="{c['chip']}"/><text x="{x+40}" y="{PY+228}" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{c['primary']}">{cond}</text>
</g>'''
    return f'''
<rect x="{PX-6}" y="{PY+6}" width="{PW}" height="{PH}" rx="18" fill="#000000" opacity="0.12"/>
<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="18" fill="{c['panel']}" stroke="{c['line']}"/>
<g>{_in(0.1)}
<rect x="{PX+22}" y="{PY+20}" width="268" height="36" rx="18" fill="{c['card']}" stroke="{c['line']}"/>
<circle cx="{PX+46}" cy="{PY+38}" r="8" fill="none" stroke="{c['sub']}" stroke-width="2.5"/>
<text x="{PX+62}" y="{PY+43}" font-family="{FONT}" font-size="14" fill="{c['sub']}">Search pre-loved goods…</text>
<rect x="{PX+304}" y="{PY+20}" width="76" height="36" rx="18" fill="{c['primary']}"/><text x="{PX+342}" y="{PY+43}" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="800" fill="#FFFFFF">Sell</text>
<rect x="{PX+394}" y="{PY+20}" width="84" height="36" rx="18" fill="{c['chip']}"/><text x="{PX+436}" y="{PY+43}" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" fill="{c['primary']}">✓ Verified</text>
</g>
{cards}
<g>{_in(1.15)}<text x="{PX+24}" y="{PY+282}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{c['secondary']}">Admin-approved sellers · Stripe secure payment · Buyer reviews</text></g>
'''


def mock_pizzahub(c):
    pizzas = ""
    items = [("Margherita", "BDT 450", "#F7941E"), ("BBQ Feast", "BDT 720", "#E63A22")]
    for i, (name, price, col) in enumerate(items):
        x = PX + 24 + i * 176
        pizzas += f'''
<g>{_in(0.3 + i * 0.3)}<g>{_bob(3 + i)}
<rect x="{x}" y="{PY+76}" width="162" height="150" rx="14" fill="{c['card']}" stroke="{c['line']}"/>
<circle cx="{x+81}" cy="{PY+128}" r="36" fill="{col}"/><circle cx="{x+81}" cy="{PY+128}" r="28" fill="#FFD36B"/>
<circle cx="{x+68}" cy="{PY+116}" r="7" fill="#C92E18"/><circle cx="{x+94}" cy="{PY+134}" r="7" fill="#C92E18"/><circle cx="{x+80}" cy="{PY+146}" r="6" fill="#06994C"/>
<text x="{x+14}" y="{PY+192}" font-family="{FONT}" font-size="15" font-weight="700" fill="{c['ink']}">{name}</text>
<text x="{x+14}" y="{PY+214}" font-family="{FONT}" font-size="15" font-weight="800" fill="{c['primary']}">{price}</text>
</g></g>'''
    steps = ""
    for i, label in enumerate(["Ordered", "Preparing", "Delivered"]):
        x = PX + 52 + i * 92
        fill = c['primary'] if i < 2 else c['chip']
        tcol = "#FFFFFF" if i < 2 else c['primary']
        steps += f'<circle cx="{x}" cy="{PY+262}" r="9" fill="{fill}"/><text x="{x}" y="{PY+290}" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{c["sub"]}">{label}</text>'
    return f'''
<rect x="{PX-6}" y="{PY+6}" width="{PW}" height="{PH}" rx="18" fill="#000000" opacity="0.12"/>
<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="18" fill="{c['panel']}" stroke="{c['line']}"/>
<g>{_in(0.1)}
<circle cx="{PX+44}" cy="{PY+38}" r="17" fill="{c['secondary']}"/><circle cx="{PX+44}" cy="{PY+38}" r="12" fill="#FFD36B"/><circle cx="{PX+40}" cy="{PY+34}" r="3.5" fill="#C92E18"/><circle cx="{PX+49}" cy="{PY+43}" r="3.5" fill="#C92E18"/>
<text x="{PX+70}" y="{PY+45}" font-family="{FONT}" font-size="19" font-weight="800" fill="{c['primary']}">PizzaHub</text>
<rect x="{PX+312}" y="{PY+22}" width="150" height="32" rx="16" fill="#06994C"/><text x="{PX+387}" y="{PY+43}" text-anchor="middle" font-family="{FONT}" font-size="12.5" font-weight="800" fill="#FFFFFF">★ PREMIUM VENDOR</text>
</g>
{pizzas}
<g>{_in(0.9)}
<line x1="{PX+52}" y1="{PY+262}" x2="{PX+236}" y2="{PY+262}" stroke="{c['line']}" stroke-width="4" stroke-linecap="round"/>
<line x1="{PX+52}" y1="{PY+262}" x2="{PX+144}" y2="{PY+262}" stroke="{c['primary']}" stroke-width="4" stroke-linecap="round"><animate attributeName="x2" values="{PX+52};{PX+144};{PX+52}" dur="4s" repeatCount="indefinite"/></line>
{steps}
<rect x="{PX+330}" y="{PY+240}" width="146" height="44" rx="12" fill="{c['primary']}"/><text x="{PX+403}" y="{PY+267}" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="800" fill="#FFFFFF">ORDER NOW</text>
</g>
'''


def mock_booknook(c):
    books = ""
    items = [("The Alchemist", "Fiction", "#7A203B", 3), ("A Brief History", "History", "#C85A32", 1), ("Kids: Tales", "Kids", "#5E172C", 0)]
    for i, (name, genre, col, copies) in enumerate(items):
        x = PX + 24 + i * 158
        dot = "#1F9D55" if copies else "#C0392B"
        note = ("1 copy left" if copies == 1 else f"{copies} copies left") if copies else "All borrowed"
        books += f'''
<g>{_in(0.3 + i * 0.25)}
<rect x="{x}" y="{PY+78}" width="142" height="170" rx="12" fill="{c['card']}" stroke="{c['line']}"/>
<rect x="{x+12}" y="{PY+90}" width="118" height="86" rx="7" fill="{col}"/>
<rect x="{x+12}" y="{PY+90}" width="10" height="86" rx="5" fill="#000000" opacity="0.22"/>
<text x="{x+34}" y="{PY+126}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#FFFFFF">{escape(name)}</text>
<text x="{x+34}" y="{PY+146}" font-family="{FONT}" font-size="11" fill="#FFFFFF" opacity="0.8">{genre}</text>
<circle cx="{x+20}" cy="{PY+200}" r="6" fill="{dot}"><animate attributeName="opacity" values="1;0.35;1" dur="1.8s" begin="{i*0.4}s" repeatCount="indefinite"/></circle>
<text x="{x+32}" y="{PY+205}" font-family="{FONT}" font-size="12.5" fill="{c['sub']}">{note}</text>
<rect x="{x+12}" y="{PY+216}" width="118" height="24" rx="12" fill="{c['primary'] if copies else c['chip']}"/><text x="{x+71}" y="{PY+232}" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="800" fill="{"#FFFFFF" if copies else c["sub"]}">{"BORROW" if copies else "UNAVAILABLE"}</text>
</g>'''
    return f'''
<rect x="{PX-6}" y="{PY+6}" width="{PW}" height="{PH}" rx="18" fill="#000000" opacity="0.12"/>
<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="18" fill="{c['panel']}" stroke="{c['line']}"/>
<g>{_in(0.1)}
<text x="{PX+24}" y="{PY+46}" font-family="{FONT}" font-size="20" font-weight="800" fill="{c['primary']}">BookNook</text>
<rect x="{PX+176}" y="{PY+22}" width="214" height="34" rx="17" fill="{c['card']}" stroke="{c['line']}"/><text x="{PX+196}" y="{PY+44}" font-family="{FONT}" font-size="13" fill="{c['sub']}">Search 1,200+ titles…</text>
<rect x="{PX+404}" y="{PY+22}" width="72" height="34" rx="17" fill="{c['chip']}"/><text x="{PX+440}" y="{PY+44}" text-anchor="middle" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{c['primary']}">My Books</text>
</g>
{books}
<g>{_in(1.1)}<text x="{PX+24}" y="{PY+284}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{c['secondary']}">Share your shelf · Borrow · Return · Track loans</text></g>
'''


def mock_grocery(c):
    rows_data = [("Rice (1 kg)", "BDT 62", "▲ 2", "#C0392B"), ("Soybean oil (1 L)", "BDT 185", "▼ 5", "#05893E"), ("Eggs (dozen)", "BDT 145", "▲ 3", "#C0392B"), ("Onion (1 kg)", "BDT 55", "▼ 2", "#05893E")]
    rows = ""
    for i, (name, price, delta, col) in enumerate(rows_data):
        y = PY + 86 + i * 42
        barw = [110, 70, 92, 60][i]
        rows += f'''
<g>{_in(0.25 + i * 0.18)}
<rect x="{PX+24}" y="{y}" width="{PW-48}" height="34" rx="9" fill="{c['card']}" stroke="{c['line']}"/>
<text x="{PX+40}" y="{y+22}" font-family="{FONT}" font-size="14" font-weight="600" fill="{c['ink']}">{escape(name)}</text>
<rect x="{PX+222}" y="{y+13}" width="{barw}" height="9" rx="4.5" fill="{c['primary']}" opacity="0.75"><animate attributeName="width" values="0;{barw}" dur="1s" begin="{0.4+i*0.18}s" fill="freeze"/></rect>
<text x="{PX+412}" y="{y+22}" text-anchor="end" font-family="{FONT}" font-size="14.5" font-weight="800" fill="{c['ink']}">{price}</text>
<text x="{PX+430}" y="{y+22}" font-family="{FONT}" font-size="13" font-weight="800" fill="{col}">{delta}</text>
</g>'''
    ticker = "Rice BDT 62 ▲2   ·   Oil BDT 185 ▼5   ·   Eggs BDT 145 ▲3   ·   Onion BDT 55 ▼2   ·   Lentils BDT 120 ▲1   ·   "
    return f'''
<rect x="{PX-6}" y="{PY+6}" width="{PW}" height="{PH}" rx="18" fill="#000000" opacity="0.12"/>
<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="18" fill="{c['panel']}" stroke="{c['line']}"/>
<g>
<rect x="{PX}" y="{PY}" width="{PW}" height="58" rx="18" fill="{c['primary']}"/><rect x="{PX}" y="{PY+30}" width="{PW}" height="28" fill="{c['primary']}"/>
<text x="{PX+24}" y="{PY+38}" font-family="{FONT}" font-size="18" font-weight="800" fill="#FFFFFF">Bazar Dor · Today's Prices</text>
<circle cx="{PX+452}" cy="{PY+29}" r="7" fill="#FFD36B"><animate attributeName="opacity" values="1;0.3;1" dur="1.4s" repeatCount="indefinite"/></circle>
<text x="{PX+466}" y="{PY+34}" font-family="{FONT}" font-size="12" font-weight="700" fill="#FFFFFF">LIVE</text>
</g>
<defs><clipPath id="tickclip"><rect x="{PX+24}" y="{PY+262}" width="{PW-48}" height="30" rx="15"/></clipPath></defs>
{rows}
<g>{_in(1.0)}
<rect x="{PX+24}" y="{PY+262}" width="{PW-48}" height="30" rx="15" fill="{c['chip']}"/>
<g clip-path="url(#tickclip)"><text x="{PX+36}" y="{PY+282}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{c['primary']}"><animateTransform attributeName="transform" type="translate" values="0 0;-260 0" dur="9s" repeatCount="indefinite"/>{ticker}{ticker}</text></g>
</g>
'''


def mock_fitlog(c):
    lime = "#CCFF00"
    rows_data = [("Bench Press", "320 kcal", True), ("Squats", "210 kcal", True), ("Deadlift", "—", False)]
    rows = ""
    for i, (name, kcal, done) in enumerate(rows_data):
        y = PY + 168 + i * 38
        box = f'<rect x="{PX+398}" y="{y+6}" width="20" height="20" rx="5" fill="{lime}"/><path d="M{PX+402} {y+16} l5 5 l9 -10" stroke="#0C0D10" stroke-width="3" fill="none" stroke-linecap="round"/>' if done else f'<rect x="{PX+398}" y="{y+6}" width="20" height="20" rx="5" fill="none" stroke="#3A4150" stroke-width="2.5"/>'
        rows += f'''
<g>{_in(0.6 + i * 0.2)}
<rect x="{PX+24}" y="{y}" width="{PW-48}" height="32" rx="9" fill="#15171D" stroke="#222630"/>
<text x="{PX+40}" y="{y+21}" font-family="{FONT}" font-size="13.5" font-weight="600" fill="#E8ECF2">{name}</text>
<text x="{PX+386}" y="{y+21}" text-anchor="end" font-family="{FONT}" font-size="13" font-weight="700" fill="{lime if done else "#9CA3AF"}">{kcal}</text>
{box}
</g>'''
    stats_row = ""
    for i, (big, label, w) in enumerate([("12", "EXERCISES", 150), ("48", "MINUTES", 110), ("530", "KCAL BURNED", 170)]):
        x = PX + 24 + i * 158
        stats_row += f'''
<g>{_in(0.2 + i * 0.2)}
<rect x="{x}" y="{PY+66}" width="142" height="66" rx="12" fill="#15171D" stroke="#222630"/>
<text x="{x+14}" y="{PY+96}" font-family="{FONT}" font-size="22" font-weight="800" fill="{lime}">{big}</text>
<text x="{x+14}" y="{PY+118}" font-family="{FONT}" font-size="10.5" letter-spacing="1.5" fill="#9CA3AF">{label}</text>
<rect x="{x+14}" y="{PY+124}" width="0" height="0" fill="none"><animate attributeName="width" values="0;{w-46}" dur="1s" begin="{0.5+i*0.2}s" fill="freeze"/></rect>
</g>'''
    return f'''
<rect x="{PX-6}" y="{PY+6}" width="{PW}" height="{PH}" rx="18" fill="#000000" opacity="0.35"/>
<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="18" fill="{c['panel']}" stroke="#222630"/>
<g>{_in(0.1)}
<rect x="{PX+24}" y="{PY+20}" width="26" height="26" rx="7" fill="{lime}"/><path d="M{PX+30} {PY+38} l14 -11 l14 11" stroke="#0C0D10" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<text x="{PX+60}" y="{PY+40}" font-family="{FONT}" font-size="18" font-weight="800" letter-spacing="2" fill="#FFFFFF">FITLOG</text>
<rect x="{PX+360}" y="{PY+20}" width="116" height="28" rx="14" fill="#15171D" stroke="#222630"/><text x="{PX+418}" y="{PY+38}" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" fill="{lime}">♥ 4 SAVED</text>
</g>
{stats_row}
<polyline points="{PX+30},{PY+152} {PX+110},{PY+152} {PX+150},{PY+136} {PX+190},{PY+160} {PX+230},{PY+152} {PX+470},{PY+152}" fill="none" stroke="{lime}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="520" stroke-dashoffset="520"><animate attributeName="stroke-dashoffset" values="520;0" dur="2.2s" begin="0.8s" fill="freeze"/></polyline>
{rows}
<g>{_in(1.3)}<text x="{PX+24}" y="{PY+296}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#9CA3AF">TODAY'S PLAN · LIVE METRICS</text></g>
'''


MOCKS = {"reloop": mock_reloop, "pizzahub": mock_pizzahub, "booknook": mock_booknook, "grocery": mock_grocery, "fitlog": mock_fitlog}

PROJECTS = [
    ("reloop", "ReLoop", "COMMUNITY MARKETPLACE",
     ["Verified sellers, moderated listings and secure",
      "payments — a calmer, safer alternative to chaotic",
      "social-media buy/sell groups."],
     ["Verified sellers", "Stripe payments", "AI assistant", "Role dashboards"], mock_reloop),
    ("pizzahub", "PizzaHub", "FOOD ORDERING & DELIVERY",
     ["Customers order, vendors manage menus, admins",
      "oversee it all — with vendor Premium upgrades via",
      "server-verified Stripe, no webhooks."],
     ["Menu browsing", "Vendor Premium", "Order tracking", "Admin panel"], mock_pizzahub),
    ("booknook", "BookNook", "COMMUNITY LIBRARY",
     ["Readers share books from their own shelves and",
      "borrow or return copies, with live availability",
      "on every single card."],
     ["Live copies", "Borrow & return", "Genre filters", "Dark / light"], mock_booknook),
    ("grocery", "Bazar Dor", "GROCERY MARKET PRICES",
     ["Everyday essential prices across local bazaars —",
      "what rose, what fell, and what each market",
      "charges, at a glance."],
     ["Daily updates", "Price ticker", "Market compare", "Categories"], mock_grocery),
    ("fitlog", "FitLog", "GYM COMPANION",
     ["Browse workouts, lock them into today's plan,",
      "and watch duration and calories recalculate",
      "live as you train."],
     ["Workout library", "Live metrics", "Plan & saved", "Dark UI"], mock_fitlog),
]


def project_card(key, title, eyebrow, pitch, features, mock, theme_name):
    t = THEMES[theme_name]
    c = PCFG[key][theme_name]
    pitch_txt = "".join(
        f'<text x="52" y="{164 + i*27}" font-family="{FONT}" font-size="17.5" fill="{c["sub"]}">{escape(line)}</text>'
        for i, line in enumerate(pitch))
    pills = ""
    x = 52
    py = 262
    for f in features:
        w = 22 + len(f) * 8.68
        if x + w > 618:  # wrap before the mock panel starts at x=652
            x = 52
            py += 44
        el, _w = _pill(x, py, f, c)
        pills += el
        x += w + 10
    body = f'''
<rect width="1200" height="420" fill="{c['bg']}"/>
<rect x="16" y="16" width="1168" height="388" rx="20" fill="none" stroke="{c['line']}" stroke-width="1.5"/>
<g font-family="{FONT}">
<text x="52" y="84" font-size="14" font-weight="800" letter-spacing="3" fill="{c['primary']}">{escape(eyebrow)}</text>
<text x="50" y="132" font-size="42" font-weight="800" fill="{c['ink']}">{escape(title)}</text>
</g>
{pitch_txt}
<g>{pills}</g>
{mock(c)}
'''
    return svg(1200, 420, t, body, f"{title}: {eyebrow.lower()}. " + " ".join(pitch))


def main():
    for name, t in THEMES.items():
        (OUT / f"header-{name}.svg").write_text(header(t), encoding="utf-8")
        (OUT / f"stats-{name}.svg").write_text(stats(t), encoding="utf-8")
        (OUT / f"fields-{name}.svg").write_text(fields(t), encoding="utf-8")
        for key, title, eyebrow, pitch, features, mock in PROJECTS:
            (OUT / f"{key}-{name}.svg").write_text(
                project_card(key, title, eyebrow, pitch, features, mock, name), encoding="utf-8")
        print("wrote", name)
    print("done:", sorted(p.name for p in OUT.glob("*.svg")))


if __name__ == "__main__":
    main()
