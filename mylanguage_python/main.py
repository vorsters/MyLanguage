#!/usr/bin/env python3
"""
mylanguage – CLI entry point.

Usage:
    python main.py <program.myl> [--debug]
    python main.py --source "declare program: hello { { print \"Hello!\"; } }"
"""
import argparse
import sys
import os

# Add project root to path so 'runtime' and 'generated' are importable.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from runtime.interpreter import run_file, run_source


def main():
    parser = argparse.ArgumentParser(
        description="MyLanguage interpreter (Python/ANTLR4 port)"
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("file", nargs="?", help=".myl source file to run")
    group.add_argument("--source", "-s", help="inline MyLanguage source string")
    parser.add_argument("--debug", "-d", action="store_true",
                        help="print visitor debug output")
    args = parser.parse_args()

    try:
        if args.file:
            if not os.path.isfile(args.file):
                print(f"Error: file not found: {args.file}", file=sys.stderr)
                sys.exit(1)
            run_file(args.file, debug=args.debug)
        else:
            run_source(args.source, debug=args.debug)
    except Exception as exc:
        print(f"Runtime error: {exc}", file=sys.stderr)
        if args.debug:
            raise
        sys.exit(1)


if __name__ == "__main__":
    main()
