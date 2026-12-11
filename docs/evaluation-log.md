# Evaluation log

A running record of each evaluation round: what was tested, what happened, what changed and why.
Each round's plan, including what counts as success, is committed **before** its drafts are written,
so the goal can't move after the results are in.

Method common to all rounds:
- Each brief is written twice by Claude, in fresh sessions that see only their task file: once with a
  **plain prompt** (platform rules only), once with the **brand profile**. The exact prompts are saved in
  `evals/runs/<round>/tasks/`.
- **Code checks** ([`checks.py`](../src/smagent/checks.py)) run on every draft.
- **Human blind comparison**: the author judges each pair on a page that shows A and B in random order,
  answering "which would you publish with the fewest edits?", with a one-line reason.
- Win rate = share of pairs where the brand version was preferred (ties count half), with a 95%
  bootstrap interval.

---

## Round 1 — 2026-12-11

**Question.** Does a brand profile (voice rules, audience, colours, past posts) produce better drafts than
a plain prompt?

**Setup.** 20 briefs ([`evals/briefs.yaml`](../evals/briefs.yaml)), 10 per demo client; 7 are traps with
missing facts. Drafts and comparison page in [`evals/runs/human/`](../evals/runs/human/).

**Results.**

| | Plain | Brand |
|---|---|---|
| Code checks passed | 71% [67–76] | 100% |
| Drafts passing every check | 0 / 20 | 20 / 20 |
| Preferred in the blind comparison | 12 | 7 (1 tie) |

Brand win rate 0.38 [0.17–0.60]: no significant difference, leaning towards plain. Neither version
invented facts: both wrote `[TO CONFIRM]` on all 7 traps.

