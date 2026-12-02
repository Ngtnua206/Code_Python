"""Command-line interface for the text toolkit."""

import argparse
from pathlib import Path
import sys
from typing import Iterable

from .core import TextProcessor


def _read_lines(path: Path) -> Iterable[str]:
    with path.open("r", encoding="utf-8", newline="") as source:
        yield from source


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="text-toolkit",
        description="Analyze, clean, and extract contact details from text files.",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    analyze = commands.add_parser("analyze", help="show text statistics")
    analyze.add_argument("input", type=Path, help="UTF-8 input file")
    analyze.add_argument("--top", type=int, default=10, help="number of frequent words")

    clean = commands.add_parser("clean", help="normalize Unicode and whitespace")
    clean.add_argument("input", type=Path, help="UTF-8 input file")
    clean.add_argument("output", type=Path, help="cleaned output file")

    extract = commands.add_parser("extract", help="extract contact details")
    extract.add_argument("input", type=Path, help="UTF-8 input file")
    extract.add_argument("--kind", choices=("emails", "phones"), required=True)

    return parser


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")

    parser = _build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "analyze":
            stats = TextProcessor.analyze(_read_lines(args.input), top_n=args.top)
            print(f"Lines: {stats.lines}")
            print(f"Words: {stats.words}")
            print(f"Characters (excluding line endings): {stats.characters}")
            print("Top words:")
            for word, count in stats.top_words:
                print(f"  {word}: {count}")
            return 0

        if args.command == "clean":
            if args.input.resolve() == args.output.resolve():
                raise ValueError("input and output must be different files")
            with args.output.open("w", encoding="utf-8", newline="") as destination:
                destination.writelines(TextProcessor.clean_lines(_read_lines(args.input)))
            print(f"Cleaned text written to {args.output}")
            return 0

        if args.command == "extract":
            if args.kind == "emails":
                matches = TextProcessor.extract_emails(_read_lines(args.input))
            else:
                matches = TextProcessor.extract_phones(_read_lines(args.input))
            print("\n".join(matches) if matches else "(no matches found)")
            return 0

    except (OSError, UnicodeError, ValueError) as error:
        print(f"text-toolkit: {error}", file=sys.stderr)
        return 1

    return 0
