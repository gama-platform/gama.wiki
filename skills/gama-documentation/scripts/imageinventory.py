#!/usr/bin/env python3
"""Inventory of the wiki illustrations: what every page references, what is missing, what nothing
references, and which pictures carry evidence of an old or foreign interface.

Pure standard library, so it runs anywhere the repository is checked out.

    python skills/gama-documentation/scripts/imageinventory.py
    python skills/gama-documentation/scripts/imageinventory.py --verdicts .goose/inventory/image-verdicts.md \
           --oscheck tmp/os.txt --check-links --out .goose/inventory/image-register.md

Refs are read from the rendered text: a `![alt](path)` written inside an HTML comment (the
`SCREENSHOT NEEDED` markers quote one on purpose) is not a reference. `--check-links` probes every
external image url, which is how the six dead `github.com/.../assets/...` links of the Preferences page
were found.
"""
import argparse, io, os, re, struct, sys
from collections import defaultdict

SKIP_DIRS = {".git", "tmp", ".goose", ".claude", "skills", "node_modules"}
IMG_EXT = (".png", ".jpg", ".jpeg", ".gif", ".svg", ".pdf")
REF = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")
PLACEHOLDER = re.compile(r"SCREENSHOT NEEDED:\s*(\S+)")
COMMENT = re.compile(r"<!--.*?-->", re.S)


def dimensions(data):
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        try:
            return struct.unpack(">II", data[16:24])
        except Exception:
            return None
    if data[:3] == b"\xff\xd8\xff":
        i = 2
        while i < len(data) - 9:
            if data[i] != 0xFF:
                break
            code = data[i + 1]
            if code in (0xD8, 0x01) or 0xD0 <= code <= 0xD7:
                i += 2
                continue
            seg = struct.unpack(">H", data[i + 2:i + 4])[0]
            if 0xC0 <= code <= 0xCF and code not in (0xC4, 0xC8, 0xCC):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return w, h
            i += 2 + seg
        return None
    if data[:6] in (b"GIF87a", b"GIF89a"):
        return struct.unpack("<HH", data[6:10])
    return None


def visible(text):
    """Blank out comment blocks but keep the line numbering."""
    return COMMENT.sub(lambda m: "\n" * m.group(0).count("\n"), text)


