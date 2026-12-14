"""Responsive reading views derived from the same tables and figures GitHub uses."""

from functools import lru_cache
from html import escape, unescape
from pathlib import Path
import re
from xml.etree import ElementTree

import material

ICONS = Path(material.__file__).parent / "templates/.icons/material"
FACTS = {
    "Path": "compass-outline", "Time": "clock-outline", "You need": "clipboard-list-outline",
    "Produces": "file-check-outline", "Source": "link-variant", "Sources": "link-variant",
    "Concept": "lightbulb-outline", "Posted": "calendar-blank-outline",
}


@lru_cache(maxsize=None)
def icon(name):
    if not re.fullmatch(r"[a-z0-9-]+", name):
        raise ValueError(f"Invalid icon name {name}")
    svg = (ICONS / f"{name}.svg").read_text(encoding="utf-8")
    return svg.replace("<svg ", '<svg aria-hidden="true" focusable="false" class="as-icon" ', 1)


def table(match):
    # Material wraps classless tables in a second, negative-margin scroll area.
    # Supply our own class and keep table headers in the accessibility tree.
    rows = [re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>", row, re.S)
            for row in re.findall(r"<tr>(.*?)</tr>", match[0], re.S)]
    headings, *records = rows
    if headings == ["", ""] and records and records[0][0] == "Path":
        fields = "".join(
            f'<div><dt>{icon(FACTS[key])}{key}</dt><dd>{value}</dd></div>'
            for key, value in records
        )
        return f'<dl class="as-brief as-fields-{len(records)}">{fields}</dl>'

    first = headings[0]
    numeric = first in ("Order", "#")
    labels = "".join(f'<th scope="col" role="columnheader">{label}</th>' for label in headings)
    body = []
    for row in records:
        cells = []
        for idx, (heading, value) in enumerate(zip(headings, row, strict=True)):
            # Narrow layouts expose labels visually, while the original headings
            # supply accessible names even when CSS changes the display type.
            label = f'<span class="as-key" aria-hidden="true">{heading}</span>' if heading else ""
            content = f'{label}<div>{value}</div>'
            cells.append(f'<th scope="row" role="rowheader">{content}</th>' if idx == 0
                         else f'<td role="cell">{content}</td>')
        body.append(f'<tr role="row">{"".join(cells)}</tr>')
    styles = f"as-table as-cols-{len(headings)}"
    if numeric:
        styles += " as-order"
    return (f'<div class="as-data"><table class="{styles}" role="table">'
            f'<thead role="rowgroup"><tr role="row">{labels}</tr></thead>'
            f'<tbody role="rowgroup">{"".join(body)}</tbody></table></div>')


# Each Mermaid comment supplies a reading order and glyphs for one lane.
# Labels are always read from the nodes, including when a branch rejoins.
_NODE = re.compile(r'(\w+)[\[{]"([^"]+)"[\]}]')
_LANE = re.compile(r"^\s*%% (route|group) (.*?)\|(.*?)\|(.*)$", re.M)


def flow(match):
    source = unescape(match[1])
    nodes = dict(_NODE.findall(source))
    seen = set()

    def heading_node(match):
        key = match[1]
        seen.add(key)
        return nodes[key]

    lanes = []
    for mode, title, steps, note in _LANE.findall(source):
        title = re.sub(r"@(\w+)", heading_node, title)
        items = []
        for step in steps.split():
            key, glyph = step.split("/")
            seen.add(key)
            items.append(f'<li><span>{icon(glyph)}</span><b>{escape(nodes[key])}</b></li>')
        tag = "ol" if mode == "route" else "ul"
        header = f'<strong>{escape(title.strip())}</strong>' if title.strip() else ""
        hint = f'<p>{icon("information-outline")}{escape(note.strip())}</p>' if note.strip() else ""
        lanes.append(f'<div class="as-lane as-steps-{len(items)}">{header}'
                     f'<{tag} role="list">{"".join(items)}</{tag}>{hint}</div>')
    if not lanes or seen != nodes.keys():
        raise ValueError(f"Missing layout for flowchart nodes {nodes.keys() - seen}: {source}")
    return f'<figure class="as-flow">{"".join(lanes)}</figure>'


