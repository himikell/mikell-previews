"""Generate personalized concept-demo sites from verified prospect data.

Only facts verified from public listings go in PROSPECTS. Anything that needs
owner confirmation is listed under "confirm" and printed into a notes file.
"""
import json, os, html

AGENCY = "Mikell Digital"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "public", "preview")

import sys
SRC = sys.argv[1] if len(sys.argv) > 1 else "prospects/batch.json"
PROSPECTS = json.load(open(SRC))

ICONS = {
    "tree": '<path d="M12 2 5 12h4l-3 5h5v5h2v-5h5l-3-5h4z"/>',
    "storm": '<path d="M7 18a5 5 0 1 1 1-9.9A6 6 0 0 1 19.5 10 4 4 0 0 1 18 18zM13 13l-3 5h3l-1 4 4-6h-3l1-3z"/>',
    "saw": '<path d="M3 17 17 3l4 4L7 21H3zM14 6l4 4"/>',
    "leaf": '<path d="M20 4C10 4 4 10 4 18v2h2c8 0 14-6 14-16zM6 18c4-4 7-6 11-9"/>',
    "grade": '<path d="M2 20h20M4 16l6-6 4 4 6-6"/>',
    "soil": '<path d="M3 14h18v6H3zM7 14V9m5 5V6m5 8v-4"/>',
    "wrench": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
    "gauge": '<path d="M12 14l4-6M4 18a8 8 0 1 1 16 0"/>',
    "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
    "car": '<path d="M5 16h14l-1.5-6h-11zM7 19a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm10 0a1 1 0 1 0 0-2 1 1 0 0 0 0 2zM3 16h18v2H3z"/>',
    "shield": '<path d="M12 2 4 5v6c0 5 3.5 9 8 11 4.5-2 8-6 8-11V5z"/>',
    "clock": '<path d="M12 7v5l3 2M12 21a9 9 0 1 1 0-18 9 9 0 0 1 0 18z"/>',
    "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
    "home": '<path d="M3 11 12 4l9 7v9h-6v-6H9v6H3z"/>',
}

def icon(name):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'

def e(s):
    return html.escape(s, quote=True)

def page(p):
    c = p["colors"]
    tel = "tel:+1" + "".join(ch for ch in p["phone"] if ch.isdigit())
    services = "".join(
        f'<article class="svc">{icon(s["icon"])}<h3>{e(s["name"])}</h3><p>{e(s["desc"])}</p></article>'
        for s in p["services"])
    why = "".join(f'<li>{icon(w["icon"])}<div><strong>{e(w["title"])}</strong><span>{e(w["text"])}</span></div></li>' for w in p["why"])
    hours = "".join(f"<tr><th>{e(d)}</th><td>{e(h)}</td></tr>" for d, h in p["hours"])
    areas = "".join(f"<span>{e(a)}</span>" for a in p["areas"])
    gallery = "".join(
        f'<figure class="ph"><div>{icon(p["hero_icon"])}<em>Your photo: {e(g)}</em></div></figure>' for g in p["gallery"])
    reviews = "".join(
        f'<blockquote class="rv"><div class="stars">{icon("star")*5}</div><p>&ldquo;{e(r["text"])}&rdquo;</p><cite>{e(r["name"])} &middot; Google review</cite></blockquote>'
        for r in p.get("reviews", []))
    reviews_sec = (f'<section id="reviews"><div class="wrap"><h2>What customers say</h2><p class="sub">{e(p["rating"])} stars from {e(p["review_count"])} Google reviews.</p><div class="grid">{reviews}</div></div></section>') if reviews else ""
    options = "".join(f"<option>{e(s['name'])}</option>" for s in p["services"])
    return f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{e(p['name'])} — concept preview</title>
