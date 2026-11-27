#!/usr/bin/env python3
"""Draws assets/banner.svg: my name spelled in letter stickers on a wall of the tools I build with, role on a strip of tape.

Usage: python3 scripts/make-banner.py
Logos are Simple Icons (CC0) in scripts/logos; Inter and JetBrains Mono (SIL OFL) in scripts/fonts are embedded.
"""
import base64
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOGOS = ROOT / "scripts" / "logos"
FONTS = ROOT / "scripts" / "fonts"
W, H = 1280, 320
NAME = "SOHAIB SAMAD"
ROLE = "SOFTWARE ENGINEER · AI AGENTS · PAYMENTS · ANDROID"


def logo(path):
    s = path.read_text()
    fill = re.search(r'fill="(#[0-9A-Fa-f]{6})"', s)
    color = fill.group(1) if fill else "#1f2328"
    # A white brand mark (LiveKit) would vanish on a white sticker, so it gets ink instead.
    if int(color[1:3], 16) + int(color[3:5], 16) + int(color[5:7], 16) > 690:
        color = "#1f2328"
    return color, "".join(re.findall(r"<path[^>]*/>", s))


def face(family, weight, file):
    data = base64.b64encode((FONTS / file).read_bytes()).decode()
    return f"@font-face{{font-family:'{family}';font-weight:{weight};src:url(data:font/woff2;base64,{data}) format('woff2');}}"


def sticker(cx, cy, size, rot, inner, rnd, extra="", fill="#fff"):
    float_s, delay = rnd.uniform(4.5, 8), rnd.uniform(0, 6)
    return (f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({rot:.1f})"><g{extra}>'
            f'<g class="f" style="animation-duration:{float_s:.1f}s;animation-delay:-{delay:.1f}s">'
            f'<rect x="{-size / 2:.1f}" y="{-size / 2:.1f}" width="{size:.1f}" height="{size:.1f}" rx="{size * 0.24:.1f}" fill="{fill}" filter="url(#sh)"/>'
            f"{inner}</g></g></g>")


def main():
    rnd = random.Random(42)
    logos = [logo(p) for p in sorted(LOGOS.glob("*.svg"))]
    rnd.shuffle(logos)
    tiles = []

    def place(cx, cy, size):
        color, paths = logos[len(tiles) % len(logos)]
        pad = size * 0.2
        inner = f'<svg x="{-size / 2 + pad:.1f}" y="{-size / 2 + pad:.1f}" width="{size - 2 * pad:.1f}" height="{size - 2 * pad:.1f}" viewBox="0 0 24 24" fill="{color}">{paths}</svg>'
        tiles.append(sticker(cx, cy, size, rnd.uniform(-13, 13), inner, rnd))

    # Logos frame the name: a full row above and below, and small stacks at both ends of the middle band.
    for cy, base in ((44, 66), (282, 66)):
        x = -24 + rnd.uniform(0, 20)
        while x < W + 30:
            size = base + rnd.uniform(-8, 12)
            place(x + size / 2, cy + rnd.uniform(-7, 7), size)
            x += size + rnd.uniform(6, 16)
    for cx in (34, 104, 1176, 1246):
        for cy in (126, 200):
            place(cx + rnd.uniform(-6, 6), cy + rnd.uniform(-6, 6), 58 + rnd.uniform(-6, 8))

    # The name, one blue letter sticker each (blue so it reads apart from the white tool stickers), dropping in left to right.
    size, step, gap = 80, 86, 30
    width = sum(gap if ch == " " else step for ch in NAME) - (step - size)
    x, letters, i = (W - width) / 2, [], 0
    for ch in NAME:
        if ch == " ":
            x += gap
            continue
        inner = f'<text class="lt" x="0" y="21" text-anchor="middle">{ch}</text>'
        letters.append(sticker(x + size / 2, 132 + rnd.uniform(-6, 6), size, rnd.uniform(-9, 9), inner, rnd,
                               f' class="drop" style="animation-delay:{0.15 + i * 0.07:.2f}s"', fill="url(#name)"))
        x += step
        i += 1

    tape = ('<g transform="translate(640 222) rotate(-2.2)"><g class="slap">'
            '<path d="M-318 -21 l6 6 -6 6 6 6 -6 6 6 6 -6 6 H318 l-6 -6 6 -6 -6 -6 6 -6 -6 -6 6 -6 Z" fill="#f2cc60" fill-opacity=".93" filter="url(#sh)"/>'
            f'<text class="tp" x="0" y="6" text-anchor="middle">{ROLE}</text></g></g>')

    css = (face("Inter", 800, "inter-latin-800-normal.woff2") + face("JB", 700, "jetbrains-mono-latin-700-normal.woff2") + """
.lt{font:800 60px 'Inter',sans-serif;fill:#fff}
.tp{font:700 16px 'JB',monospace;letter-spacing:2px;fill:#1f2328}
.f{animation:f 6s ease-in-out infinite alternate}
@keyframes f{from{transform:translateY(-3px) rotate(-1.5deg)}to{transform:translateY(3px) rotate(1.5deg)}}
.drop{opacity:0;animation:drop .7s cubic-bezier(.3,1.6,.5,1) forwards}
@keyframes drop{from{opacity:0;transform:translateY(-70px) rotate(-25deg) scale(.6)}to{opacity:1;transform:none}}
.slap{opacity:0;transform-box:fill-box;transform-origin:center;animation:slap .45s cubic-bezier(.3,1.5,.5,1) 1.2s forwards}
@keyframes slap{from{opacity:0;transform:scale(1.3)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.f,.drop,.slap{animation:none;opacity:1}}
""")
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
<title id="t">Sohaib Samad, spelled in stickers. Software Engineer: AI agents, payments, Android. Around the name, the tools I build with.</title>
<defs>
<radialGradient id="g1" cx="18%" cy="20%" r="60%"><stop offset="0" stop-color="#2f81f7" stop-opacity=".35"/><stop offset="1" stop-color="#2f81f7" stop-opacity="0"/></radialGradient>
<radialGradient id="g2" cx="85%" cy="85%" r="60%"><stop offset="0" stop-color="#a371f7" stop-opacity=".32"/><stop offset="1" stop-color="#a371f7" stop-opacity="0"/></radialGradient>
<linearGradient id="name" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4493f8"/><stop offset="1" stop-color="#1f6feb"/></linearGradient>
<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="3" stdDeviation="3.5" flood-color="#000" flood-opacity=".45"/></filter>
<clipPath id="c"><rect width="{W}" height="{H}" rx="20"/></clipPath>
</defs>
<style>{css}</style>
<g clip-path="url(#c)">
<rect width="{W}" height="{H}" fill="#0d1117"/>
<rect width="{W}" height="{H}" fill="url(#g1)"/><rect width="{W}" height="{H}" fill="url(#g2)"/>
{''.join(tiles)}
{''.join(letters)}
{tape}
</g>
</svg>"""
    out = ROOT / "assets" / "banner.svg"
    out.write_text(svg)
    print(f"{out.relative_to(ROOT)}  {out.stat().st_size // 1024} KB, {len(tiles)} logo stickers + {len(letters)} letters")


if __name__ == "__main__":
    main()
