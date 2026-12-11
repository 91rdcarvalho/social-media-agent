"""Write one task file per (client, condition) for drafts produced without the API.

Each file holds the exact system prompt, the user prompts and the JSON schema. A writer that has
seen nothing else (a fresh Claude session) answers it and saves drafts/<client>_<condition>.json.
"""

from __future__ import annotations

import json
from pathlib import Path

from rounds import round_paths

from smagent.brand import load_brand
from smagent.evaluation import load_briefs
from smagent.models import Draft
from smagent.prompts import system_prompt, user_prompt

HERE = Path(__file__).parent


def main(round_name: str = "round1") -> None:
    briefs_file, RUN = round_paths(round_name)
    (RUN / "tasks").mkdir(parents=True, exist_ok=True)
    (RUN / "drafts").mkdir(exist_ok=True)
    briefs = load_briefs(briefs_file)
    schema = json.dumps(Draft.model_json_schema(), indent=1)
    for client in sorted({b.client for b in briefs}):
        mine = [b for b in briefs if b.client == client]
        for condition in ("plain", "brand"):
            system = system_prompt(load_brand(client) if condition == "brand" else None)
            users = "\n\n".join(f"<request id='{b.id}'>\n{user_prompt(b)}\n</request>" for b in mine)
            out = RUN / "drafts" / f"{client}_{condition}.json"
            text = f"""# Writing task: {client}, {condition}

Follow the SYSTEM PROMPT below as your instructions. Answer each REQUEST independently, as if it were
the only one. Use only what is in this file: do not open any other file.

Save the answers to {out} as one JSON object mapping each request id to a draft that matches the
DRAFT SCHEMA, e.g. {{"{mine[0].id}": {{"pieces": [...], "alternative_hooks": [...]}}, ...}}.
Then check it with:
    {HERE.parent.parent / ".venv/bin/python"} {HERE / "validate.py"} {out}
and fix any error it reports.

## SYSTEM PROMPT
{system}

## REQUESTS
{users}

## DRAFT SCHEMA
{schema}
"""
            (RUN / "tasks" / f"{client}_{condition}.md").write_text(text, encoding="utf-8")
            print(RUN / "tasks" / f"{client}_{condition}.md", len(text), "chars")


if __name__ == "__main__":
    import sys

    main(*sys.argv[1:])
