import pytest
import yaml

from dockitchen.engine.personas import load_persona, run_check

from conftest import PACK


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
    assert d["how"] == "website" and d["runs"] == "claude-session" and d["requires"] == ["section:answer"]


def test_pack_defines_no_publisher():
    """The site destination is the product's `website`; the pack only sets its section."""
    org = yaml.safe_load((PACK / "dockitchen.org.yaml").read_text())
    assert "publishers" not in org and not (PACK / "publishers").exists()
    from dockitchen.engine.templates_lib import load_destination
    assert load_destination("labs-site")["settings"] == {"section": "answers"}
    from dockitchen.publishers import get_publisher
    assert get_publisher("website").name == "website"


def test_larder_terms_plugin_passes_the_contract():
    from dockitchen.testing.contract import check_step
    assert check_step("larder-terms") == []


def test_larder_terms_flags_banned_terms():
    import sys
    sys.path.insert(0, str(PACK / "plugins" / "larder-terms"))
    from larder_terms import find
    hits = find("Try Larder Pro today.\nLarder is fine.\n", ["larder pro"])
    assert [h["quote"] for h in hits] == ["Try Larder Pro today."] and hits[0]["issue"] == "banned term: larder pro"
    assert find("anything", []) == []
