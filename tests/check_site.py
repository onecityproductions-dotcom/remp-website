"""Checks the built site: every internal link and anchor resolves, form names are unique per purpose, ids are unique."""
import glob, os, re, sys
D = "dist"; bad = []
pages = {("/" + os.path.relpath(f, D)[:-5]).replace("/index", "/"): f for f in glob.glob(D + "/**/*.html", recursive=True)}
redir = {l.split()[0] for l in open(D + "/_redirects") if l.startswith("/")}
src = {k: open(f, encoding="utf-8").read() for k, f in pages.items()}
forms = set()
for p, h in src.items():
    ids = re.findall(r'\bid="([^"]+)"', h)
    bad += [f"{p}: duplicate id {i}" for i in set(ids) if ids.count(i) > 1]
    bad += [f"{p}: label without field {i}" for i in re.findall(r'<label for="([^"]+)"', h) if i not in ids]
    for n, inner in re.findall(r'<form\b[^>]*name="([^"]+)"[^>]*>(.*?)</form>', h, re.S):
        forms.add(n)
        if f'name="form-name" value="{n}"' not in inner: bad.append(f"{p}: form-name mismatch {n}")
    for href in re.findall(r'(?:href|src)="(/[^"]*|#[^"]*)"', h):
        path, _, frag = href.partition("#"); path = path.split("?")[0]
        if path.startswith("/assets/"):
            if not os.path.exists(D + path): bad.append(f"{p}: missing {path}")
            continue
        t = p if not path else next((x for x in (path, path.rstrip("/"), path + "/") if x in src), None)
        if t is None:
            if path not in redir: bad.append(f"{p}: broken link {href}")
        elif frag and f'id="{frag}"' not in src[t]: bad.append(f"{p}: missing anchor {href}")
print(len(src), "pages,", len(forms), "forms:", ", ".join(sorted(forms)))
print("\n".join(sorted(set(bad))) or "all links, anchors, ids and forms ok")
sys.exit(bool(bad))
