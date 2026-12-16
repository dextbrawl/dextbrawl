"""Generates the SVGs in assets/ (a light and a dark version of each).

Run: python3 tools/make_assets.py
"""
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
    "light": {"ink": "#111111", "mute": "#8a8a8a", "faint": "#d9d9d9", "fire": "#b8692a"},
    "dark": {"ink": "#ededed", "mute": "#8b8b8b", "faint": "#2e2e2e", "fire": "#e39a52"},
}


def svg(name, h, draw, style=""):
    for theme, c in THEMES.items():
        (OUT / f"{name}-{theme}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" '
            f'font-family=\'{FONT}\'>{style}{draw(c)}</svg>')


def text(x, y, s, size, fill, weight=400, spacing=0, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" letter-spacing="{spacing}" '
            f'text-anchor="{anchor}" fill="{fill}">{escape(s)}</text>')


# ------------------------------------------------------------------ bonfire
# A coiled sword in a pile of ash. The flames are two frames that swap.
SWORD = r"""
                    _
                   (_)
                   | |
                   | |
               ____|_|____
              (___________)
                   |\|
                   |/|
                   |\|
                   |/|
                   |\|
                   |/|
           ___.--''|\|''--.___
       .-''  .   '  ' '  '   .  ''-.
      (__ ,  '  .  ~ . ~  .  '  , __)
         ''---...____|____...---''
"""[1:].splitlines()

FLAMES = [r"""
                         .
             '
                        ,
              .


                 (     )
                ) )   ( (
               ( (     ) )
              ) ) )   ( ( (
             ( ( (     ) ) )
            ) ) ) )   ( ( ( (
""", r"""
               .
                          '
            ,
                           .


                  )   (
                 (     )
                ) )   ( (
               ( (     ) )
              ) ) )   ( ( (
             ( ( (     ) ) )
"""]
FLAMES = [f[1:].splitlines() for f in FLAMES]


def ascii_block(lines, x, y, lh, size, fill, cls=""):
    out = [f'<g class="{cls}" font-family=\'{MONO}\' font-size="{size}" fill="{fill}">']
    for i, line in enumerate(lines):
        if line.strip():
            out.append(f'<text x="{x}" y="{y + i * lh}" xml:space="preserve">{escape(line)}</text>')
    out.append("</g>")
    return "".join(out)


def masked(layer):
    """Drop flame characters that would sit on top of the sword or the ash."""
    rows = []
    for i, line in enumerate(layer):
        base = SWORD[i] if i < len(SWORD) else ""
        rows.append("".join(ch if (j >= len(base) or base[j] == " ") else " " for j, ch in enumerate(line)))
    return rows


FLICKER = ("<style>"
           ".f0{animation:f0 1s steps(1) infinite}.f1{animation:f1 1s steps(1) infinite}"
           "@keyframes f0{0%{opacity:1}50%{opacity:0}}@keyframes f1{0%{opacity:0}50%{opacity:1}}"
           "@media (prefers-reduced-motion:reduce){.f0,.f1{animation:none}.f1{opacity:0}}"
           "</style>")


def header():
    def draw(c):
        ax, ay, lh, size = 830, 30, 18, 15
        out = [
            text(2, 66, "NICO SÁNCHEZ ÁLVAREZ", 15, c["mute"], 500, 3.5),
            text(-3, 178, "I do things.", 84, c["ink"], 300, -2.6),
            text(1, 262, "Computer vision, signals, and lately deep learning.", 22, c["ink"], 400, -0.1),
            text(2, 296, "Computer Engineering, 3rd year · Universidad de Córdoba", 19, c["mute"], 400, 0.2),
            ascii_block(SWORD[:12], ax, ay, lh, size, c["ink"]),
            ascii_block([""] * 12 + SWORD[12:], ax, ay, lh, size, c["mute"]),
        ]
        for k, frame in enumerate(FLAMES):
            out.append(ascii_block(masked(frame), ax, ay, lh, size, c["fire"], f"f{k}"))
        return "".join(out)

    svg("header", 330, draw, FLICKER)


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
