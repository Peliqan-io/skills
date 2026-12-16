#!/usr/bin/env python3
"""Build a click-through account overview (and optionally a clickable PDF) from a JSON spec.

usage:
  python3 build_overview.py spec.json out.html                 # interactive page
  python3 build_overview.py spec.json out.html --pdf out.pdf   # + PDF, one page per view, blocks link to pages
  python3 build_overview.py spec.json out.html --png outdir    # + a screenshot per view, to review the layout

The spec format is described in references/spec-format.md. Every problem the script can detect in
the spec is printed as a WARNING line; fix the spec instead of ignoring them. The page itself needs
only Python. The PDF and the screenshots need Playwright with Chromium; without it the script says
NOT MADE and still writes the page.
"""
import argparse, json, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "..", "assets", "overview_template.html")
KINDS = {"person", "focus", "container", "component", "ext", "store", "table"}
LANGS = {"en", "nl"}
LEVEL = {1: "Context", 2: "Overview", 3: "In depth"}


def check(spec):
    w = []
    cw, ch = spec.get("canvas", {}).get("w", 1200), spec.get("canvas", {}).get("h", 680)
    views = spec.get("views", {})
    lv = {i: v.get("level") for i, v in views.items()}
    if spec.get("lang", "en") not in LANGS: w.append(f'"lang" must be "en" or "nl"; {spec.get("lang")!r} falls back to English.')
    if list(lv.values()).count(1) > 1: w.append("there can be at most one Context view (level 1).")
    if list(lv.values()).count(2) != 1: w.append("there must be exactly one Overview view (level 2).")
    l2 = next((i for i, l in lv.items() if l == 2), None)
    for vid, v in views.items():
        if v.get("level") not in LEVEL: w.append(f'view "{vid}": "level" must be 1 (Context), 2 (Overview) or 3 (In depth).')
        for key in ("title", "src") + (("crumb",) if v.get("level") == 3 else ()):
            if not v.get(key): w.append(f'view "{vid}": missing "{key}".')
        ids = [n["id"] for n in v.get("nodes", [])]
        if len(ids) != len(set(ids)): w.append(f'view "{vid}": duplicate node ids.')
        for n in v.get("nodes", []):
            tag = f'view "{vid}", node "{n.get("id")}"'
            if n.get("kind") not in KINDS: w.append(f"{tag}: unknown kind {n.get('kind')!r}.")
            for k in ("x", "y", "w", "h", "t"):
                if k not in n: w.append(f"{tag}: missing {k}.")
            if "x" in n and (n["x"] < 0 or n["y"] < 0 or n["x"] + n["w"] > cw or n["y"] + n["h"] > ch):
                w.append(f"{tag}: outside the {cw}x{ch} canvas.")
            if n.get("zoom") and n["zoom"] not in views: w.append(f'{tag}: zoom target "{n["zoom"]}" does not exist.')
            # rough text-fit check: ~7 px per character at 12 px over (w-24), lines of ~16 px
            text = len(n.get("d", "")) + len(n.get("k", "")) + len(n.get("t", ""))
            per_line = max(8, (n.get("w", 0) - 24) / 6.6)
            if n.get("kind") == "table":
                need = 14 + 15 * (text / per_line + 1)
            else:
                need = 22 + 16 * (text / per_line + 1.5) + (22 if n.get("zoom") else 0) + (16 if n.get("kind") == "person" else 0)
            if n.get("h", 0) + 8 < need: w.append(f"{tag}: text probably does not fit (needs ~{int(need)} px height, has {n.get('h')}). Shorten it or enlarge the box.")
        nodes = v.get("nodes", [])
        for i, a in enumerate(nodes):
            for b in nodes[i + 1:]:
                if a["x"] < b["x"] + b["w"] and b["x"] < a["x"] + a["w"] and a["y"] < b["y"] + b["h"] and b["y"] < a["y"] + a["h"]:
                    w.append(f'view "{vid}": nodes "{a["id"]}" and "{b["id"]}" overlap.')
        for e in v.get("edges", []):
            if "p" not in e:
                for k in ("from", "to"):
                    if e.get(k) not in ids: w.append(f'view "{vid}": edge {k} "{e.get(k)}" is not a node.')
        if v.get("level") == 3:
            if vid not in spec.get("here", {}): w.append(f'view "{vid}": add it to "here" (the Overview block it opens from).')
            elif l2 and spec["here"][vid] not in [n["id"] for n in views[l2]["nodes"]]: w.append(f'view "{vid}": "here" points to a block that is not on the Overview.')
            if vid not in spec.get("kind3", {}): w.append(f'view "{vid}": add a short description to "kind3" (e.g. "a data app of the sync").')
            if not v.get("bounds"): w.append(f'view "{vid}": the first boundary must be the part you zoomed into.')
    return w


def build(spec, out):
    tpl = open(TEMPLATE, encoding="utf-8").read()
    data = json.dumps(spec, ensure_ascii=False).replace("</", "<\\/")
    lang = spec.get("lang") if spec.get("lang") in LANGS else "en"
    page = tpl.replace("__SPEC__", data).replace("__LANG__", lang).replace("__TITLE__", html.escape(spec.get("title", "Peliqan account overview")))
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    open(out, "w", encoding="utf-8").write(page)


def render_extra(out_html, pdf=None, png=None, views=()):
    """Write the PDF and/or the screenshots. Returns False when no browser is available."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("NOT MADE: the PDF and screenshots need Playwright with Chromium (pip install playwright && playwright install chromium).")
        return False
    url = "file://" + os.path.abspath(out_html)
    with sync_playwright() as p:
        try:
            b = p.chromium.launch()
        except Exception as e:
            print("NOT MADE: the PDF and screenshots need Chromium, and it did not start (playwright install chromium):", str(e).strip().splitlines()[0])
            return False
        if png:
            os.makedirs(png, exist_ok=True)
            pg = b.new_page(viewport={"width": 1600, "height": 1100})
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            for vid in views:
                pg.goto(url + "#" + vid); pg.wait_for_timeout(400)
                pg.screenshot(path=os.path.join(png, f"{vid}.png"), full_page=True)
            for e in errs: print("WARNING: page error:", e)
        if pdf:
            pg = b.new_page(viewport={"width": 1200, "height": 900})
            pg.add_init_script("window.__OVERVIEW_PRINT=true")
            pg.goto(url); pg.wait_for_timeout(300)
            pg.evaluate("buildPrint()"); pg.wait_for_timeout(300)
            pg.pdf(path=pdf, width="297mm", height="210mm", print_background=True, prefer_css_page_size=True)
        b.close()
    return True


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("spec"); ap.add_argument("out")
    ap.add_argument("--pdf", help="also write a clickable PDF (needs Playwright with Chromium)")
    ap.add_argument("--png", help="also write a screenshot per view into this folder (needs Playwright with Chromium)")
    a = ap.parse_args()
    spec = json.load(open(a.spec, encoding="utf-8"))
    for w in check(spec): print("WARNING:", w)
    build(spec, a.out); print("saved", a.out)
    if (a.pdf or a.png) and render_extra(a.out, a.pdf, a.png, list(spec["views"].keys())):
        if a.png: print("saved", len(spec["views"]), "screenshots in", a.png)
        if a.pdf: print("saved", a.pdf)


if __name__ == "__main__":
    main()