def probe(urls):
    import urllib.error
    import urllib.request
    out = {}
    for u in urls:
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            resp = urllib.request.urlopen(req, timeout=30)
            out[u] = (resp.status, resp.headers.get("Content-Type") or "unknown")
        except urllib.error.HTTPError as exc:
            out[u] = (exc.code, "http error")
        except Exception as exc:
            out[u] = ("ERR", repr(exc)[:48])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--images", default="resources/images")
    ap.add_argument("--out", default="")
    ap.add_argument("--verdicts", default="",
                    help="markdown table | image | verdict | note |, kept under version control")
    ap.add_argument("--oscheck", default="", help="output of oscheck.ps1, to attach FOREIGN/STALE")
    ap.add_argument("--check-links", action="store_true", dest="check_links")
    args = ap.parse_args()
    root = os.path.abspath(args.root)

    verdicts, notes = {}, {}
    if args.oscheck and os.path.exists(args.oscheck):
        for line in io.open(args.oscheck, encoding="utf-8", errors="replace"):
            m = re.match(r"^(FOREIGN|STALE)\s+(\S+)", line.strip())
            if m:
                key = m.group(2).replace("\\", "/")
                key = key[key.find("resources/"):] if "resources/" in key else key
                verdicts.setdefault(key, m.group(1))
    if args.verdicts and os.path.exists(args.verdicts):
        for line in io.open(args.verdicts, encoding="utf-8", errors="replace"):
            m = re.match(r"^\|\s*`?([^|`\s][^|]*?)`?\s*\|\s*([a-z-]+)\s*\|\s*([^|]*?)\s*\|$", line.strip())
            if not m or m.group(1) in ("image", "---") or not m.group(1).startswith("resources/"):
                continue
            img = m.group(1).replace("\\", "/")
            notes[img] = (m.group(2), m.group(3))
            if m.group(2) != "ok":
                verdicts.setdefault(img, m.group(2))

    refs, placeholders, hotlinked = defaultdict(list), [], []
    pages = 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if not name.endswith(".md"):
                continue
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, root).replace("\\", "/")
            pages += 1
            text = io.open(path, encoding="utf-8", errors="replace").read()
            for i, line in enumerate(visible(text).splitlines(), 1):
                for m in REF.finditer(line):
                    alt, url = m.group(1).strip(), m.group(2).strip()
                    if url.startswith("data:"):
                        continue
                    if url.startswith(("http://", "https://")):
                        hotlinked.append((rel, url))
                        continue
                    refs[url.replace("%20", " ")].append((rel, i, alt))
            for i, line in enumerate(text.splitlines(), 1):
                for m in PLACEHOLDER.finditer(line):
                    placeholders.append((rel, i, m.group(1)))

    disk = set()
    for dirpath, dirnames, filenames in os.walk(os.path.join(root, args.images)):
        for name in filenames:
            if name.lower().endswith(IMG_EXT):
                disk.add(os.path.relpath(os.path.join(dirpath, name), root).replace("\\", "/"))

    dead = []
    if args.check_links:
        unique = sorted({u for _p, u in hotlinked})
        statuses = probe(unique)
        for p, u in hotlinked:
            code, ctype = statuses.get(u, ("?", "?"))
            looks_image = str(code) == "200" and (str(ctype).startswith("image/")
                                                 or u.split("?")[0].lower().endswith((".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp")))
            if not looks_image:
                dead.append((u, code, ctype, p))

    missing = sorted(u for u in refs if not os.path.isfile(os.path.join(root, u)))
    orphans = sorted(d for d in disk if d not in refs)
    referenced = sorted(disk - set(orphans))
    reviewed = sum(1 for u in disk if u in notes)

    out = []
    w = out.append
    w("# Register of the wiki illustrations")
    w("")
    w("Generated by `scripts/imageinventory.py`. Regenerate after adding, renaming or removing an image;")
    w("never edit this file by hand, edit `.goose/inventory/image-verdicts.md` instead.")
    w("")
    w("| measure | value |")
    w("|---|---|")
    w("| pages read | %d |" % pages)
    w("| images on disk | %d |" % len(disk))
    w("| images referenced by a page | %d |" % len(referenced))
    w("| referenced but absent | %d |" % len(missing))
    w("| on disk, referenced by nothing | %d |" % len(orphans))
    w("| SCREENSHOT NEEDED markers | %d |" % len(placeholders))
    w("| hotlinked from another site (forbidden) | %d |" % len(hotlinked))
    if args.check_links:
        w("| hotlinked and unreachable | %d |" % len({d[0] for d in dead}))
    w("| flagged FOREIGN/STALE by oscheck or a verdict | %d |" % len(verdicts))
    w("| examined by a human or an agent | %d |" % reviewed)
    w("| still unchecked | %d |" % (len(disk) - reviewed))
    w("")
    if dead:
        w("## External images that cannot be fetched")
        w("")
        w("The page shows a broken image. Mirror the file into `resources/images`, or replace the")
        w("reference by a `SCREENSHOT NEEDED` marker until it can be captured.")
        w("")
        for u, code, ctype, p in sorted(dead):
            w("- `%s` -> %s %s  (in %s)" % (u, code, ctype, p))
        w("")
    if missing:
        w("## Referenced but not in the repository")
        w("")
        for u in missing:
            where = ", ".join("%s:%d" % (pg, l) for pg, l, a in refs[u])
            w("- `%s`  <- %s" % (u, where))
        w("")
    if placeholders:
        w("## SCREENSHOT NEEDED markers (work still to do)")
        w("")
        for p, l, u in placeholders:
            w("- `%s`  (%s:%d)" % (u, p, l))
        w("")
    if orphans:
        w("## On disk, referenced by no page")
        w("")
        for u in orphans:
            w("- `%s`" % u)
        w("")
    if hotlinked:
        w("## Hotlinked from outside the repository")
        w("")
        by = defaultdict(set)
        for p, u in hotlinked:
            by[u].add(p)
        for u in sorted(by):
            w("- %s  (%s)" % (u, ", ".join(sorted(by[u]))))
        w("")
    w("## Per image")
    w("")
    w("`ok`/`reshoot`/... come from the verdict table; `FOREIGN`/`STALE` from oscheck; `unchecked` means")
    w("nobody has looked at the picture yet.")
    w("")
    w("| image | size | verdict | used by | note |")
    w("|---|---|---|---|---|")
    for u in sorted(disk):
        full = os.path.join(root, u.replace("/", os.sep))
        try:
            head = open(full, "rb").read(64 * 1024)
            d = dimensions(head)
        except Exception:
            d = None
        dim = "%dx%d" % d if d else "?"
        used = refs.get(u, [])
        where = ", ".join(sorted({pg for pg, l, a in used})) or "-"
        v = notes.get(u, (verdicts.get(u, ""), ""))[0]
        note = notes.get(u, ("", ""))[1]
        alts = {a for _pg, _l, a in used}
        weak = " ; " .join(sorted(a for a in alts if len(a) < 5))
        if weak:
            note = (note + " " if note else "") + "[weak alt: %s]" % weak
        w("| `%s` | %s | %s | %s | %s |" % (u, dim, v or "unchecked", where, note))
    text = "\n".join(out) + "\n"
    if args.out:
        parent = os.path.dirname(os.path.abspath(args.out))
        if parent:
            os.makedirs(parent, exist_ok=True)
        io.open(args.out, "w", encoding="utf-8", newline="\n").write(text)
    print("pages=%d disk=%d referenced=%d missing=%d orphans=%d placeholders=%d hotlinked=%d "
          "unreachable=%d flagged=%d reviewed=%d unchecked=%d"
          % (pages, len(disk), len(referenced), len(missing), len(orphans), len(placeholders),
             len(hotlinked), len({d[0] for d in dead}), len(verdicts), reviewed, len(disk) - reviewed))
    for u in missing:
        print("MISSING " + u)


if __name__ == "__main__":
    main()
