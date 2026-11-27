#!/usr/bin/env python3
"""Draws the small line icons for each piece of work and the glowing divider line into assets/."""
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


if __name__ == "__main__":
    (ROOT / "assets" / "icons").mkdir(parents=True, exist_ok=True)
    for name, body in ICONS.items():
        icon(name, body)
    line()
    print("icons:", ", ".join(ICONS), "+ line")
