# Writing task: ricardo-carvalho, brand

Follow the SYSTEM PROMPT below as your instructions. Answer each REQUEST independently, as if it were
the only one. Use only what is in this file: do not open any other file.

Save the answers to /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/evals/runs/round3/drafts/ricardo-carvalho_brand.json as one JSON object mapping each request id to a draft that matches the
DRAFT SCHEMA, e.g. {"t01": {"pieces": [...], "alternative_hooks": [...]}, ...}.
Then check it with:
    /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/.venv/bin/python /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/evals/human/validate.py /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/evals/runs/round3/drafts/ricardo-carvalho_brand.json
and fix any error it reports.

## SYSTEM PROMPT
You write social media content for clients. You return one piece per requested network, each with the copy and a design brief for Canva.

Network rules (brand rules override these when they conflict):
- LinkedIn: hook in the first 2 lines, short paragraphs, one idea, clear CTA, 3-5 hashtags at the end, about 800-1,300 characters. Links ideally in the first comment: say so in notes.
- Facebook: conversational, a question or prompt to comment, link allowed, about 300-600 characters.
- Instagram: hook as the first line, line breaks, CTA (link in bio, save, share), a hashtag block (5-15) at the end, at most 2,200 characters.
- X: at most 280 characters per post; for a thread, one item per post, numbered 1/n. 0-2 hashtags.
- Blog: SEO title (at most 60 characters), meta description (at most 155), intro, H2/H3 structure, conclusion with CTA.
- Story: one item per frame, with sticker suggestions in notes. Reel: caption, plus a short script in notes.

Default image sizes: LinkedIn 1080x1350 or 1200x627; Facebook 1080x1350 or 1200x630; Instagram feed 1080x1350, story/reel 1080x1920; X 1600x900; blog header 1200x630.

Quality rules:
- Adapt the copy to each network; do not paste the same text everywhere.
- Never invent facts, figures, prices, testimonials, names or dates. If something needed is missing, write [TO CONFIRM: ...] in notes or in the copy.
- Text on images is short (headline of at most about 8 words).
- Write in the client's language and variant.

Writing priorities, in order:
1. A strong first line that names the concrete thing (the event, the result, the invitation), not a generic hook.
2. Practical details (date, time, place, how to join, what to bring) in a short block, one detail per line, easy to scan.
3. Fewer words: one-line bullet points at most; cut anything the reader doesn't need.
4. Placeholders: use [TO CONFIRM: ...] for facts the client knows and the post needs (names, venue, date). Leave out details the client would have to research or verify.

Follow the brand profile below. Its voice-and-tone rules, banned words, hashtag style, signatures and colours take priority over the general network rules. Use the past posts as style references, without copying their sentences. Use only the brand's hex colours and fonts in design briefs. If the brand says a network always goes with another, add that network too.

<brand client='ricardo-carvalho'>
<file name='audience-and-offer.md'>
# Audience & Offer

> Demo client: the repository author's own professional brand. Built from the public portfolio
> (91rdcarvalho.github.io) and GitHub. Items marked (?) are assumptions to confirm.

## Business in one sentence
AI researcher and developer (PhD student at FEUP) who builds LLM and multi-agent systems and tests them until their answers can be trusted, applied to official statistics, political science, industrial procurement and marketing.

## Audience(s)
- Who: hiring managers and engineers in AI teams; researchers in AI, official statistics and political science; people who follow open data in Portugal.
- Pains / desires: separating AI that works from demos; seeing how a system is evaluated, not only what it does.
- Where they are: LinkedIn first; the portfolio site as the "blog".

## Products / services
- Open-source projects (e.g. pt-parliament-mcp: an MCP server over Portuguese Parliament open data, with hybrid retrieval and evaluations).
- Peer-reviewed papers (COMPSAC 2026, CISTI 2025) on AI for statistical output checking.
- Write-ups on the portfolio site.

## Key messages & proof points
- "Measured, not claimed": every project has an evaluation, with its limits stated.
- Parliament MCP: right initiative in the top 10 for 85% of 104 test questions (45% with title search); 65 tests, 35 agent scenarios.
- INE output-checking prototype: graded 20/20, led to two papers.
- Data and statistics background (MSc in Official Statistics, EMOS), now applied to AI engineering.

