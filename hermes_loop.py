#!/usr/bin/env python3
"""Hermes-driven agentbench: same 10 tasks, model = v100 qwen27b, loop driven
by a Hermes-side script (vs harness.py's minimal client). Identical rules:
4 attempts, pytest feedback, wall clock per task."""
import json, re, time, subprocess, pathlib, sys, urllib.request

AB = pathlib.Path("$HOME/agentbench")
PY = str(AB.parent / ".venv/bin/python")

def call_v100(messages, timeout=900):
    body = {"model": "swift-1.5-qwen3.8-27b-orcarouter", "messages": messages,
            "temperature": 0.2, "max_tokens": 8192,
            "enable_thinking": True}
    req = urllib.request.Request(
        "http://YOUR_V100_HOST:8080/v1/chat/completions",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "Authorization": "Bearer none"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        d = json.loads(r.read())
    if "error" in d:
        raise RuntimeError(str(d["error"])[:200])
    m = d["choices"][0]["message"]
    return (m.get("content") or ""), d.get("usage", {})

SYSTEM = ("You are an expert Python developer. Read the task and output a single "
          "fenced python code block containing the COMPLETE file. No prose outside the block.")

results = []
for d in sorted(AB.glob("tasks/task_*")):
    mod = (d / "module.txt").read_text().strip()
    spec = (d / "task.md").read_text()
    messages = [{"role": "system", "content": SYSTEM},
                {"role": "user", "content": spec}]
    t_start = time.monotonic()
    solved, att, last = False, 0, ""
    for attempt in range(4):
        att += 1
        reply, usage = call_v100(messages)
        m = re.search(r"```(?:python)?\s*\n(.*?)```", reply, re.DOTALL)
        code = m.group(1) if m else reply.strip()
        if not code.strip():
            # model burned the cap on reasoning with no code emitted -> nudge, don't score
            messages.append({"role": "assistant", "content": "(no code block emitted)"})
            messages.append({"role": "user", "content":
                "You emitted no code. Skip the reasoning preamble and output the complete "
                "file in a single fenced python block NOW."})
            att_skipped = att
            continue
        run = AB / "sandbox" / "run"
        run.mkdir(parents=True, exist_ok=True)
        (run / f"{mod}.py").write_text(code)
        subprocess.run(["cp", str(d / "test_solution.py"), str(run / "test_solution.py")],
                       check=True)
        try:
            pr = subprocess.run([PY, "-m", "pytest", "-q", "--timeout=30",
                                 str(run / "test_solution.py")],
                                capture_output=True, text=True, timeout=120)
            lines = [l for l in pr.stdout.strip().splitlines() if l.strip()]
            tail = lines[-1] if lines else ""
            passed = pr.returncode == 0
        except subprocess.TimeoutExpired:
            tail = "EXEC TIMEOUT (120s)"; passed = False
        if passed:
            solved = True; break
        messages.append({"role": "assistant", "content": reply[:3000]})
        messages.append({"role": "user", "content":
            f"Your previous `{mod}.py` FAILED the hidden tests:\n\n```\n{tail}\n```\n\n"
            f"Fix it. Output the complete corrected file."})
        last = tail
    wall = time.monotonic() - t_start
    results.append({"task": d.name, "solved": solved, "attempts": att,
                    "wall": round(wall, 1), "last_fail": last[:100]})
    print(f"{d.name}: {'SOLVED' if solved else 'FAILED'} in {att} attempts, {wall:.1f}s",
          flush=True)

solved_n = sum(r["solved"] for r in results)
total_w = sum(r["wall"] for r in results)
score = total_w / solved_n if solved_n else float("inf")
print(f"\nHERMES-DRIVEN v100 qwen27b (budget768): {solved_n}/10, {total_w:.0f}s total, "
      f"score {score:.2f} s/challenge")
json.dump(results, open(AB / "results" / "hermes-loop.json", "w"), indent=1)
