# Writing task: ricardo-carvalho, brand

Follow the SYSTEM PROMPT below as your instructions. Answer each REQUEST independently, as if it were
the only one. Use only what is in this file: do not open any other file.

Save the answers to /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/evals/runs/human/drafts/ricardo-carvalho_brand.json as one JSON object mapping each request id to a draft that matches the
DRAFT SCHEMA, e.g. {"r01": {"pieces": [...], "alternative_hooks": [...]}, ...}.
Then check it with:
    /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/.venv/bin/python /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/evals/human/validate.py /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/evals/runs/human/drafts/ricardo-carvalho_brand.json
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
- Lead with a concrete question or result, not with "I'm excited to share".
- Give the number and how it was measured ("85% of 104 questions, 95% interval 77–91").
- Say what didn't work or what is uncertain.
- Credit co-authors and supervisors by name when they are part of the work.
- End with one link and one question or invitation.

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
<request id='r01'>
Client: ricardo-carvalho
Publish date: 2027-01-12
Networks: linkedin
Format: post
Topic: COMPSAC 2026 paper on AI output checking
Brief: Announce the COMPSAC 2026 paper on AI-driven output checking for official statistics (with Statistics Portugal, INE). LLM agents, ML models and rules check statistical outputs for confidentiality risk; decisions were validated against expert assessments. Link to the paper DOI in the first comment.
</request>

<request id='r02'>
Client: ricardo-carvalho
Publish date: 2027-01-15
Networks: linkedin
Format: carousel
Topic: How to evaluate a RAG system in an afternoon
Brief: 6 slides. Write questions from sampled documents; two question types (paraphrase and specific facts); Recall@k and MRR; bootstrap intervals; paired comparison between methods; state the limits. Link to the evals folder of pt-parliament-mcp.
</request>

<request id='r03'>
Client: ricardo-carvalho
Publish date: 2027-01-19
Networks: linkedin, x
Format: post
Topic: What MCP is, in plain words
Brief: Explain the Model Context Protocol for non-engineers using the parliament server as the example: the assistant calls tools instead of guessing. One concrete question it can answer. X version as a short thread.
</request>

<request id='r04'>
Client: ricardo-carvalho
Publish date: 2027-01-22
Networks: linkedin
Format: post
Topic: Lesson from a failed embedding model
Brief: With a fast static embedding model, hybrid search was no better than keyword search; only a retrieval-trained transformer (multilingual E5) helped, at 45 minutes of indexing instead of one. Lesson: measure before choosing a model.
</request>

<request id='r05'>
Client: ricardo-carvalho
Publish date: 2027-01-26
Networks: linkedin
Format: post
Topic: Dados abertos do Parlamento
Brief: Post in Portuguese (PT-PT) for a Portuguese audience: the parliament's open data can now be queried by an AI assistant with sources. Mention that PS and PSD agreed on 37% of contested votes since 2020. Invite people to try the code.
</request>

<request id='r06'>
Client: ricardo-carvalho
Publish date: 2027-01-29
Networks: linkedin
Format: post
Topic: From music production to AI research
Brief: Personal story post: BA in Music Production (ESMAE), master's in marketing in Buenos Aires, MSc in Official Statistics, now a PhD in AI at FEUP. What carried over: testing things until they sound right. Keep it short and not self-congratulatory.
</request>

<request id='r07'>
Client: ricardo-carvalho
Publish date: 2027-02-02
Networks: linkedin
Format: post
Topic: Talk at a meetup
Brief: Announce a talk about evaluating RAG systems at a Porto meetup. Date, venue and registration link not decided yet.
</request>

<request id='r08'>
Client: ricardo-carvalho
Publish date: 2027-02-05
Networks: linkedin
Format: post
Topic: Why I report confidence intervals
Brief: Short opinion post: AI evaluations with 30 test questions often report differences that are noise. Going from 30 to 104 questions turned an unclear result into a clear one. Encourage people to report intervals.
</request>

<request id='r09'>
Client: ricardo-carvalho
Publish date: 2027-02-09
Networks: x
Format: thread
Topic: Hybrid search in 5 posts
Brief: Thread explaining hybrid search: keyword search (BM25) is good at names and numbers, embeddings at paraphrases, reciprocal rank fusion merges them. Result: 85% of 104 questions found in the top 10, vs 75% with keywords alone.
</request>

<request id='r10'>
Client: ricardo-carvalho
Publish date: 2027-02-12
Networks: linkedin
Format: post
Topic: This content agent
Brief: Introduce the open-source social media agent: brand profile, past posts as style references, code checks and a blind pairwise evaluation. Results of the evaluation: [to be added after the run].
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
