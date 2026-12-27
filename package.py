"""Create both distributions in the parent directory."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parent
with ZipFile(root.parent / "Worldbook.pyz","w",ZIP_DEFLATED) as app, \
     ZipFile(root.parent / "Worldbook-source.zip","w",ZIP_DEFLATED) as source:
    for path in sorted([*root.glob("*.py"), *root.glob("*.svg"), *root.glob("*.md"), *root.glob("catalog/*"), *root.glob("schema/*"), *root.glob("tests/*.py"), *root.glob("design/Phase_38*.md")]):
        if path.suffix not in (".py",".sql",".json",".md",".svg"):
            continue
        name = path.relative_to(root)
        source.write(path,str(name))
        if name.parts[0] not in ("tests","design","package.py","samples.py","install_desktop.py") and path.suffix != ".md":
            app.write(path,str(name))
