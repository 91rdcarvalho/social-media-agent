"""An offline stand-in for anthropic.Anthropic, for tests and --dry-run. No network, no cost.

Brand-condition drafts follow the client's rules; plain ones break a few. The fake judge prefers the
draft that contains the brand's signature or, failing that, fewer hashtags, whatever its position.
"""

from __future__ import annotations

from types import SimpleNamespace

from .brand import load_brand
from .judge import CriteriaVotes, Verdict
from .models import DesignBrief, Draft, NetworkPiece

DESIGN = DesignBrief(
    format_and_size="1080x1350",
    layout="single image",
    text_on_image="Headline",
    colors=["#1F3A5F"],
    fonts="Inter",
    image_direction="none",
    logo_placement="bottom left",
)


class _Messages:
    def __init__(self, served_model: str | None):
        self.served_model = served_model

    def parse(self, *, model, system, messages, output_format, max_tokens):
        user = messages[0]["content"]
        if output_format is Verdict:
            a, b = user.split("<draft id='A'>")[1].split("<draft id='B'>")
            sa, sb = ("Até já" in a, "Até já" in b) if "Até já" in a + b else (-a.count("#"), -b.count("#"))
            w = "A" if sa > sb else "B" if sb > sa else "tie"
            votes = CriteriaVotes(voice=w, facts="tie", network_fit=w, design="tie", ready_to_post=w)
            parsed = Verdict(criteria=votes, winner=w, reason="fake")
        else:
            branded = "<brand" in system
            nets = [n.strip() for n in user.split("Networks: ")[1].split("\n")[0].split(",")]
            if branded and "oficina-gaivota" in system and "instagram" in nets and "x" not in nets:
                nets.append("x")
            client = user.split("Client: ")[1].split("\n")[0]
            gaivota = client == "oficina-gaivota"
            colors = load_brand(client).rules["palette"][:2] if branded else ["#FF00FF"]
            design = DESIGN.model_copy(update={"colors": colors})

            def text(net: str) -> str:
                if not branded:
                    return "Exciting news! Unlock the future. #a #b #c #d #e #f #g #h"
                if gaivota and net == "x":
                    return "Jam na Oficina Gaivota #Porto"
                if gaivota:
                    return "Jam na Oficina.\n\nAté já, na Oficina\n\n#OficinaGaivota #Porto #Campanhã #Jam"
                return "What I measured, and how.\n\n#RAG #OpenData"

            parsed = Draft(pieces=[NetworkPiece(network=n, posts=[text(n)], design=design) for n in nets])
        usage = SimpleNamespace(
            input_tokens=1000, output_tokens=200, cache_read_input_tokens=0, cache_creation_input_tokens=0
        )
        return SimpleNamespace(
            parsed_output=parsed, model=self.served_model or model, usage=usage, stop_reason="end_turn"
        )


class FakeClient:
    def __init__(self, served_model: str | None = None):
        self.messages = _Messages(served_model)
