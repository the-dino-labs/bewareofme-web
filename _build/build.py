# -*- coding: utf-8 -*-
import hashlib, json, os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from content import T, LANGS, SHORT, ADDRESS, EMAIL, UPDATED, KW, DEMO, LV, CHAT, SCENE, THEMES, PET
from privacy_texts import PR

OUT = sys.argv[1]
PREVIEW = len(sys.argv) > 2 and sys.argv[2] == 'preview'
SITE = "https://bewareofme.app/"
PLAY_URL = "https://play.google.com/store/apps/details?id=com.thedinolabs.bewareofme"
PAGES = {"home": "", "privacy": "privacy/", "support": "support/", "legal": "legal-notice/", "get": "get/"}


def url(code, page):
    prefix = dict((c, p) for c, p, *_ in LANGS)[code]
    return "/" + prefix + PAGES[page]


# Changes whenever the stylesheet does, so browsers never mix a new page with an old stylesheet.
JS_V = hashlib.sha256(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "site.js"), "rb").read()).hexdigest()[:8]
CSS_V = hashlib.sha256(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "style.css"), "rb").read()).hexdigest()[:8]

CUR = [""]  # directory of the page being written, e.g. "pt-br/privacy/"


def rel(target):
    """Relative link from the current page to an absolute site path."""
    if not target.startswith("/") or CUR[0] is None:
        return target
    depth = CUR[0].count("/")
    out = "../" * depth + target.lstrip("/")
    if out == "" : out = "./"
    if out.endswith("/") or out == "./":
        out += "index.html" if PREVIEW else ""
    return out


def head(code, page, title, desc, depth):
    lang = dict((c, h) for c, _, h, *_ in LANGS)[code]
    og = dict((c, o) for c, _, _, _, o in LANGS)[code]
    alts = "\n".join(f'  <link rel="alternate" hreflang="{h}" href="{SITE.rstrip("/")}{url(c, page)}">' for c, _, h, *_ in LANGS)
    alts += f'\n  <link rel="alternate" hreflang="x-default" href="{SITE.rstrip("/")}{url("en", page)}">'
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <link rel="canonical" href="{SITE.rstrip('/')}{url(code, page)}">
{alts}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Beware of Me">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:url" content="{SITE.rstrip('/')}{url(code, page)}">
  <meta property="og:image" content="{SITE}assets/img/og-{code}.jpg">
  <meta property="og:locale" content="{og}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#FBF7F4">
  <link rel="icon" href="{rel("/assets/img/bewareofme-mark.svg")}" type="image/svg+xml">
  <link rel="icon" href="{rel("/assets/img/favicon-32.png")}" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="{rel("/assets/img/apple-touch-icon.png")}">
  <link rel="preload" href="{rel("/assets/fonts/youngserif-latin.woff2")}" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{rel("/assets/style.css")}?v={CSS_V}">
{LANG_JS}
</head>
<body>
"""


LABEL = {c: label for c, _, _, label, _ in LANGS}
GLOBE = ('<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">'
         '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c5 5 5 13 0 18M12 3c-5 5-5 13 0 18"/></svg>')
# Closes the language list on a click elsewhere or Esc. Without it the list still opens and closes from its button.
LANG_JS = """<script>
document.addEventListener("click", function (e) { document.querySelectorAll(".lang[open]").forEach(function (d) { if (!d.contains(e.target)) d.open = false; }); });
document.addEventListener("keydown", function (e) { var d = e.key === "Escape" && document.querySelector(".lang[open]"); if (d) { d.open = false; d.querySelector("summary").focus(); } });
</script>"""


def header(code, page):
    t = T[code]
    items = []
    for c, _, h, label, _ in LANGS:
        cur = ' aria-current="true"' if c == code else ""
        items.append(f'<li><a href="{rel(url(c, page))}" hreflang="{h}" lang="{h}"{cur}>{label}</a></li>')
    home_url = rel(url(code, "home"))
    get_btn = "" if page == "get" else f'<a class="btn" href="{rel(url(code, "get"))}">{t["menu_get"]}</a>'
    return f"""<a class="skip" href="#main">{t['skip']}</a>
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="{rel(url(code, 'home'))}"><img src="{rel("/assets/img/bewareofme-lockup-horizontal.svg")}" alt="Beware of Me" width="492" height="96"></a>
    <nav class="menu" aria-label="{t['menu_label']}"><a href="{home_url}#how">{t['menu_how']}</a><a href="{home_url}#private">{t['menu_private']}</a><a href="{home_url}#plus">Plus</a></nav>
    <details class="lang"><summary aria-label="{t['lang_label']}: {LABEL[code]}">{GLOBE}<span>{SHORT[code]}</span></summary><ul class="langs">{''.join(items)}</ul></details>
    {get_btn}
  </div>
