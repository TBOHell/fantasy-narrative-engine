"""Single-file Worldbook launcher."""
import runpy
import sys

if "--desktop" in sys.argv:
    sys.argv.remove("--desktop")
    runpy.run_module("desktop",run_name="__main__")
elif "--browser" in sys.argv:
    sys.argv.remove("--browser")
    runpy.run_module("studio",run_name="__main__")
else:
    runpy.run_module("play",run_name="__main__")
