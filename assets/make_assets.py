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


def project(t, title, tagline, desc, stack, art, col):
    desc_lines = "".join(
        f'<text x="56" y="{150 + i*27}" font-family="{FONT}" font-size="17.5" fill="{t["sub"]}">{escape(line)}</text>'
        for i, line in enumerate(desc))
    chips = ""
    x = 56
    for s in stack:
        wch = 16 + len(s) * 9
        chips += (f'<rect x="{x}" y="292" width="{wch}" height="32" rx="16" fill="{t["chip"]}"/>'
                  f'<text x="{x+wch//2}" y="313" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="700" fill="{col}">{escape(s)}</text>')
        x += wch + 10
    body = f'''
<rect x="0" y="0" width="1200" height="360" fill="{t['bg2']}" opacity="0.55"/>
<rect x="24" y="24" width="1152" height="312" rx="18" fill="{t['card']}" stroke="{t['line']}"/>
<text x="56" y="84" font-family="{FONT}" font-size="34" font-weight="800" fill="{t['ink']}">{escape(title)}</text>
<text x="56" y="116" font-family="{FONT}" font-size="18" font-weight="700" fill="{col}">{escape(tagline)}</text>
{desc_lines}
<text x="56" y="272" font-family="{FONT}" font-size="14" font-weight="700" letter-spacing="2" fill="{t['sub']}">BUILT WITH</text>
{chips}
<g>{art(t, col)}</g>
'''
    return svg(1200, 360, t, body, f"{title}: {tagline}")


def art_reloop(t, col):
    # circular arrow loop + listing cards
    return f'''
<g fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round">
<path d="M 965 105 A 62 62 0 0 1 1042 150"><animateTransform attributeName="transform" type="rotate" values="0 985 145;360 985 145" dur="7s" repeatCount="indefinite"/></path>
<path d="M 1005 185 A 62 62 0 0 1 928 140"><animateTransform attributeName="transform" type="rotate" values="0 985 145;360 985 145" dur="7s" repeatCount="indefinite"/></path>
</g>
<polygon points="1046,132 1058,158 1028,156" fill="{col}"/>
<polygon points="924,158 912,132 942,134" fill="{col}"/>
<text x="985" y="137" text-anchor="middle" font-family="{FONT}" font-size="26" font-weight="800" fill="{t['ink']}">ReLoop</text>
<text x="985" y="163" text-anchor="middle" font-family="{FONT}" font-size="13" fill="{t['sub']}">reuse · resell</text>
<g font-family="{FONT}"><rect x="858" y="238" width="118" height="62" rx="10" fill="{t['bg']}" stroke="{t['line']}"/><text x="917" y="264" text-anchor="middle" font-size="13" font-weight="700" fill="{t['accent']}">VERIFIED</text><text x="917" y="285" text-anchor="middle" font-size="12" fill="{t['sub']}">sellers</text></g>
<g font-family="{FONT}"><rect x="992" y="238" width="118" height="62" rx="10" fill="{t['bg']}" stroke="{t['line']}"/><text x="1051" y="264" text-anchor="middle" font-size="13" font-weight="700" fill="{t['accent2']}">STRIPE</text><text x="1051" y="285" text-anchor="middle" font-size="12" fill="{t['sub']}">secure pay</text></g>
'''


def art_pizza(t, col):
    return f'''
<g><animateTransform attributeName="transform" type="rotate" values="-4 985 150;4 985 150;-4 985 150" dur="4s" repeatCount="indefinite"/>
<path d="M 900 92 L 1070 92 L 985 235 Z" fill="#F59E0B" stroke="#D97706" stroke-width="3"/>
<path d="M 900 92 L 1070 92 L 1058 114 L 912 114 Z" fill="#FBBF24"/>
<circle cx="960" cy="140" r="15" fill="#DC2626"/><circle cx="1012" cy="128" r="13" fill="#DC2626"/><circle cx="988" cy="178" r="12" fill="#16A34A"/>
</g>
<g font-family="{FONT}"><rect x="852" y="252" width="126" height="48" rx="24" fill="{t['chip']}"/><text x="915" y="282" text-anchor="middle" font-size="14" font-weight="700" fill="{col}">ORDER</text></g>
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -7;0 0" dur="2s" repeatCount="indefinite"/><g font-family="{FONT}"><rect x="992" y="252" width="126" height="48" rx="24" fill="{t['chip']}"/><text x="1055" y="282" text-anchor="middle" font-size="14" font-weight="700" fill="{col}">DELIVERED</text></g></g>
'''


def art_book(t, col):
    return f'''
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="3.2s" repeatCount="indefinite"/>
<path d="M 985 96 C 940 66, 900 66, 858 82 L 858 220 C 900 204, 940 204, 985 234 Z" fill="{t['bg']}" stroke="{col}" stroke-width="4"/>
<path d="M 985 96 C 1030 66, 1070 66, 1112 82 L 1112 220 C 1070 204, 1030 204, 985 234 Z" fill="{t['bg']}" stroke="{col}" stroke-width="4"/>
<line x1="985" y1="96" x2="985" y2="234" stroke="{col}" stroke-width="3"/>
<g stroke="{t['sub']}" stroke-width="3" opacity="0.7"><line x1="878" y1="116" x2="958" y2="104"/><line x1="878" y1="140" x2="958" y2="128"/><line x1="878" y1="164" x2="958" y2="152"/></g>
<g stroke="{t['sub']}" stroke-width="3" opacity="0.7"><line x1="1012" y1="104" x2="1092" y2="116"/><line x1="1012" y1="128" x2="1092" y2="140"/><line x1="1012" y1="152" x2="1092" y2="164"/></g>
</g>
<text x="985" y="282" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="700" fill="{col}">BORROW · READ · RETURN</text>
'''


