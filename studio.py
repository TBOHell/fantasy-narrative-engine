"""Run with python3 studio.py. Local, single-author, no network dependencies."""
import argparse
import randomize
import cartography
import compendium
import patterns
import stories
import journal
import gazetteer
import atlas
import themes
import direction
from world import OPTIONS, slots_for
from copy import deepcopy
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
import secrets
import sqlite3
import threading
from urllib.parse import parse_qs
import webbrowser

from repository import Repository, FORMAT, RELEASE
from connections import connections, TRADE
from world import build, create_brief, project, reroll, MODES
from semantics import check

from graph_view import NAMES, graph_html, history_html
STYLE = """
*{box-sizing:border-box}body{margin:0;color:#213e38;background:#f6f3e9;font:16px/1.5 system-ui}
main{max-width:1180px;margin:auto;padding:30px 4vw}header,article,nav{display:flex;align-items:center;justify-content:space-between;gap:15px}
header{border-bottom:2px solid #234a40;padding-bottom:15px}header strong{font: bold 25px Georgia}
aside{font-size:14px}section{min-width:0;background:#fffdf7;padding:clamp(18px,4vw,44px);border:1px solid #ded8c6;border-radius:5px}
.grid{display:grid;grid-template-columns:310px 1fr;gap:34px;margin-top:28px}
input:not([type=checkbox]),select{display:block;width:100%;padding:9px;background:#fffdf7;border:1px solid #c8c8b4;color:inherit;font:inherit}
label{display:block;margin:12px 0}button{padding:9px 14px;background:#204f46;color:white;border:none;border-radius:4px;font:inherit;cursor:pointer}
button:hover{background:#963f27;color:white}button.small{font-size:13px;padding:6px 10px;background:transparent;border:1px solid #988d75;color:#714328}
button.small:hover{background:#efe5cd}button:disabled{opacity:.45;cursor:default}
h1,p{font-family:Georgia,serif;font-weight:400}h1{font-size:clamp(30px,5vw,52px);line-height:1.1;margin:12px 0}
p{margin:5px 0;font-size:20px;line-height:1.45}article{border-top:1px solid #ded8c6;padding:17px 0}
small,h3{font: bold 11px/1.4 system-ui;text-transform:uppercase;letter-spacing:1.6px;color:#8e4a31}
nav{flex-wrap:wrap;margin:22px 0}summary{cursor:pointer}pre{overflow:auto;max-height:390px;font-size:12px}
a{color:#21564b;overflow-wrap:anywhere}aside button{width:100%;margin-bottom:7px}aside h3{margin-top:26px}
.response{border-left:3px solid #bd9759;padding-left:12px;color:#48655d;font-size:17px;margin-top:10px}details{margin-top:20px}.map{font-size:15px;margin:14px 0 20px;background:#f2efe3;padding:13px 16px;border-radius:4px}
.map summary{font-weight:600}.map details{margin:8px 0}.map div{padding:8px 0}.map ol{list-style:none;padding-left:14px;border-left:2px solid #bd9759}.map li{margin-bottom:10px}
aside summary{font-weight:600}aside details{border-top:1px solid #ccc3ac;padding-top:10px;margin-top:12px}
.threads{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:10px}
.threads label{margin:0;padding:5px;font-size:13px;border:1px solid #d7ceb7;border-radius:5px;cursor:pointer}
.threads label:has(:checked){background:#d4e5d8;border-color:#204f46}
textarea{width:100%;padding:9px;border:1px solid #c8c8b4;background:#fffdf7;font:inherit;resize:vertical}
aside form:has(.era option:checked:not([value=after])) .fall,aside form:has(.fantasy option[value=grounded]:checked) label:has(select[name=price]){display:none}
aside button[value=new]{position:sticky;bottom:8px;box-shadow:0 0 0 4px #f6f3e9}
@media(max-width:740px){.grid{display:flex;flex-direction:column}article{align-items:start;flex-direction:column}main{padding:16px}}
"""


