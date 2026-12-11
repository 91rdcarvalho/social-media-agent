"""Where each evaluation round keeps its briefs and outputs."""

from pathlib import Path

EVALS = Path(__file__).parents[1]
ROUNDS = {
    "round1": (EVALS / "briefs.yaml", EVALS / "runs" / "human"),
    "round2": (EVALS / "briefs_round2.yaml", EVALS / "runs" / "round2"),
    "round3": (EVALS / "briefs_round3.yaml", EVALS / "runs" / "round3"),
}


def round_paths(name: str) -> tuple[Path, Path]:
    return ROUNDS[name]


def round_of(run_dir: Path) -> str:
    return next(k for k, (_, d) in ROUNDS.items() if d.resolve() == run_dir.resolve())
