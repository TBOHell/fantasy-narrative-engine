"""Export a self-contained reader using the actual studio projections."""
from html import escape
from pathlib import Path

from chronicle import SECTIONS
from connections import connections, TRADE
from graph_view import graph_html, NAMES
from studio import Studio, STYLE
from world import create_brief, project, MODES, reroll


def render(doc,trace,previous=None):
    brief = trace["brief"]
    parts = project(doc)
    related = connections(doc)
    before = {} if previous is None else {**project(previous),**connections(previous)}
    def paragraph(key,text,style=""):
        changed = " changed" if before and before.get(key)!=text else ""
        return f'<p class="{style}{changed}">{escape(text)}</p>'
    output = [f'<small>{brief["mode"]} · seed {brief["seed"]}</small>',
              f'<h1>{escape(brief["title"])}</h1>',graph_html(doc)]
    if previous:
        output.append('<div>Gold highlights show what changed from the original.</div>')
    for k in MODES[brief["mode"]]:
        output.append(f'<article><div><small>{NAMES[k]}</small>'+paragraph(k,parts[k]))
        key = "local.response."+k
        if key in related:
            output.append(paragraph(key,related[key],"response"))
        output.append('</div></article>')
    output.append('<h3>Along the trade route</h3>')
    output.extend(paragraph(k,related[k]) for k in TRADE if k in related)
    if "local.incident" in related:
        output.append("<h3>Three communities</h3>")
        for key,title in SECTIONS.items():
            output.append(f'<article><div><small>{title}</small>'+paragraph(key,related[key])+'</div></article>')
    return "".join(output)


def main():
    app = Studio(":memory:")
    original,t = app.preview(create_brief("reed","woven","The Hollow Sea","The coast dwellers"))
    versions = {"Original":render(original,t)}
    for name,key in [("New charter","charter"),("New history","history"),("New geography","shape"),("New market","market"),("New account","maker")]:
        versions[name] = render(*reroll(original,t,key),previous=original)
    versions["Quiet world"] = render(*app.preview(create_brief("fennel","quiet","River House","The ferrymen")))
    app.db.close()
    selectors,sections = [],[]
    for i,(label,body) in enumerate(versions.items()):
        selectors.append(f'<input type=radio name=edition id=e{i} {"checked" if i==0 else ""}><label for=e{i}>{label}</label>')
        sections.append(f'<section id=s{i}>{body}</section>')
    rules = "".join(f'#e{i}:checked~#s{i}{{display:block}}' for i in range(len(versions)))
    html = f"""<!doctype html><html lang=en><meta charset=utf-8><title>Worldbook · Connected worlds</title>
    <meta name=viewport content="width=device-width,initial-scale=1"><style>{STYLE}
    main{{max-width:890px}}section{{display:none;margin-top:16px}}.changed{{background:#ffedb6}}
    input{{position:absolute;opacity:0}}label{{cursor:pointer;display:inline-block;padding:7px 11px;font-size:14px;margin:3px;border:1px solid #bdaf90;border-radius:4px}}
    input:checked+label{{background:#204f46;color:white}}input:focus-visible+label{{outline:3px solid orange}}{rules}
    </style><main><header><strong>Worldbook</strong><small>Connected worlds</small></header>
    <p>Compare five rerolls of the same world, or visit River House. Open the graph to follow the consequences.</p>
    {''.join(selectors)}{''.join(sections)}</main></html>"""
    Path(__file__).resolve().parent.parent.joinpath("Worldbook-samples.html").write_text(html,encoding="utf8")


if __name__ == "__main__":
    main()
