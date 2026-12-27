"""Install a user-local Linux launcher pointing to this source directory."""
from pathlib import Path
from sys import executable
from PyQt6 import QtWidgets
from PIL import ImageQt


def install():
    root=Path(__file__).resolve().parent
    shortcut=f"""[Desktop Entry]
Type=Application
Name=Worldbook
Comment=Explore and write a local fantasy world
Exec="{executable}" "{root / 'desktop.py'}"
Icon={root / 'worldbook.svg'}
Terminal=false
Categories=Office;Graphics;
StartupNotify=true
"""
    for folder in (Path.home()/".local/share/applications",Path.home()/"Desktop"):
        if folder.name=="Desktop" and not folder.is_dir():
            continue
        folder.mkdir(parents=True,exist_ok=True)
        path=folder/"worldbook.desktop"
        if path.exists() and "Comment=Explore and write a local fantasy world" not in path.read_text():
            raise FileExistsError(path)
        path.write_text(shortcut)
        path.chmod(0o755)
        print(path)


if __name__=="__main__":
    install()
