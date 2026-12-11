"""Typed shapes: what the generator must return (enforced with structured outputs) and what a brief is."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

Network = Literal["linkedin", "facebook", "instagram", "x", "blog"]
NETWORK_TITLES = {"linkedin": "LinkedIn", "facebook": "Facebook", "instagram": "Instagram", "x": "X", "blog": "Blog"}


class DesignBrief(BaseModel):
    format_and_size: str
    layout: str
    text_on_image: str = Field(description="Exact text on the image: headline / subline / CTA")
    colors: list[str] = Field(description="Hex codes, e.g. #1F3A5F")
    fonts: str
    image_direction: str
    logo_placement: str
    slides: list[str] = Field(default_factory=list, description="Carousel or story frames, in order; empty otherwise")


class NetworkPiece(BaseModel):
    network: Network
    posts: list[str] = Field(
        description="The copy. One item, except an X thread or story frames: one item per post/frame"
    )
    design: DesignBrief
    notes: str = Field(
        default="", description="Publishing notes, e.g. 'link in first comment', or [TO CONFIRM: ...] items"
    )


class Draft(BaseModel):
    pieces: list[NetworkPiece]
    alternative_hooks: list[str] = Field(default_factory=list)


class Brief(BaseModel):
    id: str
    client: str
    date: str
    networks: list[Network]
    format: str = "post"
    topic: str
    brief: str
