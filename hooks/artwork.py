"""Generate the native GitHub illustrations from the Pages labels and icons.

Run python -m hooks.artwork after editing a path, diagram, or flow source.
"""
import argparse
from html import escape
import re
from textwrap import wrap
from xml.etree import ElementTree as ET

from hooks import native, visuals

DEST = native.ROOT / "assets/native"
STYLE = """<style>
text{font-family:Arial,Helvetica,sans-serif}
.gold{fill:#ffb63f}.ink{fill:#10243f}.body{fill:#34465a}.frame{fill:#f4f7fb;stroke:#d7e0ea}
.wire{stroke:#8094ae;fill:none;stroke-width:1.6}.accent{fill:#9a5600}
.start{fill:#fff1d7}.step{fill:#e7eef8}.finish{fill:#dcf4ef}.end{fill:#06665f}
@media(prefers-color-scheme:dark){
.ink{fill:#eef4ff}.body{fill:#c4d0e0}.frame{fill:#121c29;stroke:#2d3d51}
.wire{stroke:#6984a3}.accent{fill:#ffb63f}.start{fill:#382b19}
.step{fill:#21344d}.finish{fill:#103836}.end{fill:#73dfd0}}
</style>"""


def lines(text, width, size):
    return wrap(text, max(1, int(width / (size * .55))), break_long_words=False)


class Drawing:
    def __init__(self, width, title):
        self.width = width
        self.title = title
        self.items = []

    def svg(self, height, frame=False):
        border = (f'<rect class="frame" x="1" y="1" width="{self.width-2}" '
                  f'height="{height-2}" rx="15"/>') if frame else ""
        content = "\n".join(self.items)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {height}" '
                f'width="{self.width}" height="{height}" role="img">\n'
                f'<title>{escape(self.title)}</title>\n{STYLE}\n{border}\n{content}\n</svg>\n')

    def path(self, d):
        self.items.append(f'<path class="wire" d="{d}"/>')

    def glyph(self, svg, x, y, color="accent", size=24):
        paths = "".join(f'<path d="{p.get("d")}"/>' for p in svg.findall(".//{*}path"))
        if not paths:
            raise ValueError(f"Missing icon in {self.title}")
        self.items.append(f'<g class="{color}" transform="translate({x-size/2:g} {y-size/2:g}) '
                          f'scale({size/24:g})">{paths}</g>')

    def text(self, x, y, words, size=16, color="ink", bold=False, middle=False):
        anchor = "middle" if middle else "start"
        for line in ([words] if isinstance(words, str) else words):
            self.items.append(f'<text class="{color}" x="{x:g}" y="{y:g}" font-size="{size}" '
                              f'font-weight="{700 if bold else 400}" text-anchor="{anchor}">'
                              f'{escape(line)}</text>')
            y += size + 6
        return y

    def point(self, node, x, y, position):
        shade, ink = {"start": ("start", "accent"), "step": ("step", "ink"),
                      "finish": ("finish", "end")}[position]
        self.items.append(f'<circle cx="{x:g}" cy="{y:g}" r="22" class="{shade}"/>')
        self.glyph(node, x, y, ink)


def flow(source, width):
    # Reuse the checked ordering, labels, and conditional notes from Pages.
    markup = visuals.flow(re.match(r"(.*)", escape(source), re.S))
    lanes = ET.fromstring(markup)
    art = Drawing(width, " / ".join(lane.findtext("strong") for lane in lanes))
    y = 0
    for lane in lanes:
        if y:
            art.path(f"M1 {y}H{width-1}")
        y = art.text(18, y+30, lines(lane.findtext("strong"), width-36, 18), 18, bold=True)
        route = lane.find("ol") is not None
        nodes = lane.findall(".//li")
        vertical = width < 500 and len(nodes) > 2
        stride = (width-28) / len(nodes)
        bottom = y
        for i, node in enumerate(nodes):
            position = ("start" if i == 0 else "finish" if i == len(nodes)-1 else "step")
            name = node.findtext("b")
            if vertical:
                x, cy = 42, y+13
                if i and route:
                    art.path(f"M{x} {cy-42}v16m-5 -5l5 5 5 -5")
                label = lines(name, width-94, 16)
                art.text(80, cy+5-11*(len(label)-1), label, bold=True)
                bottom = cy+25
                y = bottom + (30 if route else 19)
            else:
                x, cy = 14+stride*(i+.5), y+14
                if i and route:
                    art.path(f"M{x-stride+28:g} {cy}H{x-28:g}m-5 -5l5 5 -5 5")
                end = art.text(x, cy+46, lines(name, stride-10, 16), bold=True, middle=True)
                bottom = max(end-4, bottom)
            art.point(node, x, cy, position if route else "step")
        y = bottom+17
        note = lane.find("p")
        if note is not None:
            art.glyph(note, 28, y, "end", 19)
            y = art.text(46, y+5, lines(note.find("{*}svg").tail, width-62, 16), 16, "body")
    return art.svg(y, True)