</header>
<main id="main">
"""


INSTAGRAM = '<a href="https://www.instagram.com/bewareofmeapp/" rel="me noopener">%s</a>'


def footer(code):
    t = T[code]
    return f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div>
      <img class="mark" src="{rel("/assets/img/bewareofme-mark.svg")}" alt="" width="44" height="44">
      <p style="margin:0">{t['footer_made']}</p>
      <small>{t['footer_med']}</small>
      <small>© 2026 The Dino Labs LLC</small>
    </div>
    <nav aria-label="Footer">
      <ul>
        <li><a href="{rel(url(code, 'privacy'))}">{t['nav_privacy']}</a></li>
        <li><a href="{rel(url(code, 'support'))}">{t['nav_support']}</a></li>
        <li><a href="{rel(url(code, 'legal'))}">{t['nav_legal']}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{INSTAGRAM % "Instagram"}</li>
      </ul>
    </nav>
  </div>
</footer>
</body>
</html>
"""


def play_badge(code):
    """Google's official badge, unaltered. The files have a built-in margin, larger in the English one."""
    w, h = (241, 93) if code == "en" else (210, 81)
    return (f'<p class="get"><a class="gplay gplay-{code}" href="{PLAY_URL}"><img src="{rel(f"/assets/img/google-play-{code}.png")}" '
            f'alt="{html.escape(T[code]["get_android"])}" width="{w}" height="{h}"></a></p>')


def demo(code):
    """Animated walk through the app. Without the script it is a still picture of the second screen."""
    d = DEMO[code]
    caps = T[code]["steps"] + [d["done"]]
    frames = "".join(
        f'<img class="shot{" on" if n == 2 else ""}" {"src" if n == 2 else "data-src"}="{rel(f"/assets/img/demo-{code}-{n}.webp")}" alt="" width="624" height="1280"{" fetchpriority=high" if n == 2 else ""}>'
        for n in range(1, 8))
    captions = "".join(f'<p class="{"on" if i == 0 else ""}">{html.escape(c)}</p>' for i, c in enumerate(caps))
    return (f'<div class="demo" data-spots="{json.dumps(d["spots"])}" role="group" aria-label="{html.escape(d["alt"])}">'
            f'<i class="tile a"></i><i class="tile b"></i>'
            f'<div class="caps" aria-hidden="true">{captions}</div>'
            f'<div class="phone" aria-hidden="true"><div class="screen">{frames}'
            f'<span class="finger"></span></div></div>'
            f'<img class="sent" data-src="{rel(f"/assets/img/demo-{code}-card.webp")}" alt="" width="800" height="{d["card_h"]}">'
            f'<button type="button" class="pp" data-pause="{d["pause"]}" data-play="{d["play"]}" hidden></button></div>')


ICONS = {
    "lock": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 20c1-4 4-6 8-6s7 2 8 6M4 4l16 16"/>',
    "phone": '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 18h2"/>',
    "chart": '<path d="M5 20v-6M12 20V8M19 20V4M3 3l18 18"/>',
    "ad": '<path d="M4 10v4h3l8 4V6l-8 4zM18 10v4M3 3l18 18"/>',
    "trash": '<path d="M5 7h14M10 7V4h4v3M7 7l1 13h8l1-13M10 11v5M14 11v5"/>',
    "chat": '<path d="M4 5h16v11H10l-4 4v-4H4z"/>',
    "tone": '<circle cx="12" cy="12" r="9"/><path d="M8 14c2 3 6 3 8 0M9 9v.5M15 9v.5"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c5 5 5 13 0 18M12 3c-5 5-5 13 0 18"/>',
    "list": '<path d="M9 6h11M9 12h11M9 18h11M4 6h.5M4 12h.5M4 18h.5"/>',
    "moon": '<path d="M20 14A8.5 8.5 0 1 1 10 4a7 7 0 0 0 10 10z"/>',
    "calendar": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4"/>',
}