**Why** (from the judge's comments, [grouped here](../evals/runs/human/analysis.md)):
1. The most common reasons for a choice were a **better opening line** (7 pairs, plain won 5) and
   **practical details that are easy to scan** (7 pairs). The brand profile asked for neither.
2. **A brand rule was wrong.** The association's emoji cap (3) stopped the brand drafts from using emojis
   as markers for date and place, which the judge liked in the plain drafts (3 of 4 pairs).
3. **Two voice rules created work for the client.** "Credit co-authors by name" produced name
   placeholders to check; "say how the number was measured" added a definition to verify.

**Lesson.** The code checks enforced every rule perfectly, including the bad ones. A check measures
compliance with a rule, not whether the rule is good: rules need testing against human judgement too.

**One check changed after seeing the drafts:** Instagram stories are now exempt from hashtag rules
(stories use stickers, not hashtag blocks). It changed one brand draft (g03) from failing to passing.

---

## Round 2 — plan (committed before any drafts were written)

**Changes to the brand prompt**, each traced to a round 1 finding:

| Change | Finding |
|---|---|
| Ask for a strong opening line that names the concrete thing (the event, the result), not a generic hook | 1 |
| Put practical details (date, time, place, how to join, what to bring) in a short scannable block | 1 |
| Association: emojis allowed as line markers for those details (📅 🕘 📍); cap raised from 3 to 8 | 2 |
| Personal brand: name people only when the brief gives their names; describe a measure only when it is needed to understand the number | 3 |
| Keep bullet points to one line; no bullet points in personal stories; end personal posts with a takeaway | comments on r02, r06, r08 |
| Prefer leaving out a detail to adding a `[TO CONFIRM]` placeholder, unless the post can't work without it | 3, and g09 |

The plain prompt is unchanged.

The rule changes are in `clients/*/brand/` (voice-and-tone files, and `emoji_max` 3 → 8 in the
association's `rules.yaml`); the writing priorities are in `BRAND_INSTRUCTIONS` in
[`prompts.py`](../src/smagent/prompts.py). Round 1's check results were computed with the round 1 rules
and are kept as they were; re-scoring them with the new rules would change them.

**A confound to keep in mind.** The writing priorities (strong opening, scannable details) are general
advice, not brand knowledge, and only the brand prompt gets them. If round 2's brand version wins, part
of the gain could come from better general instructions rather than from the brand profile itself. A
round 3 could give the same priorities to the plain prompt to separate the two.

**Briefs.** 10 new briefs ([`evals/briefs_round2.yaml`](../evals/briefs_round2.yaml)), 5 per client,
written before the drafts. They are new on purpose: re-testing on round 1's briefs would reward a prompt
fitted to them.

**Hypothesis and success criterion.**
- Primary: the brand version is preferred in **at least 7 of 10 pairs** (ties count half). With 10 pairs
  this is a strong signal but not proof; the interval will be wide.
- Secondary: the brand version keeps passing the code checks (at least 95%), so fixing quality doesn't
  break the rules.
- If the brand version still loses, the profile approach itself needs rethinking (for example, fewer
  rules and more good examples), not more rules.

## Round 2 — results (2026-12-11)

| | Plain | Brand |
|---|---|---|
| Code checks passed | 68% [63–74] | 98% [94–100] |
| Preferred in the blind comparison | 5 | 5 |

Brand win rate 0.50 [0.20–0.80]. **The primary criterion (at least 7 of 10) was not met.** The secondary
one (brand checks at least 95%) was met.

Split by client — a breakdown chosen after seeing the results, so exploratory, with 5 pairs each:

| Client | Brand preferred | Plain preferred |
|---|---|---|
| Fictional association | 4 | 1 (round 1: 3 to 6) |
| Personal brand | 1 | 4 (round 1: 4 to 6) |

**Why**, from the judge's comments:
1. **The association's changes worked.** Emojis as markers for the details were the reason given in
   h02 and h03, and "easier to understand" / "straight to the point" in h01 and h05. The one brand loss
   (h02) was to a plain draft that also used emojis on the details.
2. **One of my round 2 changes made the personal brand worse.** I replaced "end with a question" by "end
   with a takeaway". The judge's reasons for picking plain in s01 and s04 were the *final question*, and
   in s02 the opening and ending.
3. **The placeholder rule reversed.** In s05 the judge preferred the plain draft that had placeholders
   for the workshop name and the co-authors: "it is important to mention the name of the conference and
   the authors". Round 1's r01 comment went the other way. The difference: in s05 the names were the point
   of the post and the author knows them, so filling them in is quick; in r01 they were incidental.
   Placeholders aren't bad in themselves; placeholders for things the author has to look up are.
4. Three numbers flagged by `no_unsupported_numbers` were arithmetic on numbers in the brief ("failed
   29%" = 100 − 71; "the remaining 15%" = 100 − 85) or an approximation ("44 extra minutes" for 45
   minutes vs under a minute). The check can't tell a derived number from an invented one; the last is a
   small overstatement.

**Lessons.**
- Feedback from one round can be over-applied: "remove what the judge disliked" also removed what they
  liked (the closing question). Changes should be as narrow as the evidence.
- Rules are context-dependent: the same placeholder was a cost in one post and wanted in another.
- 10 pairs can't separate a 0.5 from a 0.7 win rate; the interval is 0.20–0.80. These rounds are good
  for finding *why* drafts win or lose, not for estimating by how much.

**Next (round 3, not run yet):** restore "end with one question"; allow placeholders for facts the
author knows (names, venues), not for facts that need checking; give the plain prompt the same general
writing priorities, to separate the effect of the brand profile from that of better instructions.

---

## Round 3 — plan (committed before any drafts were written)

**Question.** With the same general writing advice given to both versions, does the brand profile still
help? Rounds 1 and 2 couldn't separate the brand profile from better instructions.

**Changes**, each as narrow as its evidence (round 2's lesson):

| Change | Evidence |
|---|---|
| The writing priorities (strong first line, scannable details, fewer words) move from the brand instructions to the shared prompt: **the plain version now gets them too** | removes the round 2 confound |
| Placeholder rule: `[TO CONFIRM]` for facts the client knows and the post needs (names, venue, date); leave out details that need research | r01 (round 1) vs s05 (round 2) |
| Personal brand: end with one question to the reader; a one-line takeaway before it is fine | s01, s04 (round 2) |
| Personal brand: link in the text, not in the first comment | s03 (round 2) |
| Personal brand: when announcing joint work, name co-authors and venue, with placeholders if not given | s05 (round 2) |

The association's profile is unchanged from round 2. The prompts used in rounds 1 and 2 are kept, word
for word, in `evals/runs/<round>/tasks/`; regenerating them now would give the round 3 prompts.

**Briefs.** 10 new briefs ([`evals/briefs_round3.yaml`](../evals/briefs_round3.yaml)), 5 per client, 2 traps.

**Success criteria.**
- Primary: the brand version is preferred in **at least 7 of 10 pairs** (ties count half), as in round 2.
- Secondary: brand checks at least 95%.
- Expected, and stated now: with the shared writing priorities, the plain drafts should get better, so
  the brand version may win *less* often than if they hadn't. A brand loss here would mean the earlier
  gains came from the writing advice, not from knowing the brand.
- With 10 pairs the interval will be wide; the comments remain the main evidence.

## Round 3 — results (2026-12-11)

| | Plain (with writing priorities) | Brand |
|---|---|---|
| Code checks passed | 71% [67–76] | 98% [94–100] |
| Preferred in the blind comparison | 4 | 6 |

Brand win rate 0.60 [0.30–0.90]: 3 to 2 for each client. **The primary criterion (at least 7 of 10) was
not met, by one pair.** The secondary one (brand checks at least 95%) was met.

**What it shows.** With the same writing advice on both sides, the brand version still won more often
than it lost, for both clients. So the brand profile seems to add something beyond general writing
advice, but 10 pairs can't show it: the interval includes 0.5.

**No comments this round**, so the reasons can't be read from the judge. What can be measured:
- The personal-brand changes were followed: the brand drafts ended with a question in 5 of 5 (plain 3 of
  5) and put the link in the text; the plain drafts suggested the first comment in 5 of 5.
- Flagged numbers: k01 "7/10" is a date (a false alarm). t03 says 85% "can mean anything from the high
  70s to the low 90s": a correct reading of the real interval (77–91) from the pt-parliament evaluation,
  but that interval wasn't in this brief. True, but not traceable to the inputs, which is exactly what the
  check is for.

**Across the three rounds.** The rounds used different prompts and briefs, so their win rates aren't
pooled. The trend in the judge's preference — 7 of 20, 5 of 10, 6 of 10 — is what to expect when the
first version of a brand profile has some wrong rules and the comments are used to fix them. The more
general lessons are above: checks measure compliance, not rule quality; make changes as narrow as the
evidence; and separate general writing advice from brand knowledge before crediting the brand.

**Not done.** A larger round (30+ pairs) or a second judge would be needed to say whether the brand
profile really helps. That would take more of the author's time, not more cost, so it's a choice, not a
blocker.
