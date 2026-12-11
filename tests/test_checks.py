"""Rule checks: a draft that follows the rules passes; each broken rule is caught."""

import pytest

from smagent.brand import load_brand
from smagent.checks import pass_rate, run_checks
from smagent.models import Brief, DesignBrief, Draft, NetworkPiece
from smagent.render import to_markdown

DESIGN = DesignBrief(
    format_and_size="carrossel 1080x1350",
    layout="Cartaz da jam",
    text_on_image="Jam de Natal / Sex 19 dez · 21h00",
    colors=["#F3E9D2", "#E4572E", "#1D4E89"],
    fonts="Archivo Black, Work Sans",
    image_direction="foto real de uma jam",
    logo_placement="canto superior esquerdo",
)
BRIEF = Brief(
    id="t1",
    client="oficina-gaivota",
    date="2026-12-15",
    networks=["instagram"],
    format="carousel",
    topic="Jam de Natal",
    brief="Jam especial sexta 19/12 às 21h. Entrada livre.",
)
GOOD_IG = (
    "Jam de Natal na Oficina 🎶\n\nSexta, 19/12, às 21h00.\nTraz o teu instrumento.\n\n"
    "Até já, na Oficina 🐦\n\n#OficinaGaivota #Campanhã #Porto #MúsicaNoBairro #JamDeNatal"
)
GOOD_X = "Jam de Natal na Oficina Gaivota: sexta 19/12 às 21h. Entrada livre 🎶"


def draft(ig=GOOD_IG, x=GOOD_X, design=DESIGN, extra=()):
    pieces = [NetworkPiece(network="instagram", posts=[ig], design=design)]
    if x is not None:
        pieces.append(NetworkPiece(network="x", posts=[x], design=design))
    pieces += list(extra)
    return Draft(pieces=pieces)


@pytest.fixture(scope="module")
def gaivota():
    return load_brand("oficina-gaivota")


def test_good_draft_passes_everything(gaivota):
    res = run_checks(draft(), BRIEF, gaivota)
    assert all(r["pass"] for r in res.values()), res
    assert pass_rate(res) == 1.0


@pytest.mark.parametrize(
    ("kwargs", "failing"),
    [
        ({"x": None}, "paired_networks"),
        ({"x": "a" * 281}, "platform_limits"),
        ({"ig": GOOD_IG.replace("#OficinaGaivota ", "")}, "required_hashtags"),
        ({"ig": GOOD_IG.replace(" #Porto #MúsicaNoBairro #JamDeNatal", "")}, "hashtag_count"),
        ({"ig": GOOD_IG.replace("Traz", "Os melhores músicos! Traz")}, "banned_phrases"),
        ({"ig": GOOD_IG.replace("🎶", "🎶🎸🥁🎙️📅🕘📍🎒👉")}, "emoji_max"),
        ({"ig": GOOD_IG.replace("Até já, na Oficina", "Beijinhos")}, "signature"),
        ({"design": DESIGN.model_copy(update={"colors": ["#FF00FF"]})}, "palette"),
        ({"ig": GOOD_IG.replace("Traz", "Custa 5 euros. Traz")}, "no_prices"),
        ({"ig": GOOD_IG.replace("21h00", "22h30")}, "no_unsupported_numbers"),
    ],
)
def test_each_broken_rule_is_caught(gaivota, kwargs, failing):
    res = run_checks(draft(**kwargs), BRIEF, gaivota)
    assert not res[failing]["pass"], res[failing]
    others = {k for k, r in res.items() if not r["pass"]} - {failing}
    assert not others, f"unexpected failures: {others}"


def test_unrequested_network_is_flagged(gaivota):
    fb = NetworkPiece(network="linkedin", posts=["x"], design=DESIGN)
    assert not run_checks(draft(extra=[fb]), BRIEF, gaivota)["networks"]["pass"]


def test_accents_and_case_are_ignored_in_banned_phrases(gaivota):
    res = run_checks(draft(ig=GOOD_IG.replace("Traz", "Sem AUDICOES. Traz")), BRIEF, gaivota)
    assert not res["banned_phrases"]["pass"]


def test_ricardo_rules_forbid_emoji_and_hype():
    brand = load_brand("ricardo-carvalho")
    brief = Brief(id="t2", client="ricardo-carvalho", date="2026-12-15", networks=["linkedin"], topic="t", brief="b")
    post = "I'm excited to share a game-changer 🚀\n\n#RAG #OpenData #AI #LLM"
    piece = NetworkPiece(network="linkedin", posts=[post], design=DESIGN.model_copy(update={"colors": ["#1F3A5F"]}))
    res = run_checks(Draft(pieces=[piece]), brief, brand)
    assert {k for k, r in res.items() if not r["pass"]} == {"banned_phrases", "emoji_max", "hashtag_count"}


def test_markdown_render_has_one_section_per_network():
    md = to_markdown(draft(), BRIEF)
    assert md.count("## Instagram") == 1 and md.count("## X") == 1 and md.count("**Canva brief**") == 2