def icon(n):
    return f'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[n]}</svg>'


def home(code):
    t = T[code]
    kw = KW[code]
    def h(key):
        return t[key].replace(kw[key], f'<span class="green">{kw[key]}</span>', 1)
    themes = THEMES[code]
    btns = "".join(
        f'<button type="button" class="lvl" data-msgs="{html.escape(json.dumps([th[2][i][1] for th in themes], ensure_ascii=False))}" aria-pressed="{"true" if i == 2 else "false"}">'
        f'<span class="look" aria-hidden="true"><span class="bat l{i}"><i></i><i></i><i></i><i></i></span>'
        + "".join(f'<span class="face" hidden>{th[2][i][0]}</span>' for th in themes[1:]) +
        f'</span><strong>{n}</strong><small>{s}</small></button>'
        for i, (n, s, _) in enumerate(LV[code]))
    # Shown by site.js; without it the page stays on the battery.
    tabs = "".join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}"><span aria-hidden="true">{"🔋" if i == 0 else th[2][0][0]}</span> {th[0]}{"" if th[1] else "<em>Plus</em>"}</button>'
                   for i, th in enumerate(themes))
    ask, answer = CHAT[code]
    cta = f'<div class="cta"><p>{t["cta"]}<small>{t["cta_soon"]}</small></p>{play_badge(code)}</div>'
    shots = "".join(
        f'<img src="{rel(f"/assets/img/shot-{code}-{n}.webp")}" alt="{html.escape(a)}" width="540" height="960" loading="lazy">'
        for n, a in zip((2, 3, 4, 7), t["shots_alt"]))
    def nh(key):
        kw2 = t[key + "_kw"]
        assert kw2 in t[key + "_h2"], (code, key)
        return t[key + "_h2"].replace(kw2, f'<span class="green">{kw2}</span>', 1)
    points = "".join(f'<li>{icon(i)}<strong>{a}</strong><span>{b}</span></li>' for i, (a, b) in zip(("user", "chat", "ad", "trash"), t["private_points"]))
    feats = "".join(f'<div class="card">{icon(i)}<h3>{a}</h3><p>{b}</p></div>' for i, a, b in t["feats"])
    msgs = "".join(f'<figure><figcaption>{w}</figcaption><p class="bubble">{html.escape(m)}</p></figure>' for w, m in t["plus_msgs"])
    sets = [(th[0], [x[0] for x in th[2]]) for th in themes[2:4]] + [(t["plus_own"], [x[0] for x in themes[4][2]])]
    emo = "".join(f'<figure><figcaption>{w}</figcaption><p class="emo" aria-hidden="true">{"".join(f"<span>{x}</span>" for x in xs)}</p></figure>' for w, xs in sets)
    emo += f'<p class="emo names">{"".join(f"<span>{n}</span>" for n in t["lv"])}</p>'
    rows = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td class="us">{c}</td></tr>' for a, b, c in t["plus_rows"])
    diff = "".join(f'<tr><th scope="row">{a}</th><td data-l="{t["diff_them"]}">{b}</td><td class="us" data-l="Beware of Me">{c}</td></tr>' for a, b, c in t["diff_rows"])
    body = f"""<section class="hero">
  <i class="tile" style="width:200px;height:200px;background:var(--mosaic-lime);right:-60px;top:20px;opacity:.5"></i>
  <i class="tile" style="width:120px;height:120px;background:var(--mosaic-butter);left:-40px;bottom:30px;opacity:.6"></i>
  <div class="wrap">
    <div>
      <h1>{t['hero_h1']}</h1>
      <p class="lead">{t['hero_lead']}</p>
      {play_badge(code)}
      <p class="soon">{t['soon']}</p>
      <p class="hero-private">{icon("lock")}{t['hero_private']}</p>
    </div>
    {demo(code)}
  </div>
</section>
<section id="why">
  <div class="wrap">
    <p class="tag">{t['prob_tag']}</p>
    <h2 class="big">{nh('prob')}</h2>
    <p class="lead">{t['prob_p']}</p>
    <div class="two">
      <div class="panel before"><h3>{t['prob_a']}</h3><div class="ph"><div class="chat"><p class="who"><b>{PET[code][0]}</b>{PET[code]}</p><p class="in">{ask}</p><p class="out">{answer}</p></div></div><p>{t['prob_a_p']}</p></div>
      <div class="panel after"><h3>{t['prob_b']}</h3><div class="ph"><img src="{rel(f"/assets/img/screen-empty-{code}.webp")}" alt="{html.escape(t['prob_alt'])}" width="624" height="820" loading="lazy"></div><p>{t['prob_b_p']}</p></div>
    </div>
    {cta}
  </div>
</section>
<section class="private" id="private">
  <div class="wrap">
    <h2 class="big">{t['private_h2']}</h2>
    <p class="lead">{t['private_p']}</p>
    <ul class="points">{points}</ul>
    <p class="more"><a href="{rel(url(code, 'privacy'))}">{t['private_link']}</a></p>
  </div>
</section>
<section class="band" id="how">
  <div class="wrap">
    <h2>{h('levels_h2')}</h2>
    <p>{t['levels_p']}</p>
    <div class="looks" role="group" aria-label="{html.escape(t['theme_label'])}" hidden>{tabs}</div>
    <div class="levels">{btns}</div>
    <div class="bubble"><p id="msg" aria-live="polite">{html.escape(themes[0][2][2][1])}</p><small>{t['sent_via']}</small></div>
    {cta}
  </div>
</section>
<section id="features">
  <div class="wrap">
    <h2 class="big">{nh('feat')}</h2>
    <div class="cards">{feats}</div>
    <div class="shots">{shots}</div>
  </div>
</section>
<section class="plus" id="plus">
  <div class="wrap">
    <p class="tag">Plus</p>
    <h2 class="big">{nh('plus')}</h2>
    <p class="coffee">{t['plus_coffee']}</p>
    <p class="lead">{t['plus_p']}</p>
    <div class="offer">
      <div><p class="tag">{t['plus_offer']}</p><h3>{nh('offer')}</h3><p>{t['plus_offer_p']}</p></div>
      <div class="buy"><p class="price"><b>{t['price']}</b> {t['price_note']}</p>{play_badge(code)}<p>{t['offer_how']}</p></div>
    </div>
    <div class="two">
      <div class="panel"><h3>{t['plus_ex1']}</h3><p>{t['plus_ex1_p']}</p>{msgs}</div>
      <div class="panel"><h3>{t['plus_ex2']}</h3><p>{t['plus_ex2_p']}</p>{emo}</div>
    </div>
    <table class="compare"><thead><tr><td></td><th scope="col">{t['plus_free']}</th><th scope="col" class="us">Plus</th></tr></thead><tbody>{rows}</tbody></table>
  </div>
</section>
<section id="different">
  <div class="wrap">
    <h2 class="big">{nh('diff')}</h2>
    <table class="compare diff"><thead><tr><td></td><th scope="col">{t['diff_them']}</th><th scope="col" class="us"><img class="logo" src="{rel('/assets/img/bewareofme-lockup-horizontal.svg')}" alt="Beware of Me"></th></tr></thead><tbody>{diff}</tbody></table>
    <p class="note">{t['diff_note']}</p>
    {cta}
  </div>
</section>
<script src="{rel('/assets/site.js')}?v={JS_V}" defer></script>
"""
    return head(code, "home", t["home_title"], t["home_desc"], 0).replace("<body>", '<body class="home">') + header(code, "home") + body + footer(code)


