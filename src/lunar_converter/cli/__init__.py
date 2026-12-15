import argparse
from pathlib import Path
from lunar_converter.core.routing import convert
from lunar_converter.core.registry import ROUTES

def main():
    parser = argparse.ArgumentParser(prog="lunar-converter")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("formats")
    cmd = sub.add_parser("convert")
    cmd.add_argument("source", type=Path)
    cmd.add_argument("destination", type=Path)
    args = parser.parse_args()
    if args.command == "formats":
        for source, targets in ROUTES.items():
            print(source, "->", ", ".join(targets))
        return 0
    try:
        print(convert(args.source, args.destination))
        return 0
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Conversion failed: {exc}\n")