def art_grocery(t, col):
    pts = "858,230 898,205 938,218 978,178 1018,188 1058,150 1098,160"
    return f'''
<rect x="838" y="78" width="302" height="180" rx="14" fill="{t['bg']}" stroke="{t['line']}"/>
<g stroke="{t['line']}"><line x1="858" y1="120" x2="1120" y2="120"/><line x1="858" y1="165" x2="1120" y2="165"/><line x1="858" y1="210" x2="1120" y2="210"/></g>
<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="4" stroke-linejoin="round"/>
<g fill="{t['accent3']}"><circle cx="1058" cy="150" r="7"><animate attributeName="r" values="7;10;7" dur="1.8s" repeatCount="indefinite"/></circle><circle cx="1098" cy="160" r="7"/></g>
<g font-family="{FONT}"><rect x="886" y="92" width="206" height="34" rx="17" fill="{t['chip']}"/><text x="989" y="114" text-anchor="middle" font-size="14" font-weight="700" fill="{col}">LIVE · TODAY'S PRICES</text></g>
<text x="855" y="282" font-family="{FONT}" font-size="14" font-weight="700" fill="{t['accent']}">▼ rice</text>
<text x="945" y="282" font-family="{FONT}" font-size="14" font-weight="700" fill="{t['accent2']}">▲ oil</text>
<text x="1025" y="282" font-family="{FONT}" font-size="14" font-weight="700" fill="{col}">● bazaar-wise</text>
'''


def art_fit(t, col):
    pts = "848,170 908,170 938,110 968,225 998,170 1122,170"
    return f'''
<rect x="828" y="78" width="312" height="180" rx="14" fill="{t['bg']}" stroke="{t['line']}"/>
<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">
<animate attributeName="opacity" values="1;0.55;1" dur="1.6s" repeatCount="indefinite"/></polyline>
<g font-family="{FONT}"><rect x="852" y="96" width="150" height="32" rx="16" fill="{t['chip']}"/><text x="927" y="117" text-anchor="middle" font-size="13" font-weight="700" fill="{col}">12 EXERCISES</text></g>
<g font-family="{FONT}" font-size="14" font-weight="700"><text x="852" y="282" fill="{t['accent']}">PLAN</text><text x="930" y="282" fill="{t['accent2']}">TRACK</text><text x="1022" y="282" fill="{col}">DONE ✓</text></g>
'''


PROJECTS = [
    ("reloop", "ReLoop", "Reuse · Resell · Repeat — a trusted pre-owned marketplace",
     ["Verified sellers, moderated listings and secure payments —",
      "a calmer, safer alternative to chaotic social-media buy/sell groups."], art_reloop),
    ("pizzahub", "PizzaHub", "Pizza ordering & delivery, end to end",
     ["Customers order, vendors manage menus, admins oversee it all —",
      "with vendor Premium upgrades via server-verified Stripe."], art_pizza),
    ("booknook", "BookNook", "A community library in the browser",
     ["Readers share books from their own shelves and borrow or",
      "return copies, with live availability on every card."], art_book),
    ("grocery", "Bazar Dor — Grocery Market Prices", "Everyday market prices, at a glance",
     ["Daily prices for essentials across local bazaars — compare",
      "min / max / average and track what rose or fell today."], art_grocery),
    ("fitlog", "FitLog", "Your gym companion",
     ["Browse workouts, build today's plan, and track duration,",
      "calories and progress — dark, focused, instant."], art_fit),
]

STACKS = {
    "reloop": ["Next.js 16", "Express", "MongoDB", "Better Auth", "Stripe", "Gemini"],
    "pizzahub": ["Next.js 16", "TypeScript", "Better Auth", "Stripe", "Framer Motion"],
    "booknook": ["Next.js 16", "TypeScript", "Better Auth", "Tailwind", "DaisyUI"],
    "grocery": ["Next.js", "TypeScript", "MongoDB", "Better Auth", "DaisyUI"],
    "fitlog": ["Next.js", "TypeScript", "Tailwind CSS", "React Context"],
}


def main():
    for name, t in THEMES.items():
        (OUT / f"header-{name}.svg").write_text(header(t), encoding="utf-8")
        (OUT / f"stats-{name}.svg").write_text(stats(t), encoding="utf-8")
        (OUT / f"fields-{name}.svg").write_text(fields(t), encoding="utf-8")
        for key, title, tag, desc, art in PROJECTS:
            (OUT / f"{key}-{name}.svg").write_text(
                project(t, title, tag, desc, STACKS[key], art, t['accent']), encoding="utf-8")
        print("wrote", name)
    print("done:", sorted(p.name for p in OUT.glob("*.svg")))


if __name__ == "__main__":
    main()
