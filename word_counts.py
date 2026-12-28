#!/usr/bin/env python3
"""Print a markdown table with the word count of each built persona and role.

Words are whitespace-separated tokens, markup included. The word-counts
GitHub workflow runs this after each push to main and publishes the output as the
notes of the `word-counts` release, so the table is never committed.
"""

import argparse
import subprocess
from pathlib import Path

ROOT = Path(__file__).parent


def is_role(path: Path) -> bool:
    """Whether the path is roles/<codename>.md."""
    return (
        len(path.parts) == 2 and path.parts[0] == "roles" and path.name != "README.md"
    )


def is_persona(path: Path) -> bool:
    """Whether the path is personas/<name>/<name>.md."""
    return (
        len(path.parts) == 3
        and path.parts[0] == "personas"
        and path.stem == path.parts[1]
    )


def built_files() -> list[str]:
    """Return the roles and built personas, tracked or new but not ignored.

    Raises RuntimeError if either group is empty, so that a moved directory fails
    the workflow instead of publishing an incomplete table.
    """
    listing = subprocess.run(
        [
            *("git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"),
            *("--", "personas/*.md", "roles/*.md"),
        ],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    paths = [Path(p) for p in listing.split("\0") if p]
    roles = [p.as_posix() for p in paths if is_role(p)]
    personas = [p.as_posix() for p in paths if is_persona(p)]
    if not roles or not personas:
        raise RuntimeError(f"found {len(roles)} roles and {len(personas)} personas")
    return sorted(roles + personas)


def render(counts: dict[str, int], link_base: str = "") -> str:
    """Format a {path: words} mapping as a markdown table."""
    rows = "".join(f"| [{p}]({link_base}{p}) | {n:,} |\n" for p, n in counts.items())
    return (
        "Words are whitespace-separated tokens, markup included. "
        "Each persona includes the text spliced in from its role.\n\n"
        "| File | Words |\n"
        "|---|---:|\n"
        f"{rows}"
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
