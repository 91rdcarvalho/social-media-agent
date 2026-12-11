# Writing task: ricardo-carvalho, plain

Follow the SYSTEM PROMPT below as your instructions. Answer each REQUEST independently, as if it were
the only one. Use only what is in this file: do not open any other file.

Save the answers to /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/evals/runs/round2/drafts/ricardo-carvalho_plain.json as one JSON object mapping each request id to a draft that matches the
DRAFT SCHEMA, e.g. {"s01": {"pieces": [...], "alternative_hooks": [...]}, ...}.
Then check it with:
    /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/.venv/bin/python /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/evals/human/validate.py /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/evals/runs/round2/drafts/ricardo-carvalho_plain.json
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

## REQUESTS
<request id='s01'>
Client: ricardo-carvalho
Publish date: 2027-02-02
Networks: linkedin
Format: post
Topic: What my content agent's evaluation taught me
Brief: I evaluated my social media agent: 20 briefs, each written with a plain prompt and with a brand profile, judged blind by me. The brand version passed 100% of the code checks (plain: 71%), but I preferred the plain drafts 12 to 7. My comments showed why: better openings and easier-to-scan details, and one brand rule (an emoji cap) was making posts worse. Lesson: a check measures whether a rule was followed, not whether the rule is good. Link to the evaluation log on GitHub.
</request>

<request id='s02'>
Client: ricardo-carvalho
Publish date: 2027-02-05
Networks: linkedin, x
Format: post
Topic: A better embedding model, and what it cost
Brief: In pt-parliament-mcp I replaced a fast static embedding model with a multilingual transformer (E5-small). Hybrid search found the right initiative for 85% of 104 test questions, up from 75%. Indexing went from under a minute to 45 minutes on a laptop GPU. Worth it for this use, but it's a trade-off. Link to the repository.
</request>

<request id='s03'>
Client: ricardo-carvalho
Publish date: 2027-02-09
Networks: linkedin
Format: post
Topic: Demo video of the Parliament assistant
Brief: Share the demo video: Claude answering questions about the Portuguese Parliament through my MCP server, with sources. It covers 7,700+ initiatives and 8,600+ votes from the official open data. Invite people to try a question. Link to the write-up on my portfolio.
</request>

<request id='s04'>
Client: ricardo-carvalho
Publish date: 2027-02-12
Networks: linkedin
Format: carousel
Topic: Five checks before trusting an LLM evaluation
Brief: 5 slides plus a cover: fixed test set written before looking at results; blind comparison with random order; confidence intervals, not just averages; read the failures, not only the score; test changes on new cases, not the ones you tuned on. Link to the evaluation log.
</request>

<request id='s05'>
Client: ricardo-carvalho
Publish date: 2027-02-16
Networks: linkedin
Format: post
Topic: Workshop paper accepted
Brief: Our paper on checking statistical outputs with LLM agents was accepted at a workshop. Venue and dates will be announced; thank the co-authors.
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
