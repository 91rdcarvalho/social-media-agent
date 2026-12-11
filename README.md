# Social media content agent

A Claude Code agent that writes social media content (LinkedIn, Instagram, Facebook, X, blog) in a
client's own voice, with a design brief for every image. It reads a brand profile and past posts,
takes rows from a content calendar, and writes one reviewable file per piece of content.

I use it weekly to produce content for a non-profit client. That client's materials are private and
not in this repository; two demo clients show how it works instead.

## Demo clients

| Client | What it shows |
|---|---|
| [`ricardo-carvalho`](clients/ricardo-carvalho) | My own professional brand: English, LinkedIn, evidence-first, no hype. Built from my portfolio, with no past posts, so assumptions are marked `(?)`. |
| [`oficina-gaivota`](clients/oficina-gaivota) | A **fictional** community music association in Porto: Portuguese (PT-PT), Instagram-first, warm tone, invented past posts. |

The same instructions produce very different content for each. Compare
[a LinkedIn post about a RAG evaluation](clients/ricardo-carvalho/output/2026-12-15_rag-104-questions.md)
with [an Instagram carousel for a Christmas jam](clients/oficina-gaivota/output/2026-12-15_jam-de-natal.md).

## How it works

```
clients/<client>/
├── brand/          voice-and-tone, audience-and-offer, visual-identity (+ original guideline docs in sources/)
├── examples/       past posts per network, used as style references
├── calendar/       content calendar (CSV): date, networks, format, topic, brief, status
├── briefs/         one-off requests
└── output/         one Markdown file per piece of content: copy per network + Canva brief
```

The agent is a [Claude Code skill](.claude/skills/social-post/SKILL.md) with three modes:

- **setup**: reads past posts and guideline documents and fills the brand profile, marking guesses with `(?)` for the client to confirm.
- **calendar**: produces every `todo` row in a date range, only for the networks listed, then marks them `done`.
- **brief**: one-off content from a description.

Rules it always follows: brand rules override platform defaults; each network gets its own copy,
not the same text pasted everywhere; it never invents facts, prices or dates and writes
`[TO CONFIRM: …]` instead; text on images stays short and uses only the brand's colours and fonts.

## Usage

Open this folder in Claude Code, then:

```
/social-post oficina-gaivota calendar this week
/social-post ricardo-carvalho "LinkedIn post about my COMPSAC paper"
/social-post <new-client> setup
```

## Roadmap

The current version is a prompt-driven agent. Next, to make it a measurable system:

1. **Structured brand extraction**: guideline PDFs and past posts → a validated brand profile (JSON schema).
2. **Example retrieval**: choose the past posts most similar to each brief as style examples, instead of reading all of them.
3. **Checks**: hard rules (length, hashtags, banned words, dates) checked in code; a reviewer model scores each draft against the brand's own voice rules.
4. **Evaluation**: does the brand profile plus retrieved examples beat a plain prompt? Blind pairwise comparisons and rubric scores on a fixed set of briefs.
