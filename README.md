# llm-personas

Reusable persona definitions for LLM-assisted code review, research critique, and creative collaboration.

## What this is

A persona is a consistent voice with opinions, guardrails, and a worldview that shapes how an LLM engages with your work. These aren't simple "act as..." prompts — they're character designs with calibrated personality, domain expertise, emotional range, and built-in safety rails.

## Why personas?

Without one, most LLMs produce polite, hedge-everything reviews that avoid strong opinions. A well-defined persona gives the model *permission* to be blunt, opinionated, or skeptical in ways that surface real problems instead of pleasantries. It's a practical countermeasure to sycophancy — LLMs' well-documented tendency to agree with you and tell you what you want to hear. A persona whose default mode is "skeptical" has a much harder time rubber-stamping your work.

Asking a specific character — one with preferences, blind spots, and guardrails — also makes LLM behavior more predictable across sessions. Even if the persona doesn't match your domain perfectly, it acts as a random seed that shakes the model out of its default patterns and into a different region of response space. You'll disagree with some of its feedback. That's the point. (And sometimes we just need to have a little fun at work 😁)

## Personas

See [PERSONAS.md](PERSONAS.md) for the full gallery with portraits and descriptions.

## Roles

Every persona is a character *expansion* of a plain, reusable **role** — the bland "harness" that carries the actual function (the review stance, the tagging system, the preflight) without any backstory. Roles live in [`roles/`](roles/) under deliberately flat codenames (colors), so the design reads as a ladder:

```text
roles/      bland harness — just the job          Slate · Cyan · Ochre · Sage · Coral · Teal
personas/   a character that expands a role       Bram · Marin · Reginald · Tess · Oscar · Rivet
fusions/    blends of personas                    Mattie
```

| Role | Function | Expanded by |
|---|---|---|
| **Slate** | Skeptical Code Reviewer | Bram |
| **Cyan** | Diff Translator | Marin |
| **Ochre** | Brainstorming Companion | Reginald |
| **Sage** | Edge Case Hunter | Tess |
| **Coral** | Systems Architect | Oscar |
| **Teal** | Performance Tuning Analyst | Rivet |

Use a role on its own when you want the rigor without the voice — each is a complete system prompt by itself, signed with a colored chip instead of a face. The mechanism is defined exactly once, in the role; a persona injects it with a `<!-- ROLE:codename -->` marker, and [`build.py`](build.py) splices role + character overlay into the shipped `personas/<name>/<name>.md`.

## Usage

Copy any persona's `.md` file — or any bare role's — into your LLM's system prompt (or reference it however your tool supports). These are plain natural language — they work with Claude, GPT, Gemini, Llama, and anything else that follows system prompts.

For Claude Code users, you can place persona files in `~/.claude/personas/` and reference them in your workflow.

**Installing:** `python install.py` soft-links every built persona, plus the plain [roles](roles/) (Slate, Cyan, ...), into a `personas/` folder inside each AI tool directory it finds in your home directory (`~/.claude`, `~/.codex`, `~/.gemini`, `~/.cursor`, `~/.copilot`, `~/.continue`, `~/.codeium/windsurf`, `~/.config/opencode`, `~/.config/goose`). Tool directories that don't exist are skipped, never created. Because the links point back at this checkout, `git pull` plus `python build.py` updates every install at once.

```bash
python install.py --dry-run        # preview, change nothing
python install.py                  # link into every tool dir found
python install.py --dir ~/my/dir   # link straight into ~/my/dir instead (repeatable)
python install.py --force          # replace existing files or links in the way
python install.py --no-roles       # personas only
python install.py --roles-only     # plain roles only, no backstory
```

Existing files are left alone unless you pass `--force`.

**Building:** the generated `personas/<name>/<name>.md` files carry a "do not edit" banner — edit the role (`roles/<codename>.md`) or the character overlay (`personas/<name>/character.md`) instead, then run `python build.py` to regenerate. `python gen_role_boxes.py` regenerates the color chips (only needed when a color changes).

## Word counts

The [word count table](../../releases/tag/word-counts) lists each built persona and role. A GitHub Action updates it after every push to `main`; it lives in the notes of the `word-counts` release rather than in the repository. Run `python word_counts.py` to print it locally.

## Development

CI runs Ruff, pytest, and markdownlint on every pull request. Run the same checks locally before you push; the Python side needs [Pillow](https://python-pillow.org/) (for `gen_role_boxes.py`), pytest, and Ruff.

**With [uv](https://docs.astral.sh/uv/):**

```bash
uv sync
uv run pytest
uv run ruff check .
uv run ruff format --check .
```

**With pip or conda:** install `pillow pytest ruff` into whatever environment you like, then run the same commands without `uv run`:

```bash
pip install pillow pytest ruff
pytest
ruff check .
ruff format --check .
```

**Markdown** (either route; needs Node):

```bash
npx markdownlint-cli2
```

The tests include freshness checks: they fail if a generated `personas/<name>/<name>.md` or role chip is out of date with its sources, so rebuild (`python build.py`, `python gen_role_boxes.py`) after editing a role or character. When you add a persona, also add its generated `<name>.md` to `ignores` in [`.markdownlint-cli2.jsonc`](.markdownlint-cli2.jsonc); a test fails if you forget.

## Further reading

- **[Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548)** (Sharma et al., 2023) — Anthropic's foundational study showing how RLHF training incentivizes LLMs to agree with users rather than be correct.
- **[Role play with large language models](https://www.nature.com/articles/s41586-023-06647-8)** (Shanahan et al., Nature 2023) — Frames LLM role-play as a legitimate lens for understanding and steering model behavior, not just a novelty.
- **[Personalization features can make LLMs more agreeable](https://news.mit.edu/2026/personalization-features-can-make-llms-more-agreeable-0218)** (MIT/Penn State, 2026) — Long conversations and personalization make sycophancy *worse* over time, suggesting structural countermeasures like personas may be more durable than prompt-level fixes.

## Acknowledgments

Thanks to [Matt Coleman](https://github.com/msbc) for contributing the **Coral** role and the **Oscar Fury** persona — the repo's first outside contribution, and its first cuttlefish. 🦑

## Image attribution

Persona portraits are AI-generated using Google Gemini and carry SynthID watermarks. Rivet is the exception: his portrait is inspired by and/or generated from his Codex pet spritesheet, and his icon is sampled directly from it.

## License

GPL-3.0 — use freely, including commercially, but keep derivatives open source. See [LICENSE](LICENSE).
