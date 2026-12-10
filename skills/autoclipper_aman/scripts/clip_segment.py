#!/usr/bin/env python3
"""Build one Reels clip in a single ffmpeg pass: intro card + segment + outro card.

Usage:
  clip_segment.py <input.mp4> <start_seconds> <end_seconds> <output.mp4> [options]

Why one pass (fixed 6 Dec 2026 after pengguna reported mouth/voice/subtitle delay):
- The segment is cut with trim/atrim + setpts/asetpts inside the filtergraph,
  NOT with `-ss` before `-i`, so audio and video start on the same timeline.
- Intro/segment/outro are joined with the concat FILTER and re-encoded once.
  The old pipeline joined three files with the concat demuxer + `-c copy`;
  intro/outro audio was 44100 Hz while a 48000 Hz source segment stayed
  48000 Hz, so the segment audio played ~8.8% slow and drifted seconds
  behind the video by the end of the clip. Here every branch is resampled
  to 48000 Hz stereo before concat, so no drift is possible.
- Subtitles are burned AFTER concat. The SRT is given in SOURCE timeline
  coordinates; this script shifts every event by (intro_dur - cut_start),
  so the first subtitle lands exactly when the first word is spoken.
  Long events are split into <=2-line chunks with durations proportional
  to character count (the old equal split made mid-sentence text appear
  early/late against the mouth).
- Subtitle style: bottom-center (Alignment=2) with MarginV=340 on a
  1080x1920 canvas, i.e. the bottom edge of the text sits ~340 px above
  the bottom of the screen, above the Facebook Reels UI (caption/buttons).
  BorderStyle=3 draws a semi-transparent black box behind the text.
  PlayResX/PlayResY are mandatory (libass default 384x288 blows text up).
- `-t <total>` caps the output so `-loop 1` image inputs can never make
  ffmpeg encode forever.

Premium blurred-background mode (`--blur-bg`, added 6 Dec 2026 but REJECTED by pengguna the same night — it looked like a repost/comotan; kept in the script only, NOT the standard. Standard for landscape sources is now a full 9:16 portrait crop that excludes the source banner/burned-subtitle zone; see SKILL.md):
- The trimmed segment is split in two. Background: scaled to fill
  1080x1920 (crop-to-fill), strong gaussian blur (sigma 40), darkened
  (brightness -0.25, saturation 0.8). Foreground: scaled to width 1080
  (height follows source aspect) and overlaid slightly above center
  (y = (H-h)/2 - 120) so the subtitle zone below it stays clear.
- Subtitles keep the standard style (MarginV=340, BorderStyle=3) and sit
  on the blurred background below the sharp foreground.
- In blur mode `--band` is ignored (there is no black band anymore);
  `--crop`, if given, applies to the FOREGROUND branch only (e.g. to cut
  a source lower-third/banner out of the sharp frame). Portrait 9:16
  sources do not need this mode.

Rules kept from the skill: caller picks start/end at complete sentence
boundaries; pill-badge watermark on the segment; intro/outro cards;
fade out across the last second (on the outro when present, else on the
segment tail). Standard library only, no shell.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import textwrap

SUB_STYLE = (
    "FontName=DejaVu Sans,FontSize=46,Bold=1,"
    "PrimaryColour=&HFFFFFF,BackColour=&H80000000,"
    "BorderStyle=3,Outline=6,Shadow=0,Alignment=2,"
    "MarginL=40,MarginR=40,MarginV=340,PlayResX=1080,PlayResY=1920"
)
WRAP_WIDTH = 36          # chars per subtitle line at FontSize 46
MAX_LINES = 2            # lines per subtitle event
SAMPLE_RATE = 48000


# ---------- SRT handling ----------

def parse_srt(path):
    """Return list of (start, end, text) from an SRT file."""
    events = []
    block = []
    with open(path, encoding="utf-8-sig") as f:
        lines = f.read().splitlines()
    lines.append("")
    for line in lines:
        if line.strip() == "":
            if len(block) >= 2 and "-->" in block[1]:
                timing = block[1].replace(",", ".")
                a, b = [p.strip() for p in timing.split("-->")]
                text = " ".join(block[2:]).strip()
                if text:
                    events.append((to_seconds(a), to_seconds(b), text))
            block = []
        else:
            block.append(line)
    return events


def to_seconds(ts):
    h, m, s = ts.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def fmt_ts(t):
    ms = int(round(t * 1000))
    h, m = divmod(ms, 3600000)
    m, s = divmod(m, 60000)
    s, ms = divmod(s, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def shift_and_rewrap(events, cut_start, cut_end, intro_dur, timeline):
    """Map SRT events onto the final timeline and rewrap to <=2 lines.

    timeline='source': events use source timestamps; keep the part inside
    [cut_start, cut_end], shift by (intro_dur - cut_start).
    timeline='segment': events already start at 0 at the cut; shift by
    intro_dur only.
    """
    out = []
    for s, e, text in events:
        if timeline == "source":
            if e <= cut_start or s >= cut_end:
                continue
            s, e = max(s, cut_start), min(e, cut_end)
            shift = intro_dur - cut_start
        else:
            if e <= 0 or s >= cut_end - cut_start:
                continue
            s, e = max(s, 0.0), min(e, cut_end - cut_start)
            shift = intro_dur
        s, e = s + shift, e + shift
        lines = textwrap.wrap(text, width=WRAP_WIDTH, break_on_hyphens=False)
        chunks = [lines[i:i + MAX_LINES] for i in range(0, len(lines), MAX_LINES)]
        if len(chunks) == 1:
            out.append((s, e, "\n".join(chunks[0])))
            continue
        # Split duration proportionally to characters per chunk so text
        # tracks the speech rate instead of appearing in equal slices.
        weights = [sum(len(l) for l in ch) for ch in chunks]
        total_w = sum(weights) or 1
        t = s
        for ch, w in zip(chunks, weights):
            d = (e - s) * w / total_w
            out.append((t, t + d, "\n".join(ch)))
            t += d
    return out


def write_srt(events, path):
    with open(path, "w", encoding="utf-8") as f:
        for i, (s, e, text) in enumerate(events, 1):
            f.write(f"{i}\n{fmt_ts(s)} --> {fmt_ts(e)}\n{text}\n\n")


# ---------- ATM OpenShorts: word-by-word highlight (pengguna 6 Dec 2026) ----------
# Observed from OpenShorts: big bold words, current word highlighted.
# Modified for our pipeline: Indonesian text (from our corrected SRT),
# clean single language (NOT bilingual), chunks of 3-4 words, current
# word in yellow, white otherwise, black outline, safe zone MarginV 340.
# Word timings are interpolated inside each SRT cue proportionally to
# word length; cues themselves stay synced to the speech.

KATA_HEADER = """[Script Info]
Title: ATM OpenShorts ID
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Kata,DejaVu Sans,72,&H00FFFFFF,&H0000D4FF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,5,2,2,60,60,340,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

