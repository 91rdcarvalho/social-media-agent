"""Load a client's brand profile (prose rules, machine rules, past posts) from clients/<name>/."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
CLIENTS = ROOT / "clients"


@dataclass
class Brand:
    name: str
    docs: dict[str, str]  # brand/*.md file name -> text
    rules: dict  # brand/rules.yaml
    examples: dict[str, str] = field(default_factory=dict)  # network -> concatenated past posts

    def as_prompt(self, with_examples: bool = True) -> str:
        parts = [f"<brand client='{self.name}'>"]
        for fname, text in sorted(self.docs.items()):
            parts.append(f"<file name='{fname}'>\n{text.strip()}\n</file>")
        if with_examples and self.examples:
            for net, text in sorted(self.examples.items()):
                parts.append(f"<past_posts network='{net}'>\n{text.strip()}\n</past_posts>")
        parts.append("</brand>")
        return "\n".join(parts)

    @property
    def text(self) -> str:
        """All brand text, used to decide which facts are supported."""
        return "\n".join(list(self.docs.values()) + list(self.examples.values()))


def load_brand(name: str, clients_dir: Path = CLIENTS) -> Brand:
    base = clients_dir / name
    if not base.is_dir():
        raise FileNotFoundError(f"No client folder: {base}")
    docs = {p.name: p.read_text(encoding="utf-8") for p in sorted((base / "brand").glob("*.md"))}
    rules_path = base / "brand" / "rules.yaml"
    rules = yaml.safe_load(rules_path.read_text(encoding="utf-8")) if rules_path.exists() else {}
    examples = {}
    for net_dir in sorted((base / "examples").glob("*")):
        texts = [p.read_text(encoding="utf-8") for p in sorted(net_dir.glob("*.md"))]
        if net_dir.is_dir() and texts:
            examples[net_dir.name] = "\n\n".join(texts)
    return Brand(name=name, docs=docs, rules=rules or {}, examples=examples)