<style>
:root{{--brand:{c['brand']};--brand2:{c['brand2']};--ink:#14181f;--muted:#5b6472;--bg:#fbfaf7;--card:#fff;--line:#e7e3da;--accent:{c['accent']}}}
*{{box-sizing:border-box;margin:0}}
body{{font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:var(--bg)}}
svg{{width:28px;height:28px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}}
a{{color:inherit}}
.concept{{background:#111;color:#f5f5f5;font-size:13px;text-align:center;padding:8px 14px}}
.concept b{{color:var(--accent)}}
header{{position:sticky;top:0;z-index:5;background:rgba(251,250,247,.95);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}}
.bar{{max-width:1120px;margin:auto;display:flex;align-items:center;justify-content:space-between;padding:14px 20px;gap:16px}}
.logo{{display:flex;align-items:center;gap:10px;font-weight:800;font-size:19px;letter-spacing:-.01em;text-decoration:none}}
.logo i{{display:grid;place-items:center;width:38px;height:38px;border-radius:10px;background:var(--brand);color:#fff}}
.logo i svg{{width:22px;height:22px}}
nav a{{margin-left:22px;text-decoration:none;color:var(--muted);font-weight:500}}
.btn{{display:inline-flex;align-items:center;gap:8px;background:var(--accent);color:#111;font-weight:700;padding:12px 20px;border-radius:999px;text-decoration:none;border:0;cursor:pointer;font-size:16px}}
.btn.ghost{{background:transparent;color:#fff;border:2px solid rgba(255,255,255,.6)}}
.hero{{background:linear-gradient(135deg,var(--brand) 0%,var(--brand2) 100%);color:#fff;overflow:hidden;position:relative}}
.hero .in{{max-width:1120px;margin:auto;padding:88px 20px 96px;display:grid;grid-template-columns:1.3fr .9fr;gap:40px;align-items:center}}
.eyebrow{{text-transform:uppercase;letter-spacing:.14em;font-size:13px;font-weight:700;opacity:.85}}
h1{{font-size:clamp(34px,5vw,56px);line-height:1.06;letter-spacing:-.02em;margin:14px 0 18px}}
.hero p.lead{{font-size:19px;opacity:.92;max-width:34ch}}
.cta{{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}}
.proof{{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.2);border-radius:20px;padding:26px}}
.stars{{display:flex;gap:2px;color:var(--accent)}} .stars svg{{fill:currentColor;stroke:none;width:24px;height:24px}}
.big{{font-size:48px;font-weight:800;line-height:1;margin:10px 0 4px}}
.proof small{{opacity:.8}}
.proof hr{{border:0;border-top:1px solid rgba(255,255,255,.2);margin:18px 0}}
section{{padding:80px 20px}} .wrap{{max-width:1120px;margin:auto}}
h2{{font-size:clamp(28px,3.4vw,38px);letter-spacing:-.02em;line-height:1.15;margin-bottom:10px}}
.sub{{color:var(--muted);max-width:60ch;margin-bottom:36px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px}}
.svc{{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:26px}}
.svc svg{{color:var(--brand);width:34px;height:34px}} .svc h3{{margin:14px 0 6px;font-size:19px}} .svc p{{color:var(--muted)}}
.why{{background:#fff;border-block:1px solid var(--line)}}
.why ul{{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:26px}}
.why li{{display:flex;gap:14px}} .why li svg{{flex:none;color:var(--brand)}}
.why strong{{display:block;font-size:17px}} .why span{{color:var(--muted)}}
.gal{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}}
.ph div{{aspect-ratio:4/3;border-radius:16px;background:repeating-linear-gradient(45deg,#efece4 0 14px,#f6f3ec 14px 28px);display:grid;place-items:center;text-align:center;color:var(--muted);padding:16px;border:1px dashed #cfc8b8}}
.ph em{{display:block;font-size:13px;font-style:normal;margin-top:6px}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:36px}}
table{{width:100%;border-collapse:collapse}} th,td{{text-align:left;padding:10px 0;border-bottom:1px solid var(--line)}} th{{font-weight:600;width:40%}}
.areas{{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}} .areas span{{background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 14px;font-size:14px}}
form{{background:#fff;border:1px solid var(--line);border-radius:20px;padding:28px;display:grid;gap:14px}}
label{{font-weight:600;font-size:14px;display:grid;gap:6px}}
input,select,textarea{{font:inherit;padding:12px 14px;border:1px solid #d6d0c3;border-radius:12px;background:#fdfcfa}}
.note{{font-size:13px;color:var(--muted)}}
footer{{background:#111;color:#bbb;padding:36px 20px;font-size:14px}} footer .wrap{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px}}
.rv{{background:#fff;border:1px solid var(--line);border-radius:18px;padding:24px}} .rv .stars svg{{width:18px;height:18px}} .rv p{{margin:10px 0}} .rv cite{{color:var(--muted);font-style:normal;font-size:14px}}
.revcard{{display:grid;grid-template-columns:auto 1fr;gap:28px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:20px;padding:28px}}
.qr{{width:132px;height:132px;border-radius:14px;background:conic-gradient(from 90deg,#111 25%,#fff 0 50%,#111 0 75%,#fff 0) 0 0/22px 22px;border:10px solid #fff;outline:1px solid var(--line)}}
.owner{{background:var(--accent);color:#111;font-size:14px;text-align:center;padding:8px 14px;font-weight:600}} .owner a{{font-weight:800}}
.callbar{{display:none}}
@media(max-width:820px){{
 .revcard{{grid-template-columns:1fr;justify-items:start}}
 nav{{display:none}} .bar>.btn{{display:none}} .hero .in{{grid-template-columns:1fr;padding:56px 20px 64px}} .two{{grid-template-columns:1fr}}
 section{{padding:56px 20px}}
 .callbar{{display:flex;position:fixed;bottom:0;left:0;right:0;z-index:9;background:var(--brand);padding:10px;gap:10px}}
 .callbar a{{flex:1;justify-content:center}} body{{padding-bottom:70px}}
}}
</style></head><body>
<div class="concept">Concept preview prepared for <b>{e(p['name'])}</b> by {e(AGENCY)}. Not live, not affiliated, not indexed by search engines.</div>
<div class="owner">Like it? It can be live in 7 days, with your Google profile cleaned up and review cards for your trucks. Call or text Isaiah: <a href="tel:+17062949691">(706) 294-9691</a></div>
<header><div class="bar">
 <a class="logo" href="#"><i>{icon(p['hero_icon'])}</i>{e(p['name'])}</a>
 <nav><a href="#services">Services</a><a href="#work">Our work</a><a href="#hours">Hours</a><a href="#quote">{e(p['cta_word'])}</a></nav>
 <a class="btn" href="{tel}">{icon('bolt') if False else ''}Call {e(p['phone'])}</a>
</div></header>
<div class="hero"><div class="in">
 <div>
  <div class="eyebrow">{e(p['eyebrow'])}</div>
  <h1>{e(p['headline'])}</h1>
  <p class="lead">{e(p['lead'])}</p>
  <div class="cta"><a class="btn" href="{tel}">Call {e(p['phone'])}</a><a class="btn ghost" href="#quote">{e(p['cta_word'])}</a></div>
 </div>
 <aside class="proof">
  <div class="stars">{icon('star')*5}</div>
  <div class="big">{e(p['rating'])}</div>
  <small>from {e(p['review_count'])} Google reviews</small>
  <hr><div>{icon('home')} {e(p['address'])}</div>
  <div style="margin-top:8px">{icon('clock')} {e(p['hours_short'])}</div>
 </aside>
</div></div>
<section id="services"><div class="wrap">
 <h2>{e(p['services_title'])}</h2><p class="sub">{e(p['services_sub'])}</p>
 <div class="grid">{services}</div>
</div></section>
{reviews_sec}
<section class="why"><div class="wrap"><h2>Why customers call us back</h2><p class="sub">{e(p['why_sub'])}</p><ul>{why}</ul></div></section>
<section id="work"><div class="wrap"><h2>Recent work</h2><p class="sub">This gallery fills with your own job photos — before and afters work best.</p><div class="gal">{gallery}</div></div></section>
<section><div class="wrap"><div class="revcard"><div class="qr" role="img" aria-label="Sample QR code"></div><div><h2>Happy with the job? Leave us a review</h2><p class="sub" style="margin:0">Scan the code on our truck or invoice, or tap below. It takes 30 seconds and helps a local business.</p><p style="margin-top:16px"><a class="btn" href="#" onclick="event.preventDefault();this.textContent='Demo only: on the live site this opens your Google review page'">Leave a Google review</a></p></div></div></div></section>
<section id="hours"><div class="wrap two">
 <div><h2>Hours &amp; service area</h2><table>{hours}</table><div class="areas">{areas}</div></div>
 <form id="quote" onsubmit="event.preventDefault();this.querySelector('.note').textContent='Demo only: on the live site this request goes straight to your phone and inbox.'">
  <h2 style="margin:0">{e(p['cta_word'])}</h2>
  <label>Name<input required placeholder="Your name"></label>
  <label>Phone<input required type="tel" placeholder="{e(p['phone'][:5])} 555-0100"></label>
  <label>What do you need?<select>{options}<option>Something else</option></select></label>
  <label>Details<textarea rows="3" placeholder="{e(p['form_hint'])}"></textarea></label>
  <button class="btn" type="submit">Send request</button>
  <p class="note">Or call {e(p['phone'])}.</p>
 </form>
</div></section>
<footer><div class="wrap"><span>© {e(p['name'])} · {e(p['address'])} · {e(p['phone'])}</span><span>Concept by {e(AGENCY)}</span></div></footer>
<div class="callbar"><a class="btn" href="{tel}">Call now</a><a class="btn ghost" href="#quote">{e(p['cta_word'])}</a></div>
</body></html>"""

notes = []
for p in PROSPECTS:
    d = os.path.join(OUT, p["slug"])
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, "index.html")
    open(path, "w").write(page(p))
    notes.append(f"## {p['name']}\nConfirm with owner before going live:\n" + "\n".join(f"- {x}" for x in p["confirm"]) + "\n")
    print("wrote", path)
os.makedirs(os.path.join(ROOT, "prospects"), exist_ok=True)
open(os.path.join(ROOT, "prospects", "CONFIRM_BEFORE_LIVE.md"), "a").write("\n".join(notes) + "\n")
