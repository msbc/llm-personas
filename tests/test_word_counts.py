"""Tests for word_counts.py: the word count table."""

import word_counts as wc


def test_render_lists_files_and_total():
    text = wc.render({"a.md": 1200, "dir/b.md": 34})

    assert "| [a.md](a.md) | 1,200 |" in text
    assert "| [dir/b.md](dir/b.md) | 34 |" in text
    assert "| **Total** | **1,234** |" in text


def test_render_prefixes_links():
    text = wc.render({"a.md": 1}, "https://example.com/blob/main/")

    assert "| [a.md](https://example.com/blob/main/a.md) | 1 |" in text


def test_built_files_are_personas_and_roles_without_sources():
    files = wc.built_files()

    assert "roles/slate.md" in files
    assert "personas/bram/bram.md" in files
    assert "personas/bram/character.md" not in files
    assert all(f.startswith(("personas/", "roles/")) for f in files)
