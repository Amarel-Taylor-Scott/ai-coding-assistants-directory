"""Registry integrity + CLI smoke tests (pure stdlib, no network)."""

from __future__ import annotations

import json

import data
import report
import main as cli


def test_registry_nonempty():
    assert len(data.TOOLS) >= 20


def test_unique_names():
    names = [t.name for t in data.TOOLS]
    assert len(names) == len(set(names)), "duplicate names"


def test_every_entry_has_link_and_fields():
    for t in data.TOOLS:
        assert t.repo or t.homepage, f"{t.name} has no repo/homepage"
        assert isinstance(t.category, data.Category)
        assert t.vendor.strip() and t.editors.strip() and t.license.strip()
        assert t.note.strip()


def test_open_source_have_repos():
    # open-source tools should link a repository, not just a homepage
    for t in data.TOOLS:
        if t.open_source:
            assert t.repo, f"open-source {t.name} should link a repo"


def test_report_generates_markdown():
    md = report.generate()
    assert md.startswith("<!-- AUTO-GENERATED")
    assert "# 🤖 AI Coding Assistants Directory" in md
    for label in {t.category.label for t in data.TOOLS}:
        assert f"### {label}" in md


def test_export_json_roundtrips():
    rows = [cli._to_dict(t) for t in data.TOOLS]
    back = json.loads(json.dumps(rows))
    assert len(back) == len(data.TOOLS)
    assert all("name" in r and "category" in r for r in back)


def test_cli_parser_builds():
    parser = cli.build_parser()
    ns = parser.parse_args(["list", "--open-source", "--free"])
    assert ns.func is cli.cmd_list and ns.open_source and ns.free
    ns = parser.parse_args(["search", "cursor"])
    assert ns.func is cli.cmd_search
