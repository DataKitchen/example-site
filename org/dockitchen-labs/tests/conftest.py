"""Run the pack's tests against the installed dockitchen, never against a developer's real config or workspace.

Every test gets a throwaway HOME and a throwaway workspace whose `org:` key names a copy of this pack, so the pack's
files are read from this checkout (no git clone, no network)."""
import shutil
from pathlib import Path

import pytest
import yaml

PACK = Path(__file__).resolve().parent.parent


@pytest.fixture(autouse=True)
def _isolated_workspace(monkeypatch, tmp_path_factory):
    home = tmp_path_factory.mktemp("home")
    xdg = home / ".config"
    (xdg / "dockitchen").mkdir(parents=True)
    ws = tmp_path_factory.mktemp("workspace")
    # org.path must be a folder inside the workspace, so the workspace gets a copy of the pack.
    shutil.copytree(PACK, ws / "org" / "dockitchen-labs",
                    ignore=shutil.ignore_patterns("tests", "__pycache__", ".venv", ".pytest_cache"))
    (ws / "dockitchen.workspace.yaml").write_text(
        yaml.safe_dump({"org": {"name": "dockitchen-labs", "path": "org/dockitchen-labs"}, "site_repo": "site"}))
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("XDG_CONFIG_HOME", str(xdg))
    monkeypatch.setenv("DOCKITCHEN_WORKSPACE", str(ws))
    for k in ("WRITER_DOCS", "DOCKITCHEN_DOCS"):
        monkeypatch.delenv(k, raising=False)
    from dockitchen import workspace
    workspace._load.cache_clear()
    yield
    workspace._load.cache_clear()
