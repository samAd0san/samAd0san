#!/usr/bin/env python3
"""Draws assets/banner.svg: a sticker wall of the tools I build with, each logo on a tile that floats gently.

Usage: python3 scripts/make-banner.py
Logos are Simple Icons (CC0) saved in scripts/logos; add or remove a file there and run this again.
"""
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOGOS = ROOT / "scripts" / "logos"
W, H = 1280, 320


def logo(path):
    s = path.read_text()
    fill = re.search(r'fill="(#[0-9A-Fa-f]{6})"', s)
    paths = "".join(re.findall(r"<path[^>]*/>", s))
    color = fill.group(1) if fill else "#1f2328"
    # A white brand mark (LiveKit) would vanish on a white sticker, so it gets ink instead.
    if int(color[1:3], 16) + int(color[3:5], 16) + int(color[5:7], 16) > 690:
        color = "#1f2328"
    return color, paths


def main():
    rnd = random.Random(42)
    items = [logo(p) for p in sorted(LOGOS.glob("*.svg"))]
    tiles, n = [], 0
    rows = [(46, 70), (118, 78), (196, 74), (272, 66)]
    for r, (cy, base) in enumerate(rows):
        order = items[:]
        rnd.shuffle(order)  # each row gets its own order, so no row repeats another
        x, k = -30 + (r % 2) * 36, 0
        while x < W + 40:
            size = base + rnd.uniform(-10, 14)
            color, paths = order[k % len(order)]
            n, k = n + 1, k + 1
            cx = x + size / 2
            y = cy + rnd.uniform(-8, 8)
            rot = rnd.uniform(-13, 13)
            pad = size * 0.2
            float_s, delay = rnd.uniform(4.5, 8), rnd.uniform(0, 6)
            tiles.append(
                f'<g transform="translate({cx:.1f} {y:.1f}) rotate({rot:.1f})">'
                f'<g class="f" style="animation-duration:{float_s:.1f}s;animation-delay:-{delay:.1f}s">'
                f'<rect x="{-size / 2:.1f}" y="{-size / 2:.1f}" width="{size:.1f}" height="{size:.1f}" rx="{size * 0.24:.1f}" fill="#fff" filter="url(#sh)"/>'
                f'<svg x="{-size / 2 + pad:.1f}" y="{-size / 2 + pad:.1f}" width="{size - 2 * pad:.1f}" height="{size - 2 * pad:.1f}" viewBox="0 0 24 24" fill="{color}">{paths}</svg>'
                f"</g></g>"
            )
            x += size + rnd.uniform(4, 14)
    rnd.shuffle(tiles)  # mixed stacking order reads as a real sticker wall
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
<title id="t">The tools I build with: Python, TypeScript, React Native, Kotlin, Node.js, NestJS, FastAPI, PostgreSQL, Redis, Kafka, Docker, LiveKit, LangChain, Ollama, Stripe and more</title>
<defs>
<radialGradient id="g1" cx="18%" cy="20%" r="60%"><stop offset="0" stop-color="#2f81f7" stop-opacity=".35"/><stop offset="1" stop-color="#2f81f7" stop-opacity="0"/></radialGradient>
<radialGradient id="g2" cx="85%" cy="85%" r="60%"><stop offset="0" stop-color="#a371f7" stop-opacity=".32"/><stop offset="1" stop-color="#a371f7" stop-opacity="0"/></radialGradient>
<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="3" stdDeviation="3.5" flood-color="#000" flood-opacity=".45"/></filter>
<clipPath id="c"><rect width="{W}" height="{H}" rx="20"/></clipPath>
</defs>
<style>.f{{animation:f 6s ease-in-out infinite alternate}}@keyframes f{{from{{transform:translateY(-3px) rotate(-1.5deg)}}to{{transform:translateY(3px) rotate(1.5deg)}}}}@media (prefers-reduced-motion:reduce){{.f{{animation:none}}}}</style>
<g clip-path="url(#c)">
<rect width="{W}" height="{H}" fill="#0d1117"/>
<rect width="{W}" height="{H}" fill="url(#g1)"/><rect width="{W}" height="{H}" fill="url(#g2)"/>
{''.join(tiles)}
</g>
</svg>"""
    out = ROOT / "assets" / "banner.svg"
    out.parent.mkdir(exist_ok=True)
    out.write_text(svg)
    print(f"{out.relative_to(ROOT)}  {out.stat().st_size // 1024} KB, {n} tiles from {len(items)} logos")


if __name__ == "__main__":
    main()
