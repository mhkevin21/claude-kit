#!/usr/bin/env python3
"""Claude Code status line (multi-row):

  Fable 5 │ 🧠 118k/1M (12%) │ 💰 $4.12 │ ⏱ 1h04m
  Claude   5h ██████░░░░ 53%   wk █░░░░░░░░░  6%   Fable █░░░░░░░░░  9%   ⟳ 5h in 2h27m · wk in 2d06h
  Codex    5h ███░░░░░░░ 27%   wk ░░░░░░░░░░  4%   ⟳ 5h in 1h12m
  Gemini   api █░░░░░░░░░  6%   (14/250 req)   cli 3/1000   ⟳ day in 7h41m PT

- Claude plan limits (the /usage panel numbers) come from Anthropic's OAuth usage
  endpoint. The token is read from ~/.claude/.credentials.json (Windows/Linux) or
  the macOS Keychain, only sent to api.anthropic.com and never written anywhere;
  the (non-sensitive) usage response is cached 60s. Both the 5-hour and weekly
  windows report a reset time; the weekly one covers the per-model caps too.
- Codex limits are read from the newest ~/.codex/sessions rollout file, which records
  the rate-limit percentages the OpenAI backend returned on the last request.
- Gemini has no weekly window and no remaining-quota API on any auth path, so its
  two daily buckets are counted locally: `api` from the usage log the gemini MCP
  server writes, `cli` from ~/.gemini/tmp/*/logs.json. See the Gemini section for
  why these are separate allowances and both are lower bounds.
"""
import glob
import json
import os
import subprocess
import sys
import time
import urllib.request
from datetime import datetime, timedelta, timezone

