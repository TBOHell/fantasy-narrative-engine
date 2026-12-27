"""Read-only HTML and terminal dependency views, computed from snapshot edges."""
from html import escape
import themes
from chronicle import SECTIONS
from connections import connections, impact, TRADE

NAMES = dict(shape="Geography",practice="Custom",weather="Harvest",ruin="Landmark",
             maker="Local account",gift="Power",craft="Technique",market="Market",history="Shared history",charter="Charter")
LABELS = dict(zip(TRADE,["Passage","Trade","Delivery","Local use","Seed fair","Stall"]))
LABELS.update(themes.LABELS)
LABELS.update(SECTIONS)
LABELS["fair.council"] = "Institution"
LABELS.update({"local.response."+k:"Local response" for k in NAMES})


def graph_text(doc):
    for slot,levels in sorted(impact(doc).items()):
        line = [NAMES.get(slot,slot)]
        for layer in levels:
            line.append(" + ".join(LABELS.get(key,key) for key in layer))
        yield " → ".join(line) if levels else line[0]+" · independent"


def graph_html(doc):
    related = {**connections(doc),**themes.render(doc)}
    if not related:
        return ""
    paths = impact(doc)
    branches = []
    for slot in NAMES:
        if slot not in paths:
            continue
        levels = paths[slot]
        items = []
        for depth,level in enumerate(levels,1):
            for key in level:
                if key in related:
                    items.append(f'<li><small>{depth} · {escape(LABELS.get(key,key))}</small><br>{escape(related[key])}</li>')
        if items:
            body = '<ol>'+"".join(items)+'</ol>'
        else:
            body = '<div>This account can change without settling the landmark’s origin.</div>'
        branches.append(f'<details><summary>{NAMES[slot]} · {len(items)} linked</summary>{body}</details>')
    return ('<details class="map"><summary>Explore the world graph</summary>'
            '<div>Choose a detail to see which facts a reroll rechecks. Numbers count links from the source.</div>'
            +"".join(branches)+'</details>')


def history_html(related):
    if "local.incident" not in related:
        return ""
    parts = ['<nav id="chronicle"><h3>Three communities</h3><button class=small name=action formaction="/#chronicle" value=history>Reroll history</button></nav>']
    for key,title in SECTIONS.items():
        if key == "local.reform":
            parts.append('<nav><h3>Present charter</h3><button class=small name=action formaction="/#chronicle" value=charter>Change charter</button></nav>')
        if key in related:
            style = "response" if key in ("local.growers","local.traders") else ""
            parts.append(f'<article><div><small>{title}</small><p class="{style}">{escape(related[key])}</p></div></article>')
    return "".join(parts)
