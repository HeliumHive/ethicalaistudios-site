# Free-check pages (/check/<code>/, noindex) and the AI Visibility Index (/ai-visibility-index/).
# Data: _src/data/answers.json  {question_id: {"question":..., "city":..., "category":..., "asked":"YYYY-MM-DD",
#          "engines": {"ChatGPT": {"brands":[...], "note":...}, "Gemini": {...}, "Google AI Mode": {...}}}}
#       _src/data/checks.json   [{"code":..., "brand":..., "first":..., "domain":..., "city":..., "category":..., "qid":...,
#          "aliases":[...], "fixes":[[title,text],[title,text]], "plan":"Find buyers", "month1":[...], "expires":"YYYY-MM-DD"}]
#       _src/data/index.json    {"updated":"YYYY-MM-DD", "rows":[{"brand":..., "city":..., "category":..., "qid":..., "aliases":[...], "domain":...}]}
import json, pathlib, html, re, datetime
D = pathlib.Path(__file__).parent / "data"
def load(n, default):
    p = D / n
    return json.loads(p.read_text()) if p.exists() else default
ANSWERS = load("answers.json", {}); CHECKS = load("checks.json", []); INDEX = load("index.json", {"updated": DATE, "rows": []})
ENGINES = ["ChatGPT", "Gemini", "Google AI Mode"]

def named(brand, aliases, lst):
    keys = [brand] + list(aliases or [])
    for i, b in enumerate(lst):
        for k in keys:
            if k and k.lower() in b.lower(): return i
    return -1

def check_page(c):
    a = ANSWERS.get(c["qid"], {}); q = a.get("question", ""); asked = a.get("asked", DATE)
    cards = []
    for e in ENGINES:
        r = a.get("engines", {}).get(e, {}); lst = r.get("brands", []); pos = named(c["brand"], c.get("aliases"), lst)
        items = "".join(f'<li{" class=\"me\"" if i==pos else ""}>{html.escape(b)}</li>' for i, b in enumerate(lst))
        verdict = (f'<p class="yes">{html.escape(c["brand"])} is named, position {pos+1} of {len(lst)}.</p>' if pos >= 0
                   else f'<p class="none">{html.escape(c["brand"])} is not named.</p>')
        note = f'<p class="why">{html.escape(r["note"])}</p>' if r.get("note") else ""
        cards.append(f'<article class="eng"><h3>{e}</h3><p class="d">Asked {asked}</p><ol>{items or "<li>No brands named</li>"}</ol>{verdict}{note}</article>')
    fixes = "".join(f'<article><h3>{html.escape(t)}</h3><p>{html.escape(x)}</p></article>' for t, x in c.get("fixes", []))
    m1 = "".join(f'<li>{html.escape(x)}</li>' for x in c.get("month1", []))
    wa_fix = wa(f"Hello. Please fix this for {c['brand']}. I saw the check page.")
    wa_call = wa(f"Hello. I would like a 20-minute call about {c['brand']}.")
    body = f"""
<section class="hero dark" style="padding-bottom:48px"><div class="wrap">
  <p class="eyebrow">Free AI-answer check · private page for {html.escape(c['brand'])}</p>
  <h1 style="max-width:16ch">What AI says about {html.escape(c['brand'])} today.</h1>
  <p class="lead" style="color:#D9E4F5">Prepared for {html.escape(c.get('first') or 'the owner')} by Ethical AI Studios on {asked}. We asked the three assistants buyers use the question a buyer would ask, and recorded the answer word for word.</p>
</div></section>
<section class="chk"><div class="wrap">
  <p class="eyebrow">The buyer's question</p><h2 class="h2" style="font-size:clamp(22px,3vw,32px)">&ldquo;{html.escape(q)}&rdquo;</h2>
  <div class="engines3">{''.join(cards)}</div>
  <p class="cap-note" style="margin-top:18px">Answers from AI assistants change as they re-crawl the web. The dates shown are when each was asked. Other brands are named only as the assistants named them.</p>
</div></section>
<section class="tint chk"><div class="wrap">
  <p class="eyebrow">Two fixes that would change this</p><h2 class="h2">What is missing, in plain words.</h2>
  <div class="fixes">{fixes}</div>
  <div class="m1"><p class="eyebrow">If you handed this to the AI team</p><h3 style="margin-top:8px">Month one for {html.escape(c['brand'])}, on the {html.escape(c.get('plan','Find buyers'))} plan</h3><ul>{m1}</ul></div>
  <div class="btns" style="margin-top:28px"><a class="btn" href="{wa_fix}">Fix this for {html.escape(c['brand'])}</a><a class="btn ghost" href="/plans/">See the plans</a><a class="btn ghost" href="{wa_call}">Book a 20-minute call</a></div>
  <p class="private">This page is private to {html.escape(c['brand'])} and is not listed anywhere. It expires on {html.escape(c.get('expires',''))}. Ethical AI Studios, Firm Reg No PNJ-F51-2026, Panjim, Goa. raghav@ethicalaistudios.com · WhatsApp +91 99101 09130.</p>
</div></section>
<div class="wabar" aria-label="Quick actions"><a class="a" href="{wa_fix}">Fix this for my brand</a><a class="b" href="/plans/">See the plans</a></div>
"""
    write(f"/check/{c['code']}/", page(f"/check/{c['code']}/", f"What AI says about {c['brand']} | Free check by Ethical AI Studios",
        f"Private AI-answer check for {c['brand']}: what ChatGPT, Gemini and Google AI answer when a buyer asks, and two fixes.",
        "/og/work.jpg", "Ethical AI Studios free AI-answer check", body, [], noindex=True))