DIM = "\033[2m"
RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[36m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RED = "\033[31m"

HOME = os.path.expanduser("~")
CACHE_FILE = os.path.join(HOME, ".claude", "statusline-cache.json")
CACHE_TTL = 60  # seconds
DEFAULT_CTX_LIMIT = 200_000
LABEL_WIDTH = 9
BAR_WIDTH = 10
CELL_GAP = "   "


def pct_color(p):
    return GREEN if p < 50 else YELLOW if p < 80 else RED


def bar_cell(label, p):
    """e.g. 'wk █░░░░░░░░░  6%'"""
    filled = max(0, min(BAR_WIDTH, round(p / 100 * BAR_WIDTH)))
    bar = (f"{pct_color(p)}{'█' * filled}{RESET}"
           f"{DIM}{'░' * (BAR_WIDTH - filled)}{RESET}")
    return f"{label} {bar} {pct_color(p)}{p:>3.0f}%{RESET}"


def row(name, cells):
    return f"{BOLD}{name:<{LABEL_WIDTH}}{RESET}" + CELL_GAP.join(cells)


def fmt_tokens(n):
    if n >= 1_000_000:
        return f"{n / 1_000_000:g}M"
    if n >= 1_000:
        return f"{n / 1_000:.0f}k"
    return str(n)


def fmt_countdown(seconds):
    if seconds <= 0:
        return "now"
    m = int(seconds // 60)
    h, m = divmod(m, 60)
    d, h = divmod(h, 24)
    if d:
        return f"{d}d{h:02d}h"
    return f"{h}h{m:02d}m" if h else f"{m}m"


# ---------------------------------------------------------------- context

def context_from_transcript(path):
    """Context = token usage of the last main-thread assistant message."""
    if not path or not os.path.exists(path):
        return None
    try:
        with open(path, "rb") as f:
            try:
                f.seek(-400_000, os.SEEK_END)
            except OSError:
                f.seek(0)
            lines = f.read().decode("utf-8", "ignore").splitlines()
    except OSError:
        return None
    for line in reversed(lines):
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        if entry.get("isSidechain"):
            continue
        usage = (entry.get("message") or {}).get("usage")
        if isinstance(usage, dict) and usage.get("input_tokens") is not None:
            return (
                usage.get("input_tokens", 0)
                + usage.get("cache_read_input_tokens", 0)
                + usage.get("cache_creation_input_tokens", 0)
            )
    return None


# ---------------------------------------------------------------- Claude plan limits

def _oauth_token():
    """Windows/Linux: ~/.claude/.credentials.json. macOS: Keychain."""
    try:
        with open(os.path.join(HOME, ".claude", ".credentials.json")) as f:
            token = (json.load(f).get("claudeAiOauth") or {}).get("accessToken")
        if token:
            return token
    except (OSError, ValueError):
        pass
    if sys.platform == "darwin":
        try:
            creds = subprocess.run(
                ["security", "find-generic-password",
                 "-s", "Claude Code-credentials", "-w"],
                capture_output=True, text=True, timeout=5,
            )
            if creds.returncode == 0:
                return (json.loads(creds.stdout).get("claudeAiOauth") or {}
                        ).get("accessToken")
        except (OSError, ValueError, subprocess.SubprocessError):
            pass
    return None


def fetch_claude_usage():
    token = _oauth_token()
    if not token:
        return None
    req = urllib.request.Request(
        "https://api.anthropic.com/api/oauth/usage",
        headers={"Authorization": "Bearer " + token,
                 "anthropic-beta": "oauth-2025-04-20"},
    )
    with urllib.request.urlopen(req, timeout=3) as r:
        return json.loads(r.read())


def claude_usage_cached():
    cached = None
    try:
        with open(CACHE_FILE) as f:
            cached = json.load(f)
    except (OSError, ValueError):
        pass
    if cached and time.time() - cached.get("fetched_at", 0) < CACHE_TTL:
        return cached.get("data")
    try:
        data = fetch_claude_usage()
        if data:
            tmp = CACHE_FILE + ".tmp"
            with open(tmp, "w") as f:
                json.dump({"fetched_at": time.time(), "data": data}, f)
            os.replace(tmp, CACHE_FILE)
            return data
    except Exception:
        pass
    return cached.get("data") if cached else None  # stale beats nothing


def claude_row():
    data = claude_usage_cached()
    if not data:
        return None
    cells = []
    resets = {}  # window label -> earliest reset time for that window

    def note_reset(label, iso):
        try:
            when = datetime.fromisoformat(iso)
        except (ValueError, TypeError):
            return
        if when.tzinfo is None:
            when = when.replace(tzinfo=timezone.utc)
        if label not in resets or when < resets[label]:
            resets[label] = when

    limits = data.get("limits") or []
    for lim in limits:
        p = lim.get("percent")
        if p is None:
            continue
        kind = lim.get("kind")
        if kind == "session":
            cells.append(bar_cell("5h", p))
            note_reset("5h", lim.get("resets_at"))
        elif kind == "weekly_all":
            cells.append(bar_cell("wk", p))
            note_reset("wk", lim.get("resets_at"))
        elif kind == "weekly_scoped":
            # per-model weekly cap (e.g. Fable) — shares the weekly window,
            # but take the earliest in case the backend ever staggers them
            name = (((lim.get("scope") or {}).get("model") or {})
                    .get("display_name") or "model")
            cells.append(bar_cell(name, p))
            note_reset("wk", lim.get("resets_at"))
    if not cells:  # older response shape fallback
        for key, label in (("five_hour", "5h"), ("seven_day", "wk")):
            window = data.get(key) or {}
            u = window.get("utilization")
            if u is not None:
                cells.append(bar_cell(label, u))
                note_reset(label, window.get("resets_at"))
    if not cells:
        return None

    now = datetime.now(timezone.utc)
    countdowns = [f"{label} in {fmt_countdown((resets[label] - now).total_seconds())}"
                  for label in ("5h", "wk") if label in resets]
    if countdowns:
        cells.append(f"{DIM}⟳ " + " · ".join(countdowns) + RESET)
    return row("Claude", cells)


# ---------------------------------------------------------------- Codex limits

def find_key(obj, key):
    if isinstance(obj, dict):
        if key in obj:
            return obj[key]
        for v in obj.values():
            hit = find_key(v, key)
            if hit is not None:
                return hit
    elif isinstance(obj, list):
        for v in obj:
            hit = find_key(v, key)
            if hit is not None:
                return hit
    return None


def _codex_rate_limit_records(max_files=10):
    """(mtime, rate_limits dict) per record, newest session file first.

    When the plan window is exhausted AND no flexible credits remain, the
    backend returns primary/secondary as null with a credits:{has_credits:
    false} object — so the NEWEST record may carry no bars at all, and the
    last usable percentages live in an earlier file. Scan back for both.
    """
    files = glob.glob(os.path.join(HOME, ".codex", "sessions", "*", "*", "*", "*.jsonl"))
    for path in sorted(files, key=os.path.getmtime, reverse=True)[:max_files]:
        try:
            with open(path, "rb") as f:
                try:
                    f.seek(-300_000, os.SEEK_END)
                except OSError:
                    f.seek(0)
                lines = f.read().decode("utf-8", "ignore").splitlines()
        except OSError:
            continue
        for line in reversed(lines):
            if '"rate_limits"' not in line:
                continue
            try:
                limits = find_key(json.loads(line), "rate_limits")
            except ValueError:
                continue
            if isinstance(limits, dict):
                yield os.path.getmtime(path), limits


def _codex_window_label(win):
    """Label a rate-limit slot by its actual window length, not slot position.
    (Team plans report ONLY a weekly window, and it arrives in `primary`.)"""
    minutes = win.get("window_minutes")
    if minutes is None:
        return "?"
    if minutes == 300:
        return "5h"
    if minutes == 10080:
        return "wk"
    if minutes % 1440 == 0:
        return f"{minutes // 1440}d"
    if minutes % 60 == 0:
        return f"{minutes // 60}h"
    return f"{minutes}m"


def codex_row():
    newest = None            # newest record of ANY shape (credit status lives here)
    bars = bars_mtime = None  # newest record that still has used_percent numbers
    for mtime, limits in _codex_rate_limit_records():
        if newest is None:
            newest = limits
        if any((limits.get(s) or {}).get("used_percent") is not None
               for s in ("primary", "secondary")):
            bars, bars_mtime = limits, mtime
            break
    if newest is None:
        return None

    cells, reset_txt, reset_left = [], None, None
    if bars:
        windows = [w for w in (bars.get("primary"), bars.get("secondary"))
                   if isinstance(w, dict) and w.get("used_percent") is not None]
        for win in windows:
            cells.append(bar_cell(_codex_window_label(win), win["used_percent"]))
        # countdown for the shortest window that has a reset time
        timed = [w for w in windows
                 if w.get("resets_at") is not None
                 or w.get("resets_in_seconds") is not None]
        if timed:
            win = min(timed, key=lambda w: w.get("window_minutes") or 10**9)
            resets_at = win.get("resets_at")
            if resets_at is None:
                resets_at = bars_mtime + win["resets_in_seconds"]
            label = _codex_window_label(win)
            reset_left = resets_at - time.time()
            reset_txt = (f"⟳ {label} resets in " + fmt_countdown(reset_left)
                         if reset_left > 0 else f"⟳ {label} window reset")

    credits = newest.get("credits")
    out_of_credits = (isinstance(credits, dict)
                      and credits.get("has_credits") is False
                      and not credits.get("unlimited"))
    if out_of_credits:
        if reset_left is not None and reset_left > 0:
            cells.append(f"{RED}⛔ out of credits · {reset_txt}{RESET}")
        else:
            cells.append(f"{YELLOW}⛔ was out of credits · "
                         f"{reset_txt or 'window reset'} — retry{RESET}")
    else:
        if reset_txt:
            cells.append(f"{DIM}{reset_txt}{RESET}")
        if isinstance(credits, dict) and credits.get("balance") is not None:
            cells.append(f"{DIM}credits: {credits['balance']}{RESET}")

    if bars_mtime:
        age = time.time() - bars_mtime
        if age > 6 * 3600:
            cells.append(f"{DIM}(bars {int(age // 3600)}h old){RESET}")
    if not cells:
        cells.append(f"{DIM}no usage data in recent sessions{RESET}")
    return row("Codex", cells)


# ---------------------------------------------------------------- Gemini today
#
# Gemini has NO weekly window and no 5-hour window — every documented Google quota
# is per-minute and per-day only, on every auth path (verified 2026-07-25 against
# ai.google.dev/gemini-api/docs/rate-limits and the gemini-cli quota-and-pricing
# doc). There is also no API that reports remaining quota, so both numbers below
# are locally counted lower bounds.
#
# Two SEPARATE quota buckets are in play here, so they get separate counters:
#   api — the gemini MCP server (~/.claude/mcp-servers/gemini-mcp.js) calling
#         generativelanguage.googleapis.com with GEMINI_API_KEY. This is what
#         Claude Code's ask_gemini tool spends. Free API tier = 250 req/day,
#         resetting at midnight Pacific.
#   cli — the Gemini CLI logged in with a personal Google account (oauth-personal),
#         a different allowance entirely: 1000 req/day free, 1500 on AI Pro, 2000
#         on AI Ultra. Its daily window is reported to roll from first use rather
#         than resetting at a fixed clock time, so no countdown is shown for it.
GEMINI_API_DAILY_FREE = 250
GEMINI_CLI_DAILY_FREE = 1000
GEMINI_MCP_USAGE_LOG = os.path.join(HOME, ".gemini", "claude-mcp-usage.jsonl")

try:
    from zoneinfo import ZoneInfo
    PACIFIC = ZoneInfo("America/Los_Angeles")
except Exception:
    PACIFIC = None


def _today_pt():
    now_pt = datetime.now(PACIFIC) if PACIFIC else datetime.now().astimezone()
    return now_pt, now_pt.date()


def _gemini_mcp_count(today_pt):
    """Successful ask_gemini calls today, from the MCP server's own usage log."""
    count = 0
    try:
        with open(GEMINI_MCP_USAGE_LOG, encoding="utf-8") as f:
            for line in f:
                try:
                    entry = json.loads(line)
                except ValueError:
                    continue
                if entry.get("ok") is False:
                    continue
                ms = entry.get("t")
                if not isinstance(ms, (int, float)):
                    continue
                when = datetime.fromtimestamp(ms / 1000, timezone.utc)
                when_pt = when.astimezone(PACIFIC) if PACIFIC else when.astimezone()
                if when_pt.date() == today_pt:
                    count += 1
    except OSError:
        return None
    return count


def _gemini_cli_count(today_pt):
    """Prompts entered in the Gemini CLI today. A turn can span several backend
    requests, so this undercounts the CLI's own quota."""
    logs = glob.glob(os.path.join(HOME, ".gemini", "tmp", "*", "logs.json"))
    if not logs:
        return None
    count = 0
    for path in logs:
        try:
            with open(path, encoding="utf-8") as f:
                entries = json.load(f)
        except (OSError, ValueError):
            continue
        for entry in entries:
            ts = entry.get("timestamp")
            if not ts:
                continue
            try:
                when = datetime.fromisoformat(ts.replace("Z", "+00:00"))
            except ValueError:
                continue
            when_pt = when.astimezone(PACIFIC) if PACIFIC else when.astimezone()
            if when_pt.date() == today_pt:
                count += 1
    return count


def gemini_row():
    now_pt, today_pt = _today_pt()
    api = _gemini_mcp_count(today_pt)
    cli = _gemini_cli_count(today_pt)
    if api is None and cli is None:
        return None

    cells = []
    if api is not None:
        p = min(100, api / GEMINI_API_DAILY_FREE * 100)
        cells.append(bar_cell("api", p))
        cells.append(f"{DIM}({api}/{GEMINI_API_DAILY_FREE} req){RESET}")
    if cli:  # only worth a cell once the CLI has actually been used today
        cells.append(f"{DIM}cli {cli}/{GEMINI_CLI_DAILY_FREE}{RESET}")
    if not cells:
        return None

    midnight_pt = (now_pt + timedelta(days=1)).replace(hour=0, minute=0,
                                                       second=0, microsecond=0)
    left = (midnight_pt - now_pt).total_seconds()
    cells.append(f"{DIM}⟳ day in {fmt_countdown(left)} PT{RESET}")
    return row("Gemini", cells)


# ---------------------------------------------------------------- main

def main():
    # Windows pipes default to the locale codepage (cp949 here) — force UTF-8
    # so the emoji/bar glyphs survive.
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass

    try:
        data = json.load(sys.stdin)
    except ValueError:
        data = {}

    model = data.get("model") or {}
    model_name = model.get("display_name") or model.get("id") or "?"
    model_id = model.get("id") or ""

    ctx_limit = 1_000_000 if "[1m]" in model_id else DEFAULT_CTX_LIMIT
    ctx_used = None
    native = data.get("context_window") or data.get("context")
    if isinstance(native, dict):
        ctx_used = native.get("used_tokens") or native.get("input_tokens")
        ctx_limit = native.get("max_tokens") or native.get("limit") or ctx_limit
    if ctx_used is None:
        ctx_used = context_from_transcript(data.get("transcript_path"))

    cost = data.get("cost") or {}
    usd = cost.get("total_cost_usd")
    dur_ms = cost.get("total_duration_ms") or 0

    parts = [f"{BOLD}{CYAN}{model_name}{RESET}"]
    if ctx_used is not None:
        p = ctx_used / ctx_limit * 100
        parts.append(
            f"\U0001f9e0 {pct_color(p)}{fmt_tokens(ctx_used)}/{fmt_tokens(ctx_limit)}"
            f" ({p:.0f}%){RESET}"
        )
    if usd is not None:
        parts.append(f"\U0001f4b0 ${usd:.2f}")
    if dur_ms:
        mins = int(dur_ms / 60_000)
        h, m = divmod(mins, 60)
        parts.append(f"⏱ {h}h{m:02d}m" if h else f"⏱ {m}m")

    lines = [f" {DIM}│{RESET} ".join(parts)]
    for row_fn in (claude_row, codex_row, gemini_row):
        try:
            r = row_fn()
        except Exception:
            r = None
        if r:
            lines.append(r)

    print("\n".join(lines))


if __name__ == "__main__":
    main()
