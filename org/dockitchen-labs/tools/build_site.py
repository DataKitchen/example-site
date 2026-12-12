#!/usr/bin/env python3
"""Build the example website from site/ into _site/.

Usage: python3 tools/build_site.py [--site site] [--out _site] [--library <state>/library] [--check-published docs]

Renders every site/**/*.md through site/_layout.html ({{title}}, {{content}}), writes _site/index.html with a list of
the pages, and copies the Library folder when --library is given. With --check-published <docs folder> it re-runs the
site_page publisher on each published document's last publish run into a temp folder and exits 1 when a committed
site/ file differs. Needs `markdown` and `pyyaml`; --check-published also needs dockitchen.
"""
from __future__ import annotations

import argparse
import html
import importlib.util
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

import markdown
import yaml

HERE = Path(__file__).resolve().parent


FRONT = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def split_front(text: str) -> tuple[dict, str]:
    m = FRONT.match(text)
    if not m:
        return {}, text
    return yaml.safe_load(m.group(1)) or {}, text[m.end():].lstrip("\n")


def render_layout(layout: str, title: str, content: str) -> str:
    """Fill {{title}} and {{content}} in one pass, so text inside a page that looks like a placeholder stays text."""
    values = {"title": html.escape(title), "content": content}
    return re.sub(r"\{\{(title|content)\}\}", lambda m: values[m.group(1)], layout)


def first_heading(body: str, fallback: str) -> str:
    for line in body.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def build(site: Path, out: Path, library: Path | None = None) -> list[tuple[str, str]]:
    layout = (site / "_layout.html").read_text()
    pages = []
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    for src in sorted(site.rglob("*.md")):
        rel = src.relative_to(site)
        front, body = split_front(src.read_text())
        title = str(front.get("title") or ("Home" if rel.name == "index.md" and rel.parent == Path(".") else first_heading(body, rel.stem)))
        dest = out / rel.with_suffix("") / "index.html" if rel.name != "index.md" else out / rel.parent / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        content = markdown.markdown(body, extensions=["extra"])
        dest.write_text(render_layout(layout, title, content))
        pages.append((dest.relative_to(out).parent.as_posix() + "/", title))
    items = "\n".join(f'<li><a href="/{html.escape(u) if u != "./" else ""}">{html.escape(t)}</a></li>'
                      for u, t in pages if u != "./")
    index = out / "index.html"
    home = index.read_text() if index.exists() else render_layout(layout, "Home", "")
    listing = f"<h2>All pages</h2>\n<ul>\n{items}\n</ul>\n" if items else ""
    index.write_text(home.replace("</main>", listing + "</main>", 1) if "</main>" in home else home + listing)
    if library is not None and library.is_dir():
        shutil.copytree(library, out / "library")
    return pages


def _site_page_module():
    spec = importlib.util.spec_from_file_location("site_page_mod", HERE.parent / "publishers" / "site_page.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def check_published(site: Path, docs: Path) -> list[str]:
    """Site files whose document's publish run, published again, gives different bytes. Each file is matched to
    its own record in the document's published.json (by path, else slug); no record, no run: it is flagged."""
    from dockitchen.engine.document import Document
    mod = _site_page_module()
    bad = []
    for section in mod.SECTIONS:
        for f in sorted((site / section).glob("*.md")) if (site / section).is_dir() else []:
            front, _ = split_front(f.read_text())
            name = front.get("doc")
            run = publish_run(docs / str(name), f"{section}/{f.name}", f.stem) if name else None
            if run is None:
                bad.append(f"{f.relative_to(site)}: no publish run for document {name!r}")
                continue
            with tempfile.TemporaryDirectory() as tmp:
                mod.site_page(Document.parse((run / "document.md").read_text()),
                              {"section": section, "slug": f.stem, "date": str(front.get("date")),
                               "doc": str(name), "site_repo": tmp})
                if (Path(tmp) / section / f.name).read_text() != f.read_text():
                    bad.append(f"{f.relative_to(site)}: differs from its publish run {run.name}")
    return bad


def publish_run(doc: Path, path: str, slug: str) -> Path | None:
    """The newest run (by run number) of the publish step that published.json records for this page, or None."""
    from dockitchen.engine import ids
    try:
        recs = json.loads((doc / "published.json").read_text())
    except (OSError, ValueError):
        return None
    steps = [v["step"] for v in recs.values()
             if isinstance(v, dict) and v.get("step") and (v.get("path") == path or v.get("slug") == slug)]
    if not steps:
        return None
    runs = [r for r in (doc / "build" / steps[-1] / "runs").glob("*") if (r / "document.md").is_file()]
    return max(runs, key=ids.run_order_key) if runs else None


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--site", default="site")
    ap.add_argument("--out", default="_site")
    ap.add_argument("--library")
    ap.add_argument("--check-published", metavar="DOCS")
    a = ap.parse_args(argv)
    site = Path(a.site)
    if a.check_published:
        bad = check_published(site, Path(a.check_published))
        for b in bad:
            print(b, file=sys.stderr)
        if bad:
            return 1
    pages = build(site, Path(a.out), Path(a.library) if a.library else None)
    print(f"built {len(pages)} pages into {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