def fmt_ass(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def shift_only(events, cut_start, cut_end, intro_dur, timeline):
    """Map events onto final timeline without rewrapping (for --kata)."""
    out = []
    for s, e, text in events:
        if timeline == "source":
            if e <= cut_start or s >= cut_end:
                continue
            s, e = max(s, cut_start), min(e, cut_end)
            shift = intro_dur - cut_start
        else:
            if e <= 0 or s >= cut_end - cut_start:
                continue
            s, e = max(s, 0.0), min(e, cut_end - cut_start)
            shift = intro_dur
        out.append((s + shift, e + shift, " ".join(text.split())))
    return out

def write_kata_ass(events, path):
    YELLOW = r"{\c&H00D4FF&}"
    WHITE = r"{\c&HFFFFFF&}"
    lines = [KATA_HEADER]
    for start, end, text in events:
        words = text.split()
        if not words:
            continue
        chunks, i = [], 0
        while i < len(words):
            n = 4 if len(words) - i > 4 else len(words) - i
            if len(words) - i == 5:
                n = 3
            chunks.append(words[i:i + n]); i += n
        total_chars = sum(len(w) for w in words) + len(words)
        dur = end - start
        t = start
        for chunk in chunks:
            chunk_chars = sum(len(w) for w in chunk) + len(chunk)
            chunk_dur = dur * chunk_chars / total_chars
            wt = t
            for wi, w in enumerate(chunk):
                wd = chunk_dur * (len(w) + 1) / chunk_chars
                parts = [YELLOW + cw + WHITE if j == wi else cw
                         for j, cw in enumerate(chunk)]
                lines.append(
                    f"Dialogue: 0,{fmt_ass(max(wt, 0))},{fmt_ass(wt + wd)},"
                    f"Kata,,0,0,0,,{' '.join(parts)}")
                wt += wd
            t += chunk_dur
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


# ---------- helpers ----------

def probe_has_audio(ffprobe, path):
    r = subprocess.run(
        [ffprobe, "-v", "error", "-select_streams", "a",
         "-show_entries", "stream=index", "-of", "json", path],
        capture_output=True, text=True)
    try:
        return bool(json.loads(r.stdout).get("streams"))
    except Exception:
        return False


def escape_filter_path(path):
    return path.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


# ---------- main ----------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("start", type=float)
    ap.add_argument("end", type=float)
    ap.add_argument("output")
    ap.add_argument("--intro", help="intro card PNG (shown before segment)")
    ap.add_argument("--intro-dur", type=float, default=2.5)
    ap.add_argument("--outro", help="outro card PNG (shown after segment)")
    ap.add_argument("--outro-dur", type=float, default=2.5)
    ap.add_argument("--watermark", help="pill-badge watermark PNG (segment only)")
    ap.add_argument("--wm-width", type=int, default=469)
    ap.add_argument("--wm-x", type=int, default=16)
    ap.add_argument("--wm-y", type=int, default=16)
    ap.add_argument("--srt", help="subtitle SRT (source timeline by default)")
    ap.add_argument("--srt-timeline", choices=["source", "segment"],
                    default="source")
    ap.add_argument("--kata", action="store_true",
                    help="ATM OpenShorts subtitle: word-by-word highlight "
                         "(current word yellow) in Indonesian from the SRT, "
                         "instead of the standard boxed style")
    ap.add_argument("--crop", help="crop before scaling, W:H:X:Y "
                                   "(foreground only in --blur-bg mode)")
    ap.add_argument("--band", help="black band over source banner, Y:H "
                                   "(ignored in --blur-bg mode)")
    ap.add_argument("--blur-bg", action="store_true",
                    help="premium blurred-background mode for landscape "
                         "sources: blurred darkened fill behind, sharp "
                         "segment scaled to full width and placed above "
                         "center; subtitle sits on the blur below it")
    ap.add_argument("--blur-sigma", type=float, default=40,
                    help="gaussian blur sigma for --blur-bg background")
    ap.add_argument("--blur-y-offset", type=int, default=-120,
                    help="foreground vertical offset from center in px "
                         "(negative = above center)")
    ap.add_argument("--width", type=int, default=1080)
    ap.add_argument("--height", type=int, default=1920)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--fade-out", type=float, default=1.0)
    args = ap.parse_args()

    seg_dur = args.end - args.start
    if seg_dur <= 1.5:
        print("segment too short, need more than 1.5 seconds", file=sys.stderr)
        return 2
    ffmpeg = shutil.which("ffmpeg")
    ffprobe = shutil.which("ffprobe")
    if not ffmpeg or not ffprobe:
        print("ffmpeg/ffprobe not found", file=sys.stderr)
        return 2

    intro_dur = args.intro_dur if args.intro else 0.0
    outro_dur = args.outro_dur if args.outro else 0.0
    total_dur = intro_dur + seg_dur + outro_dur
    full_reels = bool(args.intro or args.outro)
    has_audio = probe_has_audio(ffprobe, args.input)

    # ---- shifted subtitle file (burned after concat) ----
    sub_path = None
    if args.srt and args.kata:
        events = shift_only(parse_srt(args.srt), args.start, args.end,
                            intro_dur, args.srt_timeline)
        if not events:
            print("no subtitle events inside the cut range", file=sys.stderr)
            return 2
        sub_path = os.path.splitext(os.path.abspath(args.output))[0] + ".subs.ass"
        write_kata_ass(events, sub_path)
        print(f"subtitle file (kata): {sub_path}")
        print(f"subtitle cues: {len(events)} | first {events[0][0]:.3f}s "
              f"| last end {events[-1][1]:.3f}s")
    elif args.srt:
        events = shift_and_rewrap(parse_srt(args.srt), args.start, args.end,
                                  intro_dur, args.srt_timeline)
        if not events:
            print("no subtitle events inside the cut range", file=sys.stderr)
            return 2
        sub_path = os.path.splitext(os.path.abspath(args.output))[0] + ".subs.srt"
        write_srt(events, sub_path)
        print(f"subtitle file: {sub_path}")
        print(f"subtitle events: {len(events)} | first {events[0][0]:.3f}s "
              f"| last end {events[-1][1]:.3f}s "
              f"(expected first = intro {intro_dur:.2f} + source_start - cut {args.start:.2f})")

    # ---- inputs ----
    cmd = [ffmpeg, "-hide_banner", "-y", "-i", args.input]
    idx = {"src": 0}
    nxt = 1
    if args.intro:
        cmd += ["-loop", "1", "-i", args.intro]
        idx["intro"] = nxt; nxt += 1
    if args.outro:
        cmd += ["-loop", "1", "-i", args.outro]
        idx["outro"] = nxt; nxt += 1
    if args.watermark:
        cmd += ["-loop", "1", "-i", args.watermark]
        idx["wm"] = nxt; nxt += 1
    need_silence = bool(args.intro or args.outro or not has_audio)
    if need_silence:
        cmd += ["-f", "lavfi", "-i", f"anullsrc=r={SAMPLE_RATE}:cl=stereo"]
        idx["sil"] = nxt; nxt += 1

    S, E = args.start, args.end
    W, H, FPS = args.width, args.height, args.fps
    fc = []

    # ---- segment video: accurate trim, absolute rebase ----
    fade_tail = (not args.outro and args.fade_out > 0)
    if args.blur_bg:
        # Premium blurred background (pengguna 6 Dec 2026): split the trimmed
        # segment; background fills 1080x1920 blurred + darkened,
        # foreground scaled to full width sits above center so the
        # subtitle zone (MarginV 340) below it stays clear.
        if args.band:
            print("note: --band ignored in --blur-bg mode")
        base = [f"trim=start={S:.3f}:end={E:.3f}", f"setpts=PTS-{S:.3f}/TB"]
        fc.append(f"[{idx['src']}:v]{','.join(base)}[segbase]")
        fc.append("[segbase]split=2[segbg0][segfg0]")
        bg = [f"scale={W}:{H}:force_original_aspect_ratio=increase",
              f"crop={W}:{H}", f"gblur=sigma={args.blur_sigma:g}",
              "eq=brightness=-0.25:saturation=0.8",
              f"fps={FPS}", "format=yuv420p", "setsar=1"]
        fc.append(f"[segbg0]{','.join(bg)}[segbg]")
        fg = []
        if args.crop:
            fg.append(f"crop={args.crop}")
        fg += [f"scale={W}:-2", f"fps={FPS}", "format=yuv420p", "setsar=1"]
        fc.append(f"[segfg0]{','.join(fg)}[segfg]")
        fc.append(f"[segbg][segfg]overlay=0:(H-h)/2{args.blur_y_offset:+d}"
                  f",format=yuv420p[segcomp]")
        if fade_tail:
            fc.append(f"[segcomp]fade=t=out:st={seg_dur - args.fade_out:.3f}"
                      f":d={args.fade_out:.3f}[segv0]")
        else:
            fc.append("[segcomp]null[segv0]")
    else:
        segv = [f"trim=start={S:.3f}:end={E:.3f}", f"setpts=PTS-{S:.3f}/TB"]
        if args.crop:
            segv.append(f"crop={args.crop}")
        if full_reels or args.crop:
            segv.append(f"scale={W}:{H}")
        if args.band:
            by, bh = args.band.split(":")
            segv.append(f"drawbox=x=0:y={by}:w={W}:h={bh}:color=black:t=fill")
        segv += [f"fps={FPS}", "format=yuv420p", "setsar=1"]
        if fade_tail:
            segv.append(f"fade=t=out:st={seg_dur - args.fade_out:.3f}:d={args.fade_out:.3f}")
        fc.append(f"[{idx['src']}:v]{','.join(segv)}[segv0]")
    if args.watermark:
        fc.append(f"[{idx['wm']}:v]scale={args.wm_width}:-1,format=rgba[wm]")
        fc.append(f"[segv0][wm]overlay=W-w-{args.wm_x}:{args.wm_y}:shortest=1[segv]")
    else:
        fc.append("[segv0]null[segv]")

    # ---- segment audio: sample-accurate atrim, same absolute rebase ----
    if has_audio:
        sega = [f"atrim=start={S:.3f}:end={E:.3f}", f"asetpts=PTS-{S:.3f}/TB",
                f"aresample={SAMPLE_RATE}",
                "aformat=sample_fmts=fltp:channel_layouts=stereo"]
        if not args.outro and args.fade_out > 0:
            sega.append(f"afade=t=out:st={seg_dur - args.fade_out:.3f}:d={args.fade_out:.3f}")
        fc.append(f"[{idx['src']}:a]{','.join(sega)}[sega]")
    else:
        fc.append(f"[{idx['sil']}:a]atrim=duration={seg_dur:.3f},"
                  f"asetpts=PTS-STARTPTS[sega]")

    # ---- intro / outro branches ----
    branches = []  # (video_label, audio_label) in concat order
    sil_labels = []
    n_sil = (1 if args.intro else 0) + (1 if args.outro else 0)
    if need_silence and n_sil:
        if n_sil == 1:
            sil_labels = [f"[{idx['sil']}:a]"]
        else:
            fc.append(f"[{idx['sil']}:a]asplit={n_sil}" +
                      "".join(f"[sil{i}]" for i in range(n_sil)))
            sil_labels = [f"[sil{i}]" for i in range(n_sil)]

    def card_branch(kind, dur, fade):
        v = [f"scale={W}:{H}", f"fps={FPS}", "format=yuv420p", "setsar=1",
             f"trim=duration={dur:.3f}", "setpts=PTS-STARTPTS"]
        if fade and args.fade_out > 0:
            v.append(f"fade=t=out:st={dur - args.fade_out:.3f}:d={args.fade_out:.3f}")
        fc.append(f"[{idx[kind]}:v]{','.join(v)}[{kind}v]")
        a = [f"atrim=duration={dur:.3f}", "asetpts=PTS-STARTPTS",
             "aformat=sample_fmts=fltp:channel_layouts=stereo"]
        if fade and args.fade_out > 0:
            a.append(f"afade=t=out:st={dur - args.fade_out:.3f}:d={args.fade_out:.3f}")
        fc.append(f"{sil_labels.pop(0)}{','.join(a)}[{kind}a]")
        return (f"[{kind}v]", f"[{kind}a]")

    if args.intro:
        branches.append(card_branch("intro", intro_dur, fade=False))
    branches.append(("[segv]", "[sega]"))
    if args.outro:
        branches.append(card_branch("outro", outro_dur, fade=True))

    # ---- concat filter (single encode, no demuxer seams) ----
    if len(branches) == 1:
        catv, cata = "[segv]", "[sega]"
    else:
        ins = "".join(v + a for v, a in branches)
        fc.append(f"{ins}concat=n={len(branches)}:v=1:a=1[catv][cata]")
        catv, cata = "[catv]", "[cata]"

    # ---- subtitles last, on the final timeline ----
    if sub_path:
        if args.kata:
            fc.append(f"{catv}subtitles='{escape_filter_path(sub_path)}'[vout]")
        else:
            fc.append(f"{catv}subtitles='{escape_filter_path(sub_path)}'"
                      f":force_style='{SUB_STYLE}'[vout]")
        vmap = "[vout]"
    else:
        vmap = catv

    cmd += ["-filter_complex", ";".join(fc),
            "-map", vmap, "-map", cata,
            "-t", f"{total_dur:.3f}",
            "-c:v", "libx264", "-preset", "medium", "-crf", "20",
            "-c:a", "aac", "-b:a", "128k", "-ar", str(SAMPLE_RATE),
            "-movflags", "+faststart", args.output]
    print(" ".join(cmd))
    return subprocess.run(cmd).returncode


if __name__ == "__main__":
    raise SystemExit(main())
