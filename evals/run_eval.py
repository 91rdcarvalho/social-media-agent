"""Run the brand-vs-plain evaluation.

    python evals/run_eval.py --dry-run                 # offline, fake model, no cost
    python evals/run_eval.py --run pilot --limit 4     # paid: 4 briefs
    python evals/run_eval.py --run full                # paid: every brief

Needs Claude API credentials (`ant auth login`, or ANTHROPIC_API_KEY) except with --dry-run.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from smagent.evaluation import load_briefs, run, summarize
from smagent.generate import MODEL
from smagent.judge import JUDGE_MODEL

HERE = Path(__file__).parent


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", default="dry-run", help="name of the run directory under evals/runs/")
    ap.add_argument("--briefs", type=Path, default=HERE / "briefs.yaml")
    ap.add_argument("--limit", type=int, help="only the first N briefs, alternating clients")
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--judge-model", default=JUDGE_MODEL)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--dry-run", action="store_true", help="fake model, no network, no cost")
    args = ap.parse_args()

    briefs = load_briefs(args.briefs)
    if args.limit:
        by_client: dict[str, list] = {}
        for b in briefs:
            by_client.setdefault(b.client, []).append(b)
        interleaved = [b for group in zip(*by_client.values(), strict=False) for b in group]
        briefs = interleaved[: args.limit]

    if args.dry_run:
        from smagent.fake import FakeClient

        client = FakeClient()
    else:
        import anthropic

        client = anthropic.Anthropic(timeout=300.0, max_retries=3)

    out = HERE / "runs" / args.run
    rows = run(client, briefs, out, model=args.model, judge_model=args.judge_model, workers=args.workers)
    report = summarize(rows)
    (out / "summary.md").write_text(report + "\n", encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
