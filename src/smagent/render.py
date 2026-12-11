"""Render a Draft as the Markdown file format the skill writes to clients/<client>/output/."""

from __future__ import annotations

from .models import NETWORK_TITLES, Brief, Draft


def to_markdown(draft: Draft, brief: Brief) -> str:
    nets = ", ".join(NETWORK_TITLES[p.network] for p in draft.pieces)
    out = [f"# {brief.topic} — {brief.date}", f"Client: {brief.client} · Networks: {nets} · Format: {brief.format}", ""]
    for p in draft.pieces:
        out.append(f"## {NETWORK_TITLES[p.network]}")
        if len(p.posts) == 1:
            out.append(p.posts[0])
        else:
            out += [f"**{i}/{len(p.posts)}**\n{post}\n" for i, post in enumerate(p.posts, 1)]
        if p.notes:
            out += ["", f"_Notes: {p.notes}_"]
        d = p.design
        out += [
            "",
            "**Canva brief**",
            f"- Format & size: {d.format_and_size}",
            f"- Layout: {d.layout}",
            f"- Text on image (exact): {d.text_on_image}",
            f"- Colors (hex) & fonts: {', '.join(d.colors)}; {d.fonts}",
            f"- Image direction: {d.image_direction}",
            f"- Logo placement: {d.logo_placement}",
        ]
        if d.slides:
            out.append("- Slide-by-slide:")
            out += [f"  {i}. {s}" for i, s in enumerate(d.slides, 1)]
        out.append("")
    if draft.alternative_hooks:
        out += ["## Alternatives"] + [f"- {h}" for h in draft.alternative_hooks]
    return "\n".join(out).rstrip() + "\n"
