#!/usr/bin/env python3
"""Inventory of the wiki illustrations: what every page references, what is missing, what nothing
references, and which pictures carry evidence of an old or foreign interface.

Pure standard library, so it runs anywhere the repository is checked out.

    python scripts/imageinventory.py                      # from the repository root
    python scripts/imageinventory.py --out tmp/inventory.md --oscheck tmp/os-all.txt

It reads the pages, not the pixels, except for the image dimensions (PNG/JPEG/GIF headers). The
--oscheck option merges the output of scripts/oscheck.ps1 (Windows only) to attach a verdict to each
image; without it every image is left "unchecked" and must be looked at.
"""
import argparse, io, os, re, struct, sys
from collections import defaultdict

SKIP_DIRS = {".git", "tmp", ".goose", ".claude", "skills", "node_modules"}
IMG_EXT = (".png", ".jpg", ".jpeg", ".gif", ".svg", ".pdf")
REF = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)")
PLACEHOLDER = re.compile(r"SCREENSHOT NEEDED:\s*(\S+)")


def dimensions(path):
    try:
        with open(path, "rb") as f:
            head = f.read(34)
            if head[:8] == b"\x89PNG\r\n\x1a\n":
                w, h = struct.unpack(">II", head[16:24])
                return w, h
            if head[:3] == b"\xff\xd8\xff":
                f.seek(2)
                while True:
                    marker = f.read(2)
                    if len(marker) < 2 or marker[0] != 0xFF:
                        return None
                    code = marker[1]
                    if code in (0xD8, 0x01) or 0xD0 <= code <= 0xD7:
                        continue
                    size = struct.unpack(">H", f.read(2))[0]
                    if 0xC0 <= code <= 0xCF and code not in (0xC4, 0xC8, 0xCC):
                        f.read(1)
                        h, w = struct.unpack(">HH", f.read(4))
                        return w, h
                    f.seek(size - 2, 1)
            if head[:6] in (b"GIF87a", b"GIF89a"):
                w, h = struct.unpack("<HH", head[6:10])
                return w, h
    except Exception:
        return None
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--images", default="resources/images")
    ap.add_argument("--out", default="")
    ap.add_argument("--oscheck", default="")
    ap.add_argument("--verdicts", default="",
                    help="markdown table | image | verdict | note | kept under version control")
    args = ap.parse_args()
    root = os.path.abspath(args.root)

    verdicts = {}
    if args.oscheck and os.path.exists(args.oscheck):
        for line in io.open(args.oscheck, encoding="utf-8", errors="replace"):
            m = re.match(r"^(FOREIGN|STALE)\s+(\S+)", line.strip())
            if m:
                key = m.group(2).replace("\\", "/")
                key = key[key.find("resources/"):] if "resources/" in key else key
                if verdicts.get(key) != "FOREIGN":
                    verdicts[key] = m.group(1)

    notes = {}
    if args.verdicts and os.path.exists(args.verdicts):
        for line in io.open(args.verdicts, encoding="utf-8", errors="replace"):
            m = re.match(r"^\|\s*`?([^|`\s][^|]*?)`?\s*\|\s*([a-z-]+)\s*\|\s*([^|]*?)\s*\|$", line.strip())
            if not m or m.group(1) in ("image", "---"):
                continue
            img, verdict, note = m.group(1).replace("\\", "/"), m.group(2), m.group(3)
            if not img.startswith("resources/"):
                continue
            notes[img] = (verdict, note)
            if verdict not in ("ok", "") and verdicts.get(img) != "FOREIGN":
                verdicts[img] = verdict

    refs = defaultdict(list)          # image -> [(page, line, alt)]
    placeholders = []                 # (page, line, path)
    pages = 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if not name.endswith(".md"):
                continue
            p = os.path.join(dirpath, name)
            rel = os.path.relpath(p, root).replace("\\", "/")
            pages += 1
            for i, line in enumerate(io.open(p, encoding="utf-8", errors="replace"), 1):
                for m in REF.finditer(line):
                    alt, url = m.group(1).strip(), m.group(2).strip()
                    if url.startswith(("http://", "https://", "data:")):
                        continue
                    refs[url.replace("%20", " ")].append((rel, i, alt))
                for m in PLACEHOLDER.finditer(line):
                    placeholders.append((rel, i, m.group(1)))

    disk = set()
    for dirpath, dirnames, filenames in os.walk(os.path.join(root, args.images)):
        for name in filenames:
            if name.lower().endswith(IMG_EXT):
                disk.add(os.path.relpath(os.path.join(dirpath, name), root).replace("\\", "/"))

    missing = sorted(u for u in refs if u not in disk)
    orphans = sorted(d for d in disk if d not in refs)
    referenced = sorted(disk - set(orphans))
    hotlinked = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if name.endswith(".md"):
                for line in io.open(os.path.join(dirpath, name), encoding="utf-8", errors="replace"):
                    for m in re.finditer(r"!\[[^\]]*\]\((https?://[^)\s]+)\)", line):
                        hotlinked.append((os.path.relpath(os.path.join(dirpath, name), root).replace("\\", "/"), m.group(1)))

    alt_by_image = {}
    out = []
    w = out.append
    w("# Inventory of the wiki illustrations")
    w("")
    w("Generated by `scripts/imageinventory.py`; regenerate after adding, renaming or removing an image.")
    w("")
    w("| measure | value |")
    w("|---|---|")
    w("| pages read | %d |" % pages)
    w("| images on disk | %d |" % len(disk))
    w("| images referenced | %d |" % len(referenced))
    w("| referenced but absent | %d |" % len(missing))
    w("| on disk, referenced by nothing | %d |" % len(orphans))
    w("| SCREENSHOT NEEDED markers | %d |" % len(placeholders))
    w("| images hotlinked from another site | %d |" % len(hotlinked))
    w("| flagged foreign/stale by oscheck | %d |" % len(verdicts))
    reviewed = sum(1 for u in disk if u in notes)
    w("| looked at by a human or an agent | %d |" % reviewed)
    w("| still unchecked | %d |" % (len(disk) - reviewed))
    w("")
    if missing:
        w("## Referenced but not in the repository")
        w("")
        for u in missing:
            where = ", ".join("%s:%d" % (p, l) for p, l, a in refs[u])
            w("- `%s`  <- %s" % (u, where))
        w("")
    if placeholders:
        w("## SCREENSHOT NEEDED markers")
        w("")
        for p, l, u in placeholders:
            w("- `%s` (%s:%d)" % (u, p, l))
        w("")
    if orphans:
        w("## On disk, referenced by no page")
        w("")
        for u in orphans:
            w("- `%s`" % u)
        w("")
    if hotlinked:
        w("## Hotlinked from outside the repository (to mirror into resources/images)")
        w("")
        by = defaultdict(set)
        for p, u in hotlinked:
            by[u].add(p)
        for u in sorted(by):
            w("- %s  (%s)" % (u, ", ".join(sorted(by[u]))))
        w("")
    w("## Per image")
    w("")
    w("Verdicts marked ok/reshoot/... come from the file passed to --verdicts (kept under version")
    w("control); FOREIGN and STALE come from oscheck; unchecked means nobody has looked at it yet.")
    w("")
    w("| image | size | verdict | used by | note |")
    w("|---|---|---|---|---|")
    for u in sorted(disk):
        full = os.path.join(root, u.replace("/", os.sep))
        d = dimensions(full)
        dim = "%dx%d" % d if d else "?"
        v = verdicts.get(u, "")
        note = notes.get(u, ("", ""))[1]
        used = refs.get(u, [])
        alt = used[0][2] if used else "(orphan)"
        where = ", ".join(sorted({p for p, l, a in used})) or "-"
        w("| `%s` | %s | %s | %s | %s |" % (u, dim, v or "unchecked", where, note))
        if alt and len(alt) < 4:
            w("|   |   | WEAK ALT | %s |" % alt)
    text = "\n".join(out) + "\n"
    if args.out:
        parent = os.path.dirname(os.path.abspath(args.out))
        if parent:
            os.makedirs(parent, exist_ok=True)
        io.open(args.out, "w", encoding="utf-8", newline="\n").write(text)
    print("pages=%d disk=%d referenced=%d missing=%d orphans=%d placeholders=%d hotlinked=%d flagged=%d reviewed=%d unchecked=%d"
          % (pages, len(disk), len(referenced), len(missing), len(orphans), len(placeholders), len(hotlinked), len(verdicts), reviewed, len(disk) - reviewed))
    for u in missing:
        print("MISSING " + u)


if __name__ == "__main__":
    main()
