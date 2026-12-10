#!/usr/bin/env python3
"""Check the local clipper tools. Standard library only. No network access."""
import shutil
import subprocess
import sys
from pathlib import Path

VENV_YTDLP = Path.home() / "workspace/video-tools/venv-clipper/bin/yt-dlp"
VENV_PYTHON = Path.home() / "workspace/video-tools/venv-clipper/bin/python"


def run(cmd):
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
        return out.returncode, (out.stdout or out.stderr).strip()
    except Exception as exc:
        return 1, str(exc)


def main():
    ok = True
    print(f"python: {sys.version.split()[0]}")
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        print("ffmpeg: MISSING")
        ok = False
    else:
        code, text = run([ffmpeg, "-hide_banner", "-filters"])
        has_sub = " subtitles " in text or " ass " in text
        print(f"ffmpeg: {ffmpeg} subtitles_filter={'yes' if has_sub else 'no'}")
        ok = ok and has_sub
    ytdlp = str(VENV_YTDLP) if VENV_YTDLP.exists() else shutil.which("yt-dlp")
    if not ytdlp:
        print("yt-dlp: MISSING")
        ok = False
    else:
        code, text = run([ytdlp, "--version"])
        print(f"yt-dlp: {ytdlp} version={text.splitlines()[0] if text else 'unknown'}")
        ok = ok and code == 0
    if VENV_PYTHON.exists():
        code, text = run([str(VENV_PYTHON), "-c", "import yt_dlp; print('yt_dlp import ok')"])
        print(f"venv python yt_dlp: {'ok' if code == 0 else text}")
        ok = ok and code == 0
    print("RESULT:", "OK" if ok else "NOT READY")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
