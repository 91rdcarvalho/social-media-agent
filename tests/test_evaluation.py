"""The whole evaluation pipeline, offline with the fake client."""

import json

import pytest

from smagent.evaluation import cost, load_briefs, run, summarize
from smagent.fake import FakeClient
from smagent.models import Brief

BRIEFS = [
    Brief(id="g1", client="oficina-gaivota", date="2026-12-15", networks=["instagram"], topic="Jam", brief="sexta 21h"),
    Brief(id="r1", client="ricardo-carvalho", date="2026-12-15", networks=["linkedin"], topic="RAG", brief="eval"),
]


def test_pipeline_writes_rows_outputs_and_summary(tmp_path):
    rows = run(FakeClient(), BRIEFS, tmp_path, workers=1)
    assert {r["prompt_id"] for r in rows} == {"g1", "r1"}
    g1 = next(r for r in rows if r["prompt_id"] == "g1")
    assert g1["grade"]["win"] == 1.0  # brand draft wins in both orders
    assert g1["grade"]["all_checks_brand"] == 1.0 and g1["grade"]["checks_plain"] < 1.0
    assert g1["judge"]["consistent"] == 1.0
    assert g1["cost_usd"] > 0 and g1["usage"]["brand"]["input_tokens"] > 0
    assert (tmp_path / "outputs" / "g1_brand.md").exists()
    assert json.loads((tmp_path / "traces" / "g1.json").read_text())["judge"]
    assert "Pairwise win rate" in summarize(rows)


def test_resume_skips_finished_cases(tmp_path, capsys):
    run(FakeClient(), BRIEFS[:1], tmp_path, workers=1)
    rows = run(FakeClient(), BRIEFS, tmp_path, workers=1)
    assert len(rows) == 2
    assert "1 cases already done, 1 to run" in capsys.readouterr().out


def test_substituted_model_is_an_error_not_a_result(tmp_path):
    rows = run(FakeClient(served_model="claude-haiku-5-5"), BRIEFS[:1], tmp_path, workers=1)
    assert rows == []
    err = json.loads((tmp_path / "errors.jsonl").read_text().splitlines()[0])
    assert err["failure_class"] == "model_mismatch"


def test_cost_uses_cache_multipliers():
    u = {
        "input_tokens": 1_000_000,
        "output_tokens": 0,
        "cache_read_input_tokens": 1_000_000,
        "cache_creation_input_tokens": 0,
    }
    assert cost("claude-opus-5-5", u) == pytest.approx(4.0 + 0.4)


def test_brief_file_is_valid():
    from pathlib import Path

    path = Path(__file__).parents[1] / "evals" / "briefs.yaml"
    if path.exists():
        briefs = load_briefs(path)
        assert len({b.id for b in briefs}) == len(briefs)