class Studio:
    def __init__(self, path):
        self.db = Repository(path, lambda command:"local-author")
        self.token = secrets.token_urlsafe()
        self.drafts = {}

    def preview(self, brief):
        blank = dict(format=FORMAT,release=RELEASE,project=secrets.token_hex(12),
                     revision="preview",record_snapshot=[],fact_role=[],record_link=[])
        return build(blank,brief)

    def action(self, form):
        check(secrets.compare_digest(form["token"],self.token), "invalid form")
        action = form["action"]
        if action == "new":
            return self.preview(create_brief(form["seed"],form["mode"],form["title"],
                                             form["people"],"godless" in form,
                                             controls=direction.preferences(form,OPTIONS),
                                             **{k:form[k] for k in themes.CONTROLS if k in form}))
        if action == "open":
            doc = self.db.load(form["project"])
            trace = self.db.trace(doc["project"],doc["revision"])
            check(trace.get("source") == "studio", "not a studio world")
            return doc,trace
        doc, trace = deepcopy(self.drafts[form["draft"]])
        gazetteer.edit(doc,trace,form)
        if action.startswith("toggle."):
            key = action.removeprefix("toggle.")
            data = (trace.get("graph") or {}).get("atlas",{})
            check(key in data.get("goals",[]),"unknown objective")
            atlas.set_status(doc,trace,key,key not in data.get("complete",[]))
            return doc,trace
        if action.startswith("swap.story."):
            return stories.swap(doc,trace,action.removeprefix("swap."))
        if action.startswith("swap."):
            return patterns.swap(doc,trace,action.removeprefix("swap."))
        if action.startswith("play:"):
            _,key,choice=action.split(":")
            return journal.play(doc,trace,key,choice)
        if action == "save":
            project_id = doc["project"]
            if doc["revision"] == "preview":
                self.db.create_from_preview(trace["brief"]["title"],form["draft"],doc,trace)
            elif self.db.export(project_id,doc["revision"]) != doc:
                self.db.edit(project_id,"main",form["draft"],doc,trace=trace)
            del self.drafts[form["draft"]]
            return self.db.load(project_id),trace
        return reroll(doc,trace,action)

    def stage(self, doc, trace):
        key = secrets.token_hex(12)
        if len(self.drafts) >= 100:
            del self.drafts[next(iter(self.drafts))]
        self.drafts[key] = doc,trace
        return key

    def render(self, doc, trace, focus=None):
        key = self.stage(doc,trace)
        brief = trace["brief"]
        saved = doc["revision"] != "preview" and self.db.export(doc["project"],doc["revision"]) == doc
        tag = "Saved · "+doc["revision"][:8] if saved else "Unsaved preview"
        hidden = f'<input type=hidden name=token value="{self.token}">'
        library = "".join(f'<form method=post action="/">{hidden}<input type=hidden name=project value="{escape(pid)}">'
                          f'<button class=small name=action value=open>{escape(title)} · {escape(pid[:5])}</button></form>'
                          for pid,title in self.db.projects())
        atlas_download = (f'<a href="/atlas/{key}" download="world-atlas.html">Download map</a>'
                          if (trace.get("graph") or {}).get("atlas") else "")
        parts = project(doc)
        related = connections(doc)
        def response(slot):
            value = related.get("local.response."+slot)
            return f'<p class="response">{escape(value)}</p>' if value else ""
        trade = ""
        if related:
            trade = '<nav><h3>Along the trade route</h3><button class=small name=action value=market>Reroll market</button></nav>' +"".join(
                f'<p>{escape(related[key])}</p>' for key in TRADE if key in related)
        def reroll_button(k):
            if k in brief["locked"]:
                return "<small>Pinned</small>"
            return f'<button class=small name=action value="{k}" aria-label="Reroll {NAMES[k]}">Reroll</button>'
        articles = "".join(f'<article><div><small>{NAMES[k]}</small><p>{escape(parts[k])}</p>{response(k)}</div>'
                           f'{reroll_button(k)}</article>'
                           for k in slots_for(brief))
        options = "".join(f'<option {"selected" if brief["mode"]==m else ""} value="{m}">{m.title()}</option>' for m in MODES)
        detail = escape(json.dumps(trace,indent=2,ensure_ascii=False))
        return f"""<!doctype html><html lang=en><meta charset=utf-8>
        <meta name=viewport content="width=device-width,initial-scale=1"><title>Worldbook · {escape(brief["title"])}</title>
        <style>{STYLE}{randomize.STYLE}{cartography.STYLE}</style><main><header><strong>Worldbook</strong><small>Fantasy narrative engine</small></header>
        <div class=grid><aside><h3>World controls</h3><form id=controls method=post action="/">{hidden}
        <button type=button class=all hidden>⚄ Randomize all</button>
        <span class=hint role=status>Roll one setting or all. Pinned details and your written premise stay in place.</span>
        <label>Realm<input name=title required maxlength=80 value="{escape(brief["title"])}"></label>
        <label>Community (plural)<input name=people required maxlength=80 value="{escape(brief["people"])}"></label>
        <label>Brief<select name=mode>{options}</select></label>
        {themes.fields(brief)}{direction.fields(brief,OPTIONS,NAMES)}
        <label>Seed<input name=seed required maxlength=80 value="{escape(brief["seed"])}"></label>
        <label><input type=checkbox name=godless {"checked" if brief["godless"] else ""}> No gods in this realm</label>
        <button name=action value=new>Generate preview</button></form>
        Change the seed for a new set of details. Save before starting another world.
        <h3>Saved worlds</h3>{library or "No worlds saved yet."}</aside>
        <section><small>{tag}</small><h1>{escape(brief["title"])}</h1>
        {escape(brief["mode"].title())} · Seed {escape(brief["seed"])} {"· No gods" if brief["godless"] else ""}
        <form method=post action="/">{hidden}<input type=hidden name=draft value="{key}">
        <nav><button name=action value=save {"disabled" if saved else ""}>Save revision</button>
        {atlas_download}<a href="/compile/{key}" download="world-book.html" title="Every story, place, event, map and detail in one document">Compile all</a><a href="/export/{key}" download="world.json">Export JSON</a></nav>{cartography.panel(doc,trace,focus)}{themes.panel(doc,brief)}{direction.panel(doc,brief)}{graph_html(doc)}{articles}{trade}{history_html(related)}</form>
        <details><summary>Generation trace</summary><pre>{detail}</pre></details></section></div></main><script src="/controls.js"></script></html>"""


