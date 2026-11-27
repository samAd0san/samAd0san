#!/usr/bin/env python3
"""Draws the small line icons for each piece of work and the glowing divider line into assets/."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLUE = "#2f81f7"  # a mid-tone blue that reads on GitHub's light and dark backgrounds

ICONS = {
    "voice": '<path d="M7.2 3.5c.7-.6 1.8-.5 2.3.2l1.3 1.8c.5.7.4 1.6-.2 2.2l-.8.8c.7 1.4 1.8 2.5 3.2 3.2l.8-.8c.6-.6 1.5-.7 2.2-.2l1.8 1.3c.7.5.8 1.6.2 2.3l-.9.9c-1 1.1-2.6 1.5-4 .8C9.4 14.6 6.5 11.7 5.1 8.6c-.6-1.4-.3-3 .8-4z"/><path d="M15 3.5a5.5 5.5 0 0 1 5.5 5.5M15 6.5A2.5 2.5 0 0 1 17.5 9"/>',
    "payments": '<rect x="2.5" y="5.5" width="19" height="13" rx="2.5"/><path d="M2.5 9.5h19M6 15h4"/>',
    "ttp": '<rect x="4" y="3" width="10" height="18" rx="2.5"/><path d="M8 18h2M17 8.5a5 5 0 0 1 0 7M19.5 6a8.5 8.5 0 0 1 0 12"/>',
    "mobile": '<rect x="3" y="4" width="12" height="16" rx="2"/><rect x="15" y="8" width="6" height="12" rx="1.5"/><path d="M6 8h6M6 11h6M6 14h3"/>',
    "clover": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/><path d="M10 6.5h4.5a3 3 0 0 1 3 3V14M14 17.5H9.5a3 3 0 0 1-3-3V10"/>',
    "observability": '<path d="M3 20h18M5 16l4-5 3.5 3L18 7"/><circle cx="18" cy="7" r="1.6"/>',
    "devops": '<path d="M12 3l8.5 4.5L12 12 3.5 7.5z"/><path d="M3.5 12L12 16.5 20.5 12M3.5 16.5L12 21l8.5-4.5"/>',
    "youtchat": '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3h11A2.5 2.5 0 0 1 20 5.5v8a2.5 2.5 0 0 1-2.5 2.5H10l-4.5 4v-4h0A1.5 1.5 0 0 1 4 14.5z"/><path d="M10.5 7.2v5.6l4.4-2.8z"/>',
    "web": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.6 2.6 15.4 0 18M12 3c-2.6 2.6-2.6 15.4 0 18"/>',
}


def icon(name, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="{BLUE}" '
           f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{body}</svg>')
    (ROOT / "assets" / "icons" / f"{name}.svg").write_text(svg)


def line():
    # The glowing line at the top and bottom of the README; its colours drift slowly from left to right.
    svg = """<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="14" viewBox="0 0 1280 14" role="img" aria-label="divider">
