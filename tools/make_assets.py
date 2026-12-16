"""Generates the SVGs in assets/ (a light and a dark version of each).

The header is a (2,3) torus knot rendered as ASCII, one frame per step of a
120 degree turn (the knot is 3-fold symmetric, so that loops seamlessly).

Run: python3 tools/make_assets.py
"""
import math
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)
for old in OUT.glob("*.svg"):
    old.unlink()

FONT = '"Helvetica Neue", Helvetica, Arial, sans-serif'
MONO = 'ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace'
W = 1200

THEMES = {
    "light": {"ink": "#111111", "mute": "#8a8a8a", "faint": "#d9d9d9", "glow": False},
    "dark": {"ink": "#ededed", "mute": "#8b8b8b", "faint": "#2e2e2e", "glow": True},
}


def svg(name, h, draw):
    for theme, c in THEMES.items():
        (OUT / f"{name}-{theme}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" '
            f'font-family=\'{FONT}\'>{draw(c)}</svg>')


def text(x, y, s, size, fill, weight=400, spacing=0, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" letter-spacing="{spacing}" '
            f'text-anchor="{anchor}" fill="{fill}">{escape(s)}</text>')


# ------------------------------------------------------------------ ascii knot
COLS, ROWS = 78, 36
RAMP = " .,-~:;=!*#$@"


def knot(t):
    r = 2 + math.cos(3 * t)
    return r * math.cos(2 * t), r * math.sin(2 * t), -math.sin(3 * t)


def tube():
    """Points and normals on a thin tube around the knot."""
    pts = []
    n_len, n_ring, radius = 1500, 34, 0.42
    for i in range(n_len):
        t = 2 * math.pi * i / n_len
        p, q = knot(t), knot(t + 1e-3)
        T = [q[k] - p[k] for k in range(3)]
        n = math.hypot(*T); T = [x / n for x in T]
        B = [T[1], -T[0], 0.0]  # T x up, up = z
        n = math.hypot(*B); B = [x / n for x in B]
        N = [B[1] * T[2] - B[2] * T[1], B[2] * T[0] - B[0] * T[2], B[0] * T[1] - B[1] * T[0]]
        for j in range(n_ring):
            u = 2 * math.pi * j / n_ring
            nv = [math.cos(u) * N[k] + math.sin(u) * B[k] for k in range(3)]
            pts.append(([p[k] + radius * nv[k] for k in range(3)], nv))
    return pts


def render(pts, spin, tilt):
    zbuf = [[0.0] * COLS for _ in range(ROWS)]
    out = [[" "] * COLS for _ in range(ROWS)]
    cs, ss, ct, st = math.cos(spin), math.sin(spin), math.cos(tilt), math.sin(tilt)
    lx, ly, lz = -0.35, 0.55, -0.76

    def rot(v):
        x, y, z = v
        x, y = x * cs - y * ss, x * ss + y * cs
        y, z = y * ct - z * st, y * st + z * ct
        return x, y, z

    for p, nv in pts:
        x, y, z = rot(p)
        ooz = 1 / (z + 8.5)
        sx, sy = int(COLS / 2 + 74 * x * ooz), int(ROWS / 2 - 42 * y * ooz)
        if 0 <= sx < COLS and 0 <= sy < ROWS and ooz > zbuf[sy][sx]:
            zbuf[sy][sx] = ooz
            a, b, c = rot(nv)
            lum = max(0.0, a * lx + b * ly + c * lz)
            out[sy][sx] = RAMP[1 + int(lum ** 0.8 * (len(RAMP) - 2) + 0.5)]
    return ["".join(r) for r in out]


def frames(n=36):
    pts = tube()
    return [render(pts, 2 * math.pi / 3 * k / n, 0.62) for k in range(n)]


def header():
    fr = frames()
    n, dur = len(fr), 3.6
    size, lh = 10, 10.5
    ax, ay = W - COLS * size * 0.6 - 10, 12
    style = ("<style>"
             f".k{{opacity:0;animation:k {dur}s steps(1,end) infinite}}"
             f"@keyframes k{{0%{{opacity:1}}{100 / n:.4f}%{{opacity:0}}100%{{opacity:0}}}}"
             "@media (prefers-reduced-motion:reduce){.k{animation:none}.k0{opacity:1}}"
             "</style>")

    def draw(c):
        out = [style]
        if c["glow"]:
            out.append('<filter id="g" x="-10%" y="-10%" width="120%" height="120%">'
                       '<feGaussianBlur stdDeviation="1.6" result="b"/>'
                       '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
        out.append(text(-3, 220, "I do things.", 84, c["ink"], 300, -2.6))
        out.append(f'<g font-family=\'{MONO}\' font-size="{size}" fill="{c["ink"]}"'
                   + (' filter="url(#g)"' if c["glow"] else "") + ">")
        for k, lines in enumerate(fr):
            out.append(f'<text class="k k{k}" style="animation-delay:{-dur + (k + 0.5) * dur / n:.3f}s" '
                       f'xml:space="preserve">')
            for i, line in enumerate(lines):
                if line.strip():
                    out.append(f'<tspan x="{ax:.1f}" y="{ay + (i + 1) * lh:.1f}">{escape(line.rstrip())}</tspan>')
            out.append("</text>")
        out.append("</g>")
        return "".join(out)

    svg("header", ay * 2 + ROWS * lh, draw)


# ------------------------------------------------------------------ section label
def label(name, title):
    def draw(c):
        return (text(2, 40, title.upper(), 14, c["mute"], 500, 3.5)
                + f'<line x1="0" y1="58.5" x2="{W}" y2="58.5" stroke="{c["faint"]}"/>')
    svg(f"label-{name}", 60, draw)


if __name__ == "__main__":
    header()
    label("contact", "Contact")
    print("ok")
