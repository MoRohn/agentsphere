"""Restore Pages layouts from the wrapping Markdown shown on github.com."""

from html import unescape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
TABLE = re.compile(r"^\|[^\n]*\|\n\|[ :|-]+\|(?:\n\|[^\n]*\|)+", re.M)
SAMPLE = re.compile(r'<blockquote lang="(\w+)"><samp>(.*?)</samp></blockquote>', re.S)
ART = re.compile(r'<picture>\s*<source media="\(max-width: 660px\)" '
                 r'srcset="([^"]*assets/native/)([\w-]+)-phone.svg">.*?</picture>', re.S)


def cells(line):
    return [v.strip() for v in line.strip("|").split("|")]


def pipe(rows):
    return "\n".join("| " + " | ".join(row) + " |" for row in rows)


def unfold(match):
    header, divider, *body = map(cells, match[0].splitlines())
    if header[0].startswith('<img ') and 'assets/native/path.svg' in header[0]:
        fields = [[re.sub(r"^<img [^>]+> ", "", key).replace("&nbsp;", " "), value] for key, value in [header, *body]]
        return pipe([["", ""], ["---", "---"], *fields])
    if len(header) != 1 or " · " not in header[0]:
        return match[0]
    headings = header[0].split(" · ")
    values = []
    for (row,) in body:
        title, *rest = row.split("<br>")
        record = [title.removeprefix("<strong>").removesuffix("</strong>")]
        for key, value in zip(headings[1:], rest, strict=True):
            text = value.removeprefix(f"**{key}** — ")
            record.append("" if text == "____" else text)
        values.append(record)
    if headings[0] == "Compare":
        headings[0] = ""
    return pipe([headings, ["---"] * len(headings), *values])


def sample_text(markup):
    return unescape(markup.replace("<br>\n", "\n").replace("&nbsp;", " "))


def restore_art(match):
    name = match[2]
    if name.startswith("flow-"):
        source = (ROOT / "assets/flows" / f"{name[5:]}.mmd").read_text(encoding="utf-8")
        return f"\n```mermaid\n{source.rstrip()}\n```\n"
    # The remaining sources are the standard light/dark diagram pair.
    return "<picture>" + match[0].split(">", 3)[3]


CARDS = re.compile(r'<p align="center">\n(<a href="paths/[^<]*<img src="assets/native/level-.*?</a>\n)+</p>')
CARD = re.compile(r'<a href="([^"]+)"><img src="assets/native/level-([a-z-]+).svg" alt="([^"]+) · ([^"]+)"')


def level_table(match):
    links = [[f"[{label}]({href})", outcome]
             for href, _, label, outcome in CARD.findall(match[0])]
    return pipe([["Level", "You will be able to"], ["---", "---"], *links])


def restore(markdown):
    markdown = TABLE.sub(unfold, markdown)
    markdown = CARDS.sub(level_table, markdown)
    markdown = ART.sub(restore_art, markdown)
    return SAMPLE.sub(lambda m: f"```{m[1]}\n{sample_text(m[2])}\n```", markdown)


def on_page_markdown(markdown, **kwargs):
    return restore(markdown)
