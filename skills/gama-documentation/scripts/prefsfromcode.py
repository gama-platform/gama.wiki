"""Extract the catalogue of Gama preferences from GamaPreferences.java.

The preferences dialog is built from this file, so it is the reference against which the Preferences
page of the wiki has to be checked: pane, group, label, and the flags that say whether an option is
hidden from the UI, absent from the player, and readable from GAML.

    python scripts/prefsfromcode.py [path/to/GamaPreferences.java] > preferences-catalogue.md

Names are resolved by the closest declaration above the option, because the file nests one class per
pane and each of them redeclares NAME, TESTS, and so on.
"""
import io, re, sys, os
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
DEFAULT = os.path.join("tmp", "gama", "gama.api", "src", "gama", "api", "utils", "prefs",
                       "GamaPreferences.java")
path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT
if not os.path.exists(path):
    print("NO_FILE %s  (pass the path to a checkout of gama-platform/gama)" % path)
    sys.exit(1)
src = io.open(path, encoding="utf-8", errors="replace").read()

DECL = re.compile(r'String\s+([A-Z_0-9]{2,})\s*=\s*"((?:[^"\\]|\\.)*)"')


def resolve(token, pos):
    """Value of a constant (or a Class.CONSTANT) as declared closest above pos."""
    if token is None:
        return ""
    token = token.strip()
    if token.startswith('"') and token.endswith('"'):
        return token[1:-1]
    name = token.split(".")[-1]
    if name == "NAME" and "." in token:
        cls = token.split(".")[-2]
        m = re.search(r'class\s+' + re.escape(cls) + r'\b[\s\S]{0,6000}?String\s+NAME\s*=\s*"([^"]+)"', src)
        if m:
            return m.group(1)
    best = None
    for m in DECL.finditer(src, 0, pos):
        if m.group(1) == name:
            best = m.group(2)
    if best is not None:
        return best
    # the constant may be declared below the option: fall back to the first declaration anywhere
    for m in DECL.finditer(src):
        if m.group(1) == name:
            return m.group(2)
    return name if name != "NAME" else "?"


rows, seen = [], set()
for m in re.finditer(r'\bcreate\(', src):
    i, depth = m.end(), 1
    while i < len(src) and depth:
        c = src[i]
        if c == '"':
            i += 1
            while i < len(src) and src[i] != '"':
                if src[i] == "\\":
                    i += 1
                i += 1
        elif c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
            if depth == 0:
                break
        i += 1
    body, tail = src[m.end():i], src[i:i + 300]
    strings = re.findall(r'"((?:[^"\\]|\\.)*)"', body)
    key = label = None
    for s in strings:
        if key is None:
            key = s
        elif label is None:
            label = s
            break
    if not key or not label or len(label) < 3:
        continue
    if key in seen:
        continue
    seen.add(key)
    inp = re.search(r'\.in\(\s*([A-Za-z_0-9.]+)\s*(?:,\s*([A-Za-z_0-9.]+|"([^"]*)"))?\s*\)', tail)
    pane = group = ""
    if inp:
        pane = resolve(inp.group(1), m.start())
        group = resolve(inp.group(2) or inp.group(3), m.start())
    flags = " ".join(x for x in (".hidden()" in tail and "hidden",
                                 ".inPlayer(false)" in tail and "player",
                                 re.search(r'IType\.\w+\s*,\s*true\s*\)', body) and "gaml" or "") if x)
    rows.append((pane or "?", group or "", key, label, flags))

rows.sort(key=lambda r: (r[0], r[1], r[3]))
print("| pane | group | key | label | flags |")
print("|---|---|---|---|---|")
for pane, group, key, label, flags in rows:
    print("| %s | %s | `%s` | %s | %s |" % (pane, group, key, label.replace("|", "/"), flags))
print()
print("total: %d" % len(rows))
print("panes: %s" % dict(Counter(r[0] for r in rows)))
