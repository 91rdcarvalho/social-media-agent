# Writing task: oficina-gaivota, brand

Follow the SYSTEM PROMPT below as your instructions. Answer each REQUEST independently, as if it were
the only one. Use only what is in this file: do not open any other file.

Save the answers to /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/evals/runs/human/drafts/oficina-gaivota_brand.json as one JSON object mapping each request id to a draft that matches the
DRAFT SCHEMA, e.g. {"g01": {"pieces": [...], "alternative_hooks": [...]}, ...}.
Then check it with:
    /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/.venv/bin/python /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/evals/human/validate.py /Users/ricardocarvalho/Desktop/Portfolio/social-media-agent/evals/runs/human/drafts/oficina-gaivota_brand.json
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

<brand client='oficina-gaivota'>
<file name='audience-and-offer.md'>
# Audience & Offer

> Fictional demo client. Everything here is invented.

## Business in one sentence
A Oficina Gaivota é uma associação sem fins lucrativos em Campanhã, no Porto, que ensina música e produção musical a jovens e adultos do bairro e abre o seu pequeno estúdio a bandas locais.

## Audience(s)
- Who: jovens dos 14 aos 25 anos do bairro e arredores; pais; adultos que querem voltar a tocar; bandas locais sem dinheiro para estúdio.
- Pains / desires: aprender música sem pagar escola privada; ter um sítio para tocar com outros; gravar a primeira maqueta.
- Where they are: Instagram (principal), Facebook (pais e vizinhos), X (pouco; anúncios curtos).

## Products / services
- Oficinas semanais: guitarra, bateria, voz, produção no computador.
- Jam aberta: primeira sexta-feira de cada mês, entrada livre.
- Estúdio comunitário: gravação de maquetas para bandas locais, preço solidário.
- Mensalidade com escalões (paga quem pode mais, para que outros paguem menos).

## Key messages & proof points
- "Ninguém fica de fora por não poder pagar."
- Não é preciso saber tocar para começar.
- Instrumentos emprestados durante as aulas.

## Default CTAs and links
- Website: oficinagaivota.example
- Inscrições: formulário no link da bio
- Contacto: mensagem direta

## Competitors / positioning
Não é uma escola de música: é um sítio do bairro onde se aprende a tocar com outros.
</file>
<file name='visual-identity.md'>
# Visual Identity (for Canva)

> Fictional demo client.

## Colors
| Role | Name | Hex |
|---|---|---|
| Primary | Azul Douro | #1D4E89 |
| Secondary | Areia | #F3E9D2 |
| Accent | Laranja tijolo | #E4572E |
| Background | Branco | #FFFFFF |
| Text | Quase preto | #1A1A1A |

## Fonts
- Headlines: Archivo Black
- Body: Work Sans
- Canva equivalents: both available in Canva

## Logo
- Gaivota em linha simples, azul ou branca. Canto superior esquerdo, pequena.

## Image style
- Fotografia real das oficinas: mãos em instrumentos, grupos a tocar, luz quente.
- Things to avoid: bancos de imagem, palcos grandes, estética de festival.

## Layout habits
- Text amount on images: título curto + data.
- Recurring templates: "Cartaz da jam" (fundo areia, título laranja, data em azul); "Carrossel oficina" (capa com foto + 3–4 slides de texto).
</file>
<file name='voice-and-tone.md'>
# Voice & Tone

> Fictional demo client. Built from the past posts in `examples/`.

## Language(s)
- Primary: Português (PT-PT)
- Secondary: none
- Spelling/variant: PT-PT, acordo ortográfico de 1990 ("ação", "atual")

## Personality (3–5 adjectives)
- Calorosa
- Do bairro, sem pretensão
- Entusiasta, mas concreta
- Inclusiva

## How we write
- Person: "nós" (a Oficina)
- Formality: "tu" para os jovens; "vocês" para grupos; nunca "você"
- Sentence length & rhythm: frases curtas, muitas quebras de linha
- Emoji use: leve; 🎶 🥁 🎸 🎙️ 🐦 (a gaivota é a assinatura); no máximo 3 por post
- Hashtag style: #OficinaGaivota sempre; 3–6 locais (#Campanhã #Porto #MúsicaNoBairro)

## Do
- Dizer sempre data, hora e local completos.
- Mostrar pessoas reais da oficina (com autorização) em vez de imagens genéricas.
- Lembrar que não é preciso saber tocar.

## Don't (words, topics, claims to avoid)
- Linguagem de escola ou de "talento": nada de "os melhores", "virtuosos", "audições".
- Mencionar preços exatos nos posts (os escalões explicam-se em mensagem).
- Fotografias de menores sem indicação de autorização.

## Recurring phrases / signatures / CTAs
- Assinatura final: "Até já, na Oficina 🐦"
- "Traz o teu instrumento (ou usa um dos nossos)."
- "Inscrições no link da bio."

## Per-network notes
- Instagram: post principal; carrossel para oficinas; Stories para lembretes no próprio dia.
- Facebook: mesmo conteúdo, tom para pais e vizinhos, link direto permitido.
- X: uma frase + data + link. Todo o post de Instagram tem versão X.
- Blog: não tem.
</file>
<past_posts network='facebook'>
# Past Facebook posts (invented for the demo)

## 2026-11-06 · Jam aberta
Esta sexta-feira, 7 de novembro, às 21h00, a Oficina abre as portas para mais uma jam. 🎶
Pais, vizinhos, curiosos: venham ouvir (ou tocar!). Entrada livre.
Quem já veio a uma jam? Contem-nos como foi 👇
</past_posts>
<past_posts network='instagram'>
# Past Instagram posts (invented for the demo)

## 2026-11-06 · Jam aberta
Primeira sexta do mês = jam na Oficina 🎶

Sexta, 7 de novembro, às 21h00
Na Oficina, em Campanhã

Não precisas de saber tocar. Traz o teu instrumento (ou usa um dos nossos).
Entrada livre.

Até já, na Oficina 🐦

#OficinaGaivota #Campanhã #Porto #MúsicaNoBairro #JamSession

## 2026-11-20 · Novas oficinas de produção
Sempre quiseste fazer uma batida no computador? 🎙️

Em dezembro abrimos uma nova turma de produção musical, às quartas, das 18h30 às 20h00.
Usamos programas gratuitos e os computadores da Oficina.

Vagas limitadas. Inscrições no link da bio.

Até já, na Oficina 🐦

#OficinaGaivota #ProduçãoMusical #Porto #Campanhã
</past_posts>
<past_posts network='x'>
# Past X posts (invented for the demo)

- 2026-11-06: Jam aberta na Oficina Gaivota esta sexta, 7/11, às 21h. Entrada livre, instrumentos emprestados 🎶 oficinagaivota.example
- 2026-11-20: Nova turma de produção musical em dezembro, às quartas 18h30. Inscrições: oficinagaivota.example #Porto
</past_posts>
</brand>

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
