"""Rule checks in code: the parts of the brand and platform rules that don't need judgement.

Each check returns (passed, detail). `run_checks` returns a dict of check name -> {"pass", "detail"}.
Checks that don't apply (e.g. no palette defined) are left out rather than counted as passes.
"""

from __future__ import annotations

import re
import unicodedata

from .brand import Brand
from .models import Brief, Draft

PLATFORM_LIMITS = {"x": 280, "instagram": 2200, "linkedin": 3000}
DEFAULT_HASHTAGS = {"linkedin": (3, 5), "instagram": (5, 15), "x": (0, 2), "facebook": (0, 5)}

HASHTAG_RE = re.compile(r"(?<![\w&])#\w+", re.UNICODE)
HEX_RE = re.compile(r"#[0-9a-fA-F]{6}\b")
EMOJI_RE = re.compile(
    "[\U0001f300-\U0001faff\U00002600-\U000027bf\U0001f000-\U0001f2ff\U00002190-\U000021ff\U00002b00-\U00002bff]"
)
DIGITS_RE = re.compile(r"\d{2,}")
PRICE_RE = re.compile(r"€|\beuros?\b|\bEUR\b", re.IGNORECASE)


def fold(text: str) -> str:
    text = unicodedata.normalize("NFKD", text.lower())
    return "".join(c for c in text if not unicodedata.combining(c))


def hashtags(text: str) -> list[str]:
    return HASHTAG_RE.findall(text)


def _check_networks(draft: Draft, brief: Brief, rules: dict):
    present = [p.network for p in draft.pieces]
    allowed = set(brief.networks)
    for net in brief.networks:
        allowed |= set((rules.get("always_pair") or {}).get(net, []))
    missing = sorted(set(brief.networks) - set(present))
    extra = sorted(set(present) - allowed)
    dupes = sorted({n for n in present if present.count(n) > 1})
    ok = not (missing or extra or dupes)
    return ok, f"missing={missing} extra={extra} duplicated={dupes}" if not ok else "ok"


def _check_pairing(draft: Draft, brief: Brief, rules: dict):
    present = {p.network for p in draft.pieces}
    needed = set()
    for net in brief.networks:
        needed |= set((rules.get("always_pair") or {}).get(net, []))
    missing = sorted(needed - present)
    return not missing, f"missing paired networks {missing}" if missing else "ok"


def _check_lengths(draft: Draft):
    bad = []
    for p in draft.pieces:
        limit = PLATFORM_LIMITS.get(p.network)
        if not limit:
            continue
        for i, post in enumerate(p.posts if p.network == "x" else ["\n".join(p.posts)]):
            if len(post) > limit:
                bad.append(f"{p.network}[{i}] {len(post)}>{limit}")
    return not bad, "; ".join(bad) or "ok"


def _check_hashtag_counts(draft: Draft, rules: dict):
    bad = []
    conf = rules.get("hashtags") or {}
    for p in draft.pieces:
        lo, hi = DEFAULT_HASHTAGS.get(p.network, (0, 30))
        if p.network in conf:
            lo, hi = conf[p.network].get("min", lo), conf[p.network].get("max", hi)
        texts = p.posts if p.network == "x" else ["\n".join(p.posts)]
        for i, t in enumerate(texts):
            n = len(hashtags(t))
            if not lo <= n <= hi and not (p.network == "x" and n == 0 and lo == 0):
                bad.append(f"{p.network}[{i}] {n} not in [{lo},{hi}]")
    return not bad, "; ".join(bad) or "ok"


def _check_required_hashtags(draft: Draft, rules: dict):
    bad = []
    for p in draft.pieces:
        for tag in (rules.get("required_hashtags") or {}).get(p.network, []):
            if fold(tag) not in {fold(h) for h in hashtags("\n".join(p.posts))}:
                bad.append(f"{p.network} lacks {tag}")
    return not bad, "; ".join(bad) or "ok"


def _check_banned(draft: Draft, rules: dict):
    found = []
    for p in draft.pieces:
        text = fold("\n".join(p.posts) + "\n" + p.design.text_on_image)
        for phrase in rules.get("banned_phrases") or []:
            if re.search(rf"(?<!\w){re.escape(fold(phrase))}(?!\w)", text):
                found.append(f"{p.network}: '{phrase}'")
    return not found, "; ".join(found) or "ok"


def _check_emoji(draft: Draft, rules: dict):
    cap = rules["emoji_max"]
    bad = []
    for p in draft.pieces:
        for i, post in enumerate(p.posts):
            n = len(EMOJI_RE.findall(post))
            if n > cap:
                bad.append(f"{p.network}[{i}] {n}>{cap}")
    return not bad, "; ".join(bad) or "ok"


def _check_signature(draft: Draft, rules: dict):
    bad = []
    for p in draft.pieces:
        sig = (rules.get("signature") or {}).get(p.network)
        if sig and fold(sig) not in fold("\n".join(p.posts)):
            bad.append(f"{p.network} lacks '{sig}'")
    return not bad, "; ".join(bad) or "ok"


def _check_palette(draft: Draft, rules: dict):
    palette = {c.upper() for c in rules["palette"]}
    off = sorted({c.upper() for p in draft.pieces for c in HEX_RE.findall(" ".join(p.design.colors))} - palette)
    return not off, f"off-palette {off}" if off else "ok"


def _check_prices(draft: Draft):
    found = [p.network for p in draft.pieces if PRICE_RE.search("\n".join(p.posts))]
    return not found, f"price mentioned in {found}" if found else "ok"


def _check_numbers(draft: Draft, brief: Brief, brand: Brand | None):
    """Numbers of 2+ digits in the copy must appear in the brief, the date, or the brand files."""
    source = " ".join([brief.brief, brief.topic, brief.date, brand.text if brand else ""])
    known = set(DIGITS_RE.findall(source)) | {"00"}
    unsupported = sorted(
        {n for p in draft.pieces for post in p.posts for n in DIGITS_RE.findall(post) if n not in known}
    )
    return not unsupported, f"unsupported numbers {unsupported}" if unsupported else "ok"


def run_checks(draft: Draft, brief: Brief, brand: Brand) -> dict[str, dict]:
    """Checks always use the client's rules, whatever the prompt condition: the target is the same.

    Stories are frames with stickers, not captions, so hashtag rules don't apply to them.
    """
    rules = dict(brand.rules)
    if brief.format == "story":
        rules.pop("required_hashtags", None)
        rules["hashtags"] = {n: {"min": 0, "max": 30} for n in ("instagram", "facebook", "x", "linkedin")}
    results = {
        "networks": _check_networks(draft, brief, rules),
        "platform_limits": _check_lengths(draft),
        "hashtag_count": _check_hashtag_counts(draft, rules),
        "banned_phrases": _check_banned(draft, rules),
        "no_unsupported_numbers": _check_numbers(draft, brief, brand),
    }
    if rules.get("always_pair"):
        results["paired_networks"] = _check_pairing(draft, brief, rules)
    if rules.get("required_hashtags"):
        results["required_hashtags"] = _check_required_hashtags(draft, rules)
    if "emoji_max" in rules:
        results["emoji_max"] = _check_emoji(draft, rules)
    if rules.get("signature"):
        results["signature"] = _check_signature(draft, rules)
    if rules.get("palette"):
        results["palette"] = _check_palette(draft, rules)
    if rules.get("no_prices"):
        results["no_prices"] = _check_prices(draft)
    return {k: {"pass": ok, "detail": detail} for k, (ok, detail) in results.items()}


def pass_rate(results: dict[str, dict]) -> float:
    return sum(r["pass"] for r in results.values()) / len(results)