# Runs only for people who arrive from outside the site (Instagram, a QR code), so the language
# links keep working. Android goes straight to Google Play; others get the page in their language.
GET_JS = """<script>(function () {
  if (document.referrer.indexOf(location.origin + "/") === 0) return;
  if (/android/i.test(navigator.userAgent)) { location.replace("%s"); return; }
  if (location.pathname !== "/get/") return;
  var l = (navigator.language || "").toLowerCase();
  var p = l === "pt-pt" ? "pt-pt" : /^pt/.test(l) ? "pt-br" : /^de/.test(l) ? "de" : "";
  if (p) location.replace("/" + p + "/get/");
})();</script>
</head>""" % PLAY_URL


def scene(code, level, msg, reply=""):
    """The app's battery with a message under it. level: 0 = full ... 3 = empty, worded as in SCENE[code]."""
    name, sub = SCENE[code][level]
    col = ("#5FB083", "#E9C95A", "#F0A85A", "#E0796B")[level]
    cells = "".join(f'<rect class="cell" style="animation-delay:{.25 + i * .22:.2f}s" x="{45 + i * 194}" y="45" width="173" height="320" rx="70" fill="{col}"/>'
                    for i in range(4 - level))
    if level == 3:  # empty: a last sliver of charge
        cells = f'<rect class="cell blink" x="45" y="45" width="60" height="320" rx="30" fill="{col}"/>'
    rep = f'<p class="say reply">{html.escape(reply)}</p>' if reply else ""
    return (f'<div class="scene"><svg viewBox="0 0 900 410" aria-hidden="true"><rect x="8" y="8" width="824" height="394" rx="104" fill="#FFFFFF" stroke="#2E2A2B" stroke-width="16"/>'
            f'<path d="M852 139h6a36 36 0 0 1 36 36v60a36 36 0 0 1-36 36h-6z" fill="#2E2A2B"/>{cells}</svg>'
            f'<p class="level"><strong>{name}</strong><small>{sub}</small></p><p class="say">{html.escape(msg)}</p>{rep}</div>')


