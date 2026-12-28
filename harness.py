#!/usr/bin/env python3
"""agentbench harness — 4-attempt exec-verified repair loop.

Score (Len's spec): total wall-clock / challenges solved, cap 4 attempts.
Works against any OpenAI-compatible endpoint: local omlx :8117 or cloud.

Usage:
  harness.py --model MODEL_ID --base-url URL --api-key KEY --label LABEL [--tasks 01,02]
"""
import argparse, json, subprocess, sys, time, re, os, shutil
from pathlib import Path
import urllib.request

AB = Path(__file__).resolve().parent
TASKS = AB / "tasks"
RESULTS = AB / "results"
PY = str(Path.home() / "dev/llm-benchmark/.venv/bin/python")

SYSTEM = (
    "You are an expert Python developer. You will be given a coding task spec. "
    "Reply with ONE Python file that satisfies it. Output ONLY a single fenced "
    "python code block containing the complete file contents — no prose, no "
    "explanation. If you previously failed tests, the failure output is shown; "
    "fix your code."
)


def chat(base_url, api_key, model, messages, timeout=600, extra=None):
    body = {
        "model": model,
        "messages": messages,
        "temperature": 0.2,
        "max_tokens": 4096,
        "enable_thinking": False,
        "chat_template_kwargs": {"enable_thinking": False},
    }
    for k in ("chat_template_kwargs",):
        if "enable_thinking" in (extra or {}) and k in body and \
                body.get("enable_thinking") != (extra or {}).get("enable_thinking"):
            del body[k]  # avoid conflicting_template_option 400s
    body.update(extra or {})
    req = urllib.request.Request(
        base_url.rstrip("/") + "/v1/chat/completions", data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"})
    t0 = time.monotonic()
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = json.loads(r.read())
    dt = time.monotonic() - t0
    msg = data["choices"][0]["message"]
    content = msg.get("content") or ""
    if not content and msg.get("reasoning_content"):
        content = msg["reasoning_content"]  # thinking leaked; fall back
    usage = data.get("usage", {})
    return content, dt, usage.get("output_tokens", 0)


def extract_code(reply):
    m = re.search(r"```(?:python)?\s*\n(.*?)```", reply, re.DOTALL)
    return m.group(1) if m else reply.strip()


def run_task(task_dir, base_url, api_key, model, max_attempts=4, extra=None):
    mod = (task_dir / "module.txt").read_text().strip()
    spec = (task_dir / "task.md").read_text()
    log = {"task": task_dir.name, "attempts": [], "solved": False}
    messages = [{"role": "system", "content": SYSTEM}]
    for attempt in range(1, max_attempts + 1):
        if attempt == 1:
            user = f"# Task\n\n{spec}\n\nWrite the complete `{mod}.py`."
        else:
            user = (f"Your previous `{mod}.py` FAILED the hidden tests:\n\n"
                    f"```\n{last_fail}\n```\n\nFix it. Output the complete corrected file.")
        messages.append({"role": "user", "content": user})
        reply, dt, toks = chat(base_url, api_key, model, messages, extra=extra)
        code = extract_code(reply)
        # sandbox: write module + tests, run pytest
        run = AB / "sandbox" / "run"
        shutil.rmtree(run, ignore_errors=True)
        run.mkdir(parents=True)
        (run / f"{mod}.py").write_text(code)
        shutil.copy(task_dir / "test_solution.py", run / "test_solution.py")
        texec = time.monotonic()
        try:
            pr = subprocess.run(
                [PY, "-m", "pytest", "test_solution.py", "-q", "--no-header",
                 "-p", "no:cacheprovider", "--timeout=30"],
                cwd=run, capture_output=True, text=True,
                env={**os.environ, "PYTEST_TIMEOUT_METHOD": "signal"}, timeout=120)
            ok = pr.returncode == 0
            out = pr.stdout
        except subprocess.TimeoutExpired as e:
            ok = False
            so = e.stdout or ""
            if isinstance(so, bytes):
                so = so.decode(errors="replace")
            out = so + "\nEXEC TIMEOUT (120s) — your code likely has an infinite loop; use an efficient algorithm and no blocking waits."
        exec_dt = time.monotonic() - texec
        log["attempts"].append({
            "attempt": attempt, "gen_wall": round(dt, 2), "exec_wall": round(exec_dt, 2),
            "out_tokens": toks, "passed": ok,
            "pytest_tail": ((out or "").strip().splitlines() or [""])[-1][:200],
        })
        messages.append({"role": "assistant", "content": reply})
        if ok:
            log["solved"] = True
            log["solved_at_attempt"] = attempt
            break
        last_fail = "\n".join((out or "").strip().splitlines()[-30:])
    total = sum(a["gen_wall"] + a["exec_wall"] for a in log["attempts"])
    log["task_wall"] = round(total, 2)
    return log


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--base-url", default="http://127.0.0.1:8117")
    ap.add_argument("--api-key", default="")
    ap.add_argument("--label", required=True)
    ap.add_argument("--tasks", default="")
    ap.add_argument("--extra", default="{}",
                    help="extra JSON merged into every request body (e.g. thinking knobs)")
    args = ap.parse_args()
    EXTRA = json.loads(args.extra)

    RESULTS.mkdir(exist_ok=True)
    dirs = sorted(TASKS.glob("task_*"))
    if args.tasks:
        want = {f"task_{t}" for t in args.tasks.split(",")}
        dirs = [d for d in dirs if d.name in want]

    logs = []
    t_all = time.monotonic()
    for d in dirs:
        print(f"[{args.label}] {d.name} ...", flush=True)
        log = run_task(d, args.base_url, args.api_key, args.model, extra=EXTRA)
        logs.append(log)
        s = "SOLVED" if log["solved"] else "FAILED"
        print(f"  -> {s} in {len(log['attempts'])} attempt(s), {log['task_wall']}s", flush=True)

    wall = time.monotonic() - t_all
    solved = sum(1 for l in logs if l["solved"])
    total_wall = sum(l["task_wall"] for l in logs)
    score = round(total_wall / solved, 2) if solved else None
    summary = {
        "label": args.label, "model": args.model, "base_url": args.base_url,
        "solved": solved, "total": len(logs), "attempts_total": sum(len(l["attempts"]) for l in logs),
        "total_wall_s": round(total_wall, 1), "wall_s_incl_overhead": round(wall, 1),
        "score_wall_per_solved": score, "tasks": logs,
    }
    out = RESULTS / f"{args.label}.json"
    out.write_text(json.dumps(summary, indent=2))
    print(f"\n=== {args.label}: {solved}/{len(logs)} solved, "
          f"{total_wall:.0f}s total, score {score} s/challenge ===")
    print(f"results -> {out}")


if __name__ == "__main__":
    main()
