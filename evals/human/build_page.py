"""Build a blind A/B comparison page from the drafts. The A/B assignment is random and saved to key.json.

Open the page, pick the better draft for each brief, then press "Download choices" (or leave them in
the page: they are kept in the browser's local storage).
"""

from __future__ import annotations

import html
import json
import random
from pathlib import Path

from rounds import round_paths

from smagent.brand import load_brand
from smagent.evaluation import load_briefs
from smagent.models import Draft
from smagent.render import to_markdown

HERE = Path(__file__).parent

CSS = """
body{font:15px/1.5 Inter,system-ui,sans-serif;margin:0;background:#FBFAF7;color:#1C1917}
main{max-width:1400px;margin:0 auto;padding:24px}
h1{font-size:24px;margin:0 0 4px} .muted{color:#6B6560;font-size:13px}
.case{background:#fff;border:1px solid #E7E3DC;border-radius:8px;padding:18px;margin:22px 0}
.brief{background:#E9EEF4;border-radius:6px;padding:10px 14px;margin:8px 0 14px}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.draft{border:1px solid #E7E3DC;border-radius:6px;padding:12px;white-space:pre-wrap;font-size:13.5px;max-height:560px;overflow:auto}
.draft h3{margin:0 0 8px;font-size:15px}
.choice{margin-top:12px;display:flex;gap:18px;flex-wrap:wrap;align-items:center}
.choice label{cursor:pointer} textarea{width:100%;margin-top:8px;font:inherit;font-size:13px}
.done{border-color:#1F3A5F} #bar{position:sticky;top:0;background:#1F3A5F;color:#fff;padding:10px 24px;z-index:2}
#bar button{margin-left:12px} details{margin:6px 0}
@media(max-width:800px){.pair{grid-template-columns:1fr}}
"""

JS = """
const KEY='__KEY__';
const store=JSON.parse(localStorage.getItem(KEY)||'{}');
function save(){localStorage.setItem(KEY,JSON.stringify(store));update();}
function update(){
  const n=document.querySelectorAll('.case').length, d=Object.keys(store).filter(k=>store[k].choice).length;
  document.getElementById('count').textContent=d+' / '+n+' judged';
  document.querySelectorAll('.case').forEach(c=>c.classList.toggle('done',!!(store[c.id]||{}).choice));
}
document.querySelectorAll('input[type=radio]').forEach(r=>{
  const id=r.name; if((store[id]||{}).choice===r.value) r.checked=true;
  r.addEventListener('change',()=>{store[id]=Object.assign(store[id]||{},{choice:r.value});save();});
});
document.querySelectorAll('textarea').forEach(t=>{
  const id=t.dataset.id; t.value=(store[id]||{}).note||'';
  t.addEventListener('input',()=>{store[id]=Object.assign(store[id]||{},{note:t.value});save();});
});
document.getElementById('dl').onclick=()=>{
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob([JSON.stringify(store,null,1)],{type:'application/json'}));
  a.download='choices.json'; a.click();
};
update();
"""


def main(round_name: str = "round1") -> None:
    briefs_file, RUN = round_paths(round_name)
    briefs = load_briefs(briefs_file)
    rng = random.Random(2027)
    key, cases = {}, []
    brands = {}
    for b in briefs:
        drafts = {}
        for cond in ("plain", "brand"):
            data = json.loads((RUN / "drafts" / f"{b.client}_{cond}.json").read_text(encoding="utf-8"))
            drafts[cond] = to_markdown(Draft.model_validate(data[b.id]), b)
        a_is = rng.choice(["plain", "brand"])
        key[b.id] = {"A": a_is, "B": "brand" if a_is == "plain" else "plain"}
        brands.setdefault(b.client, load_brand(b.client))
        esc = html.escape
        cases.append(f"""
<section class="case" id="{b.id}">
  <div class="muted">{esc(b.id)} · {esc(b.client)} · {esc(", ".join(b.networks))} · {esc(b.format)}</div>
  <div class="brief"><strong>{esc(b.topic)}</strong><br>{esc(b.brief)}</div>
  <div class="pair">
    <div class="draft"><h3>A</h3>{esc(drafts[key[b.id]["A"]])}</div>
    <div class="draft"><h3>B</h3>{esc(drafts[key[b.id]["B"]])}</div>
  </div>
  <div class="choice">
    <strong>Which would you rather post for this client?</strong>
    <label><input type="radio" name="{b.id}" value="A"> A</label>
    <label><input type="radio" name="{b.id}" value="B"> B</label>
    <label><input type="radio" name="{b.id}" value="tie"> About the same</label>
    <label><input type="radio" name="{b.id}" value="both_bad"> Both unusable</label>
  </div>
  <textarea data-id="{b.id}" rows="1" placeholder="Optional note: why?"></textarea>
</section>""")
    brand_docs = "".join(
        f"<details><summary>Brand profile: {html.escape(n)}</summary><div class='draft'>"
        f"{html.escape(br.docs.get('voice-and-tone.md', ''))}</div></details>"
        for n, br in brands.items()
    )
    page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Blind comparison</title>
<style>{CSS}</style></head><body>
<div id="bar">Blind comparison · <span id="count"></span><button id="dl">Download choices</button></div>
<main><h1>Which draft is better?</h1>
<p class="muted">Each brief was written twice by different setups. A and B are in random order. Judge as the client:
which one would you publish, with fewest edits? Choices are saved in this browser as you go.</p>
{brand_docs}
{"".join(cases)}
</main><script>{JS.replace("__KEY__", "smagent-choices" if round_name == "round1" else "smagent-choices-" + round_name)}</script></body></html>"""
    (RUN / "compare.html").write_text(page, encoding="utf-8")
    (RUN / "key.json").write_text(json.dumps(key, indent=1), encoding="utf-8")
    print(RUN / "compare.html")


if __name__ == "__main__":
    import sys

    main(*sys.argv[1:])
