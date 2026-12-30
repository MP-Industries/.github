"""
Draws the pictures of the MP Industries profile into profile/art/, each in a light and a dark version: the header, the
working areas of the machines to scale and the footer, in the green and steel grey of mp-industries.pl.

The sizes repeat the pages of the machines on mp-industries.pl. Run:
  pip install fonttools brotli pillow
  python scripts/build-art.py <the public/fonts folder of the site>
"""
import sys
from math import cos, pi, sin
from pathlib import Path

from art import face, frame, photo, sizes, text

FONTS = Path(sys.argv[1])
face("s", FONTS / "saira-expanded-latin.woff2", FONTS / "saira-expanded-latin-ext.woff2")
face("i", FONTS / "inter-pl-var.woff2")

LIGHT = dict(name="light", ground="#116022", ray="#17772A", ink="#FFFFFF", soft="#D8ECDB", cut="#FFFFFF", spark="#FFE08A",
             sheet="#F4F6F5", grid="#D6DCDA", steel="#FFFFFF", edge="#8F9B97", dark="#141918", mute="#4A5451", accent="#116022")
DARK = dict(name="dark", ground="#0B2713", ray="#0F4C1D", ink="#FFFFFF", soft="#B2DAB8", cut="#86CF90", spark="#FFE08A",
            sheet="#0D1110", grid="#1D2321", steel="#1D2321", edge="#5F6B67", dark="#F4F6F5", mute="#B9C2BF", accent="#5CC06A")
CSS = (".torch{opacity:0;stroke-dasharray:3 197;animation:torch 16s linear infinite}"
       "@keyframes torch{0%{stroke-dashoffset:3;opacity:0}2%{opacity:1}38%{opacity:1}40%,100%{stroke-dashoffset:-97;opacity:0}}")


def cut(theme, path, line=3, delay=1):
    """A cutting path; now and then the torch runs along it once."""
    late = f'style="animation-delay:{delay}s"'
    return (f'<path d="{path}" fill="none" stroke="{theme["cut"]}" stroke-width="{line}" stroke-linejoin="round" opacity=".6"/>'
            f'<path class="torch" {late} d="{path}" pathLength="100" fill="none" stroke="{theme["spark"]}" stroke-width="{line * 2.4}" stroke-linecap="round"/>')


def header(theme):
    rays = "".join(f'<path d="M{x} 0L{x - 170} 430" stroke="{theme["ray"]}" stroke-width="2"/>' for x in range(40, 1400, 92))
    box = "M560 28H1172V348L1118 402H560Z"
    out = [f'<rect width="1200" height="430" fill="{theme["ground"]}"/>', rays, photo("table-green.webp", 560, 28, 612, 374, (0.42, 0.5), extra='clip-path="url(#box)"'),
           cut(theme, "M536 62V368L586 418H1100"), f'<circle cx="1106" cy="418" r="6" fill="{theme["cut"]}"/>',
           text(48, 122, "MP", 104, theme["ink"], "s", 900, track=-0.01), text(48, 200, "Industries", 70, theme["ink"], "s", 900, track=-0.01),
           f'<rect x="50" y="228" width="72" height="8" fill="{theme["spark"]}"/>',
           text(50, 282, "CNC plasma cutting tables", 28, theme["ink"], "s", 700), text(50, 322, "Sales and service", 22, theme["soft"], "i", 500),
           text(50, 352, "Maksymilian Przypek", 22, theme["soft"], "i", 500)]
    frame(f"header-{theme['name']}", 1200, 430, "MP Industries, CNC plasma cutting tables of Maksymilian Przypek. A green MP-CNC table with a laptop and a plasma source.", "".join(out),
          f'<clipPath id="box"><path d="{box}"/></clipPath>', CSS)


def gear(cx, cy, r, teeth):
    points = []
    for i in range(teeth):
        for part, reach in ((0.0, 0.8), (0.18, 1), (0.42, 1), (0.6, 0.8)):
            a = 2 * pi * (i + part) / teeth
            points.append(f"{cx + r * reach * cos(a):.1f} {cy + r * reach * sin(a):.1f}")
    return "M" + "L".join(points) + "Z"


def ring(cx, cy, r):
    return f"M{cx - r} {cy}a{r} {r} 0 1 0 {2 * r} 0a{r} {r} 0 1 0 {-2 * r} 0Z"


def areas(theme):
    scale = 1.42
    out = [f'<rect width="1200" height="500" fill="{theme["sheet"]}"/>',
           "".join(f'<path d="M{x} 0V500" stroke="{theme["grid"]}"/>' for x in range(0, 1200, 40)), "".join(f'<path d="M0 {y}H1200" stroke="{theme["grid"]}"/>' for y in range(20, 500, 40)),
           text(48, 66, "Two working areas, drawn to scale", 32, theme["dark"], "s", 800)]
    part = {**theme, "cut": theme["accent"], "spark": "#F08A1D"}
    for x, table, whole, name, start in ((52, (260, 130), (300, 190), "130 × 260", 1), (636, (310, 160), (360, 210), "160 × 310", 9)):
        w, h, W, H = (n * scale for n in (*table, *whole))
        top = 420 - H
        a, b = x + (W - w) / 2, top + (H - h) / 2
        out += [f'<rect x="{x}" y="{top:.0f}" width="{W:.0f}" height="{H:.0f}" fill="none" stroke="{theme["edge"]}" stroke-width="2" stroke-dasharray="8 7"/>',
                f'<rect x="{a:.0f}" y="{b:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{theme["steel"]}" stroke="{theme["dark"]}" stroke-width="3"/>']
        g = h * 0.34
        out += [cut(part, gear(a + g * 1.35, b + h / 2, g, 14), 2.6, start + 4), cut(part, ring(a + g * 1.35, b + h / 2, g * 0.42), 2.6, start), text(a + g * 2.75, b + h / 2 + 2, name, h * 0.165, theme["dark"], "s", 900),
                text(a + g * 2.75, b + h / 2 + 34, "cm of working area", 19, theme["mute"], "i", 600),
                f'<path d="M{x} 446H{x + W:.0f}M{x} 438V454M{x + W:.0f} 438V454" stroke="{theme["edge"]}" stroke-width="2" fill="none"/>',
                text(x + W / 2, 478, f"whole machine {whole[0]} × {whole[1]} cm", 19, theme["mute"], "i", 600, "middle")]
    frame(f"working-areas-{theme['name']}", 1200, 500, "Working areas drawn to scale: 130 by 260 cm on a machine of 300 by 190 cm, and 160 by 310 cm on a machine of 360 by 210 cm.", "".join(out), css=CSS)


def footer(theme):
    rays = "".join(f'<path d="M{x} 0L{x - 48} 120" stroke="{theme["ray"]}" stroke-width="2"/>' for x in range(40, 1300, 92))
    out = [f'<rect width="1200" height="120" fill="{theme["ground"]}"/>', rays, f'<path d="M700 90H1040L1070 60V30H1160" fill="none" stroke="{theme["cut"]}" stroke-width="3" opacity=".6"/>',
           text(48, 60, "MP Industries", 32, theme["ink"], "s", 900), text(48, 92, "mp-industries.pl", 20, theme["soft"], "i", 600)]
    frame(f"footer-{theme['name']}", 1200, 120, "MP Industries, mp-industries.pl", "".join(out))


for colours in (LIGHT, DARK):
    header(colours)
    areas(colours)
    footer(colours)
sizes()
