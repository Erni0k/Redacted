"""Builds theme.css from src: styles, icons and embedded fonts."""
import base64
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

SRC = Path(__file__).parent / "src"
RANGES = {
    "latin-ext": "U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1E00-1E9F, U+1EF2-1EFF, U+20A0-20AB, U+20AD-20C0, U+2113, U+2C60-2C7F, U+A720-A7FF",
    "latin": "U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD",
}


def shape(d, attrs):
    return f"%3Cpath d='{d}' {attrs}/%3E" if d else ""


def two_tone_icons():
    stroke = "fill='none' stroke='%23000' stroke-width='1.5' stroke-linecap='square'"
    fill = "fill-rule='evenodd'"
    dim = " opacity='.5'"
    for line in (SRC / "icons-two-tone.txt").read_text().splitlines():
        head, main, detail, main_fill, detail_fill = ([p.strip() for p in line.split("|")] + [""] * 4)[:5]
        yield head, "viewBox='0 0 18 18'%3E" + (
            shape(main, stroke) + shape(detail, stroke + dim) + shape(main_fill, fill) + shape(detail_fill, fill + dim)
        )


def unix_icons():
    font = TTFont(SRC / "fonts/jetbrains-mono-latin-600-normal.woff2")
    glyphs, chars, units = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm
    for line in (SRC / "icons-unix.txt").read_text().splitlines():
        head, text = line.split(" | ", 1)
        size = 18 if len(text) == 1 else 14.5
        pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
        for i, char in enumerate(text):
            x = 9 + 0.6 * size * (i - len(text) / 2)
            scale = size / units
            glyphs[chars[ord(char)]].draw(TransformPen(pen, (scale, 0, 0, -scale, x, 9 + 0.33 * size)))
        yield head, "viewBox='0 0 18 18'%3E" + shape(pen.getCommands(), "")


def rules(scope, icons):
    names, css = [], ""
    for head, body in icons:
        classes = [f".{name}" for name in head.split()]
        names += classes
        svg = f"%3Csvg xmlns='http://www.w3.org/2000/svg' {body}%3C/svg%3E"
        css += f'{scope} svg.svg-icon:is({", ".join(classes)}) {{ --rd-icon: url("data:image/svg+xml,{svg}"); }}\n'
    assert len(names) == len(set(names)), "duplicate icon"
    every = f"{scope} svg.svg-icon:is({', '.join(names)})"
    return (
        f"{every} {{\n  background-color: currentcolor;\n"
        "  -webkit-mask: var(--rd-icon) center / contain no-repeat;\n"
        "  mask: var(--rd-icon) center / contain no-repeat;\n}\n\n"
        f"{every} > * {{\n  display: none;\n}}\n\n{css}"
    )


def icons():
    return (
        "\n/* ---------- Icons, generated from src/icons-two-tone.txt and src/icons-unix.txt ---------- */\n\n"
        + rules("body:not(.rd-default-icons)", two_tone_icons())
        + "\n"
        + rules("body.rd-unix-icons:not(.rd-default-icons)", unix_icons())
    )


def fonts():
    css = "\n/* JetBrains Mono, Copyright 2020 The JetBrains Mono Project Authors, SIL Open Font License 1.1 */\n"
    for weight in (400, 600):
        for subset, chars in RANGES.items():
            data = base64.b64encode((SRC / f"fonts/jetbrains-mono-{subset}-{weight}-normal.woff2").read_bytes()).decode()
            css += (
                f'@font-face {{\n  font-family: "Theme Mono";\n  font-weight: {weight};\n  unicode-range: {chars};\n'
                f'  src: url("data:font/woff2;base64,{data}") format("woff2");\n}}\n'
            )
    return css


(SRC.parent / "theme.css").write_text((SRC / "theme.css").read_text() + icons() + fonts())
