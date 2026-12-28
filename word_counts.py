#!/usr/bin/env python3
"""Print a markdown table with the word count of each built persona and role.

Words are whitespace-separated tokens, as counted by `wc -w`. The word-counts
GitHub workflow runs this after each push to main and publishes the output as the
notes of the `word-counts` release, so the table is never committed.
"""

import argparse
import subprocess
from pathlib import Path

ROOT = Path(__file__).parent


def built_files() -> list[str]:
    """Return the tracked roles/<codename>.md and personas/<name>/<name>.md files."""
    listing = subprocess.run(
        ["git", "ls-files", "-z", "--", "personas/*.md", "roles/*.md"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return sorted(
        p
        for p in listing.split("\0")
        if p.startswith("roles/") or (p and Path(p).stem == Path(p).parent.name)
    )


def render(counts: dict[str, int], link_base: str = "") -> str:
    """Format a {path: words} mapping as a markdown table."""
    rows = "".join(f"| [{p}]({link_base}{p}) | {n:,} |\n" for p, n in counts.items())
    return (
        "| File | Words |\n"
        "|---|---:|\n"
        f"{rows}"
        f"| **Total** | **{sum(counts.values()):,}** |\n"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--link-base",
        default="",
        help="URL prefix for the file links (default: relative paths)",
    )
    args = parser.parse_args()
    counts = {
        p: len((ROOT / p).read_text(encoding="utf-8").split()) for p in built_files()
    }
    print(render(counts, args.link_base), end="")


if __name__ == "__main__":
    main()
