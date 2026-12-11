# Content calendar

Edit `calendar.csv` in Excel, Numbers or Google Sheets (export it back as CSV), or paste a table straight into the chat.

| Column | What to put | Example |
|---|---|---|
| `date` | Publish date, `YYYY-MM-DD` | `2026-12-08` |
| `networks` | Networks for that day, separated by `;` — any of `linkedin`, `facebook`, `instagram`, `x`, `blog` | `linkedin;instagram` |
| `format` | `post`, `carousel`, `reel`, `story`, `thread`, `article` (optional; Claude picks if empty) | `carousel` |
| `topic` | Short title of the content | `5 tips for X` |
| `brief` | Angle, key points, CTA, links, anything specific | `Educational, CTA: book a call` |
| `status` | `todo` → Claude produces it and sets `done`. Leave `skip` to ignore a row. | `todo` |

One row = one piece of content (it can go to several networks). Two different contents on the same day = two rows.

You can keep one file per month (e.g. `2026-12.csv`) — just tell Claude which one.
