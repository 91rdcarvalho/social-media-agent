# What 104 test questions taught me about RAG — 2026-12-15
Client: ricardo-carvalho · Networks: LinkedIn · Format: post

## LinkedIn
I added full-text search to my Portuguese Parliament MCP server. Then I wrote 104 test questions to check whether it actually finds things.

The setup: 7,244 initiative texts split into 109,548 passages. Each question was written from a randomly sampled initiative. A hit means that initiative appears in the top 10 results.

What I found:

→ Searching titles only: 45% of questions answered.
→ Keyword search over the full text: 75%.
→ Hybrid (keywords + E5 embeddings, merged with reciprocal rank fusion): 85% (95% interval 77–91).

Two things surprised me.

First, hybrid search with a fast static embedding model was no better than keywords alone. Only a transformer trained for retrieval made the difference, at 45 minutes of indexing instead of one.

Second, the gain came entirely from questions phrased in everyday words. When a question named a law or a place, keyword search already found every initiative in the top 10.

The limits: I wrote the questions myself, and only one initiative counts as correct, so these are lower bounds.

Next: broad topic questions judged by people, and a reranker.

What do you use to evaluate retrieval when you don't have labelled data?

Write-up and code in the first comment.

#RAG #InformationRetrieval #OpenData

**First comment**
Write-up: https://91rdcarvalho.github.io/parliament.html
Code and evaluation: https://github.com/91rdcarvalho/pt-parliament-mcp

**Canva brief**
- Format & size: 1080×1350 (portrait), single image
- Layout: "result card" template. Four horizontal bars, one per method, on paper background; the hybrid bar in navy, the others in soft blue.
- Text on image (exact): Headline "45% → 85%" / Subline "Right initiative in the top 10, 104 test questions" / CTA none
- Bar labels (exact): "Title search 45%", "Keyword, full text 75%", "Embeddings (E5) 75%", "Hybrid 85%"
- Caption under the chart (small, JetBrains Mono): "95% bootstrap intervals in the write-up"
- Colors (hex) & fonts: background #FBFAF7, bars #E9EEF4 and #1F3A5F, text #1C1917; headline Source Serif 4 SemiBold, labels Inter, caption JetBrains Mono
- Image/photo/illustration direction: no photos or illustrations; the chart is the image
- Logo placement: node-graph mark, bottom left, small

## Alternatives
- Hook: "My RAG system answered 85% of my test questions. With a different embedding model, the hybrid part added nothing."
- Hook: "Titles told my search engine almost nothing. Full text took it from 45% to 85%."
