# Writing task: oficina-gaivota, plain

Follow the SYSTEM PROMPT below as your instructions. Answer each REQUEST independently, as if it were
the only one. Use only what is in this file: do not open any other file.

Save the answers to /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/evals/runs/round3/drafts/oficina-gaivota_plain.json as one JSON object mapping each request id to a draft that matches the
DRAFT SCHEMA, e.g. {"k01": {"pieces": [...], "alternative_hooks": [...]}, ...}.
Then check it with:
    /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/.venv/bin/python /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/evals/human/validate.py /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/evals/runs/round3/drafts/oficina-gaivota_plain.json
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

## REQUESTS
<request id='k01'>
Client: oficina-gaivota
Publish date: 2027-09-20
Networks: instagram
Format: post
Topic: Aulas de canto para adultos
Brief: Novas aulas de canto para adultos, às quintas, das 19h às 20h30, a partir de 7 de outubro, na Oficina, em Campanhã. Não é preciso experiência. Inscrição por mensagem privada.
</request>

<request id='k02'>
Client: oficina-gaivota
Publish date: 2027-09-01
Networks: instagram, facebook
Format: post
Topic: A Oficina faz 5 anos
Brief: A Oficina faz 5 anos. Festa a 18 de setembro, das 16h às 22h: concertos dos alunos e jam aberta no fim. Entrada livre. Trazer amigos e família.
</request>

<request id='k03'>
Client: oficina-gaivota
Publish date: 2027-09-21
Networks: facebook
Format: post
Topic: Obrigado aos voluntários da festa
Brief: Agradecer aos voluntários que ajudaram na festa dos 5 anos: montagem, som, bar e limpeza. As fotografias estão no álbum da página. Lembrar que estamos sempre à procura de mais voluntários.
</request>

<request id='k04'>
Client: oficina-gaivota
Publish date: 2027-06-23
Networks: instagram
Format: story
Topic: Últimas vagas na oficina de verão
Brief: Restam 3 vagas na oficina de verão para jovens dos 12 aos 17 anos (6 a 10 de julho, 10h–13h). Inscrições por mensagem até 30 de junho.
</request>

<request id='k05'>
Client: oficina-gaivota
Publish date: 2027-09-27
Networks: instagram
Format: post
Topic: Parceria com uma escola do bairro
Brief: Nova parceria com uma escola do bairro (nome por confirmar): aulas de percussão para os alunos, às terças à tarde, na Oficina. Data de início por confirmar.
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
