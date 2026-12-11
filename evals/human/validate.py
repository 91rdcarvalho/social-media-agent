"""Validate a drafts file: every request id present, every draft matching the Draft schema."""

import json
import sys
from pathlib import Path

from rounds import round_of, round_paths

from smagent.evaluation import load_briefs
from smagent.models import Draft

path = Path(sys.argv[1])
client = path.stem.rsplit("_", 1)[0]
ids = {b.id for b in load_briefs(round_paths(round_of(path.parents[1]))[0]) if b.client == client}
data = json.loads(path.read_text(encoding="utf-8"))
errors = [f"missing {i}" for i in sorted(ids - data.keys())] + [f"unknown {i}" for i in sorted(data.keys() - ids)]
for i, d in data.items():
    try:
        Draft.model_validate(d)
    except Exception as e:
        errors.append(f"{i}: {e}")
print("\n".join(errors) if errors else f"OK: {len(data)} drafts")
sys.exit(1 if errors else 0)