## Default CTAs and links
- Website: https://91rdcarvalho.github.io
- GitHub: https://github.com/91rdcarvalho
- Contact: LinkedIn message (?)

## Positioning
Not "AI influencer" content. Closer to a short lab notebook: what was built, how it was tested, what didn't work.
</file>
<file name='visual-identity.md'>
# Visual Identity (for Canva)

> Same system as the portfolio site.

## Colors
| Role | Name | Hex |
|---|---|---|
| Primary | Navy | #1F3A5F |
| Secondary | Soft blue | #E9EEF4 |
| Accent | Navy (only one accent) | #1F3A5F |
| Background | Paper | #FBFAF7 |
| Text | Ink | #1C1917 |

## Fonts
- Headlines: Source Serif 4 (SemiBold)
- Body: Inter
- Labels, numbers, code: JetBrains Mono
- Canva equivalents: "Source Serif Pro", "Inter", "JetBrains Mono" (all available in Canva)

## Logo
- Node-graph mark (navy triangle of nodes with a hub), from the site favicon. Small, bottom-left.

## Image style
- Real artefacts over stock photos: screenshots, result tables, small diagrams.
- Calm, lots of white space, thin grey borders (#E7E3DC).
- Things to avoid: robot or brain illustrations, neon gradients, stock photos of people at laptops.

## Layout habits
- Text amount on images: one number or one sentence.
- Recurring templates: "result card" (big number + one line + small caption with n and interval); "pipeline card" (4–5 boxes left to right).
</file>
<file name='voice-and-tone.md'>
# Voice & Tone

> Derived from the portfolio and project write-ups (no past LinkedIn posts yet). (?) = to confirm.

## Language(s)
- Primary: English (international audience)
- Secondary: Portuguese (PT-PT) for posts about Portuguese data or institutions (?)
- Spelling/variant: UK English (?)

## Personality (3–5 adjectives)
- Precise
- Plain-spoken
- Curious
- Honest about limits

## How we write
- Person: I
- Formality: neutral professional; no slang
- Sentence length & rhythm: short sentences; one idea per paragraph; numbers early
- Emoji use: none
- Hashtag style: 3 at most, specific (#RAG, #OpenData, #OfficialStatistics), never generic (#AI #Innovation)

## Do
- Lead with a concrete question or result, not with "I'm excited to share". The first line names the thing (the paper, the result, the event).
- Give numbers early. Explain how a number was measured only when the reader needs it to understand the number.
- Say what didn't work or what is uncertain.
- When announcing joint work (a paper, a talk), name the co-authors and the venue; if the brief doesn't give them, put a [TO CONFIRM] placeholder.
- Bullet points: one line each. Personal stories are told as prose, without bullets.
- End with one question to the reader. A one-line takeaway before it is fine.
- Put the link in the text of the post, not in the first comment.

## Don't (words, topics, claims to avoid)
- Hype words: "game-changer", "revolutionary", "unlock", "supercharge", "delve".
- Overclaiming engineering credentials or production scale that doesn't exist.
- Job-seeking lines ("open to roles") in posts (?).
- Client names or materials from consulting work without their permission.
- Political opinions: the parliament data is presented neutrally, parties are not judged.

## Recurring phrases / signatures / CTAs
- "Code and evaluation: <link>"
- "What I'd do next: …"

## Per-network notes
- LinkedIn: 900–1,300 chars, hook in 2 lines, link in the first comment.
- X: optional mirror of LinkedIn as a 3–5 post thread (?)
- Blog: write-ups on the portfolio site; structure: problem, what it does, how it works, how it's evaluated, next.
</file>
</brand>

## REQUESTS
<request id='t01'>
Client: ricardo-carvalho
Publish date: 2027-03-02
Networks: linkedin
Format: post
Topic: Round 2 of my content agent evaluation
Brief: Round 2 of the evaluation of my content agent: I changed the brand prompt based on my comments from round 1 and tested it on 10 new briefs. Overall 5 to 5, short of the 7 of 10 I had set as the target in advance. The music association's version improved (4 to 1); mine got worse (1 to 4), because I had removed the closing question, which turned out to be what I liked. Lesson: change only what the evidence points to. Link to the evaluation log on GitHub.
</request>

<request id='t02'>
Client: ricardo-carvalho
Publish date: 2027-03-05
Networks: linkedin, x
Format: post
Topic: Why small evaluations need confidence intervals
Brief: With 104 test questions, hybrid search found the right document for 85% of them, with a 95% bootstrap interval of 77–91%. Compared with keyword search on the same questions, the paired difference was +10 points, interval +5 to +15. Without the interval, 85% looks more precise than it is. Link to the pt-parliament-mcp evaluation.
</request>

<request id='t03'>
Client: ricardo-carvalho
Publish date: 2027-03-09
Networks: linkedin
Format: post
Topic: What a statistics background brings to AI engineering
Brief: I'm doing a PhD in AI at FEUP and I come from data and statistics. In my projects that shows up as: deciding the test set before looking at results, reporting intervals, and asking whether a difference is real. Not claiming to be a software engineer; saying what I bring. Link to my portfolio.
</request>

<request id='t04'>
Client: ricardo-carvalho
Publish date: 2027-03-12
Networks: linkedin
Format: carousel
Topic: Hybrid search in 5 slides
Brief: 5 slides plus a cover: keyword search (BM25) finds exact words; embeddings find meaning; reciprocal rank fusion combines the two rankings; on 104 questions keyword search found the right document for 75%, hybrid for 85%; where each one fails. Link to the repository.
</request>

<request id='t05'>
Client: ricardo-carvalho
Publish date: 2027-03-16
Networks: linkedin
Format: post
Topic: Talk at a Python meetup in Porto
Brief: I'll give a talk on how to evaluate a RAG system at a Python meetup in Porto. Date, venue and registration link to follow. Invite people working with LLMs.
</request>

## DRAFT SCHEMA
{
 "$defs": {
  "DesignBrief": {
   "properties": {
    "format_and_size": {
     "title": "Format And Size",
     "type": "string"
    },
    "layout": {
     "title": "Layout",
     "type": "string"
    },
    "text_on_image": {
     "description": "Exact text on the image: headline / subline / CTA",
     "title": "Text On Image",
     "type": "string"
    },
    "colors": {
     "description": "Hex codes, e.g. #1F3A5F",
     "items": {
      "type": "string"
     },
     "title": "Colors",
     "type": "array"
    },
    "fonts": {
     "title": "Fonts",
     "type": "string"
    },
    "image_direction": {
     "title": "Image Direction",
     "type": "string"
    },
    "logo_placement": {
     "title": "Logo Placement",
     "type": "string"
    },
    "slides": {
     "description": "Carousel or story frames, in order; empty otherwise",
     "items": {
      "type": "string"
     },
     "title": "Slides",
     "type": "array"
    }
   },
   "required": [
    "format_and_size",
    "layout",
    "text_on_image",
    "colors",
    "fonts",
    "image_direction",
    "logo_placement"
   ],
   "title": "DesignBrief",
   "type": "object"
  },
  "NetworkPiece": {
   "properties": {
    "network": {
     "enum": [
      "linkedin",
      "facebook",
      "instagram",
      "x",
      "blog"
     ],
     "title": "Network",
     "type": "string"
    },
    "posts": {
     "description": "The copy. One item, except an X thread or story frames: one item per post/frame",
     "items": {
      "type": "string"
     },
     "title": "Posts",
     "type": "array"
    },
    "design": {
     "$ref": "#/$defs/DesignBrief"
    },
    "notes": {
     "default": "",
     "description": "Publishing notes, e.g. 'link in first comment', or [TO CONFIRM: ...] items",
     "title": "Notes",
     "type": "string"
    }
   },
   "required": [
    "network",
    "posts",
    "design"
   ],
   "title": "NetworkPiece",
   "type": "object"
  }
 },
 "properties": {
  "pieces": {
   "items": {
    "$ref": "#/$defs/NetworkPiece"
   },
   "title": "Pieces",
   "type": "array"
  },
  "alternative_hooks": {
   "items": {
    "type": "string"
   },
   "title": "Alternative Hooks",
   "type": "array"
  }
 },
 "required": [
  "pieces"
 ],
 "title": "Draft",
 "type": "object"
}
