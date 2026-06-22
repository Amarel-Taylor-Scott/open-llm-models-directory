"""Open LLM Models Directory — CLI.

Search, filter, and export a curated registry of open-weight LLMs, and
regenerate the README from it.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from __version__ import __version__
from data import MODELS, Category, Model

PERMISSIVE = ("Apache-2.0", "MIT")


def _is_permissive(m: Model) -> bool:
    return any(m.license.startswith(p) for p in PERMISSIVE)


def _matches(m: Model, query: str) -> bool:
    q = query.lower()
    hay = " ".join([m.name, m.org, m.note, m.category.value, m.license,
                    m.modality, " ".join(m.tags)]).lower()
    return q in hay


def _to_dict(m: Model) -> dict:
    out = asdict(m)
    out["category"] = m.category.value
    out["tags"] = list(m.tags)
    out["permissive"] = _is_permissive(m)
    return out


def _print_table(models: list[Model]) -> None:
    if not models:
        print("No models matched.")
        return
    width = max(len(m.name) for m in models)
    for m in sorted(models, key=lambda m: (m.category.value, m.name.lower())):
        perm = "🟢" if _is_permissive(m) else "🟡"
        print(f"{perm} {m.name.ljust(width)}  {m.org:<16} {m.sizes:<26} [{m.category.label}]")


def cmd_list(args: argparse.Namespace) -> int:
    models = list(MODELS)
    if args.category:
        models = [m for m in models if m.category.value == args.category]
    if args.permissive:
        models = [m for m in models if _is_permissive(m)]
    if args.multimodal:
        models = [m for m in models if m.modality != "text"]
    _print_table(models)
    print(f"\n{len(models)} model(s).")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    models = [m for m in MODELS if _matches(m, args.query)]
    _print_table(models)
    print(f"\n{len(models)} match(es) for {args.query!r}.")
    return 0


def cmd_categories(_: argparse.Namespace) -> int:
    counts: dict[str, int] = {}
    for m in MODELS:
        counts[m.category.label] = counts.get(m.category.label, 0) + 1
    width = max(len(k) for k in counts)
    for label in sorted(counts):
        print(f"{label.ljust(width)}  {counts[label]}")
    print(f"\n{len(counts)} categories, {len(MODELS)} models.")
    return 0


def cmd_stats(_: argparse.Namespace) -> int:
    perm = sum(1 for m in MODELS if _is_permissive(m))
    print(f"models:        {len(MODELS)}")
    print(f"permissive:    {perm}")
    print(f"community/etc:  {len(MODELS) - perm}")
    print(f"multimodal:    {sum(1 for m in MODELS if m.modality != 'text')}")
    print(f"categories:    {len({m.category for m in MODELS})}")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    rows = [_to_dict(m) for m in MODELS]
    if args.format == "json":
        print(json.dumps(rows, indent=2))
    else:
        import csv
        cols = ["name", "org", "category", "sizes", "max_context", "license",
                "modality", "permissive", "repo"]
        w = csv.writer(sys.stdout)
        w.writerow(cols)
        for r in rows:
            w.writerow([r.get(c, "") for c in cols])
    return 0


def cmd_generate(_: argparse.Namespace) -> int:
    from report import generate
    readme = Path(__file__).parent / "README.md"
    readme.write_text(generate() + "\n", encoding="utf-8")
    print(f"Wrote {readme} ({len(MODELS)} models).")
    return 0


def cmd_version(_: argparse.Namespace) -> int:
    print(f"open-llm-models-directory {__version__}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="llm-dir", description="Open LLM Models Directory CLI")
    p.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command")

    pl = sub.add_parser("list", help="List models")
    pl.add_argument("--category", choices=[c.value for c in Category])
    pl.add_argument("--permissive", action="store_true", help="Only Apache-2.0 / MIT")
    pl.add_argument("--multimodal", action="store_true", help="Only non-text-only models")
    pl.set_defaults(func=cmd_list)

    ps = sub.add_parser("search", help="Search name/org/note/tags")
    ps.add_argument("query")
    ps.set_defaults(func=cmd_search)

    sub.add_parser("categories", help="List categories + counts").set_defaults(func=cmd_categories)
    sub.add_parser("stats", help="Registry statistics").set_defaults(func=cmd_stats)

    pe = sub.add_parser("export", help="Export the registry")
    pe.add_argument("--format", choices=["json", "csv"], default="json")
    pe.set_defaults(func=cmd_export)

    sub.add_parser("generate", help="Regenerate README.md").set_defaults(func=cmd_generate)
    sub.add_parser("version", help="Print version").set_defaults(func=cmd_version)
    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if not getattr(args, "command", None):
        parser.print_help()
        sys.exit(0)
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