<defs><linearGradient id="g" x1="0" x2="1280" y1="0" y2="0" gradientUnits="userSpaceOnUse" spreadMethod="reflect">
<stop offset="0" stop-color="#2f81f7"/><stop offset=".35" stop-color="#a371f7"/><stop offset=".7" stop-color="#3fb950"/><stop offset="1" stop-color="#2f81f7"/>
<animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="1280 0" dur="6s" repeatCount="indefinite"/></linearGradient>
<filter id="b" x="-5%" y="-200%" width="110%" height="500%"><feGaussianBlur stdDeviation="2.5"/></filter></defs>
<rect x="4" y="5" width="1272" height="4" rx="2" fill="url(#g)" filter="url(#b)" opacity=".9"/>
<rect x="4" y="6" width="1272" height="2" rx="1" fill="url(#g)"/></svg>"""
    (ROOT / "assets" / "line.svg").write_text(svg)


# Tools skillicons.dev has no icon for, drawn as matching rounded tiles: one strip per toolbox row.
STRIPS = {
    "web": ["expo", "tanstack", "shadcnui", "radixui", "framer", "reacthookform", "reactrouter", "lucide", "cytoscapedotjs"],
    "backend": ["neo4j", "socketdotio", "knexdotjs", "mongoose", "zod", "axios", "swagger", "passport", "jsonwebtokens", "pino", "camunda", "google"],
    "devops": ["nx", "render", "forgejo", "vault", "letsencrypt"],
    "observability": ["kibana", "logstash"],
    "tools": ["testinglibrary", "eslint"],
}


def strip_logo(slug):
    for d in ("logos", "logos-extra"):
        f = ROOT / "scripts" / d / f"{slug}.svg"
        if f.exists():
            s = f.read_text()
            color = re.search(r'fill="(#[0-9A-Fa-f]{6})"', s).group(1)
            title = re.search(r"<title>(.*?)</title>", s).group(1)
            return color, "".join(re.findall(r"<path[^>]*/>", s)), title
    raise SystemExit(f"missing logo: {slug}")


def tools_strips():
    for name, slugs in STRIPS.items():
        for theme, tile in (("dark", "#242938"), ("light", "#F4F2ED")):
            tiles, titles = [], []
            for i, slug in enumerate(slugs):
                color, paths, title = strip_logo(slug)
                titles.append(title)
                lum = sum(int(color[k:k + 2], 16) for k in (1, 3, 5))
                if theme == "dark" and lum < 300:  # dark brand colours vanish on the dark tile
                    color = "#ffffff"
                if theme == "light" and lum > 690:
                    color = "#1f2328"
                x = i * 300
                tiles.append(f'<rect x="{x}" width="256" height="256" rx="60" fill="{tile}"/>'
                             f'<svg x="{x + 52}" y="52" width="152" height="152" viewBox="0 0 24 24" fill="{color}">{paths}</svg>')
            w = len(slugs) * 300 - 44
            svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w * 48 / 256:.0f}" height="48" viewBox="0 0 {w} 256" role="img" '
                   f'aria-label="{", ".join(titles)}">{"".join(tiles)}</svg>')
            (ROOT / "assets" / f"tools-{name}-{theme}.svg").write_text(svg)


# Payments gets its own labelled row: the providers I integrate with, then every way a guest can pay.
# NMI, CSG Forte and the payment methods have no public logos, so they get plain wordmarks and simple glyphs.
PAY_GLYPHS = {
    "ttp": ("#2f81f7", '<rect x="5" y="3" width="9" height="16" rx="2"/><path d="M8.5 16.5h2M17 8a4.5 4.5 0 0 1 0 6M19.5 6a8 8 0 0 1 0 10"/>'),
    "card": ("#a371f7", '<rect x="2.5" y="5" width="19" height="14" rx="2.5"/><path d="M2.5 9.5h19"/><rect x="5.5" y="12.5" width="4" height="3" rx=".8"/>'),
    "ach": ("#3fb950", '<path d="M3 9.5 12 4l9 5.5M4.5 10v7M9 10v7M15 10v7M19.5 10v7M3 20h18"/>'),
    "text2pay": ("#f0883e", '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3h11A2.5 2.5 0 0 1 20 5.5v8a2.5 2.5 0 0 1-2.5 2.5H10l-4.5 4v-4A1.5 1.5 0 0 1 4 14.5z"/><path d="M14 7.2c-.5-.6-1.2-.9-2-.9-1.1 0-2 .6-2 1.5 0 2.1 4.1 1.1 4.1 3.2 0 .9-.9 1.5-2.1 1.5-.9 0-1.7-.4-2.1-1M12 5.5v1M12 12.5v1"/>'),
    "llm": ("#3fb950", '<path d="M12 3.5l1.9 4.6 4.6 1.9-4.6 1.9L12 16.5l-1.9-4.6L5.5 10l4.6-1.9z"/><path d="M18.5 15.5l.8 1.9 1.9.8-1.9.8-.8 1.9-.8-1.9-1.9-.8 1.9-.8z"/>'),
    "stt": ("#2f81f7", '<path d="M3.5 12v0M6.5 9.5v5M9.5 6.5v11M12.5 9v6M15.5 5.5v13M18.5 9.5v5M21 11.5v1"/>'),
    "tts": ("#f0883e", '<path d="M4 9.5h3.5L12.5 5v14l-5-4.5H4z"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11"/>'),
    "qr": (None, '<rect x="3.5" y="3.5" width="6" height="6" rx="1"/><rect x="14.5" y="3.5" width="6" height="6" rx="1"/><rect x="3.5" y="14.5" width="6" height="6" rx="1"/><path d="M14.5 14.5h2.5v2.5M20.5 14.5v.01M14.5 20.5h.01M17.5 20.5h3v-3"/>'),
}
PAYMENTS = [("logo", "stripe", "Stripe"), ("word", "NMI", "NMI"), ("word", "CSG|Forte", "CSG Forte"),
            ("glyph", "ttp", "Tap to Pay"), ("glyph", "card", "Card"), ("logo", "applepay", "Apple Pay"), ("logo", "googlepay", "Google Pay"),
            ("glyph", "ach", "ACH"), ("glyph", "text2pay", "Text to Pay"), ("glyph", "qr", "QR")]
# The voice stack as it runs today: LiveKit carries the call, AssemblyAI listens, gpt-realtime thinks, Cartesia speaks.
AI = [("logo", "livekit", "LiveKit"), ("glyph", "stt", "AssemblyAI"), ("glyph", "llm", "gpt-realtime"), ("glyph", "tts", "Cartesia"),
      ("logo", "elevenlabs", "ElevenLabs"), ("logo", "langchain", "LangChain"), ("logo", "ollama", "Ollama"),
      ("logo", "huggingface", "Hugging Face"), ("logo", "googlegemini", "Gemini"), ("logo", "webrtc", "WebRTC")]
LABELED = {"payments": PAYMENTS, "ai": AI}


def labeled_strips():
    # Rows that carry a name under each tile, because their glyphs and wordmarks need one.
    for strip, items in LABELED.items():
        for theme, tile, ink, label in (("dark", "#242938", "#ffffff", "#c9d1d9"), ("light", "#F4F2ED", "#1f2328", "#57606a")):
          parts = []
          for i, (kind, key, name) in enumerate(items):
              x = i * 300
              parts.append(f'<rect x="{x}" width="256" height="256" rx="60" fill="{tile}"/>')
              if kind == "logo":
                  color, paths, _ = strip_logo(key)
                  lum = sum(int(color[k:k + 2], 16) for k in (1, 3, 5))
                  color = ink if (theme == "dark" and lum < 300) or (theme == "light" and lum > 690) else color
                  parts.append(f'<svg x="{x + 52}" y="52" width="152" height="152" viewBox="0 0 24 24" fill="{color}">{paths}</svg>')
              elif kind == "word":
                  lines = key.split("|")
                  if len(lines) == 1:
                      parts.append(f'<text x="{x + 128}" y="150" text-anchor="middle" font-size="84" font-weight="800" fill="{ink}">{lines[0]}</text>')
                  else:
                      parts.append(f'<text x="{x + 128}" y="112" text-anchor="middle" font-size="52" font-weight="700" fill="{label}">{lines[0]}</text>'
                                   f'<text x="{x + 128}" y="178" text-anchor="middle" font-size="68" font-weight="800" fill="{ink}">{lines[1]}</text>')
              else:
                  color, body = PAY_GLYPHS[key]
                  parts.append(f'<svg x="{x + 48}" y="48" width="160" height="160" viewBox="0 0 24 24" fill="none" stroke="{color or ink}" '
                               f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{body}</svg>')
              parts.append(f'<text x="{x + 128}" y="324" text-anchor="middle" font-size="44" font-weight="600" fill="{label}">{name}</text>')
          w = len(items) * 300 - 44
          svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w * 56 / 256:.0f}" height="{340 * 56 / 256:.0f}" viewBox="0 0 {w} 340" role="img" '
                 f'aria-label="{", ".join(n for _, _, n in items)}"><style>text{{font-family:-apple-system,BlinkMacSystemFont,\'Segoe UI\',Helvetica,Arial,sans-serif}}</style>'
                 f'{"".join(parts)}</svg>')
          (ROOT / "assets" / f"tools-{strip}-{theme}.svg").write_text(svg)


if __name__ == "__main__":
    (ROOT / "assets" / "icons").mkdir(parents=True, exist_ok=True)
    for name, body in ICONS.items():
        icon(name, body)
    line()
    tools_strips()
    labeled_strips()
    print("icons:", ", ".join(ICONS), "+ line")
