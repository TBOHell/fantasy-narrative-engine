"""Install user-local Linux launchers pointing to this source directory."""
from pathlib import Path
from sys import executable
from PyQt6 import QtWidgets
from PIL import ImageQt

LAUNCHERS=(("worldbook","Worldbook","Explore and write a local fantasy world","desktop.py","worldbook.svg","Office;Graphics;"),
           ("worldbook-traveler","Traveler","A text story in a world nobody has seen","desktop_traveler.py","traveler.svg","Game;AdventureGame;"))


def install():
    root=Path(__file__).resolve().parent
    for file,name,comment,program,icon,kinds in LAUNCHERS:
        shortcut=f"""[Desktop Entry]
Type=Application
Name={name}
Comment={comment}
Exec="{executable}" "{root / program}"
Icon={root / icon}
Terminal=false
Categories={kinds}
StartupNotify=true
"""
        for folder in (Path.home()/".local/share/applications",Path.home()/"Desktop"):
            if folder.name=="Desktop" and not folder.is_dir():
                continue
            folder.mkdir(parents=True,exist_ok=True)
            path=folder/(file+".desktop")
            if path.exists() and "Comment="+comment not in path.read_text():
                raise FileExistsError(path)
            path.write_text(shortcut)
            path.chmod(0o755)
            print(path)


if __name__=="__main__":
    install()
