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
import json
import shutil
import sys
import tempfile
from pathlib import Path

import markdown
import yaml

HERE = Path(__file__).resolve().parent


def split_front(text: str) -> tuple[dict, str]:
    if text.startswith("---"):
        _, front, body = text.split("---", 2)
        return yaml.safe_load(front) or {}, body.lstrip("\n")
    return {}, text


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
        title = str(front.get("title") or first_heading(body, rel.stem))
        dest = out / rel.with_suffix("") / "index.html" if rel.name != "index.md" else out / rel.parent / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        content = markdown.markdown(body, extensions=["extra"])
        dest.write_text(layout.replace("{{title}}", html.escape(title)).replace("{{content}}", content))
        pages.append((dest.relative_to(out).parent.as_posix() + "/", title))
    items = "\n".join(f'<li><a href="/{html.escape(u) if u != "./" else ""}">{html.escape(t)}</a></li>'
                      for u, t in pages if u != "./")
    index = out / "index.html"
    home = index.read_text() if index.exists() else layout.replace("{{title}}", "DocKitchen Labs").replace("{{content}}", "")
    listing = f"<h2>All pages</h2>\n<ul>\n{items}\n</ul>\n" if items else ""
    index.write_text(home.replace("</main>", listing + "</main>", 1) if "</main>" in home else home + listing)
    if library is not None and library.is_dir():
        shutil.copytree(library, out / "library")
    return pages


def check_published(site: Path, docs: Path) -> list[str]:
    """Site files whose document's last publish run, published again, gives different bytes."""
    from dockitchen.engine.document import Document
    sys.path.insert(0, str(HERE.parent / "publishers"))
    import importlib.util
    spec = importlib.util.spec_from_file_location("site_page_mod", HERE.parent / "publishers" / "site_page.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    bad = []
    for section in mod.SECTIONS:
        for f in sorted((site / section).glob("*.md")) if (site / section).is_dir() else []:
            front, _ = split_front(f.read_text())
            name = front.get("doc")
            run = last_publish_run(docs / str(name)) if name else None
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


def last_publish_run(doc: Path) -> Path | None:
    """The run folder of the step published.json names (else the newest run of any step) that holds a document.md."""
    step = None
    try:
        recs = json.loads((doc / "published.json").read_text())
        steps = [v["step"] for v in recs.values() if isinstance(v, dict) and v.get("step")]
        step = steps[-1] if steps else None
    except (OSError, ValueError):
        pass
    builds = [doc / "build" / step] if step else sorted((doc / "build").glob("*"))
    runs = [r for b in builds for r in sorted((b / "runs").glob("*")) if (r / "document.md").is_file()]
    return runs[-1] if runs else None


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
