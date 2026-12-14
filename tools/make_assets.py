"""Generates the SVGs in assets/ (a light and a dark version of each).

Run: python3 tools/make_assets.py
"""
import math
import random
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)
for old in OUT.glob("*.svg"):
    old.unlink()

FONT = '"Helvetica Neue", Helvetica, Arial, sans-serif'
W = 1200

THEMES = {
    "light": {"ink": "#111111", "mute": "#8a8a8a", "faint": "#d9d9d9", "dot": "#111111"},
    "dark": {"ink": "#ededed", "mute": "#8b8b8b", "faint": "#2e2e2e", "dot": "#ffffff"},
}


def svg(name, h, draw):
    for theme, c in THEMES.items():
        body = draw(c)
        (OUT / f"{name}-{theme}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" '
            f'font-family=\'{FONT}\'>{body}</svg>')


def text(x, y, s, size, fill, weight=400, spacing=0, anchor="start", opacity=1):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" letter-spacing="{spacing}" '
            f'text-anchor="{anchor}" fill="{fill}" opacity="{opacity}">{escape(s)}</text>')


# ------------------------------------------------------------------ header
def cloud():
    """A sparse, slightly noisy point cloud of a box, like the output of recon3d."""
    rnd = random.Random(3)
    dims = (0.75, 1.0, 0.42)
    ay, ax = 0.62, -0.32
    pts = []
    for _ in range(1400):
        axis = rnd.randrange(3)
        p = [rnd.uniform(-1, 1) for _ in range(3)]
        p[axis] = rnd.choice((-1, 1))
        p = [p[i] * dims[i] + rnd.gauss(0, 0.012) for i in range(3)]
        x, y, z = p
        x, z = x * math.cos(ay) + z * math.sin(ay), -x * math.sin(ay) + z * math.cos(ay)
        y, z = y * math.cos(ax) - z * math.sin(ax), y * math.sin(ax) + z * math.cos(ax)
        pts.append((x, y, z))
    pts.sort(key=lambda p: -p[2])
    return pts


def header():
    pts = cloud()

    def draw(c):
        out = []
        cx, cy, s = 985, 178, 108
        for x, y, z in pts:
            depth = (1.1 - z) / 2.2  # 0 far, 1 near
            out.append(f'<circle cx="{cx + x * s:.1f}" cy="{cy - y * s:.1f}" r="{0.7 + 0.7 * depth:.2f}" '
                       f'fill="{c["dot"]}" opacity="{0.08 + 0.42 * depth:.2f}"/>')
        arc = " ".join(f"{cx + math.sin(t) * 190:.1f},{cy + 150 - math.cos(t) * 28:.1f}"
                       for t in [i / 40 * 2.2 - 1.1 for i in range(41)])
        out.append(f'<polyline points="{arc}" fill="none" stroke="{c["mute"]}" stroke-width="0.8" '
                   f'stroke-dasharray="1 5" opacity="0.8"/>')
        out.append(text(2, 66, "NICO SÁNCHEZ ÁLVAREZ", 15, c["mute"], 500, 3.5))
        out.append(text(-2, 150, "Computer vision,", 60, c["ink"], 300, -1.6))
        out.append(text(-2, 218, "signals, and lately", 60, c["ink"], 300, -1.6))
        out.append(text(-2, 286, "deep learning.", 60, c["ink"], 300, -1.6))
        out.append(text(2, 340, "Computer Engineering, 3rd year · Universidad de Córdoba", 19, c["mute"], 400, 0.2))
        return "".join(out)

    svg("header", 370, draw)


# ------------------------------------------------------------------ section label
def label(name, title, right=""):
    def draw(c):
        return (text(2, 40, title.upper(), 14, c["mute"], 500, 3.5)
                + (text(W - 2, 40, right.upper(), 14, c["mute"], 400, 3.5, "end") if right else "")
                + f'<line x1="0" y1="58.5" x2="{W}" y2="58.5" stroke="{c["faint"]}"/>')
    svg(f"label-{name}", 60, draw)


