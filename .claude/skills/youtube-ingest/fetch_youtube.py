#!/usr/bin/env python3
"""Fetch a YouTube video's metadata + transcript and emit one Markdown document.

Usage:
    python3 fetch_youtube.py <url-or-video-id> [-o OUTDIR] [--langs en,ko]

Writes <OUTDIR>/yt-<videoid>.md and prints a short summary (title, language,
duration, output path) to stdout. Exit codes: 0 ok, 1 no transcript, 2 bad input.

Design: metadata via yt-dlp (fail-soft — transcript still emitted if it breaks),
transcript via youtube-transcript-api (manual captions preferred over auto,
language preference list honored). No media is ever downloaded.
"""
import argparse
import re
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

VIDEO_ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")
URL_PATTERNS = [
    re.compile(r"(?:v=|/videos/|embed/|youtu\.be/|/v/|/e/|shorts/|live/)([A-Za-z0-9_-]{11})"),
]


def extract_video_id(arg: str) -> str:
    if VIDEO_ID_RE.match(arg):
        return arg
    for pat in URL_PATTERNS:
        m = pat.search(arg)
        if m:
            return m.group(1)
    sys.exit_code = 2
    print(f"ERROR: could not extract a video id from: {arg}", file=sys.stderr)
    sys.exit(2)


def fetch_metadata(video_id: str) -> dict:
    """Metadata via yt-dlp, falling back to YouTube oEmbed; fail-soft throughout."""
    url = f"https://www.youtube.com/watch?v={video_id}"
    try:
        import yt_dlp
        opts = {
            "quiet": True, "no_warnings": True, "skip_download": True,
            # web client often trips YouTube's "page needs to be reloaded" bot check
            "extractor_args": {"youtube": {"player_client": ["android", "web"]}},
        }
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(url, download=False)
        return {
            "title": info.get("title"),
            "channel": info.get("channel") or info.get("uploader"),
            "upload_date": info.get("upload_date"),  # YYYYMMDD
            "duration": info.get("duration"),        # seconds
            "view_count": info.get("view_count"),
            "description": info.get("description") or "",
            "url": info.get("webpage_url") or url,
        }
    except Exception as e:
        print(f"WARN: yt-dlp metadata failed ({type(e).__name__}); trying oEmbed.", file=sys.stderr)
    try:
        import json
        import urllib.request
        oembed = f"https://www.youtube.com/oembed?url={url}&format=json"
        with urllib.request.urlopen(oembed, timeout=15) as resp:
            data = json.load(resp)
        return {"title": data.get("title"), "channel": data.get("author_name"), "url": url}
    except Exception as e:
        print(f"WARN: oEmbed metadata failed too ({type(e).__name__}); transcript only.", file=sys.stderr)
        return {"url": url}


def fetch_transcript(video_id: str, langs):
    """Returns (snippets, language, is_generated) or (None, None, None).

    snippets: list of objects/dicts with .text/.start (new API) or ['text']/['start'] (old).
    Prefers manually-created captions in preferred langs, then any manual, then
    auto-generated in preferred langs, then any transcript at all.
    """
    from youtube_transcript_api import YouTubeTranscriptApi

    try:  # v1.x instance API
        api = YouTubeTranscriptApi()
        tlist = api.list(video_id)
    except AttributeError:  # pre-1.0 static API
        try:
            tlist = YouTubeTranscriptApi.list_transcripts(video_id)
        except Exception as e:
            print(f"ERROR: transcript listing failed: {e}", file=sys.stderr)
            return None, None, None
    except Exception as e:
        print(f"ERROR: transcript listing failed: {e}", file=sys.stderr)
        return None, None, None

    manual, generated = [], []
    for t in tlist:
        (generated if t.is_generated else manual).append(t)

    def rank(pool):
        for lang in langs:
            for t in pool:
                if t.language_code == lang or t.language_code.startswith(lang + "-"):
                    return t
        return pool[0] if pool else None

    chosen = rank(manual) or rank(generated)
    if chosen is None:
        return None, None, None
    try:
        fetched = chosen.fetch()
    except Exception as e:
        print(f"ERROR: transcript fetch failed: {e}", file=sys.stderr)
        return None, None, None
    return fetched, chosen.language_code, chosen.is_generated


def snippet_fields(s):
    if isinstance(s, dict):
        return s.get("text", ""), s.get("start", 0.0)
    return getattr(s, "text", ""), getattr(s, "start", 0.0)


def to_paragraphs(snippets, para_seconds=60):
    """Merge caption snippets into ~1-minute paragraphs, each prefixed [MM:SS]."""
    paras, current, para_start = [], [], None
    for s in snippets:
        text, start = snippet_fields(s)
        text = re.sub(r"\s+", " ", text.replace("\n", " ")).strip()
        if not text or text in ("[Music]", "[Applause]", "[음악]", "[박수]"):
            continue
        if para_start is None:
            para_start = start
        if start - para_start >= para_seconds and current:
            paras.append((para_start, " ".join(current)))
            current, para_start = [], start
        current.append(text)
    if current:
        paras.append((para_start or 0.0, " ".join(current)))
    return paras


def fmt_ts(seconds):
    seconds = int(seconds or 0)
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video", help="YouTube URL or 11-char video id")
    ap.add_argument("-o", "--outdir", default=".", help="output directory")
    ap.add_argument("--langs", default="en,ko",
                    help="comma-separated language preference (default en,ko)")
    args = ap.parse_args()

    video_id = extract_video_id(args.video)
    langs = [l.strip() for l in args.langs.split(",") if l.strip()]

    meta = fetch_metadata(video_id)
    snippets, lang, is_generated = fetch_transcript(video_id, langs)

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    outpath = outdir / f"yt-{video_id}.md"

    lines = [f"# {meta.get('title') or 'YouTube video ' + video_id}", ""]
    lines.append(f"- **URL:** {meta.get('url')}")
    if meta.get("channel"):
        lines.append(f"- **Channel:** {meta['channel']}")
    if meta.get("upload_date"):
        d = meta["upload_date"]
        lines.append(f"- **Uploaded:** {d[:4]}-{d[4:6]}-{d[6:]}")
    if meta.get("duration"):
        lines.append(f"- **Duration:** {fmt_ts(meta['duration'])}")
    if lang:
        kind = "auto-generated" if is_generated else "manual"
        lines.append(f"- **Transcript:** {lang} ({kind})")
    lines.append("")

    if meta.get("description"):
        desc = meta["description"].strip()
        if len(desc) > 2000:
            desc = desc[:2000] + " …[truncated]"
        lines += ["## Description", "", desc, ""]

    if snippets:
        lines += ["## Transcript", ""]
        for start, text in to_paragraphs(snippets):
            lines.append(f"**[{fmt_ts(start)}]** {text}")
            lines.append("")
    else:
        lines += ["## Transcript", "", "_No transcript available for this video._", ""]

    outpath.write_text("\n".join(lines), encoding="utf-8")

    print(f"title: {meta.get('title')}")
    print(f"channel: {meta.get('channel')}")
    print(f"duration: {fmt_ts(meta.get('duration'))}" if meta.get("duration") else "duration: unknown")
    if snippets:
        kind = "auto" if is_generated else "manual"
        print(f"transcript: {lang} ({kind}), {len(snippets)} snippets")
    else:
        print("transcript: none")
    print(f"output: {outpath}")
    if not snippets:
        sys.exit(1)


if __name__ == "__main__":
    main()