# The overview illustration uses the type and captions of the supplied SVG.
# Reflow them as real text at the reader's font size. Keep the vector available.
SYMBOLS = {
    "agent-loop": "eye-outline map-outline lightning-bolt-outline magnify database-outline flag-checkered",
    "builder-route": "autorenew wrench-outline notebook-outline book-open-outline file-check-outline",
    "cloud-vs-local": "laptop cloud-outline swap-horizontal",
    "explorer-route": "chat-outline robot-outline",
    "gateway-routing": "devices router-network server-network",
    "harness-eras": "message-text-outline layers-outline cog-outline school-outline",
    "harness-hero": "eye-outline layers-outline tune wrench-outline database-outline shield-check-outline",
    "harness": "eye-outline layers-outline tune wrench-outline database-outline shield-check-outline",
    "hosted-agents": "account-group-outline monitor cellphone link-variant laptop",
    "journey-map": "compass-outline hammer-wrench tune chart-timeline-variant",
    "knowledge-flow": "help-circle-outline notebook-outline book-open-outline pencil-outline lightbulb-outline restore",
    "mcp": "brain shield-check-outline server-network",
    "memory-map": "window-maximize history book-open-outline clipboard-list-outline magnify pencil-outline",
    "operator-route": "map-marker-outline source-branch chart-line shield-check-outline",
    "orchestration": "account-outline account-group-outline source-merge",
    "power-route": "tune account-group-outline source-branch bug-outline",
    "security-loop": "magnify account-check-outline wrench-outline shield-check-outline",
    "wiki-memory": "file-document-outline book-open-outline restore",
}


def overview(name):
    path = Path(__file__).resolve().parents[1] / "assets/diagrams" / f"{name}-light.svg"
    root = ElementTree.parse(path).getroot()
    title, description, *values = [escape("".join(el.itertext())) for el in root.findall("{*}text")]
    hub = ""
    if name == "harness-hero":
        model, *names, footer = values
        hub = f'<div class="as-hub">{icon("robot-outline")}{model}</div>'
        entries = [(label, "") for label in names]
        description = f"{description} {footer}"
    else:
        if name == "builder-route":
            values = [v for v in values if not v.isdigit()]
        entries = zip(values[::2], values[1::2], strict=True)
    parts = []
    for (label, detail), glyph in zip(entries, SYMBOLS[name].split(), strict=True):
        parts.append(f'<li>{icon(glyph)}<div><b>{label}</b>{detail}</div></li>')
    return (f'<figcaption><strong>{title}</strong>{description}</figcaption>'
            f'<div class="as-map">{hub}<ul class="as-parts-{len(parts)}" role="list">{"".join(parts)}</ul></div>')


def plate(match):
    name = match["name"]
    links = "".join(
        f'<a href="{url}" class="as-vector" title="Open original diagram" '
        f'aria-label="Open original diagram, {escape(name.replace("-", " "))}">{icon("arrow-expand")}</a>'
        for url in re.findall(r'src="([^"]+)"', match[0])
    )
    # A figure caption must precede its siblings.
    return f'<figure class="as-plate">{overview(name)}{links}</figure>'


def on_page_content(html, **kwargs):
    html = re.sub(r"<table>.*?</table>", table, html, flags=re.S)
    html = re.sub(r'<pre class="as-mermaid"><code>(.*?)</code></pre>', flow, html, flags=re.S)
    return re.sub(
        r'<p align="center">\s*<img src="[^"]*assets/diagrams/(?P<name>[\w-]+)-light.svg[^"]*"[^>]*>'
        r'\s*<img [^>]*>\s*</p>', plate, html,
    )
