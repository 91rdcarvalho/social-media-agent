---
name: social-post
description: Create social media content (LinkedIn, Facebook, Instagram, X, blog) for a client, with copy plus Canva image briefs. Use when the user asks for posts, a content calendar run, or to set up / learn a new client's brand. Usage - /social-post <client> calendar [file] [dates] | /social-post <client> "<brief>" | /social-post <client> setup
---

# Social post agent

All client data lives in `clients/<client>/` (relative to the repository root):

- `brand/*.md` — the rules (`voice-and-tone.md`, `visual-identity.md`, `audience-and-offer.md`, and any extra file such as `recurring-formats.md`). **Always read every `.md` in `brand/` before writing anything.** If `examples/README.md` exists, read it too: it says which examples to imitate and which phrases not to copy. `brand/sources/` holds the client's original guideline documents (consult when a rule is unclear).
- `examples/<network>/` — past posts per network (`linkedin/`, `instagram/`, `facebook/`, `x/`, `blog/`). Before writing for a network, read that network's examples to match its format and tone. If a network folder is empty, rely on the brand rules. Real design files (images/PDFs) may live in a separate folder such as `examples of visual content/<Network>/Post N/`. `visual-identity.md` summarizes them; open the images only when you need to check a specific template.
- `calendar/*.csv` — content calendar (see `calendar/README.md` for columns).
- `briefs/` — one-off requests.
- `output/` — where you write results.

If the client folder doesn't exist, copy `clients/_template/` to `clients/<client>/` and run **setup**.

## Modes

### 1. `setup` — learn the brand
1. Read everything in `examples/` (all network subfolders), `brand/sources/` and any brand assets the user provides.
2. Fill in the three `brand/` files from that evidence. Quote short real examples in voice-and-tone.md. Mark anything you guessed with `(?)`.
3. Show the user a short summary and list the open questions (`(?)` items). Don't produce posts until they confirm.

### 2. `calendar` — produce from the content calendar
1. Read the calendar file (default: the most recent `.csv` in `calendar/`; or the file/table the user gives).
2. Select rows with `status = todo`, filtered by the dates the user asked for (e.g. "this week", "2026-12-08 to 2026-12-14"). If no range is given, ask or take the next 7 days.
3. Show the user the list of rows you'll produce (date, networks, topic) before writing, unless they already said to go ahead.
4. For each row, produce **only the networks listed in that row**, in that row's `format`. Exception: if the brand files say a network always goes with another one (e.g. every Instagram post also gets an X version), add it even when the row doesn't list it. Write one file per row: `output/<date>_<topic-slug>.md`.
5. Set those rows' `status` to `done` in the CSV.
6. End with a summary table: date, topic, networks, file. (Do not build a combined monthly approval document unless the user asks for one.)

**Rows that list live opportunities** (job or volunteering roundups): if `brand/opportunity-sourcing.md` exists, follow it. Open the listed search pages in the built-in browser, read the first page of results, choose the items by its criteria, and fill the post with the real data and links. Never invent openings.

**Rows that cite blog notes** (resource lists, Stories with links, promotions): if `brand/blog-notes.md` exists, follow it. Search the client's notes index by title keywords first. Only open the note on the website when the title is unclear, when the post summarizes what the note says, or to get its short link. Never describe a note from its title alone.

Calendar `format` values: `post`, `carousel`, `reel`, `story`, `thread`, `poll`, `flyer`, `article`. Rows with `status = skip` are ignored. Older month files in `calendar/` (status `done`) are references for cadence and topic mix when the user asks you to propose a new month's calendar.

### 3. Single brief
Same as one calendar row: the user describes the content (and networks; if not given, ask). Save to `output/<date-or-today>_<slug>.md`.

## Output file format

```markdown
# <Topic> — <date>
Client: <client> · Networks: <list> · Format: <format>

## LinkedIn
<copy>

**Canva brief**
- Format & size:
- Layout:
- Text on image (exact): Headline / Subline / CTA
- Colors (hex) & fonts:
- Image/photo/illustration direction:
- Logo placement:
- (carousel) Slide-by-slide: 1. … 2. …

## Instagram
…
```

Include only the sections for the networks requested. When it helps, add 2 alternative hooks at the end under `## Alternatives`.

**If `voice-and-tone.md` defines a client delivery format (e.g. Angle / Piece / Caption / CTA / Design / Notes), use that structure inside each network section instead of the generic one above.** The Canva brief is always included (put it under the client's design heading if they have one). Write headings in the client's language.

## Network rules

| Network | Copy | Default image size |
|---|---|---|
| LinkedIn | Hook in the first 2 lines (before "…see more"), short paragraphs, 1 idea, clear CTA, 3–5 hashtags at the end. ~800–1,300 chars. Links ideally in first comment — say so. | 1080×1350 (portrait) or 1200×627 (link); carousel = PDF 1080×1350 |
| Facebook | Conversational, question or prompt to comment, link allowed in post. ~300–600 chars. | 1080×1350 or 1200×630 |
| Instagram | Hook as first line, line breaks, emojis per brand, CTA ("link in bio", save/share), hashtag block (5–15) separated at the end. Max 2,200 chars. | Feed 1080×1350; carousel 1080×1350 per slide; Story/Reel cover 1080×1920 |
| X | ≤280 chars per post; for `thread`, number posts 1/n. 0–2 hashtags. | 1600×900 |
| Blog | SEO title (≤60 chars), meta description (≤155 chars), slug, intro, H2/H3 structure, conclusion with CTA. Length per brief (default ~800–1,200 words). | Header 1200×630 |

For `reel`: write the caption plus a short script (scenes, on-screen text, duration) and a cover brief.
For `story`: frame-by-frame text and sticker suggestions (poll, link, question).

## Quality rules
- Follow `voice-and-tone.md` over these defaults when they conflict.
- Adapt each network's copy to the network's style; don't paste the same text everywhere.
- Never invent facts, figures, prices, testimonials or dates. If the brief lacks something, write `[TO CONFIRM: …]`.
- Text on images: short (headline ≤ ~8 words). Use only the brand's hex colors and fonts.
- Write in the client's language/variant as defined in the brand files.