for c in CHECKS: check_page(c)

# ---------- AI Visibility Index ----------
def index_page():
    rows = INDEX.get("rows", []); upd = INDEX.get("updated", DATE)
    bycat = {}
    for r in rows: bycat.setdefault((r["category"], r["city"]), []).append(r)
    out = []
    for (cat, city), rs in bycat.items():
        a = ANSWERS.get(rs[0]["qid"], {}); q = a.get("question", "")
        trs = []
        for r in rs:
            pips, score = [], 0
            for e in ENGINES:
                lst = a.get("engines", {}).get(e, {}).get("brands", []); pos = named(r["brand"], r.get("aliases"), lst)
                on = pos >= 0; score += 1 if on else 0
                pips.append(f'<span class="pip{" on" if on else ""}" title="{e}: {"named, position "+str(pos+1) if on else "not named"}"></span>')
            r["_score"] = score; r["_pips"] = "".join(pips)
        rs.sort(key=lambda r: -r["_score"])
        for r in rs:
            trs.append(f'<tr><td class="s">{r["_score"]}/3</td><td><b>{html.escape(r["brand"])}</b><br><span style="color:var(--mute);font-size:13px">{html.escape(r.get("domain",""))}</span></td><td>{r["_pips"]}</td><td style="color:var(--mute)">{html.escape(r.get("note",""))}</td></tr>')
        out.append(f'<p class="cat">{html.escape(cat)} · {html.escape(city)} · asked: &ldquo;{html.escape(q)}&rdquo;</p><table><thead><tr><th>Score</th><th>Brand</th><th>ChatGPT · Gemini · Google AI</th><th>Note</th></tr></thead><tbody>{"".join(trs)}</tbody></table>')
    n = len(rows)
    body = f"""
<section class="hero dark" style="padding-bottom:48px"><div class="wrap">
  <p class="eyebrow">AI Visibility Index · Indian craft and textile brands</p>
  <h1 style="max-width:16ch">Which brands do the AI assistants name when a buyer asks?</h1>
  <p class="lead" style="color:#D9E4F5">{n} owner-run brands in Delhi NCR and Jaipur, checked against the three assistants buyers use most. Updated {upd}. Scores are facts, not opinions: a brand is either named in the answer or it is not.</p>
  <div class="btns"><a class="btn" href="{WA_CHECK}">Check my brand, free</a><a class="btn ghost" href="/ai-marketing-team/">How we fix it</a></div>
</div></section>
<section class="vix"><div class="wrap">
  <p class="eyebrow">How to read this</p><h2 class="h2">One question per category. Three assistants. Named or not.</h2>
  <p class="lead">For each category we ask the question a buyer would type, word for word, in ChatGPT (web search on), Gemini and Google AI Mode, from a signed-out browser in India. We record every brand each assistant names. A green dot means the brand was named in that assistant's answer on the date shown. Nothing here is a judgement of any product.</p>
  {''.join(out)}
  <p class="legend">Method: the same question, asked on the same day, in the three assistants, answers recorded verbatim. Updated weekly. A brand that wants to be removed from the index can write to raghav@ethicalaistudios.com and will be taken off at the next update. Brands named in the answers are shown exactly as the assistants wrote them.</p>
</div></section>
<section class="dark cta"><div class="wrap"><p class="eyebrow">Your brand</p><h2 style="color:#fff">Not on the list, or not named? Check it free.</h2><p>Send your brand name on WhatsApp. Within one working day you get a private page with the answers and two fixes.</p>
<div class="btns"><a class="btn" href="{WA_CHECK}">Check my brand, free</a><a class="btn ghost" href="/plans/">See the plans</a></div></div></section>
<div class="wabar" aria-label="Quick actions"><a class="a" href="{WA_CHECK}">Check my brand, free</a><a class="b" href="/plans/">See the plans</a></div>
"""
    ld = {"@type":"Dataset","@id":BASE+"/ai-visibility-index/#dataset","name":"AI Visibility Index: Indian craft and textile brands","description":"Which owner-run craft and textile brands in Delhi NCR and Jaipur are named by ChatGPT, Gemini and Google AI Mode when a buyer asks a category question. Updated weekly by Ethical AI Studios.","creator":{"@id":BASE+"/#org"},"dateModified":upd,"license":"https://creativecommons.org/licenses/by/4.0/","keywords":["AI visibility","generative engine optimisation","Indian brands","ChatGPT","Gemini","Google AI Mode"],"spatialCoverage":"Delhi NCR and Jaipur, India","url":BASE+"/ai-visibility-index/"}
    write("/ai-visibility-index/", page("/ai-visibility-index/", "AI Visibility Index: Which Indian Craft and Textile Brands Do ChatGPT, Gemini and Google AI Name? | Ethical AI Studios",
        f"{n} owner-run craft and textile brands in Delhi NCR and Jaipur, scored on whether ChatGPT, Gemini and Google AI Mode name them when a buyer asks. Updated weekly. Free check for your brand.",
        "/og/work.jpg", "AI Visibility Index by Ethical AI Studios", body, [crumbs([("Home",BASE+"/"),("AI Visibility Index",BASE+"/ai-visibility-index/")]), ld]))

if INDEX.get("rows"): index_page()
