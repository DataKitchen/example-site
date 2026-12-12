import importlib.util
import json
import re
import sys

import pytest
import yaml

from dockitchen.engine.document import Document
from dockitchen.engine.personas import load_persona, run_check
from dockitchen.publishers import PublishResult, get_publisher

from conftest import PACK

DOC = """<!-- t -->
# How do I stop a slow step failing my run?

<!-- h:answer -->
## Answer

<!-- p:p1 -->
Give the step a longer limit.

<!-- p:p2 -->
Set `timeout=900` on the code block.
"""


def publish(tmp_path, doc=DOC, **over):
    settings = {"section": "answers", "slug": "slow-step", "date": "2026-11-03",
                "doc_root": str(tmp_path / "docs" / "slow-step-doc"), "site_repo": str(tmp_path / "site"), **over}
    return get_publisher("site_page")(Document.parse(doc), settings)


def test_site_page_writes_markdown(tmp_path):
    r = publish(tmp_path)
    assert isinstance(r, PublishResult) and r.target == "labs-site"
    text = (tmp_path / "site" / "answers" / "slow-step.md").read_text()
    front = yaml.safe_load(text.split("---", 2)[1])
    assert front == {"title": "How do I stop a slow step failing my run?", "date": __import__("datetime").date(2026, 11, 3),
                     "doc": "slow-step-doc"}
    body = text.split("---", 2)[2]
    assert "<!--" not in text and "## Answer" in body and "timeout=900" in body
    assert "# How do I stop" not in body


def test_site_page_record_is_relative(tmp_path):
    r = publish(tmp_path, section="releases", slug="larder-1-4")
    assert r.record == {"path": "releases/larder-1-4.md", "url": "/releases/larder-1-4/"}
    assert str(tmp_path) not in json.dumps(r.record)


def test_site_page_refuses_other_docs_file(tmp_path):
    publish(tmp_path)
    with pytest.raises(FileExistsError):
        publish(tmp_path, doc_root=str(tmp_path / "docs" / "another-doc"))
    publish(tmp_path)    # the same document may publish again


@pytest.mark.parametrize("ref", ["reviewers/business-reader", "reviewers/technical-reader", "reviewers/editor",
                                 "judges/meta-reviewer", "writers/writing-editor"])
def test_personas_load(ref):
    assert load_persona(ref).text.strip()


def test_voice_is_the_skill():
    assert load_persona("writers/writing-editor").text.startswith(
        (PACK / "skills" / "writing-editor" / "SKILL.md").read_text())


def test_editor_names_the_skill():
    assert "skills/writing-editor/SKILL.md" in load_persona("reviewers/editor").text


def test_check_flags_banned_words():
    ok, report = run_check(load_persona("writers/writing-editor"), "We leverage a robust, seamless tapestry — delve in.\n")
    assert not ok and "FAIL" in report


def test_check_passes_clean_text():
    ok, report = run_check(load_persona("writers/writing-editor"),
                           "Larder runs the commands in your docs. It fails the run when one stops working.\n")
    assert ok, report


def test_base_template_valid():
    from dockitchen.engine.templates_lib import check_schema, schema
    t = yaml.safe_load((PACK / "templates" / "answer-base" / "template.yaml").read_text())
    assert check_schema(t, schema()) == []
    assert t["name"] == "answer-base" and t["include"] == ["_shared/labs.md"]
    assert t["review"]["panel"] == ["business-reader", "technical-reader", "editor"]
    assert t["destinations"] == ["labs-site"]
    for f in ("brief.md", "shape.md"):
        assert (PACK / "templates" / "answer-base" / f).is_file()
    from dockitchen.engine.templates_lib import load_destination
    d = load_destination("labs-site")
    assert d["how"] == "site_page" and d["runs"] == "claude-session" and d["requires"] == ["section:answer"]


def _build_site():
    spec = importlib.util.spec_from_file_location("build_site", PACK / "tools" / "build_site.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["build_site"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_build_site_renders_index(tmp_path):
    site = tmp_path / "site"
    (site / "answers").mkdir(parents=True)
    (site / "_layout.html").write_text("<html><head><title>{{title}}</title></head><body><main>{{content}}</main></body></html>")
    (site / "index.md").write_text("# Home\n\nWelcome.\n")
    (site / "answers" / "a.md").write_text("---\ntitle: Why A?\ndate: 2026-11-03\ndoc: x\n---\n\n## Answer\n\nBecause.\n")
    (site / "answers" / "b.md").write_text("# Why B?\n\n| a | b |\n|---|---|\n| 1 | 2 |\n")
    out = tmp_path / "_site"
    pages = _build_site().build(site, out)
    assert len(pages) == 3
    for page in out.rglob("index.html"):
        assert re.search(r"<title>.+</title>", page.read_text())
    index = (out / "index.html").read_text()
    assert 'href="/answers/a/"' in index and 'href="/answers/b/"' in index
    assert "Why A?" in index and "<table>" in (out / "answers" / "b" / "index.html").read_text()
