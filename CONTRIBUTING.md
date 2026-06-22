# Contributing

This is a curated directory of public **AI coding assistants**. Listings are
pointers to upstream products/projects (name, vendor, attributes, links) — no
third-party code is vendored.

## Add or update an entry

1. Edit [`data.py`](data.py) — add a `Tool(...)` with accurate vendor, category,
   editors, license, and flags (open_source/free_tier/model_agnostic), plus a
   repo or homepage. Cite a source; this space moves fast, so omit anything you
   can't verify rather than guessing.
2. Run `python main.py generate` to refresh `README.md`.
3. Run `pytest -q`.
4. Open a PR linking the tool.

## Quality bar

- Use `proprietary` for closed tools; record the actual OSS license otherwise.
- Open-source entries must link a repository (`repo`).
- `python main.py generate` must leave `README.md` unchanged in CI.