def plate(name, width):
    panel = ET.fromstring("<div>" + visuals.overview(name) + "</div>")
    title = panel.find("figcaption/strong")
    art = Drawing(width, title.text)
    art.items.append('<rect x="8" y="5" width="44" height="4" rx="2" fill="#f5a31a"/>')
    size = 24 if width < 500 else 30
    y = art.text(8, size+19, lines(title.text, width-16, size), size, bold=True)
    y = art.text(8, y-2, lines(title.tail, width-16, 17), 17, "body")
    art.path(f"M8 {y}H{width-8}")
    nodes = panel.findall(".//li")
    if name == "harness-hero":
        cx, cy = width/2, y+106
        for i, node in enumerate(nodes):
            right = i % 2
            row = cy + (i//2-1)*68
            x = width-62 if right else 62
            art.path(f"M{x + (-18 if right else 18)} {row}H{cx + (30 if right else -30)}L{cx} {cy}")
            art.glyph(node, x, row)
            art.text(x, row+29, node.findtext("div/b"), bold=True, middle=True)
        art.items.append(f'<circle cx="{cx}" cy="{cy}" r="44" fill="#10243f" stroke="#f5a31a" stroke-width="3"/>')
        art.glyph(panel.find('.//div[@class="as-hub"]'), cx, cy-9, "gold", 30)
        art.items.append(f'<text x="{cx}" y="{cy+20}" font-size="16" fill="white" text-anchor="middle">Model</text>')
        return art.svg(y+230)
    columns = 1 if width < 500 else 3 if len(nodes) in (3, 6) else 2
    for start in range(0, len(nodes), columns):
        bottom = y
        for idx, node in enumerate(nodes[start:start+columns]):
            w = width // columns
            x = 8 + w*idx
            label = node.find("div/b")
            art.glyph(node, x+12, y+27)
            top = art.text(x+34, y+33, lines(label.text, w-52, 18), 18, bold=True)
            bottom = max(bottom, art.text(x+34, top, lines(label.tail, w-52, 16), 16, "body"))
        y = bottom
    return art.svg(y)


def outputs():
    for key, glyph in visuals.FACTS.items():
        yield key.lower().replace(" ", "-"), visuals.icon(glyph).replace(
            'class="as-icon"', 'fill="#cf850f"').strip() + "\n"
    for (_, slug, title, detail), symbol in zip(native.CARD.findall(
            (native.ROOT / "README.md").read_text()), visuals.SYMBOLS["journey-map"].split(), strict=True):
        art = Drawing(390, title)
        art.items.append('<rect x="2" y="16" width="4" height="78" rx="2" fill="#f5a31a"/>')
        art.glyph(ET.fromstring(visuals.icon(symbol)), 34, 32, size=27)
        art.text(59, 39, title, 21, bold=True)
        art.text(59, 68, lines(detail, 308, 17), 17, "body")
        art.path("M345 32h22m-7 -7l7 7 -7 7")
        yield f"level-{slug}", art.svg(110, True)
    for size, width in [("phone", 336), ("wide", 740)]:
        for name in visuals.SYMBOLS:
            yield f"{name}-{size}", plate(name, width)
        for path in sorted((native.ROOT / "assets/flows").glob("*.mmd")):
            yield f"flow-{path.stem}-{size}", flow(path.read_text(encoding="utf-8"), width)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    check = parser.parse_args().check
    DEST.mkdir(exist_ok=True)
    for stem, markup in outputs():
        path = DEST / f"{stem}.svg"
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != markup:
                raise SystemExit(f"Run python -m hooks.artwork to refresh {path.name}")
        else:
            path.write_text(markup, encoding="utf-8")
