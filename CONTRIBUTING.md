# Contributing

This is a curated directory of public **open-weight LLMs**. Listings are pointers
to upstream model cards (name, org, sizes, context, license, links) — no weights
or third-party code are vendored.

## Add or update an entry

1. Edit [`data.py`](data.py) — add a `Model(...)` with accurate org, category,
   sizes, context, license, modality, note, and repo (usually the HF collection).
   Cite the model card; omit specs you can't verify rather than guessing.
2. Run `python main.py generate` to refresh `README.md`.
3. Run `pytest -q`.
4. Open a PR linking the model card.

## Quality bar

- One-line factual notes; record the actual license string (Apache-2.0, MIT,
  Llama Community, Gemma, DeepSeek License, CC-BY-NC, etc.).
- `python main.py generate` must leave `README.md` unchanged in CI.
