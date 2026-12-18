import argparse
from pathlib import Path
from lunar_converter.engines.audio import convert_audio, INPUTS, PRESETS
from lunar_converter.services.dependencies import discover
import subprocess
from lunar_converter.core.routing import convert
from lunar_converter.core.registry import ROUTES

def main():
    parser = argparse.ArgumentParser(prog="lunar-converter")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("formats")
    sub.add_parser("diagnostics")
    audio = sub.add_parser("audio")
    audio.add_argument("source", type=Path)
    audio.add_argument("destination", type=Path)
    audio.add_argument("--ffmpeg", required=True, type=Path)
    audio.add_argument("--ffprobe", required=True, type=Path)
    cmd = sub.add_parser("convert")
    cmd.add_argument("source", type=Path)
    cmd.add_argument("destination", type=Path)
    cmd.add_argument("--encoding", default="auto", choices=["auto", "utf-8", "utf-8-sig", "utf-16", "utf-16-le", "utf-16-be", "cp1251"])
    cmd.add_argument("--pandoc", type=Path, help="Trusted absolute Pandoc executable for rendered Markdown export")
    args = parser.parse_args()
    if args.command == "formats":
        for source, targets in ROUTES.items():
            print(source, "->", ", ".join(targets))
        return 0
    if args.command == "diagnostics":
        for tool in discover():
            print(tool.name, tool.status, tool.path or "")
        return 0
    try:
        if args.command == "audio":
            print(convert_audio(args.source, args.destination, args.ffmpeg, args.ffprobe))
            return 0
        print(convert(args.source, args.destination, encoding=args.encoding, pandoc=args.pandoc))
        return 0
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        parser.exit(1, f"Conversion failed: {exc}\n")
