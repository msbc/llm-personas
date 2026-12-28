"""Tests for word_counts.py: the word count table."""

import subprocess
import sys

import pytest

import word_counts as wc


def fake_ls_files(monkeypatch, *paths):
    listing = "".join(f"{p}\0" for p in paths)
    monkeypatch.setattr(
        wc.subprocess,
        "run",
        lambda *args, **kwargs: subprocess.CompletedProcess(args, 0, listing),
    )


def test_render_lists_files_without_a_total():
    text = wc.render({"a.md": 1200, "dir/b.md": 34})

    assert "| [a.md](a.md) | 1,200 |" in text
    assert "| [dir/b.md](dir/b.md) | 34 |" in text
    assert "Total" not in text


def test_main_counts_whitespace_separated_tokens(monkeypatch, capsys, tmp_path):
    (tmp_path / "roles").mkdir()
    (tmp_path / "roles" / "demo.md").write_text(
        "one two\n\nthree \u2014 <!-- x -->\n", encoding="utf-8"
    )
    monkeypatch.setattr(wc, "ROOT", tmp_path)
    monkeypatch.setattr(wc, "built_files", lambda: ["roles/demo.md"])
    monkeypatch.setattr(sys, "argv", ["word_counts.py"])

    wc.main()

    assert "| [roles/demo.md](roles/demo.md) | 7 |" in capsys.readouterr().out


def test_built_files_skips_sources_and_nested_files(monkeypatch):
    fake_ls_files(
        monkeypatch,
        "roles/slate.md",
        "roles/README.md",
        "roles/archive/old.md",
        "personas/bram/bram.md",
        "personas/bram/character.md",
        "personas/personas.md",
        "personas/x/sub/sub.md",
    )

    assert wc.built_files() == ["personas/bram/bram.md", "roles/slate.md"]


@pytest.mark.parametrize("paths", [(), ("roles/slate.md",), ("personas/bram/bram.md",)])
def test_built_files_fails_when_a_group_is_missing(monkeypatch, paths):
    fake_ls_files(monkeypatch, *paths)

    with pytest.raises(RuntimeError):
        wc.built_files()


def test_every_persona_source_has_a_counted_build():
    files = wc.built_files()

    for source in wc.ROOT.glob("personas/*/character.md"):
        name = source.parent.name
        assert f"personas/{name}/{name}.md" in files


def test_main_prefixes_links(monkeypatch, capsys):
    base = "https://example.com/blob/main/"
    monkeypatch.setattr(sys, "argv", ["word_counts.py", "--link-base", base])

    wc.main()

    assert f"| [roles/slate.md]({base}roles/slate.md) |" in capsys.readouterr().out
