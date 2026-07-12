#!/usr/bin/env python3
"""Cross-model grader: a DIFFERENT vendor's model grades an artifact against a rubric.

    python3 .claude/skills/cross-check/grade.py --rubric rubrics/<name>.md \
        [--grader auto|codex|gemini] [--model M] [--timeout 300] [--out verdict.json] \
        <artifact> [<artifact>...]

Routing (auto): any image/PDF artifact -> gemini (vision); otherwise -> codex.
Exit codes: 0 = PASS, 1 = FAIL (verdict), 2 = infra error (CLI missing / not
logged in / bad output) — callers must distinguish 1 from 2 (a loop retries on 1,
stops and reports on 2). Graders run READ-ONLY (codex --sandbox read-only,
gemini --approval-mode plan); they grade, they never modify.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent
SCHEMA = SKILL_DIR / "verdict.schema.json"
VISION_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".pdf"}
CODEX_IMG_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp"}  # codex -i takes images, not PDFs


def gemini_available():
    """Gemini is only usable with an API key now (Google retired the free OAuth tier)."""
    import os
    if os.environ.get("GEMINI_API_KEY"):
        return True
    env = Path.home() / ".gemini" / ".env"
    return env.is_file() and "GEMINI_API_KEY" in env.read_text(encoding="utf-8", errors="ignore")


def pdf_to_pngs(pdf, limit=3):
    """Rasterize first pages of a PDF with macOS sips (page 1) as a codex-vision fallback."""
    out = Path(tempfile.mkdtemp(prefix="crosscheck-")) / (pdf.stem + "-p1.png")
    r = subprocess.run(["sips", "-s", "format", "png", str(pdf), "--out", str(out)],
                       capture_output=True, text=True)
    return [out] if r.returncode == 0 and out.exists() else []

PROMPT_TMPL = """You are an INDEPENDENT GRADER from a different AI vendor. Another model produced
the artifact(s) below; your only job is to grade them against the rubric. You have no
stake in passing them — be strict, cite evidence, and never suggest you could fix
things yourself. Do NOT modify, create, or delete anything.

RUBRIC (the pass bar — grade each criterion listed under "Criteria"):
{rubric}

ARTIFACT(S) to grade:
{artifacts}

