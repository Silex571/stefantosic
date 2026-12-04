import json, html, os, sys

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{name} | {city}, {state} (website preview)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{{--ink:#0e0e0f;--panel:#17171a;--line:#2a2a2e;--cream:#f4efe6;--muted:#a9a6a0;--gold:#c9a45c;}}
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--ink);color:var(--cream);font-family:Inter,system-ui,sans-serif;line-height:1.6;-webkit-font-smoothing:antialiased}}
a{{color:inherit}}
.preview{{background:var(--gold);color:#1a1408;font-size:13px;text-align:center;padding:8px 14px;font-weight:600}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 22px}}
nav{{display:flex;justify-content:space-between;align-items:center;padding:20px 0}}
.logo{{font-family:Oswald,sans-serif;font-weight:700;letter-spacing:.06em;text-transform:uppercase;font-size:20px}}
.navlinks a{{margin-left:22px;text-decoration:none;color:var(--muted);font-size:14px}}
.navlinks a:hover{{color:var(--cream)}}
.hero{{position:relative;padding:70px 0 90px;overflow:hidden}}
.stripe{{position:absolute;right:-60px;top:0;bottom:0;width:120px;background:repeating-linear-gradient(135deg,#b3261e 0 18px,var(--cream) 18px 36px,#1f3a93 36px 54px,var(--cream) 54px 72px);opacity:.14;transform:skewX(-8deg)}}
.eyebrow{{color:var(--gold);text-transform:uppercase;letter-spacing:.18em;font-size:12px;font-weight:600}}
h1{{font-family:Oswald,sans-serif;font-weight:700;text-transform:uppercase;font-size:clamp(44px,8vw,92px);line-height:.95;margin:14px 0 18px;letter-spacing:.01em}}
.lead{{font-size:19px;color:#d8d3ca;max-width:560px;margin:0 0 30px}}
.rating{{display:inline-flex;align-items:center;gap:10px;background:var(--panel);border:1px solid var(--line);border-radius:999px;padding:8px 16px;font-size:14px;margin-bottom:30px}}
.stars{{color:var(--gold);letter-spacing:2px}}
.btns{{display:flex;flex-wrap:wrap;gap:12px}}
.btn{{display:inline-block;text-decoration:none;font-weight:600;padding:15px 26px;border-radius:6px;font-size:15px}}
.btn-gold{{background:var(--gold);color:#1a1408}}
.btn-gold:hover{{filter:brightness(1.08)}}
.btn-line{{border:1px solid var(--line);color:var(--cream)}}
.btn-line:hover{{border-color:var(--muted)}}
section{{padding:70px 0;border-top:1px solid var(--line)}}
h2{{font-family:Oswald,sans-serif;text-transform:uppercase;font-size:34px;margin:0 0 8px;letter-spacing:.02em}}
.sub{{color:var(--muted);margin:0 0 32px;max-width:620px}}
.menu{{display:grid;gap:0;border:1px solid var(--line);border-radius:10px;overflow:hidden}}
.item{{display:flex;justify-content:space-between;gap:20px;padding:18px 22px;background:var(--panel);border-bottom:1px solid var(--line)}}
.item:last-child{{border-bottom:0}}
.item b{{font-weight:600}}
.item small{{display:block;color:var(--muted);font-size:13px}}
.price{{font-family:Oswald,sans-serif;font-size:20px;color:var(--gold);white-space:nowrap}}
.barbers{{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}}
.chip{{background:var(--panel);border:1px solid var(--line);border-radius:999px;padding:10px 18px;font-size:14px}}
.quotes{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px}}
.quote{{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:24px}}
.quote p{{margin:10px 0 12px;font-size:16px}}
.quote span{{color:var(--muted);font-size:13px}}
.quote .stars{{color:var(--gold)}}
.info{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:30px}}
table{{width:100%;border-collapse:collapse;font-size:15px}}
td{{padding:9px 0;border-bottom:1px solid var(--line)}}
td:last-child{{text-align:right;color:#d8d3ca}}
.today td{{color:var(--gold)!important;font-weight:600}}
.cta{{text-align:center;padding:80px 0}}
footer{{border-top:1px solid var(--line);padding:30px 0 110px;color:var(--muted);font-size:13px;text-align:center}}
.mobilebar{{display:none}}
@media (max-width:700px){{
 .navlinks{{display:none}}
 .hero{{padding:40px 0 60px}}
 .stripe{{width:70px;right:-40px}}
 .mobilebar{{display:flex;position:fixed;left:0;right:0;bottom:0;gap:10px;padding:12px 14px;background:rgba(14,14,15,.96);border-top:1px solid var(--line);z-index:9}}
 .mobilebar a{{flex:1;text-align:center}}
}}
</style>
</head>
<body>
<div class="preview">Website preview concept made by Stefan Tosic for {name}. Not the official site.</div>
<div class="wrap">
<nav><div class="logo">{name}</div><div class="navlinks">{nav}</div></nav>
</div>
<header class="hero">{stripe}<div class="wrap">
<div class="eyebrow">{eyebrow}</div>
<h1>{name}</h1>
<p class="lead">{tagline}</p>
{rating_pill}
<div class="btns">{book_btn}{call_btn}</div>
</div></header>

<section id="about"><div class="wrap">
<h2>{about_title}</h2>
<p class="sub">{about}</p>
{barbers}
</div></section>

<section id="services"><div class="wrap">
<h2>Services</h2>
{services}
</div></section>

{reviews_section}
<section id="visit"><div class="wrap">
<h2>{visit_title}</h2>
<div class="info">
{hours_block}
<div><p style="margin-top:0">{address}</p>
{phone_p}
{dir_btn}</div>
</div>
</div></section>

<section class="cta"><div class="wrap">
<h2>{cta_title}</h2>
<p class="sub" style="margin:0 auto 26px">{cta_sub}</p>
<div class="btns" style="justify-content:center">{book_btn}</div>
</div></section>

<footer><div class="wrap">{name} &middot; {address}<br>Preview concept by Stefan Tosic. Not affiliated with or published by {name}.</div></footer>
<div class="mobilebar">{book_btn_m}{call_m}</div>
<script>
(function(){{var d=new Date().getDay();var rows=document.querySelectorAll('#hours tr');var i=(d+6)%7;if(rows[i])rows[i].className='today';}})();
</script>
</body>
</html>
"""

e = html.escape

def build(s):
    phone = s.get("phone") or ""
    tel = "+1" + "".join(c for c in phone if c.isdigit()) if phone else ""
    if s["booking"]:
        book_btn = f'<a class="btn btn-gold" target="_blank" rel="noopener" href="{e(s["booking"])}">{e(s["booking_label"])}</a>'
        book_btn_m = f'<a class="btn btn-gold" target="_blank" rel="noopener" href="{e(s["booking"])}">Book now</a>'
        cta_sub = s.get("cta_sub", "Pick your time online. It takes less than a minute.")
    else:
        book_btn = f'<a class="btn btn-gold" href="tel:{tel}">Call to book</a>'
        book_btn_m = f'<a class="btn btn-gold" href="tel:{tel}">Call to book</a>'
        cta_sub = s.get("cta_sub", "Give the shop a call to grab your spot.")
    call_btn = f'<a class="btn btn-line" href="tel:{tel}">Call {e(phone)}</a>' if phone else ""
    call_m = f'<a class="btn btn-line" href="tel:{tel}">Call</a>' if phone else ""
    src = s.get("rating_source", "Google")
    nav = '<a href="#services">Services</a>' + ('<a href="#reviews">Reviews</a>' if s["quotes"] else "") + '<a href="#visit">Visit</a>'
    if s["services"]:
        items = "".join(
            f'<div class="item"><div><b>{e(n)}</b>{"<small>"+e(dsc)+"</small>" if dsc else ""}</div><div class="price">{e(p)}</div></div>'
            for n, dsc, p in s["services"])
        services = f'<p class="sub">Prices as listed on the current booking page.</p><div class="menu">{items}</div>'
    else:
        services = f'<p class="sub">{e(s["services_note"])}</p><div class="btns">{book_btn}</div>'
    barbers = ""
    if s["barbers"]:
        icon = s.get("chip_icon", "&#9986;")
        barbers = '<div class="barbers">' + "".join(f'<span class="chip">{icon} {e(b)}</span>' for b in s["barbers"]) + "</div>"
    quotes = "".join(f'<div class="quote"><span class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</span><p>&ldquo;{e(q)}&rdquo;</p><span>{e(src)} review</span></div>' for q in s["quotes"])
    reviews_section = (f'<section id="reviews"><div class="wrap">\n<h2>What clients say</h2>\n<p class="sub">From real {e(src)} reviews.</p>\n<div class="quotes">{quotes}</div>\n</div></section>\n') if s["quotes"] else ""
    hours = "".join(f"<tr><td>{e(a)}</td><td>{e(b)}</td></tr>" for a, b in s["hours"])
    hours_block = f'<div><table id="hours">{hours}</table></div>' if s["hours"] else ""
    extra = f' &middot; {e(s["extra_rating"])}' if s["extra_rating"] else ""
    if s.get("rating"):
        rating_pill = f'<div class="rating"><span class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</span><span><b>{e(s["rating"])}</b> on {e(src)} from {e(s["reviews"])} reviews{extra}</span></div>'
    elif s.get("badge"):
        rating_pill = f'<div class="rating"><span class="stars">&#9733;</span><span>{e(s["badge"])}</span></div>'
    else:
        rating_pill = ""
    phone_p = f'<p><a href="tel:{tel}">{e(phone)}</a></p>' if phone else ""
    mapq = e(s["name"].replace(" ", "+") + "+" + s["address"].replace(" ", "+"))
    dir_btn = f'<div class="btns"><a class="btn btn-line" target="_blank" rel="noopener" href="https://www.google.com/maps/search/?api=1&query={mapq}">Get directions</a></div>' if s.get("directions", True) else ""
    stripe = '<div class="stripe" aria-hidden="true"></div>' if s.get("stripe", True) else ""
    eyebrow = s.get("eyebrow") or f'Barbershop in {s["city"]}, Florida'
    return TEMPLATE.format(name=e(s["name"]), city=e(s["city"]), state=e(s.get("state", "FL")), tagline=e(s["tagline"]), about=e(s["about"]),
        book_btn=book_btn, book_btn_m=book_btn_m, call_btn=call_btn, call_m=call_m, rating_pill=rating_pill,
        nav=nav, services=services, barbers=barbers, reviews_section=reviews_section, hours_block=hours_block,
        address=e(s["address"]), phone_p=phone_p, dir_btn=dir_btn, cta_sub=e(cta_sub) if "cta_sub" in s else cta_sub,
        stripe=stripe, eyebrow=e(eyebrow), about_title=e(s.get("about_title", "About the shop")),
        visit_title=e(s.get("visit_title", "Hours and location")), cta_title=e(s.get("cta_title", "Ready for a fresh cut?")))

out = sys.argv[1]
for s in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "shops.json"))):
    os.makedirs(f"{out}/{s['slug']}", exist_ok=True)
    open(f"{out}/{s['slug']}/index.html", "w").write(build(s))
    print(s["slug"])
