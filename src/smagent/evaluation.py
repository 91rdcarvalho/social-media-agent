"""Brand profile vs plain prompt, on a fixed set of briefs.

For each brief: generate a draft in both conditions, run the code checks on both, and have a blind
pairwise judge compare them (twice, order swapped). Rows are written as each case finishes, so a crash
loses nothing and a rerun resumes where it stopped.
"""

from __future__ import annotations

import json
import random
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import yaml

from .brand import load_brand
from .checks import pass_rate, run_checks
from .generate import MODEL, GenerationError, generate
from .judge import CRITERIA, JUDGE_MODEL, judge_pair
from .models import Brief
from .render import to_markdown

# $ per million tokens (first-party API). Cache writes 1.25x input, cache reads 0.1x input.
PRICES = {"claude-opus-5-5": (4.0, 20.0), "claude-sonnet-5-5": (2.0, 10.0), "claude-haiku-5-5": (0.10, 0.50)}


def load_briefs(path: Path) -> list[Brief]:
    return [Brief(**b) for b in yaml.safe_load(path.read_text(encoding="utf-8"))["briefs"]]


def cost(model: str, usage: dict) -> float:
    base = next((m for m in PRICES if model.startswith(m)), None)
    if base is None:
        raise ValueError(f"No price for model {model}")
    pin, pout = PRICES[base]
    tokens_in = (
        usage["input_tokens"] + 1.25 * usage["cache_creation_input_tokens"] + 0.1 * usage["cache_read_input_tokens"]
    )
    return (tokens_in * pin + usage["output_tokens"] * pout) / 1e6


def _assert_model(requested: str, served: str) -> None:
    if not served.startswith(requested):
        raise GenerationError("model_mismatch", f"requested {requested}, served {served}", served)


def run_case(client, brief: Brief, out: Path, model: str, judge_model: str) -> dict:
    t0 = time.perf_counter()
    brand = load_brand(brief.client)
    gens = {}
    for condition, b in (("plain", None), ("brand", brand)):
        g = generate(client, brief, b, model=model)
        _assert_model(model, g.model)
        gens[condition] = g
    md = {c: to_markdown(g.draft, brief) for c, g in gens.items()}
    checks = {c: run_checks(g.draft, brief, brand) for c, g in gens.items()}
    verdict = judge_pair(client, brand, brief, treatment=md["brand"], baseline=md["plain"], model=judge_model)
    _assert_model(judge_model, verdict["judge_model"].split("|")[0])

    (out / "outputs").mkdir(exist_ok=True)
    (out / "traces").mkdir(exist_ok=True)
    for c in md:
        (out / "outputs" / f"{brief.id}_{c}.md").write_text(md[c], encoding="utf-8")
    trace = {
        c: [
            {"role": "system", "content": g.system},
            {"role": "user", "content": g.user},
            {"role": "assistant", "content": g.draft.model_dump_json(indent=2)},
        ]
        for c, g in gens.items()
    }
    trace["judge"] = verdict["raw"]
    (out / "traces" / f"{brief.id}.json").write_text(json.dumps(trace, ensure_ascii=False, indent=2), encoding="utf-8")

    gen_cost = sum(cost(g.model, g.usage) for g in gens.values())
    return {
        "prompt_id": brief.id,
        "tags": [brief.client, brief.format, "+".join(brief.networks)],
        "prompt": f"{brief.topic}: {brief.brief}",
        "status": "ok",
        "model": model,
        "judge_model": verdict["judge_model"],
        "grade": {
            "win": verdict["win"],
            "checks_brand": pass_rate(checks["brand"]),
            "checks_plain": pass_rate(checks["plain"]),
            "all_checks_brand": float(all(r["pass"] for r in checks["brand"].values())),
            "all_checks_plain": float(all(r["pass"] for r in checks["plain"].values())),
            **{f"crit_{k}": v for k, v in verdict["criteria"].items()},
        },
        "judge": {k: verdict[k] for k in ("both_bad", "consistent", "reasons")},
        "checks": checks,
        "usage": {c: g.usage for c, g in gens.items()},
        "judge_usage": verdict["judge_usage"],
        "cost_usd": round(gen_cost + cost(judge_model, verdict["judge_usage"]), 5),
        "latency_s": round(time.perf_counter() - t0, 1),
    }


