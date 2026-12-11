"""Generate a draft with the Claude API. Structured outputs guarantee the Draft shape."""

from __future__ import annotations

from dataclasses import dataclass

from .brand import Brand
from .models import Brief, Draft
from .prompts import system_prompt, user_prompt

MODEL = "claude-opus-5-5"


class GenerationError(Exception):
    def __init__(self, failure_class: str, message: str, model: str | None = None, usage: dict | None = None):
        super().__init__(message)
        self.failure_class, self.model, self.usage = failure_class, model, usage


@dataclass
class Generation:
    draft: Draft
    model: str
    usage: dict
    stop_reason: str
    system: str
    user: str


def usage_dict(usage) -> dict:
    fields = ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")
    return {f: getattr(usage, f, 0) or 0 for f in fields}


def generate(
    client, brief: Brief, brand: Brand | None, *, model: str = MODEL, with_examples: bool = True
) -> Generation:
    """brand=None is the plain-prompt baseline: network rules only, no brand profile.

    No server-side refusal fallback on purpose: in an evaluation a silent switch to another model would
    invalidate the comparison, so a refusal is recorded as a failure instead.
    """
    system, user = system_prompt(brand, with_examples), user_prompt(brief)
    response = client.messages.parse(
        model=model,
        max_tokens=16000,
        system=system,
        messages=[{"role": "user", "content": user}],
        output_format=Draft,
    )
    usage = usage_dict(response.usage)
    if response.stop_reason == "refusal":
        raise GenerationError("refusal", "model declined", response.model, usage)
    if response.stop_reason == "max_tokens":
        raise GenerationError("truncated", "hit max_tokens", response.model, usage)
    if response.parsed_output is None:
        raise GenerationError("parse_error", "no parsed output", response.model, usage)
    return Generation(response.parsed_output, response.model, usage, response.stop_reason, system, user)
