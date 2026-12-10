#!/usr/bin/env python3
"""Parse a WebVTT subtitle file into timestamped plain text. Standard library only.

Usage:
  parse_vtt.py <file.vtt> [--json]

The output is for reading and topic grouping by the agent. It does not
translate, summarise, or call any network service.
"""
import argparse
import json
import re
import sys
from pathlib import Path

TIME_RE = re.compile(r"(\d{2}:\d{2}:\d{2}[.,]\d{3})\s+-->\s+(\d{2}:\d{2}:\d{2}[.,]\d{3})")
TAG_RE = re.compile(r"<[^>]+>")


def to_seconds(ts):
    ts = ts.replace(",", ".")
    h, m, s = ts.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def parse(path):
    cues = []
    start = end = None
    buf = []
    for raw in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        m = TIME_RE.search(line)
        if m:
            if start is not None and buf:
                cues.append({"start": start, "end": end, "text": " ".join(buf).strip()})
            start, end = to_seconds(m.group(1)), to_seconds(m.group(2))
            buf = []
            continue
        if not line or line == "WEBVTT" or line.startswith(("NOTE", "STYLE", "REGION")):
            continue
        if line.isdigit():
            continue
        if start is not None:
            buf.append(TAG_RE.sub("", line).strip())
    if start is not None and buf:
        cues.append({"start": start, "end": end, "text": " ".join(buf).strip()})
    # Drop consecutive duplicates, common in auto captions.
    out = []
    for c in cues:
        if c["text"] and (not out or out[-1]["text"] != c["text"]):
            out.append(c)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("vtt")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    cues = parse(args.vtt)
    if args.json:
        json.dump(cues, sys.stdout, ensure_ascii=False, indent=1)
        print()
    else:
        for c in cues:
            print(f"[{c['start']:7.2f} - {c['end']:7.2f}] {c['text']}")
    print(f"# cues={len(cues)}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