def run(client, briefs: list[Brief], out: Path, *, model=MODEL, judge_model=JUDGE_MODEL, workers=4) -> list[dict]:
    out.mkdir(parents=True, exist_ok=True)
    results_path, errors_path = out / "results.jsonl", out / "errors.jsonl"
    done = set()
    if results_path.exists():
        done = {json.loads(line)["prompt_id"] for line in results_path.read_text().splitlines() if line.strip()}
    todo = [b for b in briefs if b.id not in done]
    print(f"{len(done)} cases already done, {len(todo)} to run")

    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(run_case, client, b, out, model, judge_model): b for b in todo}
        for fut in as_completed(futures):
            b = futures[fut]
            try:
                row = fut.result()
            except GenerationError as e:
                err = {"prompt_id": b.id, "failure_class": e.failure_class, "error": str(e), "model": e.model}
                with errors_path.open("a") as f:
                    f.write(json.dumps(err) + "\n")
                print(f"  {b.id}: {e.failure_class}")
                continue
            except Exception as e:  # harness or API error after the SDK's own retries
                err = {"prompt_id": b.id, "failure_class": "error", "error": f"{type(e).__name__}: {e}"}
                with errors_path.open("a") as f:
                    f.write(json.dumps(err) + "\n")
                print(f"  {b.id}: error {type(e).__name__}")
                continue
            with results_path.open("a") as f:
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
            print(
                f"  {b.id}: win={row['grade']['win']} checks brand/plain {row['grade']['checks_brand']:.2f}/"
                f"{row['grade']['checks_plain']:.2f} ${row['cost_usd']:.3f}"
            )
    if not results_path.exists():
        return []
    return [json.loads(line) for line in results_path.read_text().splitlines() if line.strip()]


def bootstrap_ci(values: list[float], n_boot: int = 2000, seed: int = 0) -> tuple[float, float]:
    rng = random.Random(seed)
    n = len(values)
    means = sorted(sum(rng.choice(values) for _ in range(n)) / n for _ in range(n_boot))
    return means[int(0.025 * n_boot)], means[int(0.975 * n_boot) - 1]


def summarize(rows: list[dict]) -> str:
    if not rows:
        return "No results."
    lines = []

    def stat(name: str, vals: list[float]) -> str:
        lo, hi = bootstrap_ci(vals)
        return f"| {name} | {sum(vals) / len(vals):.2f} | [{lo:.2f}–{hi:.2f}] |"

    for group in ["all"] + sorted({r["tags"][0] for r in rows}):
        rs = [r for r in rows if group == "all" or r["tags"][0] == group]
        g = [r["grade"] for r in rs]
        lines += [f"\n### {group} ({len(rs)} briefs)\n", "| Metric | Mean | 95% bootstrap interval |", "|---|---|---|"]
        lines.append(stat("Pairwise win rate, brand vs plain (0.5 = no difference)", [x["win"] for x in g]))
        for c in CRITERIA:
            lines.append(stat(f"  win rate on {c}", [x[f"crit_{c}"] for x in g]))
        lines.append(stat("Checks passed, brand", [x["checks_brand"] for x in g]))
        lines.append(stat("Checks passed, plain", [x["checks_plain"] for x in g]))
        lines.append(stat("Drafts passing every check, brand", [x["all_checks_brand"] for x in g]))
        lines.append(stat("Drafts passing every check, plain", [x["all_checks_plain"] for x in g]))

    fails = {"brand": {}, "plain": {}}
    for r in rows:
        for cond in fails:
            for name, res in r["checks"][cond].items():
                if not res["pass"]:
                    fails[cond][name] = fails[cond].get(name, 0) + 1
    lines.append("\nCheck failures (drafts): " + "; ".join(f"{c}: {dict(sorted(v.items()))}" for c, v in fails.items()))
    lines.append(f"Judge consistent across both orders: {sum(r['judge']['consistent'] for r in rows)}/{len(rows)}")
    total = sum(r["cost_usd"] for r in rows)
    lines.append(
        f"Cost: ${total:.2f} total, ${total / len(rows):.3f} per brief; "
        f"median latency {sorted(r['latency_s'] for r in rows)[len(rows) // 2]} s per brief"
    )
    return "\n".join(lines)
