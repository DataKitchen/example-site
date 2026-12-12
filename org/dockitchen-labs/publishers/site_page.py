"""Write the document as a Markdown page into the example website (the workspace's `site_repo`).

Settings: `section` (`answers` or `releases`), `slug` (lowercase letters, digits, hyphens) and `date` (YYYY-MM-DD,
always from the settings, never the clock, so a republish is repeatable). `site_repo` overrides the workspace's.

The page is `<site_repo>/<section>/<slug>.md`: front matter (`title`, `date`, `doc`) and the document body with the
marker comments removed. The title is the document's title heading, so the body starts after it. A page whose
`doc:` names another document is never overwritten. Never runs git.
"""
from __future__ import annotations

import datetime
import re
from pathlib import Path

import yaml

from dockitchen.engine.document import Document
from dockitchen.publishers import PublishResult

SECTIONS = ("answers", "releases")
SLUG_RE = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")


def _default_repo() -> Path:
    from dockitchen.workspace import settings
    repo = settings().site_repo
    if repo is None:
        raise ValueError("set site_repo in dockitchen.workspace.yaml or pass --set site_repo=<path>")
    return Path(repo)


def _front(path: Path) -> dict:
    text = path.read_text()
    if not text.startswith("---"):
        return {}
    return yaml.safe_load(text.split("---", 2)[1]) or {}


def site_page(doc: Document, settings: dict) -> PublishResult:
    section, slug = settings.get("section"), settings.get("slug")
    if section not in SECTIONS:
        raise ValueError(f"site_page needs setting section: one of {', '.join(SECTIONS)} (got {section!r})")
    if not slug or not SLUG_RE.fullmatch(str(slug)):
        raise ValueError(f"site_page slug {slug!r} must be lowercase letters, digits and hyphens")
    if not settings.get("date"):
        raise ValueError("site_page needs setting: date (YYYY-MM-DD)")
    date = datetime.date.fromisoformat(str(settings["date"]))
    name = Path(settings["doc_root"]).name if settings.get("doc_root") else str(settings.get("doc") or "")
    title = next((e.text.strip() for e in doc.elements if e.kind == "title"), "")
    if not title:
        raise ValueError("site_page needs a document with a title")

    repo = Path(settings.get("site_repo") or _default_repo())
    path = repo / section / f"{slug}.md"
    if path.exists():
        other = _front(path).get("doc")
        if other != name:
            raise FileExistsError(f"refusing to overwrite {path}: it belongs to document {other!r}, not {name!r}")
    body = Document([e for e in doc.elements if e.kind != "title"]).render(markers=False).strip("\n")
    front = yaml.safe_dump({"title": title, "date": date, "doc": name}, sort_keys=False, allow_unicode=True)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\n{front}---\n\n{body}\n")
    return PublishResult(target="labs-site", record={"path": f"{section}/{slug}.md", "url": f"/{section}/{slug}/"})
