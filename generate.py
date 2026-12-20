#!/usr/bin/python3 -I
"""generate.py [--color blue] [--out DIR]: builds the icon theme Papirus-Tabler.

It inherits Papirus-Dark and redraws every named folder (folder-documents, folder-music...) as the
Papirus folder with a Tabler symbol on its front, where Papirus has its own small glyph.
Symbol paths: Tabler Icons (MIT), taken from Cromaleta's Tabler.txt (id|name|outline|filled)."""
import argparse, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAPIRUS = "/usr/share/icons/Papirus-Dark/64x64/places"
GLYPH = "#1d344f"  # the colour Papirus draws its own glyphs in

# folder-<name> -> Tabler id
MAP = {
    "documents": "file-text", "text": "file-text", "txt": "file-text", "notes": "notebook",
    "downloads": "download", "download": "download", "music": "music", "sound": "volume",
    "pictures": "photo", "picture": "photo", "images": "photo", "image": "photo",
    "photos": "photo", "photo": "photo", "camera": "camera", "videos": "video", "video": "video",
    "desktop": "device-desktop", "code": "code", "development": "code", "html": "code",
    "script": "terminal", "git": "git-branch", "games": "device-gamepad", "projects": "blocks",
    "templates": "layout", "public": "world", "publicshare": "share", "books": "books",
    "bookmark": "bookmark", "bookmarks": "bookmark", "mail": "mail", "home": "home",
    "favorites": "star", "important": "alert-triangle", "recent": "clock", "temp": "hourglass",
    "private": "lock", "locked": "lock", "encrypted": "lock", "decrypted": "lock",
    "unlocked": "lock", "cloud": "cloud", "network": "network", "remote": "server",
    "root": "shield", "backup": "archive", "applications": "package", "print": "printer",
    "tar": "file-zip", "systemd": "settings", "vbox": "box", "snap": "box", "sync": "share",
    "activities": "bolt", "cd": "disc", "torrent": "download", "linux": "terminal",
}

# icons that are not called folder-*, but are folders in the file manager's side list
EXTRA = {"user-desktop": "device-desktop", "user-home": "home"}

# folder icons drawn as Cromaleta designs (previews of its community packs, MIT, 256 px PNG):
# file under designs/ (without .png) -> the icon names it takes
DESIGNS = {
    "volcanic-magma": "folder-3d",
    "physics": "folder-unity",
    "projects": "folder-projects",
    "photos": "folder-photos folder-photo folder-camera",
    "instant-photo": "folder-pictures folder-picture folder-images folder-image",
    "music": "folder-music folder-sound",
    "video": "folder-videos folder-video",
    "code": "folder-code folder-development folder-html folder-script folder-linux",
    "branches": "folder-git",
    "blueprint-grid": "folder-desktop user-desktop",
    "gaming": "folder-games",
    "cutouts": "folder-templates",
    "gifts": "folder-public folder-publicshare",
    "reading": "folder-books",
    "notebook": "folder-bookmark folder-bookmarks",
    "tasks": "folder-notes",
    "documents": "folder-documents folder-text folder-txt",
    "mail": "folder-mail",
    "home": "folder-home user-home",
    "favorites": "folder-favorites",
    "alerts": "folder-important",
    "day-calendar": "folder-recent folder-activities",
    "brushed-titanium": "folder-temp",
    "security": "folder-private folder-locked folder-encrypted folder-decrypted folder-unlocked folder-root",
    "cloud": "folder-cloud",
    "systems": "folder-network folder-systemd",
    "databases": "folder-remote",
    "archive": "folder-backup folder-tar",
    "tools": "folder-applications",
    "invoices": "folder-print",
    "stellar-nebula": "folder-vbox folder-snap",
    "aurora": "folder-sync",
    "podcast": "folder-cd",
    "downloads": "folder-download folder-downloads folder-torrent",
}

def load_tabler():
    out = {}
    for line in open(os.path.join(HERE, "tabler.txt"), encoding="utf-8"):
        parts = line.rstrip("\n").split("|")
        if len(parts) == 4:
            out[parts[0]] = (parts[2], parts[3])
    return out

def glyph(outline, filled):
    # Tabler is a 24x24 grid; 0.8 makes ~19 px, centred on the front of the folder (32, 39)
    g = '<g transform="translate(22.4 29.4) scale(0.8)" fill="none" stroke="%s" stroke-width="2" ' \
        'stroke-linecap="round" stroke-linejoin="round">' % GLYPH
    if outline:
        g += '<path d="%s"/>' % outline
    elif filled:
        g += '<path d="%s" fill="%s" stroke="none"/>' % (filled, GLYPH)
    return g + "</g>\n"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--color", default="blue")
    ap.add_argument("--out", default=os.path.expanduser("~/.local/share/icons/Papirus-Tabler"))
    a = ap.parse_args()
    base_path = os.path.realpath(os.path.join(PAPIRUS, "folder-%s.svg" % a.color))
    if not os.path.exists(base_path):
        sys.exit("no Papirus folder colour %r in %s" % (a.color, PAPIRUS))
    base = open(base_path, encoding="utf-8").read()
    if "</svg>" not in base:
        sys.exit("unexpected Papirus folder file: " + base_path)
    tabler = load_tabler()
    places = os.path.join(a.out, "places")
    os.makedirs(places, exist_ok=True)
    made = 0
    wanted = {"folder-" + n: t for n, t in MAP.items()}
    wanted.update(EXTRA)
    for name, tid in sorted(wanted.items()):
        if tid not in tabler:
            print("skip %s: no Tabler symbol %r" % (name, tid), file=sys.stderr)
            continue
        svg = base.replace("</svg>", glyph(*tabler[tid]) + "</svg>")
        open(os.path.join(places, "%s.svg" % name), "w", encoding="utf-8").write(svg)
        made += 1
    open(os.path.join(a.out, "index.theme"), "w").write(
        "[Icon Theme]\nName=Papirus-Tabler\nComment=Papirus folders with Tabler symbols\n"
        "Inherits=Papirus-Dark\nDirectories=places\n\n"
        "[places]\nSize=64\nMinSize=16\nMaxSize=512\nContext=Places\nType=Scalable\n")
    print("%d folder icons in %s" % (made, a.out))
    designs(os.path.join(os.path.dirname(a.out.rstrip("/")), "Papirus-Cromaleta"))

def designs(out):
    """Papirus-Cromaleta: the Tabler theme, with Cromaleta's designs where there is one."""
    import glob, shutil
    places = os.path.join(out, "places")
    shutil.rmtree(places, ignore_errors=True)
    os.makedirs(places)
    n = 0
    for design, names in DESIGNS.items():
        src = glob.glob(os.path.join(HERE, "designs", design + ".png"))
        if not src:
            sys.exit("missing design " + design)
        for name in names.split():
            shutil.copyfile(src[0], os.path.join(places, name + ".png"))
            n += 1
    open(os.path.join(out, "index.theme"), "w").write(
        "[Icon Theme]\nName=Papirus-Cromaleta\nComment=Papirus folders with Cromaleta designs and Tabler symbols\n"
        "Inherits=Papirus-Tabler\nDirectories=places\n\n"
        "[places]\nSize=256\nMinSize=16\nMaxSize=256\nContext=Places\nType=Scalable\n")
    print("%d folder icons in %s" % (n, out))

main()
