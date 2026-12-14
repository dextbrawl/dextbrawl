"""Generates the SVGs in assets/. Run: python3 tools/make_assets.py"""
import math
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

HELV = '"Helvetica Neue", Helvetica, Arial, sans-serif'
MONO = 'Menlo, Monaco, "DejaVu Sans Mono", "Courier New", monospace'

# xterm-ish palette
BG, FG, DIM = "#000000", "#d0d0d0", "#6c6c6c"
GREEN, BLUE, YELLOW, RED, MAGENTA, CYAN = "#5fd75f", "#5f87ff", "#ffd75f", "#ff5f5f", "#d75fd7", "#5fd7d7"


def window(w, h, title, body):
    """A Windows 2000 era window: grey bevel, navy gradient title bar, black terminal inside."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="tb" x1="0" x2="1"><stop offset="0" stop-color="#0a246a"/><stop offset="1" stop-color="#a6caf0"/></linearGradient>
    <pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#ffffff" opacity="0.035"/></pattern>
    <filter id="glow" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="1.1" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  </defs>
  <rect width="{w}" height="{h}" fill="#d4d0c8"/>
  <path d="M0.5,{h-0.5} V0.5 H{w-0.5}" fill="none" stroke="#ffffff"/>
  <path d="M0.5,{h-0.5} H{w-0.5} V0.5" fill="none" stroke="#404040"/>
  <rect x="4" y="4" width="{w-8}" height="24" fill="url(#tb)"/>
  <text x="12" y="21" font-family='{HELV}' font-size="13" font-weight="700" fill="#ffffff">{escape(title)}</text>
  {''.join(_btn(w - 22 - i * 20, 7, g) for i, g in enumerate(["x", "o", "_"]))}
  <rect x="6" y="32" width="{w-12}" height="{h-38}" fill="{BG}"/>
  <path d="M6.5,{h-6.5} V32.5 H{w-6.5}" fill="none" stroke="#808080"/>
  <g filter="url(#glow)">{body}</g>
  <rect x="6" y="32" width="{w-12}" height="{h-38}" fill="url(#scan)"/>
</svg>'''


def _btn(x, y, glyph):
    g = {"x": f'<path d="M{x+5},{y+4} l7,7 M{x+12},{y+4} l-7,7" stroke="#000" stroke-width="1.6"/>',
         "o": f'<rect x="{x+4}.5" y="{y+3}.5" width="9" height="8" fill="none" stroke="#000"/><path d="M{x+4},{y+4.5} h10" stroke="#000" stroke-width="2"/>',
         "_": f'<path d="M{x+5},{y+11} h7" stroke="#000" stroke-width="2"/>'}[glyph]
    return (f'<rect x="{x}" y="{y}" width="17" height="15" fill="#d4d0c8"/>'
            f'<path d="M{x}.5,{y+14}.5 V{y}.5 H{x+16}.5" fill="none" stroke="#fff"/>'
            f'<path d="M{x}.5,{y+14}.5 H{x+16}.5 V{y}.5" fill="none" stroke="#404040"/>{g}')


def mono(x, y, spans, size=15):
    """spans: list of (text, colour)."""
    inner = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in spans)
    return f'<text x="{x}" y="{y}" font-family=\'{MONO}\' font-size="{size}" xml:space="preserve">{inner}</text>'


# ---------------------------------------------------------------- spinning ASCII box
RAMP = ".,-~:;=!*#$@"


def ascii_box_frames(n=48, cols=34, rows=19):
    frames = []
    dims = (0.75, 1.0, 0.45)  # a cereal box, like the ones recon3d reconstructs
    light = (-0.5, 0.75, -0.45)
    for k in range(n):
        ay = 2 * math.pi * k / n
        ax = -0.45
        zbuf = [[-1e9] * cols for _ in range(rows)]
        out = [[" "] * cols for _ in range(rows)]
        for axis in range(3):
            for sgn in (-1, 1):
                steps = 46
                for i in range(steps + 1):
                    for j in range(steps + 1):
                        u, v = -1 + 2 * i / steps, -1 + 2 * j / steps
                        p = [0.0, 0.0, 0.0]
                        nrm = [0.0, 0.0, 0.0]
                        p[axis] = sgn
                        nrm[axis] = sgn
                        others = [a for a in range(3) if a != axis]
                        p[others[0]], p[others[1]] = u, v
                        p = [p[a] * dims[a] for a in range(3)]
                        p, nrm = _rot(p, ay, ax), _rot(nrm, ay, ax)
                        c = int(round(cols / 2 + 10.5 * p[0]))
                        r = int(round(rows / 2 - 5.4 * p[1]))
                        if 0 <= c < cols and 0 <= r < rows and -p[2] > zbuf[r][c]:
                            lum = nrm[0] * light[0] + nrm[1] * light[1] + nrm[2] * light[2]
                            if nrm[2] > 0.0:  # facing away from the viewer
                                continue
                            zbuf[r][c] = -p[2]
                            idx = int((0.12 + 0.88 * max(lum, 0.0)) * (len(RAMP) - 1))
                            out[r][c] = RAMP[idx]
        frames.append(["".join(row) for row in out])
    return frames


def _rot(p, ay, ax):
    x, y, z = p
    x, z = x * math.cos(ay) + z * math.sin(ay), -x * math.sin(ay) + z * math.cos(ay)
    y, z = y * math.cos(ax) - z * math.sin(ax), y * math.sin(ax) + z * math.cos(ax)
    return [x, y, z]


def ascii_anim(x, y, frames, size=13, lh=14, dur=7.2, colour=GREEN):
    n = len(frames)
    gs = []
    for k, fr in enumerate(frames):
        lines = "".join(f'<text x="{x}" y="{y + i * lh}" xml:space="preserve">{escape(l)}</text>' for i, l in enumerate(fr))
        if k == 0:
            kt, vals = f"0;{1 / n:.5f}", "inline;none"
        elif k == n - 1:
            kt, vals = f"0;{k / n:.5f}", "none;inline"
        else:
            kt, vals = f"0;{k / n:.5f};{(k + 1) / n:.5f}", "none;inline;none"
        gs.append(f'<g display="{"inline" if k == 0 else "none"}"><animate attributeName="display" values="{vals}" keyTimes="{kt}" dur="{dur}s" calcMode="discrete" repeatCount="indefinite"/>{lines}</g>')
    return f'<g font-family=\'{MONO}\' font-size="{size}" fill="{colour}">{"".join(gs)}</g>'


# ---------------------------------------------------------------- header
def header():
    W, H = 1200, 470
    b = []
    b.append(mono(30, 66, [("nico@uco", GREEN), (":", FG), ("~", BLUE), ("$ ", FG), ("finger nico", FG)]))
    b.append(f'<text x="28" y="150" font-family=\'{HELV}\' font-size="78" font-weight="700" letter-spacing="-3" fill="#f2f2f2">Nico Sánchez Álvarez</text>')
    b.append(f'<text x="31" y="190" font-family=\'{HELV}\' font-size="22" fill="#a8a8a8">Computer Engineering · Universidad de Córdoba · 3rd year, Computing track</text>')
    rows = [
        ("Login", "nico", "Shell", "python, c++, java, typescript"),
        ("Directory", "/home/cordoba", "Learning", "deep learning"),
        ("Builds", "vision, dsp, web", "Status", "open to internships"),
    ]
    y = 246
    for a, av, c, cv in rows:
        b.append(mono(30, y, [(f"{a}: ", DIM), (av, FG)]))
        b.append(mono(330, y, [(f"{c}: ", DIM), (cv, YELLOW if c == "Status" else FG)]))
        y += 24
    b.append(mono(30, y + 14, [("Plan:", DIM)]))
    plan = ["  1. turn video into 3D            [done: recon3d]",
            "  2. turn audio into tempo + key   [done: cratedig]",
            "  3. train a network worth showing [running...]"]
    for i, l in enumerate(plan):
        col = YELLOW if "running" in l else FG
        b.append(mono(30, y + 38 + i * 22, [(l, col)]))
    yy = y + 38 + 3 * 22 + 14
    b.append(mono(30, yy, [("nico@uco", GREEN), (":", FG), ("~", BLUE), ("$ ", FG)]) +
             f'<rect x="172" y="{yy - 13}" width="9" height="16" fill="{FG}"><animate attributeName="opacity" values="1;0;1" dur="1.06s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    # spinning box on the right + caption
    b.append(ascii_anim(878, 70, ascii_box_frames(), size=13, lh=15))
    b.append(mono(905, 362, [("$ view cereal_box.ply", DIM)], size=13))
    # colour swatches, neofetch style
    for i, c in enumerate([BG, RED, GREEN, YELLOW, BLUE, MAGENTA, CYAN, FG]):
        b.append(f'<rect x="{905 + i * 26}" y="380" width="26" height="14" fill="{c}" stroke="#303030"/>')
    (OUT / "header-v2.svg").write_text(window(W, H, "nico@uco: ~ — bash — 120×32", "".join(b)))


# ---------------------------------------------------------------- section bars
def section(slug, word, cmd):
    W, H = 1200, 124
    body = (f'<text x="21" y="106" font-family=\'{HELV}\' font-size="46" font-weight="700" letter-spacing="-1.5" fill="#f2f2f2">{escape(word)}</text>'
            + mono(24, 58, [("nico@uco", GREEN), (":", FG), ("~", BLUE), ("$ ", FG), (cmd, FG)], size=14))
    (OUT / f"sec-{slug}.svg").write_text(window(W, H, f"{word.lower()} — bash", body))


# ---------------------------------------------------------------- GP boundary as an ASCII plot
def boundary():
    # Best formula evolved with genetic programming for black-box model A (Metaheuristics, P3)
    def f(x, y):
        return (-0.061874953007699 * x - 0.00806673328368657 * y ** 2 * (x ** 2 - 1) + 0.061874953007699 * y
                + 0.0309374765038495 * (x - y) * (x ** 2 + x + y ** 2 - y - 2.4499020748082) + 0.0568069935364975)
    cols, rows = 92, 30
    x0, x1, y0, y1 = -5, 5, -5, 5
    sx = lambda c: x0 + (x1 - x0) * (c + 0.5) / cols
    sy = lambda r: y1 - (y1 - y0) * (r + 0.5) / rows
    grid = [[f(sx(c), sy(r)) for c in range(cols)] for r in range(rows)]
    lines = []
    for r in range(rows):
        spans = []
        for c in range(cols):
            v = grid[r][c]
            nb = [grid[rr][cc] for rr, cc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)) if 0 <= rr < rows and 0 <= cc < cols]
            if v > 0 and any(n <= 0 for n in nb):
                spans.append(("@", YELLOW))
            elif c == cols // 2 and r == rows // 2:
                spans.append(("+", DIM))
            elif c == cols // 2:
                spans.append(("|", "#3a3a3a"))
            elif r == rows // 2:
                spans.append(("-", "#3a3a3a"))
            else:
                spans.append(("." if v > 0 else " ", "#2f6f2f" if v > 0 else BG))
        # merge runs of same colour
        merged = []
        for t, col in spans:
            if merged and merged[-1][1] == col:
                merged[-1] = (merged[-1][0] + t, col)
            else:
                merged.append((t, col))
        lines.append(merged)
    W, H = 1200, 40 + 44 + rows * 15 + 70
    body = [mono(24, 60, [("nico@uco", GREEN), (":", FG), ("~/metaheuristics/p3", BLUE), ("$ ", FG), ("python plot.py --model A --ascii", FG)], size=14)]
    for i, l in enumerate(lines):
        body.append(mono(240, 92 + i * 15, l, size=13))
    yb = 92 + rows * 15 + 12
    body.append(mono(24, yb, [("@", YELLOW), (" evolved boundary   ", DIM), (".", "#2f6f2f"), (" f(x, y) > 0   ", DIM),
                              ("1000 generations, DEAP", DIM)], size=13))
    body.append(mono(24, yb + 22, [("f(x,y) = -0.0619x - 0.0081y²(x²-1) + 0.0619y + 0.0309(x-y)(x²+x+y²-y-2.45) + 0.0568", FG)], size=13))
    (OUT / "boundary.svg").write_text(window(W, H, "plot.py — model A decision boundary", "".join(body)))


if __name__ == "__main__":
    header()
    for slug, word, cmd in [("work", "Work", "ls -la ~/work"),
                            ("ml", "Machine learning", "cd ~/ml && cat NOTES"),
                            ("stack", "Stack", "tree ~/stack -L 1"),
                            ("contact", "Contact", "finger -l nico | grep -i reach")]:
        section(slug, word, cmd)
    boundary()
    print("ok")
