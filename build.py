#!/usr/bin/env python3
"""Derive data/manifest.json and standalone.html from the content/ + figures/ sources.
Source of truth is the .md files and SVGs; this file only generates derived artifacts.
Run from the repo root:  python build.py"""
import os, re, json, glob, sys

ROOT = os.path.dirname(os.path.abspath(__file__))

BOOKS = [
 (1,"I","Plane geometry · congruence · Pythagoras",48),
 (2,"II","Geometric algebra",14),
 (3,"III","Circles",37),
 (4,"IV","Inscribed & circumscribed figures",16),
 (5,"V","Theory of proportion (Eudoxus)",25),
 (6,"VI","Similar figures",33),
 (7,"VII","Number theory I",39),
 (8,"VIII","Continued proportions",27),
 (9,"IX","Number theory II",36),
 (10,"X","Incommensurables — the monster",115),
 (11,"XI","Solid geometry",39),
 (12,"XII","Method of exhaustion",18),
 (13,"XIII","The five Platonic solids",18),
]
N2R = {b[0]: b[1] for b in BOOKS}

def parse_front(text):
    fm = {}
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    body = text
    if m:
        for line in m.group(1).split("\n"):
            if ":" in line:
                k, v = line.split(":", 1)
                fm[k.strip()] = v.strip()
        body = m.group(2)
    return fm, body

def parse_deps(s):
    s = (s or "").strip().lstrip("[").rstrip("]").strip()
    return [d.strip() for d in s.split(",") if d.strip()] if s else []

def main():
    print("Building derived artifacts from content/ + figures/")

    books = [{"n": n, "roman": r, "title": t, "count": c} for (n, r, t, c) in BOOKS]
    props, order, files, figures = {}, {}, {}, {}

    # foundations
    f_path = os.path.join(ROOT, "content", "foundations.md")
    have_found = os.path.exists(f_path)
    if have_found:
        files["foundations"] = open(f_path, encoding="utf-8").read()
        print("  [+] foundations.md")

    # propositions, grouped by book dir
    md_paths = sorted(glob.glob(os.path.join(ROOT, "content", "book-*", "*.md")))
    for p in md_paths:
        text = open(p, encoding="utf-8").read()
        fm, _ = parse_front(text)
        pid = fm.get("id") or os.path.splitext(os.path.basename(p))[0]
        roman = pid.split("-")[0]
        meta = {"title": fm.get("title", ""), "type": fm.get("type", ""),
                "status": fm.get("status", "todo"), "deps": parse_deps(fm.get("deps"))}
        if fm.get("figure"):
            meta["figure"] = fm["figure"]
            meta["figcap"] = fm.get("figcap", "")
        props[pid] = meta
        order.setdefault(roman, []).append(pid)
        files[pid] = text
    # order props numerically within each book
    for r in order:
        order[r].sort(key=lambda x: int(x.split("-")[1]))

    counts = {r: len(order.get(r, [])) for r in order}
    print(f"  [+] {len(props)} propositions across {len(order)} book(s): " +
          ", ".join(f"{r}:{counts[r]}" for r in sorted(counts, key=lambda r:[b[0] for b in BOOKS if b[1]==r][0])))

    # figures
    for s in sorted(glob.glob(os.path.join(ROOT, "figures", "*.svg"))):
        figures[os.path.basename(s)] = open(s, encoding="utf-8").read()
    print(f"  [+] {len(figures)} figure(s)")

    manifest = {"books": books, "order": order, "props": props, "foundations": have_found}
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    with open(os.path.join(ROOT, "data", "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1, ensure_ascii=False)
    print("  [+] data/manifest.json")

    # standalone: inline css + js + data into index.html
    index = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    css = open(os.path.join(ROOT, "css", "theme.css"), encoding="utf-8").read()
    appjs = open(os.path.join(ROOT, "js", "app.js"), encoding="utf-8").read()
    inline = {"manifest": manifest, "files": files, "figures": figures}
    blob = "<script>window.__INLINE__=" + json.dumps(inline, ensure_ascii=False) + ";</script>\n"

    standalone = index.replace(
        '<link rel="stylesheet" href="css/theme.css">',
        "<style>\n" + css + "\n</style>")
    standalone = standalone.replace(
        '<script src="js/app.js"></script>',
        blob + "<script>\n" + appjs + "\n</script>")
    with open(os.path.join(ROOT, "standalone.html"), "w", encoding="utf-8") as f:
        f.write(standalone)
    print(f"  [+] standalone.html ({len(standalone)//1024} KB, self-contained)")
    print("\nDone.")

if __name__ == "__main__":
    main()
