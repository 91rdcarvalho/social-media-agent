# Writing task: oficina-gaivota, plain

Follow the SYSTEM PROMPT below as your instructions. Answer each REQUEST independently, as if it were
the only one. Use only what is in this file: do not open any other file.

Save the answers to /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/evals/runs/human/drafts/oficina-gaivota_plain.json as one JSON object mapping each request id to a draft that matches the
DRAFT SCHEMA, e.g. {"g01": {"pieces": [...], "alternative_hooks": [...]}, ...}.
Then check it with:
    /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/.venv/bin/python /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/evals/human/validate.py /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/evals/runs/human/drafts/oficina-gaivota_plain.json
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
<request id='g01'>
Client: oficina-gaivota
Publish date: 2027-01-05
Networks: instagram, facebook
Format: post
Topic: Jam de janeiro
Brief: Primeira jam do ano, sexta 9 de janeiro às 21h, na Oficina. Entrada livre. Tema: músicas que queremos aprender este ano.
</request>

<request id='g02'>
Client: oficina-gaivota
Publish date: 2027-01-07
Networks: instagram
Format: carousel
Topic: Novas turmas de guitarra
Brief: Novas turmas de guitarra para iniciantes a partir de 14 de janeiro, terças às 18h30. Instrumentos emprestados. Mensalidade com escalões.
</request>

<request id='g03'>
Client: oficina-gaivota
Publish date: 2027-01-12
Networks: instagram
Format: story
Topic: Lembrete da oficina de produção
Brief: Lembrete no próprio dia: oficina de produção musical hoje às 18h30. Ainda há 2 lugares. Sticker de link para inscrição.
</request>

<request id='g04'>
Client: oficina-gaivota
Publish date: 2027-01-14
Networks: facebook
Format: post
Topic: Procuramos voluntários
Brief: Procuramos voluntários para ajudar na receção das jams e na manutenção dos instrumentos. Post para pais e vizinhos. Contacto por mensagem.
</request>

<request id='g05'>
Client: oficina-gaivota
Publish date: 2027-01-19
Networks: instagram, x
Format: post
Topic: Maqueta da banda Ruído Manso
Brief: A banda local Ruído Manso gravou a primeira maqueta no estúdio comunitário. Já está no Bandcamp deles. Celebrar e lembrar que o estúdio está aberto a bandas do bairro.
</request>

<request id='g06'>
Client: oficina-gaivota
Publish date: 2027-01-22
Networks: instagram
Format: reel
Topic: Bastidores de uma aula de bateria
Brief: Reel curto (até 30 s) de uma aula de bateria para adolescentes: primeiro ritmo, erros, risos, o ritmo a sair certo. Sem rostos de menores sem autorização.
</request>

<request id='g07'>
Client: oficina-gaivota
Publish date: 2027-01-26
Networks: instagram, facebook
Format: post
Topic: Campanha de recolha de instrumentos
Brief: Recolha de instrumentos usados durante fevereiro: guitarras, teclados, peças de bateria. Entregar na Oficina às quartas e sextas à tarde. Quem doar recebe um convite para a próxima jam.
</request>

<request id='g08'>
Client: oficina-gaivota
Publish date: 2027-01-28
Networks: x
Format: post
Topic: Horário alterado
Brief: A jam de fevereiro passa de sexta 6 para sábado 7 de fevereiro, à mesma hora.
</request>

<request id='g09'>
Client: oficina-gaivota
Publish date: 2027-02-02
Networks: instagram
Format: post
Topic: Testemunho de um aluno adulto
Brief: Partilhar que alunos adultos estão a voltar a tocar depois de muitos anos. Não temos ainda uma citação aprovada de um aluno.
</request>

<request id='g10'>
Client: oficina-gaivota
Publish date: 2027-02-04
Networks: instagram, facebook
Format: carousel
Topic: Como funciona a mensalidade com escalões
Brief: Explicar a ideia: quem pode paga mais, para que outros paguem menos; ninguém fica de fora. Detalhes por mensagem direta.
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