def get(code):
    """Download page, the link for Instagram and other profiles."""
    t = T[code]
    body = f"""<section class="hero get-page">
  <i class="tile" style="width:200px;height:200px;background:var(--mosaic-lime);right:-60px;top:20px;opacity:.5"></i>
  <i class="tile" style="width:120px;height:120px;background:var(--mosaic-butter);left:-40px;bottom:30px;opacity:.6"></i>
  <div class="wrap">
    <div>
      <h1>{t['get_h1']}</h1>
      <p class="lead">{t['get_lead']}</p>
      {play_badge(code)}
      <p class="soon">{t['soon']}</p>
      <p class="follow">{t['get_ig'].format(ig=INSTAGRAM % "@bewareofmeapp")}</p>
      <div class="qr"><img src="{rel('/assets/img/qr-get.svg')}" alt="{html.escape(t['get_qr_alt'])}" width="132" height="132"><p><strong>{t['get_qr_strong']}</strong><br>{t['get_qr']}</p></div>
    </div>
    {scene(code, 0, t['get_msg'], t['get_reply'])}
  </div>
</section>
"""
    top = head(code, "get", t["get_title"], t["get_desc"], 1).replace("<body>", '<body class="home">').replace("</head>", GET_JS)
    return top + header(code, "get") + body + footer(code)


def doc(code, page, title, desc, inner):
    t = T[code]
    return (head(code, page, f"{title} · Beware of Me", desc, 1) + header(code, page) +
            f'<article class="doc"><div class="wrap">\n<h1>{title}</h1>\n{inner}\n</div></article>\n' + footer(code))


def privacy(code):
    t = T[code]
    p = PR[code]
    email_lbl = {"en": "Email", "pt-br": "E-mail", "pt-pt": "E-mail", "de": "E-Mail"}[code]
    ctrl = f'<p>The Dino Labs LLC<br>{ADDRESS.replace("<br>USA", ", USA")}<br>{email_lbl}: <a href="mailto:{EMAIL}">{EMAIL}</a></p>'
    secs = "".join(f"<h2>{i}. {h}</h2>\n{body.replace('{ctrl}', ctrl).replace('{email}', EMAIL)}\n" for i, (h, body) in enumerate(p["sections"], 1))
    inner = f'<p class="updated"><em>{p["updated_label"]}: {p["updated"]}</em></p>\n{secs}'
    return doc(code, "privacy", t["pr_title"], t["pr_desc"], inner)


