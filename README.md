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

## Evaluation: does the brand profile help?

Each of 20 briefs ([`evals/briefs.yaml`](evals/briefs.yaml), 10 per demo client, 7 of them traps with
missing facts) was written twice by Claude, in fresh sessions that saw nothing else:
with a **plain prompt** (platform rules only) and with the **brand profile** (voice rules, audience,
colours, past posts). Both outputs were then graded in two ways.

**1. Code checks** ([`checks.py`](src/smagent/checks.py)): rules from each client's
[`rules.yaml`](clients/oficina-gaivota/brand/rules.yaml) — hashtag counts and required tags, banned
words, emoji limit, signature line, brand colours in the design brief, paired networks, no prices,
platform limits, and no numbers that aren't in the brief or the brand files.

| Version | Checks passed | Drafts passing every check |
|---|---|---|
| Plain prompt | 71% [67–76] | 0 of 20 |
| Brand profile | 100% | 20 of 20 |

The plain prompt mostly failed rules it had no way of knowing (brand colours in 20 of 20 drafts,
hashtag counts in 15, the signature in 8, the paired X post in 7). **Neither version invented a number,
price or quote**: on all 7 trap briefs both wrote `[TO CONFIRM: …]` instead.

**2. Human blind comparison.** I judged the 20 pairs myself on a
[page](evals/human/build_page.py) showing A and B in random order, asking which one I'd publish with
the fewest edits.

| | Brand preferred | Plain preferred | About the same | Brand win rate (95% bootstrap interval) |
|---|---|---|---|---|
| All 20 briefs | 7 | 12 | 1 | 0.38 [0.17–0.60] |
| Personal brand | 4 | 6 | 0 | 0.40 [0.10–0.70] |
| Fictional association | 3 | 6 | 1 | 0.35 [0.10–0.65] |

**What this shows.** The brand profile makes drafts follow the rules, every time. It did *not* make them
better to read: I preferred the plain version slightly more often, though with 20 pairs the interval
includes "no difference". Length doesn't explain it (I picked the shorter draft in 13 of 19). Following
a brand's rules and writing a good post are different things, and the profile only guarantees the first.

**Why** ([my comments, grouped](evals/runs/human/analysis.md)): the most common reasons for a choice
were a better opening line and practical details that are easy to scan. The brand profile asked for
neither. Worse, one of its rules was wrong: it capped the association's emojis at 3, so its drafts never
used them as markers for date and place, which is what I liked in the plain ones. And two of my own
voice rules (name co-authors; explain how numbers were measured) made drafts that needed checking before
posting. The code checks enforced those rules perfectly, which is the lesson: a check only measures
compliance with a rule, not whether the rule is good.
Limits: one judge, who knows both brands (so the comparison isn't fully blind), and 20 pairs.

**Round 2.** I changed the brand prompt based on those comments and tested it on 10 new briefs. Result:
5 to 5 (win rate 0.50 [0.20–0.80]), short of the 7 of 10 I had set as the target before running it.
The association's version improved (4 to 1) because emojis now mark the practical details; mine got
worse (1 to 4) because I had replaced the closing question, which I turned out to like, with a
takeaway. The full record of both rounds, including what I'd change next, is in the
[evaluation log](docs/evaluation-log.md).

**Round 3.** To separate the brand profile from good general advice, I gave the same writing priorities
to both versions and tested 10 new briefs. The brand version won 6 to 4 (0.60 [0.30–0.90]), 3 to 2 for
each client: one pair short of my target, and not conclusive with 10 pairs, but it no longer loses.

Reproduce: `python evals/human/prepare.py` writes the writing tasks, `build_page.py` the comparison
page, `score.py choices.json` the tables (add `round2` as the first argument for round 2). With an API key, `evals/run_eval.py` runs the same comparison
with Claude as the judge (judged twice per pair, order swapped).

## Roadmap

The current version is a prompt-driven agent. Next, to make it a measurable system:

1. **Structured brand extraction**: guideline PDFs and past posts → a validated brand profile (JSON schema).
2. **Example retrieval**: choose the past posts most similar to each brief as style examples, instead of reading all of them.
3. ~~**Checks**: hard rules checked in code~~ (done, `src/smagent/checks.py`).
4. ~~**Evaluation**: brand profile vs plain prompt~~ (done, above). Next: find out *why* the plain drafts read better, change the brand prompt, and re-run the same comparison; more judges than one.
