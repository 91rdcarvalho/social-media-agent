"""Score the human blind comparison and the code checks.

python evals/human/score.py evals/runs/human/choices.json
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from rounds import round_paths

from smagent.brand import load_brand
from smagent.checks import run_checks
from smagent.evaluation import bootstrap_ci, load_briefs
from smagent.models import Draft

HERE = Path(__file__).parent
RUN: Path


def check_all(briefs):
    out = {}
    for b in briefs:
        brand = load_brand(b.client)
        for cond in ("plain", "brand"):
            data = json.loads((RUN / "drafts" / f"{b.client}_{cond}.json").read_text(encoding="utf-8"))
            out[(b.id, cond)] = run_checks(Draft.model_validate(data[b.id]), b, brand)
    return out


def fmt(vals):
    lo, hi = bootstrap_ci(vals)
    return f"{sum(vals) / len(vals):.2f} [{lo:.2f}–{hi:.2f}]"


def main() -> None:
    global RUN
    args = sys.argv[1:]
    round_name = args.pop(0) if args and args[0] in ("round1", "round2") else "round1"
    briefs_file, RUN = round_paths(round_name)
    briefs = load_briefs(briefs_file)
    checks = check_all(briefs)
    lines = [
        "## Code checks (all drafts)\n",
        "| Client | Version | Checks passed | Drafts passing every check |",
        "|---|---|---|---|",
    ]
    for client in ["all"] + sorted({b.client for b in briefs}):
        for cond in ("plain", "brand"):
            res = [checks[(b.id, cond)] for b in briefs if client == "all" or b.client == client]
            rates = [sum(r["pass"] for r in x.values()) / len(x) for x in res]
            alls = [float(all(r["pass"] for r in x.values())) for x in res]
            lines.append(f"| {client} | {cond} | {fmt(rates)} | {fmt(alls)} |")
    lines.append("\nFailures by check (number of drafts):\n")
    lines += ["| Check | Plain | Brand |", "|---|---|---|"]
    names = sorted({n for r in checks.values() for n in r})
    for n in names:
        cnt = {
            c: sum(1 for (i, cond), r in checks.items() if cond == c and n in r and not r[n]["pass"])
            for c in ("plain", "brand")
        }
        lines.append(f"| {n} | {cnt['plain']} | {cnt['brand']} |")
    details = [
        f"- {i} ({c}) {n}: {r[n]['detail']}" for (i, c), r in sorted(checks.items()) for n in r if not r[n]["pass"]
    ]
    (RUN / "check_failures.md").write_text("\n".join(details) + "\n", encoding="utf-8")

    if args:
        choices = json.loads(Path(args[0]).read_text(encoding="utf-8"))
        key = json.loads((RUN / "key.json").read_text())
        rows = []
        for b in briefs:
            c = (choices.get(b.id) or {}).get("choice")
            if not c:
                continue
            picked = key[b.id].get(c)  # "brand" / "plain", or None for tie / both_bad
            rows.append(
                {
                    "id": b.id,
                    "client": b.client,
                    "win": 1.0 if picked == "brand" else 0.0 if picked else 0.5,
                    "choice": picked or c,
                    "note": choices[b.id].get("note", ""),
                }
            )
        lines.append(f"\n## Human blind comparison ({len(rows)} briefs judged)\n")
        lines += [
            "| Client | Brand version preferred | Plain preferred | Tie / both unusable | Win rate, brand |",
            "|---|---|---|---|---|",
        ]
        for client in ["all"] + sorted({r["client"] for r in rows}):
            rs = [r for r in rows if client == "all" or r["client"] == client]
            lines.append(
                f"| {client} | {sum(r['choice'] == 'brand' for r in rs)} | "
                f"{sum(r['choice'] == 'plain' for r in rs)} | "
                f"{sum(r['choice'] not in ('brand', 'plain') for r in rs)} | {fmt([r['win'] for r in rs])} |"
            )
        (RUN / "human_results.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    report = "\n".join(lines)
    (RUN / "summary.md").write_text(report + "\n", encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
