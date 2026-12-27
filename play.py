"""Offline terminal interface. Run python3 play.py --help."""
from argparse import ArgumentParser
import json
import themes
import direction
from world import slots_for
from pathlib import Path
import sqlite3
from chronicle import SECTIONS
from connections import connections, TRADE
from studio import Studio
from graph_view import graph_text, NAMES
from world import MODES, create_brief, project


def show(doc,trace):
    brief = trace["brief"]
    print(f'\n{brief["title"]} · {brief["mode"]} · seed {brief["seed"]}')
    if brief["godless"]:
        print("No gods in this realm.")
    for key,line in themes.render(doc).items():
        print(f"  {themes.LABELS[key]} — {line}")
    for label,line in direction.display(doc,brief):
        print(f"  {label} — {line}")
    text = project(doc)
    related = connections(doc)
    for key in slots_for(brief):
        print(f'  [{key}] {NAMES[key]} — {text[key]}')

        if "local.response."+key in related:
            print("      ↳",related["local.response."+key])
    if related:
        print("\n[market] Along the trade route")
        for key in TRADE:
            if key in related:
                print("  "+related[key])
    if "local.incident" in related:
        print("\n[history] Three communities")
        for key,title in SECTIONS.items():
            if key == "local.reform":
                print("\n[charter] Present charter")
            if key in related:
                print(f"  {title} — {related[key]}")


def run(app,args):
    def act(action, **data):
        return app.action(dict(token=app.token,action=action,**data))
    if args.list:
        for key,label in app.db.projects():
            print(key,label)
        return
    if args.open:
        doc,trace = act("open",project=args.open)
    else:
        doc,trace = app.preview(create_brief(args.seed,args.mode,args.title,args.people,args.godless,
            **{key:getattr(args,key) for key in themes.CONTROLS}))
    for slot in args.reroll:
        doc,trace = act(slot,draft=app.stage(doc,trace))
    def save(doc,trace):
        if doc["revision"] != "preview" and app.db.trace(doc["project"],doc["revision"]) == trace:
            return doc,trace
        doc,trace = act("save",draft=app.stage(doc,trace))
        print("Saved project",doc["project"],"revision",doc["revision"])
        return doc,trace
    if args.save:
        doc,trace = save(doc,trace)
    if args.export:
        with args.export.open("x",encoding="utf8") as f:
            json.dump(dict(snapshot=doc,trace=trace),f,indent=2,ensure_ascii=False)
    show(doc,trace)
    if args.once:
        return
    while True:
        try:
            command = input("\nType a bracketed key to reroll, or save / graph / trace / quit > ").strip()
        except (EOFError,KeyboardInterrupt):
            return
        if command == "quit":
            return
        if command == "save":
            doc,trace = save(doc,trace)
        elif command == "graph":
            print(*graph_text(doc),sep="\n")
        elif command == "trace":
            print(json.dumps(trace,indent=2))
        elif command in trace["brief"]["locked"]:
            print("This detail is pinned.")
        elif (command in trace["brief"]["turns"] or
              (command in ("history","charter") and trace["brief"].get("chronicle")) or
              (command == "market" and trace["brief"].get("connections"))):
            doc,trace = act(command,draft=app.stage(doc,trace))
            show(doc,trace)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--db",default=str(Path.home() / "worldbook.sqlite3"))
    parser.add_argument("--mode",choices=MODES,default="woven")
    parser.add_argument("--seed",default="reed")
    parser.add_argument("--title",default="The Hollow Sea")
    parser.add_argument("--people",default="The coast dwellers")
    parser.add_argument("--godless",action="store_true")
    parser.add_argument("--list",action="store_true")
    parser.add_argument("--open",metavar="PROJECT")
    parser.add_argument("--reroll",action="append",default=[])
    parser.add_argument("--save",action="store_true")
    parser.add_argument("--once",action="store_true",help="skip interactive prompt")
    parser.add_argument("--export",type=Path,help="write a new JSON file")
    for key,(label,values) in themes.CONTROLS.items():
        parser.add_argument("--"+key,choices=values,default=themes.DEFAULTS[key],help=label)
    args = parser.parse_args()
    app = Studio(args.db)
    try:
        run(app,args)
    except (KeyError,ValueError,sqlite3.Error,OSError) as error:
        parser.error(str(error))
    finally:
        app.db.close()
