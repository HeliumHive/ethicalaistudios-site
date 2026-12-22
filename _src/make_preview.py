#!/usr/bin/env python3
"""Make a relative-path preview copy of ./site in ./preview for the private artifact."""
import pathlib, re, shutil
SRC = pathlib.Path("site"); DST = pathlib.Path("preview")
if DST.exists(): shutil.rmtree(DST)
shutil.copytree(SRC, DST, ignore=shutil.ignore_patterns("_headers"))
PAGES = ["index.html","labelproof/index.html","ai-marketing-team/index.html","ai-personas/index.html","about/index.html","contact/index.html","404.html"]
STRIP = '<div style="background:#FFE9A8;color:#3d2f00;font:600 13px/1.4 ui-monospace,Menlo,monospace;text-align:center;padding:8px 16px">Private preview of ethicalaistudios.com v2. Not live. Only you can see this page.</div>'
for p in PAGES:
    f = DST / p; html = f.read_text()
    depth = len(pathlib.Path(p).parts) - 1
    rel = "../" * depth if depth else "./"
    def fix(m):
        attr, url = m.group(1), m.group(2)
        if url.startswith("//") or url.startswith("http"): return m.group(0)
        if url == "/": return f'{attr}="{rel}index.html"'
        if url.endswith("/"): return f'{attr}="{rel}{url[1:]}index.html"'
        if "#" in url and url.split("#")[0].endswith("/"):
            path, frag = url.split("#",1); return f'{attr}="{rel}{path[1:]}index.html#{frag}"'
        return f'{attr}="{rel}{url[1:]}"'
    html = re.sub(r'(href|src|poster|data-src|data-poster|data-shot)="(/[^"]*)"', fix, html)
    html = html.replace('<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">', '<meta name="robots" content="noindex">\n<meta name="claude:search" content="Private preview of the redesigned Ethical AI Studios website: Home, LabelProof, a Leh Pashmina case study page for an AI sales and marketing team, AI personas and twins, About and Contact. Navy and ivory, labelled AI video clips.">')
    html = html.replace("<body>\n", "<body>\n" + STRIP + "\n", 1)
    f.write_text(html)
print("preview ready", sum(1 for _ in DST.rglob("*") if _.is_file()), "files")
