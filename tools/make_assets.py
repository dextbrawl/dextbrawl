"""Generates assets/header.svg: "I do things." next to a spinning ASCII galaxy.

The galaxy is two-armed and its noise is made point-symmetric, so half a turn
brings it back to the first frame and the loop is seamless.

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
MONO = 'ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace'
W, H = 1200, 360
BG = "#07060d"

# ------------------------------------------------------------------ galaxy
COLS, ROWS = 176, 56
FS, LH = 7, 6.2            # font size and line height; a char is ~0.6*FS wide
CW = FS * 0.6
GX = W - COLS * CW - 16    # left edge of the grid
GY = (H - ROWS * LH) / 2
RAMP = " .'`,:;-~=+*o%#@"
TILT = 0.5                # how flat the disc looks
FRAMES, DUR = 30, 9.0

# colour by (radius band, brightness band): hot core -> cyan arms -> violet/magenta rim
PALETTE = [
    ["#5a3a1a", "#b8743a", "#ffb35c", "#ffe3b0", "#fff7ea"],   # core
    ["#123a4a", "#1f7fa0", "#36c8e8", "#9df0ff", "#eaffff"],   # inner arms
    ["#2a1a55", "#5a3bb0", "#8f6bff", "#c9b5ff", "#f1eaff"],   # outer arms
    ["#3d0f3a", "#8a1f7c", "#e044c4", "#ff9be8", "#ffe6f8"],   # rim
]

rnd = random.Random(7)
GRID = 64
LAT = [[rnd.random() for _ in range(GRID)] for _ in range(GRID)]


def vnoise(x, y):
    x, y = x * 9 + GRID / 2, y * 9 + GRID / 2
    i, j = int(math.floor(x)), int(math.floor(y))
    fx, fy = x - i, y - j
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    g = lambda a, b: LAT[a % GRID][b % GRID]
    top = g(i, j) * (1 - fx) + g(i + 1, j) * fx
    bot = g(i, j + 1) * (1 - fx) + g(i + 1, j + 1) * fx
    return top * (1 - fy) + bot * fy


def noise(x, y):  # point-symmetric fbm
    s = 0
    for o, w in ((1, 0.55), (2.1, 0.3), (4.3, 0.15)):
        s += w * (vnoise(x * o, y * o) + vnoise(-x * o, -y * o)) / 2
    return s


def galaxy(phi):
    rows = []
    for r in range(ROWS):
        row = []
        for c in range(COLS):
            x = (c - COLS / 2 + 0.5) / (COLS / 2)
            y = (r - ROWS / 2 + 0.5) / (ROWS / 2) * (ROWS * LH) / (COLS * CW) / TILT * 1.0
            rad = math.hypot(x, y)
            if rad > 1.15:
                row.append(None); continue
            th = math.atan2(y, x)
            # rotate into the galaxy's own frame
            xr, yr = rad * math.cos(th - phi), rad * math.sin(th - phi)
            n = noise(xr, yr)
            arm = math.cos(2 * (th - phi) - 3.2 * math.log(rad + 0.03))
            arm = max(0.0, arm) ** 3
            core = math.exp(-(rad / 0.085) ** 2)
            disc = math.exp(-rad / 0.35)
            v = 0.95 * core + (0.75 * arm + 0.25) * disc * (0.4 + 1.1 * n) * 1.6
            v *= max(0.0, 1 - (rad / 1.1) ** 4)
            if v < 0.07:
                row.append(None); continue
            v = min(v, 1.0)
            ch = RAMP[min(len(RAMP) - 1, 1 + int(v ** 0.75 * (len(RAMP) - 1)))]
            band = 0 if rad < 0.11 else 1 if rad < 0.42 else 2 if rad < 0.72 else 3
            shade = min(4, int(v ** 0.7 * 5))
            row.append((ch, PALETTE[band][shade]))
        rows.append(row)
    return rows


def frame_svg(cells, cls, delay):
    """One <text> per colour; each line split into runs so blanks cost nothing."""
    by_col = {}
    for r, row in enumerate(cells):
        c = 0
        while c < COLS:
            cell = row[c]
            if cell is None:
                c += 1; continue
            col = cell[1]
            start, buf = c, []
            while c < COLS and row[c] is not None and row[c][1] == col:
                buf.append(row[c][0]); c += 1
            by_col.setdefault(col, []).append((r, start, "".join(buf)))
    out = [f'<g class="{cls}" style="animation-delay:{delay:.3f}s">']
    for col, runs in by_col.items():
        out.append(f'<text fill="{col}">')
        out.extend(f'<tspan x="{GX + s * CW:.1f}" y="{GY + (r + 1) * LH:.1f}">{escape(t)}</tspan>' for r, s, t in runs)
        out.append("</text>")
    out.append("</g>")
    return "".join(out)


def stars():
    rs = random.Random(11)
    out = []
    for i in range(140):
        x, y = rs.uniform(0, W), rs.uniform(0, H)
        ch = rs.choice("..··+*")
        col = rs.choice(["#ffffff", "#9df0ff", "#ffb3ec", "#c9b5ff"])
        tw = rs.random() < 0.45
        attrs = (f' class="tw" style="animation-delay:-{rs.uniform(0, 4):.2f}s;animation-duration:{rs.uniform(2.5, 5):.2f}s"'
                 if tw else "")
        out.append(f'<text x="{x:.0f}" y="{y:.0f}" fill="{col}" opacity="{rs.uniform(0.25, 0.8):.2f}"{attrs}>{escape(ch)}</text>')
    return f'<g font-family=\'{MONO}\' font-size="9">{"".join(out)}</g>'


def header():
    n = FRAMES
    style = ("<style>"
             f".k{{opacity:0;animation:k {DUR}s steps(1,end) infinite}}"
             f"@keyframes k{{0%{{opacity:1}}{100 / n:.4f}%{{opacity:0}}100%{{opacity:0}}}}"
             ".tw{animation:tw 4s ease-in-out infinite}"
             "@keyframes tw{0%,100%{opacity:.15}50%{opacity:1}}"
             "@media (prefers-reduced-motion:reduce){.k,.tw{animation:none}.k0{opacity:1}}"
             "</style>")
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
             f'font-family=\'{FONT}\'>', style,
             '<defs><filter id="glow" x="-5%" y="-5%" width="110%" height="110%">'
             '<feGaussianBlur stdDeviation="1.8" result="b"/>'
             '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
             f'<clipPath id="r"><rect width="{W}" height="{H}" rx="10"/></clipPath></defs>',
             f'<g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="{BG}"/>',
             stars(),
             f'<g font-family=\'{MONO}\' font-size="{FS}" filter="url(#glow)">']
    for k in range(n):
        phi = math.pi * k / n
        parts.append(frame_svg(galaxy(phi), f"k k{k}", -DUR + (k + 0.5) * DUR / n))
    parts.append("</g>")
    parts.append(f'<text x="56" y="{H / 2 + 28}" font-size="84" font-weight="300" letter-spacing="-2.6" '
                 f'fill="#f4f1ff">I do things.</text>')
    parts.append("</g></svg>")
    (OUT / "header.svg").write_text("".join(parts))


if __name__ == "__main__":
    header()
    print("ok", (OUT / "header.svg").stat().st_size // 1024, "KB")