# ------------------------------------------------------------------ project rows
def row(name, n, title, line, meta, link=True):
    def draw(c):
        return (text(2, 46, f"{n:02d}", 15, c["mute"], 400, 1)
                + text(70, 48, title + ("  ↗" if link else ""), 30, c["ink"], 400, -0.6)
                + text(70, 84, line, 19, c["mute"], 400, 0.1)
                + text(W - 2, 46, meta.upper(), 13, c["mute"], 400, 2.6, "end")
                + f'<line x1="0" y1="113.5" x2="{W}" y2="113.5" stroke="{c["faint"]}"/>')
    svg(f"row-{name}", 114, draw)


# ------------------------------------------------------------------ evolved boundary, as a fine contour
def boundary():
    # Best formula evolved with genetic programming for black-box model A (Metaheuristics, P3)
    def f(x, y):
        return (-0.061874953007699 * x - 0.00806673328368657 * y ** 2 * (x ** 2 - 1) + 0.061874953007699 * y
                + 0.0309374765038495 * (x - y) * (x ** 2 + x + y ** 2 - y - 2.4499020748082) + 0.0568069935364975)

    n = 220
    lo, hi = -4.2, 4.2
    xs = [lo + (hi - lo) * i / n for i in range(n + 1)]
    segs = []
    for i in range(n):  # marching squares with linear interpolation
        for j in range(n):
            x0, x1, y0, y1 = xs[i], xs[i + 1], xs[j], xs[j + 1]
            corners = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
            v = [f(*p) for p in corners]
            pts = []
            for k in range(4):
                a, b = v[k], v[(k + 1) % 4]
                if (a > 0) != (b > 0):
                    t = a / (a - b)
                    (px, py), (qx, qy) = corners[k], corners[(k + 1) % 4]
                    pts.append((px + t * (qx - px), py + t * (qy - py)))
            if len(pts) >= 2:
                segs.append((pts[0], pts[1]))
            if len(pts) == 4:
                segs.append((pts[2], pts[3]))
    H = 400
    cx, cy, s = W / 2, 180, 40

    def P(p):
        return f"{cx + p[0] * s:.1f},{cy - p[1] * s:.1f}"

    path = "".join(f"M{P(a)}L{P(b)}" for a, b in segs)
    rnd = random.Random(1)
    field = [(rnd.uniform(lo, hi), rnd.uniform(lo, hi)) for _ in range(900)]

    def draw(c):
        out = [f'<line x1="{cx - 4.2 * s}" y1="{cy}" x2="{cx + 4.2 * s}" y2="{cy}" stroke="{c["faint"]}"/>',
               f'<line x1="{cx}" y1="{cy - 4.2 * s}" x2="{cx}" y2="{cy + 4.2 * s}" stroke="{c["faint"]}"/>']
        for x, y in field:
            if f(x, y) > 0:
                out.append(f'<circle cx="{cx + x * s:.1f}" cy="{cy - y * s:.1f}" r="0.9" fill="{c["dot"]}" opacity="0.22"/>')
        out.append(f'<path d="{path}" fill="none" stroke="{c["ink"]}" stroke-width="1.4" stroke-linecap="round"/>')
        out.append(text(W / 2, H - 14, "Fig. 1 — The decision boundary of a black-box classifier, recovered as a formula by genetic programming.",
                        14, c["mute"], 400, 0.2, "middle"))
        return "".join(out)

    svg("fig-boundary", H, draw)


if __name__ == "__main__":
    header()
    label("work", "Selected work", "2025 — 2026")
    label("ml", "Machine learning")
    label("contact", "Contact")
    row("recon3d", 1, "recon3d", "3D point clouds from a phone video. Classical Structure from Motion, checked against ARKit.", "Python · OpenCV")
    row("cratedig", 2, "cratedig", "Detects the tempo and key of audio samples and renames them for Ableton.", "Python · DSP")
    row("loren", 3, "Loren Peluquería", "Website for a hair salon, built for a client and live.", "Client · React")
    row("blackbox", 4, "Reading a black box", "Recovering a classifier’s decision boundary with genetic programming.", "Metaheuristics")
    row("buzzwords", 5, "Buzzwords", "A bilingual dictionary of tech jargon, built with a hexagonal architecture.", "TypeScript · Astro", link=False)
    row("vision", 6, "Computer vision in C++", "Calibration, pose estimation for AR, optical flow, filtering, edges.", "C++ · OpenCV", link=False)
    boundary()
    print("ok")