Grade every rubric criterion: pass/fail + concrete evidence from the artifact (quote
or describe the exact spot). Overall pass = true only if every MUST criterion passes.
Respond with ONLY a JSON object: {{"pass": bool, "score": 0-100,
"criteria": [{{"criterion": str, "pass": bool, "evidence": str, "fix": str}}],
"summary": str}}"""


def die(code, msg):
    print(f"cross-check: {msg}", file=sys.stderr)
    sys.exit(code)


def build_prompt(rubric_path, artifacts, for_gemini):
    rubric = rubric_path.read_text(encoding="utf-8")
    if for_gemini:
        # @path makes gemini-cli inline the file (works for images/PDFs too)
        art = "\n".join(f"- @{p}" for p in artifacts)
    else:
        art = "\n".join(f"- {p}  (read this file yourself)" for p in artifacts)
    return PROMPT_TMPL.format(rubric=rubric, artifacts=art)


def extract_json(text):
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(0))
    except json.JSONDecodeError:
        return None


def run_codex(prompt, model, timeout, images=None):
    if not shutil.which("codex"):
        die(2, "codex CLI not found — npm install -g @openai/codex")
    with tempfile.NamedTemporaryFile(mode="r", suffix=".txt", delete=False) as f:
        outfile = f.name
    cmd = ["codex", "exec", "--sandbox", "read-only", "--skip-git-repo-check",
           "--output-schema", str(SCHEMA), "-o", outfile]
    for img in images or []:
        cmd += ["-i", str(img)]
    if model:
        cmd += ["-m", model]
    # prompt via stdin: a positional after variadic -i gets eaten as an image arg
    cmd.append("-")
    try:
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        die(2, f"codex timed out after {timeout}s")
    last = Path(outfile).read_text(encoding="utf-8") if Path(outfile).exists() else ""
    if r.returncode != 0 and not last.strip():
        err = (r.stderr or r.stdout or "")
        hint = " (not authenticated — run `codex login`)" \
            if any(s in err for s in ("401", "Unauthorized", "login")) else ""
        die(2, f"codex exec failed{hint}:\n{err[-800:]}")
    return last


def run_gemini(prompt, model, timeout):
    if not shutil.which("gemini"):
        die(2, "gemini CLI not found — npm install -g @google/gemini-cli")
    cmd = ["gemini", "--approval-mode", "plan", "-p", prompt]
    if model:
        cmd += ["-m", model]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        die(2, f"gemini timed out after {timeout}s")
    if r.returncode != 0 and not extract_json(r.stdout or ""):
        err = (r.stderr or r.stdout)[-800:]
        hint = ""
        if "Auth" in err or "GEMINI_API_KEY" in err:
            hint = " (not authenticated — run `gemini` once interactively, or set GEMINI_API_KEY)"
        if "not trusted" in err:
            hint = " (run `gemini` once in this folder and trust it)"
        die(2, f"gemini failed{hint}:\n{err}")
    return r.stdout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("artifacts", nargs="+")
    ap.add_argument("--rubric", required=True)
    ap.add_argument("--grader", choices=["auto", "codex", "gemini"], default="auto")
    ap.add_argument("--model", default=None)
    ap.add_argument("--timeout", type=int, default=300)
    ap.add_argument("--out", default=None, help="also write the verdict JSON here")
    args = ap.parse_args()

    rubric = Path(args.rubric)
    if not rubric.is_file():
        die(2, f"rubric not found: {rubric}")
    artifacts = [Path(a) for a in args.artifacts]
    missing = [str(a) for a in artifacts if not a.exists()]
    if missing:
        die(2, "artifact(s) not found: " + ", ".join(missing))

    def is_vision(p):
        if p.is_dir():
            return any(f.suffix.lower() in VISION_EXT for f in p.rglob("*") if f.is_file())
        return p.suffix.lower() in VISION_EXT

    grader = args.grader
    needs_vision = any(is_vision(a) for a in artifacts)
    if grader == "auto":
        grader = "gemini" if (needs_vision and gemini_available()) else "codex"
    if grader == "gemini" and not gemini_available():
        die(2, "gemini has no API key configured (~/.gemini/.env) — use --grader codex "
               "or add a GEMINI_API_KEY")

    if grader == "codex":
        images = []
        if needs_vision:
            for a in artifacts:
                files = [f for f in a.rglob("*") if f.is_file()] if a.is_dir() else [a]
                for f in files:
                    if f.suffix.lower() in CODEX_IMG_EXT:
                        images.append(f)
                    elif f.suffix.lower() == ".pdf":
                        images += pdf_to_pngs(f)
            if not images:
                die(2, "vision artifacts found but none codex-attachable (and no gemini key)")
        prompt = build_prompt(rubric, artifacts, for_gemini=False)
        raw = run_codex(prompt, args.model, args.timeout, images=images)
    else:
        prompt = build_prompt(rubric, artifacts, for_gemini=True)
        raw = run_gemini(prompt, args.model, args.timeout)

    verdict = extract_json(raw)
    if not verdict or "pass" not in verdict or "criteria" not in verdict:
        die(2, f"grader returned no parseable verdict; raw tail:\n{raw[-800:]}")

    if args.out:
        Path(args.out).write_text(json.dumps(verdict, indent=2, ensure_ascii=False), encoding="utf-8")

    icon = lambda b: "PASS" if b else "FAIL"
    print(f"grader: {grader} | overall: {icon(verdict['pass'])} | score: {verdict.get('score', '?')}/100")
    for c in verdict["criteria"]:
        print(f"  [{icon(c['pass'])}] {c['criterion']}")
        print(f"         evidence: {c['evidence']}")
        if not c["pass"] and c.get("fix"):
            print(f"         fix: {c['fix']}")
    print(f"summary: {verdict.get('summary', '')}")
    sys.exit(0 if verdict["pass"] else 1)


if __name__ == "__main__":
    main()