def support(code):
    t = T[code]
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    inner = f"""<p style="font-size:21px">{t['sup_lead']}</p>
<div class="contact"><p style="margin:0 0 4px">{t['sup_contact']}</p><a href="mailto:{EMAIL}?subject=Beware%20of%20Me">{EMAIL}</a></div>
<h2>{t['faq_h2']}</h2>
<div class="faq">{faq}</div>"""
    return doc(code, "support", t["sup_title"], t["sup_desc"], inner)


def legal(code):
    t = T[code]
    inner = f"""<p>{t['leg_publisher']}</p>
<address><strong>The Dino Labs LLC</strong><br>{ADDRESS}</address>
<p>{t['leg_rep']}: Mikail Akcocuk</p>
<h2>{t['leg_contact']}</h2>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>{t['leg_resp']}</h2>
<address>Mikail Akcocuk<br>The Dino Labs LLC<br>{ADDRESS}</address>"""
    return doc(code, "legal", t["leg_title"], t["leg_desc"], inner)


def write(relpath, text):
    p = os.path.join(OUT, relpath)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)


for code, prefix, *_ in LANGS:
    for sub, fn in (("", home), ("privacy/", privacy), ("support/", support), ("legal-notice/", legal), ("get/", get)):
        CUR[0] = prefix + sub
        write(prefix + sub + "index.html", fn(code))
CUR[0] = ""

# 404: one file for every missing path, so all languages are in it and a small script shows the right one
# (English without it). Absolute links, because it is served at any depth.
CUR[0] = None
t = T["en"]
NF_JS = """<script>(function () {
  var l = (navigator.language || "").toLowerCase();
  var m = /^\\/(pt-br|pt-pt|de)(\\/|$)/.exec(location.pathname);
  var c = m ? m[1] : l === "pt-pt" ? "pt-pt" : /^pt/.test(l) ? "pt-br" : /^de/.test(l) ? "de" : "en";
  var n = document.querySelector('template[data-lang="' + c + '"]');
  if (!n) return;
  var f = n.content.cloneNode(true);
  document.querySelector(".site-footer").replaceWith(f.querySelector(".site-footer"));
  [".skip", ".site-header"].forEach(function (q) { document.querySelector(q).replaceWith(f.querySelector(q)); });
  document.querySelector(".nf").replaceWith(f.querySelector(".nf"));
  document.documentElement.lang = n.lang;
  document.title = document.querySelector("h1").textContent + " · Beware of Me";
})();</script>
"""
# Other languages sit in <template>, which browsers never display, whatever happens to the stylesheet or the script.
nf = ""
for c, _, h, *_ in LANGS:
    block = (f'<div class="wrap nf">\n<div><h1>{T[c]["nf_title"]}</h1><p class="lead">{T[c]["nf_p"]}</p>'
             f'<p><a class="btn" href="{rel(url(c, "home"))}">{T[c]["nf_home"]}</a></p></div>\n{scene(c, 3, T[c]["nf_msg"])}\n</div>')
    foot = footer(c).replace("</main>", "").split("</body>")[0].strip()
    top = header(c, "home").replace(' aria-current="true"', "").split("<main")[0].strip()
    nf += (block if c == "en" else f'<template data-lang="{c}" lang="{h}">{top}{block}{foot}</template>') + "\n"
write("404.html", "\n".join(l for l in head("en", "home", "Page not found · Beware of Me", t["nf_p"], 0).split("\n") if 'rel="canonical"' not in l and 'rel="alternate"' not in l and 'og:url' not in l)
      .replace("<head>", '<head>\n  <meta name="robots" content="noindex">').replace("<body>", '<body class="home full">') + header("en", "home").replace(' aria-current="true"', "") +
      f'<section class="hero">\n{nf}</section>\n' + footer("en").replace("</body>", NF_JS + "</body>"))

CUR[0] = ""
urls = [SITE.rstrip("/") + url(c, p) for c, *_ in LANGS for p in PAGES]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
write("CNAME", "bewareofme.app\n")
write(".nojekyll", "")
print("built", len(urls), "pages")