class Handler(BaseHTTPRequestHandler):
    def send_data(self, data, status=200, mime="text/html"):
        raw = data.encode()
        self.send_response(status)
        self.send_header("Content-Type",mime+"; charset=utf-8")
        self.send_header("Content-Security-Policy","default-src 'none'; img-src data:; script-src 'self'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'")
        self.send_header("Cache-Control","no-store")
        self.send_header("Content-Length",str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def log_message(self,*args):
        pass

    def do_GET(self):
        app = self.server.app
        if self.headers.get("Host") != self.server.host:
            return self.send_error(403)
        if self.path == "/controls.js":
            self.send_data(randomize.SCRIPT+"\n"+cartography.SCRIPT,mime="text/javascript")
        elif self.path == "/after":
            brief = create_brief("cinder","woven","The Shattered Crown","The lantern keepers",**themes.EXAMPLE)
            self.send_data(app.render(*app.preview(brief)))
        elif self.path == "/":
            self.send_data(app.render(*app.preview(create_brief("reed","woven","The Hollow Sea","The coast dwellers"))))
        elif self.path.startswith("/atlas/") and self.path[7:] in app.drafts:
            doc,trace=self.server.app.drafts[self.path[7:]]
            if not (trace.get("graph") or {}).get("atlas"):
                return self.send_error(404)
            self.send_data(cartography.standalone(doc,trace,STYLE))
        elif self.path.startswith("/compile/") and self.path[9:] in app.drafts:
            doc,trace=app.drafts[self.path[9:]]
            self.send_data(compendium.page(doc,trace,cartography.pictures(doc,trace),cartography.STYLE))
        elif self.path.startswith("/export/") and self.path[8:] in app.drafts:
            doc,trace = app.drafts[self.path[8:]]
            self.send_data(json.dumps(dict(snapshot=doc,trace=trace),indent=2),mime="application/json")
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path != "/" or self.headers.get("Host") != self.server.host:
            return self.send_error(403)
        app = self.server.app
        try:
            size = int(self.headers.get("Content-Length","0"))
            check(0 < size <= 18000000, "bad form length")
            data = parse_qs(self.rfile.read(size).decode(),max_num_fields=512)
            form = {k:v[0] for k,v in data.items()}
            doc,trace = app.action(form)
            target=form.get("focus")
            if form["action"].startswith("toggle."):
                goal=form["action"].removeprefix("toggle.")
                target=next(r["to_record_id"] for r in doc["record_link"]
                            if r["from_record_id"]==goal and r["link_kind"]=="targets")
            self.send_data(app.render(doc,trace,target))
        except (KeyError,ValueError,sqlite3.IntegrityError) as exc:
            self.send_data(f'<p>Could not apply this change. {escape(str(exc))}</p><a href="/">Reopen studio</a>',409)


def serve(path,port=0):
    server = HTTPServer(("127.0.0.1",port),Handler)
    server.host = "127.0.0.1:"+str(server.server_port)
    server.app = Studio(path)
    return server


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--db",default=str(Path.home() / "worldbook.sqlite3"))
    parser.add_argument("--port",type=int,default=0)
    parser.add_argument("--no-browser",action="store_true")
    args = parser.parse_args()
    with serve(args.db,args.port) as server:
        url = "http://"+server.host+"/"
        print("Worldbook",url,"· Ctrl+C to stop",flush=True)
        if not args.no_browser:
            threading.Timer(.3,webbrowser.open,args=[url]).start()
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
        finally:
            server.app.db.close()
