# -*- coding: utf-8 -*-
"""Генератор статических страниц RITMO. Запуск из корня репозитория: python3 _src/build.py
Только стандартная библиотека."""
import html, json, os, sys

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC)
from content import *  # noqa

DOMAIN = "https://ritmo-ops.com"
APP_URL = "https://app.ritmo-ops.com"
EMAIL = "ritmoops@gmail.com"
LANGS = ["es", "en", "ru", "uk"]
LANG_NAMES = {"es": "Español", "en": "English", "ru": "Русский", "uk": "Українська"}
LI = 0  # текущий язык


def t(x):
    return x[LI] if isinstance(x, tuple) else x


def esc(s):
    return html.escape(s, quote=True)


def url(page, lang=None):
    lang = lang or LANGS[LI]
    base = "/" if lang == "es" else "/%s/" % lang
    if page == "index":
        return base
    return base + page + ".html"


# ---------- icons ----------
def svg(body, vb="0 0 48 48", w=1.7):
    return ('<svg viewBox="%s" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true">%s</svg>' % (vb, w, body))


ICONS = {
    "layers": svg('<path d="M24 6 43 16 24 26 5 16Z"/><path d="M5 24l19 10 19-10M5 32l19 10 19-10"/>'),
    "grid": svg('<rect x="7" y="7" width="14" height="14" rx="3"/><rect x="27" y="7" width="14" height="14" rx="3"/><rect x="7" y="27" width="14" height="14" rx="3"/><rect x="27" y="27" width="14" height="14" rx="3"/>'),
    "spark": svg('<path d="M21 8c2 11 6 15 17 17-11 2-15 6-17 17-2-11-6-15-17-17C15 23 19 19 21 8Z"/><path d="M38 5v10M33 10h10"/>'),
    "bars": svg('<path d="M6 42h36"/><rect x="8" y="26" width="8" height="16"/><rect x="20" y="16" width="8" height="26"/><rect x="32" y="7" width="8" height="35"/>'),
    "puzzle": svg('<path d="M9 14h9c-3-5 0-9 5-9s8 4 5 9h10v10c5-3 9 0 9 5s-4 8-9 5v9H27c3-5 0-7-3-7s-6 2-3 7H9V33c5 3 8 0 8-3s-3-6-8-3Z"/>'),
    "coins": svg('<ellipse cx="24" cy="10" rx="16" ry="5"/><path d="M8 10v28c0 3 7 5 16 5s16-2 16-5V10M8 19c0 3 7 5 16 5s16-2 16-5M8 29c0 3 7 5 16 5s16-2 16-5"/>'),
    "doc": svg('<path d="M12 6h19l9 9v27H12Z"/><path d="M31 6v9h9M19 21h14M19 28h14M19 35h9M12 12H7v32h27v-2"/>'),
    "tg": svg('<path d="M21 3 2 11l7 3 2 7 4-5 5 4Z M9 14l9-8-7 10"/>', "0 0 24 24", 1.6),
    "wa": svg('<path d="M4 20l1.3-4A8.5 8.5 0 1 1 8 18.8Z"/><path d="M9 8c0 4 3 7 7 7l1-2-2.5-1-1 1c-1.5-.5-2.5-1.5-3-3l1-1L10.500 7Z"/>', "0 0 24 24", 1.5),
    "mail": svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 7 9-7"/>', "0 0 24 24", 1.6),
    "form": svg('<path d="M4 20h4L19 9l-4-4L4 16Z M13 7l4 4"/>', "0 0 24 24", 1.6),
}
PULSE = ('<svg viewBox="0 0 46 40" aria-hidden="true"><path d="M2 22h7l3-7 4 14 5-26 6 34 5-22 3 7h9" fill="none" '
         'stroke="#ff8a12" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def ul(items, cls="ticks"):
    return '<ul class="%s">%s</ul>' % (cls, "".join("<li>%s</li>" % i for i in items))


def btn_lead(label, cls="btn btn-cta", topic=None):
    return '<a class="%s" href="%s" data-lead%s>%s <span aria-hidden="true">→</span></a>' % (
        cls, url("contacts"), ' data-topic="%s"' % topic if topic else "", label)


# ---------- header / footer / dialogs ----------
SOL_PAGES = ["websites", "crm", "erp", "ai-office", "ai-agents", "analytics", "finance", "integrations", "automation"]


def header(page):
    lg = LANGS[LI]

    def link(p, label=None):
        return '<li><a href="%s">%s</a></li>' % (url(p), label or t(PAGES[p]["nav"]))

    def drop(label, items):
        return ('<li class="has-drop"><button type="button" aria-expanded="false">%s <i class="chev"></i></button>'
                '<ul class="drop">%s</ul></li>' % (label, "".join(items)))

    menu = "".join([
        drop(t(UI["solutions"]), [link("solutions", t(UI["all_solutions"]))] + [link(p) for p in ["crm", "erp", "ai-office", "analytics", "finance"]]),
        drop(t(UI["products"]), [link("ops", "RITMO OPS"), link("docs", "RITMO DOCS")]),
        drop(t(UI["services"]), [link(p) for p in ["websites", "ai-agents", "automation", "integrations"]]),
        link("cases", t(UI["cases"])),
        link("about", t(UI["about"])),
        link("contacts", t(UI["contacts"])).replace("<li>", '<li class="only-m">'),
    ])
    target = page if page in PAGES else "solutions"
    langs = "".join('<li><a href="%s" hreflang="%s" lang="%s"%s><span class="flag f-%s"></span>%s</a></li>' % (
        url(target, l), l, l, ' aria-current="true"' if l == lg else "", l, LANG_NAMES[l]) for l in LANGS)
    return ('<a class="skip" href="#main">%s</a><header class="top"><div class="top-in">'
            '<a class="logo" href="%s" aria-label="RITMO">%s<span>RITMO</span></a>'
            '<span class="tagline">%s</span>'
            '<nav aria-label="%s" style="margin:0 auto"><ul class="menu" id="menu">%s</ul></nav>'
            '<div class="top-right"><div class="lang"><button type="button" class="lang-btn" aria-expanded="false" aria-label="Language">'
            '<span class="flag f-%s"></span>%s <i class="chev"></i></button><ul class="drop">%s</ul></div>'
            '<a class="btn btn-line" href="%s" data-lead>%s <span class="tg">%s</span></a>'
            '<button class="burger" type="button" aria-expanded="false" aria-controls="menu" aria-label="%s"></button></div>'
            '</div></header>') % (t(UI["skip"]), url("index"), PULSE, t(UI["tagline"]), t(UI["menu"]), menu, lg, lg.upper(), langs,
                                  url("contacts"), t(UI["contact_us"]), ICONS["tg"], t(UI["menu"]))


def form(uid):
    f = FORM

    def field(name, label, extra="", typ="text", full=False):
        return ('<label%s>%s<input type="%s" name="%s" data-label="%s" maxlength="160" %s></label>' % (
            ' class="full"' if full else "", t(label), typ, name, esc(t(label)), extra))

    def select(name, label, opts):
        return '<label>%s<select name="%s" data-label="%s">%s</select></label>' % (
            t(label), name, esc(t(label)), "".join('<option value="%s">%s</option>' % (v, o) for v, o in opts))

    topics = [(p, t(PAGES[p]["nav"])) for p in SOL_PAGES] + [("ops", "RITMO OPS"), ("docs", "RITMO DOCS"), ("other", t(f["other"]))]
    channels = [("email", "Email"), ("telegram", "Telegram"), ("whatsapp", "WhatsApp"), ("phone", t(f["phone"]))]
    return ('<form class="form" novalidate>'
            + field("name", f["name"], 'required autocomplete="name"')
            + field("company", f["company"], 'autocomplete="organization"')
            + select("sector", f["sector"], [(str(i), s) for i, s in enumerate(t(f["sectors"]))])
            + select("topic", f["topic"], topics)
            + field("email", f["email"], 'required autocomplete="email"', "email")
            + field("phone", f["phone"], 'autocomplete="tel"', "tel")
            + select("channel", f["channel"], channels)
            + '<label class="full">%s<textarea name="task" required maxlength="3000" data-label="%s"></textarea></label>' % (t(f["task"]), esc(t(f["task"])))
            + '<label class="hp" aria-hidden="true">Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label>'
            + '<label class="full check"><input type="checkbox" name="consent" required><span>%s <a href="%s" target="_blank">%s</a>.</span></label>' % (
                t(f["consent"]), url("privacidad"), t(UI["privacy"]))
            + '<div class="full"><button class="btn btn-cta" type="submit">%s <span aria-hidden="true">→</span></button></div>' % t(f["send"])
            + '<p class="form-msg" role="status" aria-live="polite"></p></form>')


def footer():
    def col(title, links):
        return '<div><h4>%s</h4><ul>%s</ul></div>' % (title, "".join('<li><a href="%s">%s</a></li>' % l for l in links))

    return ('<footer class="foot"><div class="wrap"><div class="foot-grid">'
            '<div><a class="logo" href="%s">%s<span>RITMO</span></a><p style="color:var(--tx2);margin-top:14px">Valencia, España<br><a href="mailto:%s">%s</a></p></div>' % (url("index"), PULSE, EMAIL, EMAIL)
            + col(t(UI["services"]), [(url(p), t(PAGES[p]["nav"])) for p in SOL_PAGES])
            + col(t(UI["products"]), [(url("ops"), "RITMO OPS"), (url("docs"), "RITMO DOCS"), (APP_URL, t(UI["app"]))])
            + col(t(UI["company"]), [(url("about"), t(UI["about"])), (url("cases"), t(UI["cases"])), (url("contacts"), t(UI["contacts"])),
                                     (url("privacidad"), t(UI["privacy"])), (url("legal"), t(UI["legal"]))])
            + '</div><p class="base">© 2026 RITMO · ritmo-ops.com</p></div></footer>'
            + '<aside class="rail" aria-label="%s">' % t(UI["contacts"])
            + '<a href="%s" data-chan="telegram" aria-label="Telegram">%s</a>' % (url("contacts"), ICONS["tg"])
            + '<a href="%s" data-chan="whatsapp" aria-label="WhatsApp">%s</a>' % (url("contacts"), ICONS["wa"])
            + '<a href="mailto:%s" aria-label="Email">%s</a>' % (EMAIL, ICONS["mail"])
            + '<button type="button" data-lead aria-label="%s">%s</button></aside>' % (t(FORM["title"]), ICONS["form"])
            + '<dialog id="lead" aria-labelledby="lead-h"><button class="x" type="button" aria-label="%s">×</button><h2 id="lead-h" style="font-size:1.7rem">%s</h2>%s</dialog>' % (
                t(UI["close"]), t(FORM["title"]), form("d"))
            + '<dialog id="video" aria-label="%s"><button class="x" type="button" aria-label="%s">×</button><h2 style="font-size:1.6rem">%s</h2><div class="video-box"><p>%s</p></div></dialog>' % (
                t(UI["watch"]), t(UI["close"]), t(UI["watch"]), t(UI["video_wait"])))


def document(page, title, desc, body, alternates=True, path=None):
    lg = LANGS[LI]
    canonical = DOMAIN + (path or url(page))
    alt = ""
    if alternates:
        alt = "".join('<link rel="alternate" hreflang="%s" href="%s%s">' % (l, DOMAIN, url(page, l)) for l in LANGS)
        alt += '<link rel="alternate" hreflang="x-default" href="%s%s">' % (DOMAIN, url(page, "es"))
    ld = ""
    if page == "index":
        ld = '<script type="application/ld+json">%s</script>' % json.dumps({
            "@context": "https://schema.org", "@type": "Organization", "name": "RITMO", "url": DOMAIN + "/",
            "logo": DOMAIN + "/favicon.svg", "email": EMAIL, "description": desc,
            "address": {"@type": "PostalAddress", "addressLocality": "Valencia", "addressCountry": "ES"}}, ensure_ascii=False)
    T = {k: t(v) for k, v in FORM["T"].items()}
    return ('<!doctype html>\n<html lang="%s">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s</title>\n<meta name="description" content="%s">\n<link rel="canonical" href="%s">%s\n'
            '<meta property="og:type" content="website"><meta property="og:site_name" content="RITMO"><meta property="og:url" content="%s">'
            '<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:image" content="%s/og.png">'
            '<meta name="twitter:card" content="summary_large_image">\n<meta name="theme-color" content="#101113">\n'
            '<link rel="icon" type="image/svg+xml" href="/favicon.svg">\n'
            '<link rel="preload" href="/assets/fonts/inter-400.woff" as="font" type="font/woff" crossorigin>'
            '<link rel="preload" href="/assets/fonts/inter-700.woff" as="font" type="font/woff" crossorigin>\n'
            '<link rel="stylesheet" href="/assets/css/ritmo.css">\n'
            '<script>var r=document.documentElement;r.classList.add("js");r.style.setProperty("--k",Math.min(r.clientWidth||innerWidth,2200)/1672)</script>\n'
            '%s</head>\n<body>\n%s\n<main id="main">\n%s\n</main>\n%s\n'
            '<script>window.RITMO_T=%s</script>\n<script src="/assets/js/config.js" defer></script>\n<script src="/assets/js/ritmo.js" defer></script>\n</body>\n</html>\n') % (
        lg, esc(title), esc(desc), canonical, alt, canonical, esc(title), esc(desc), DOMAIN, ld, header(page), body, footer(),
        json.dumps(T, ensure_ascii=False))


# ---------- first screen ----------
def homography(w, h, quad):
    src = [(0, 0), (w, 0), (w, h), (0, h)]
    A, b = [], []
    for (x, y), (u, v) in zip(src, quad):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    n = 8
    M = [A[i] + [b[i]] for i in range(n)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                M[r] = [a - f * bb for a, bb in zip(M[r], M[c])]
    a, bb, c, d, e, f, g, hh = [M[i][n] / M[i][i] for i in range(n)]
    return "matrix3d(%.6f,%.6f,0,%.8f,%.6f,%.6f,0,%.8f,0,0,1,0,%.4f,%.4f,0,1)" % (a, d, g, bb, e, hh, c, f)


# углы экрана ноутбука в координатах слоя .rig (428×515)
SCREEN_MATRIX = homography(430, 268, [(23, 76), (430, 17), (430, 347), (11, 342)])


def app_screen(i, a):
    bars = "".join('<i style="--h:%d%%"></i>' % v for v in a["bars"])
    if i == 0:
        extra = '<div class="tile photo" aria-hidden="true"></div>'
        cols = "grid-column:1/-1;display:grid;grid-template-columns:1fr .38fr;gap:8px;min-height:0"
        chart = '<div style="%s"><div class="tile">%s<div class="bars">%s</div></div>%s</div>' % (cols, t(a["chart"]), bars, extra)
    else:
        chart = '<div class="tile" style="grid-column:1/-1">%s<div class="bars">%s</div></div>' % (t(a["chart"]), bars)
    return ('<div class="app%s" data-pane="%d"><div class="app-h">%s RITMO %s<em>DEMO</em></div>'
            '<ul class="app-nav">%s</ul><div class="app-body">'
            '<div class="tile">%s<b>%s</b><span class="up">%s</span></div>'
            '<div class="tile">%s<div class="donut"><i style="--p:%s%%"></i><span><b>%s</b><span class="dn">%s</span></span></div></div>'
            '%s</div></div>') % (" on" if i == 0 else "", i, PULSE, a["name"], "".join("<li>%s</li>" % n for n in t(a["nav"])),
                                 t(a["k1"]), a["v1"], a["d1"], t(a["k2"]), a["pct"], a["v2"], a["d2"], chart)


def hero():
    wm = open(os.path.join(SRC, "wordmark.path")).read()
    screen = t(SCREEN_LIST)
    screen_html = '<ul class="screen-list">%s</ul>' % "".join("<li>%s</li>" % s for s in screen) if screen else ""
    dirs = "".join('<li><a href="%s">%s<span>%s<small>%s</small></span></a></li>' % (url(p), ICONS[ic], t(a), t(b)) for ic, p, a, b in DIRS)
    price = lambda v: '<span class="price">%s <b>€%d</b> / %s</span>' % (t(UI["from_"]), v, t(UI["month"]))
    tabs = "".join('<button type="button" role="tab" data-tab="%d" aria-selected="%s">%s</button>' % (i, "true" if not i else "false", n)
                   for i, n in enumerate(t(TABS)))
    return (
        '<section class="hero"><div class="stage-box"><div class="stage">'
        '<div class="ambient" aria-hidden="true"></div>'
        '<img class="amb" src="/assets/img/bokeh.webp" alt="" style="left:1278px;top:4px;width:394px;height:100px">'
        '<img class="amb" src="/assets/img/plant-top.webp" alt="" style="left:0;top:30px;width:66px;height:190px">'
        '<img class="amb" src="/assets/img/plant-low.webp" alt="" style="left:0;top:520px;width:84px;height:160px">'
        '<img class="amb" src="/assets/img/table.webp" alt="" style="left:1244px;top:510px;width:428px;height:78px">'
        '<div class="hero-copy"><h1>%s</h1><p class="subs">%s</p><p class="desc">%s</p>'
        '<div class="hero-cta">%s<button class="play" type="button" data-video><i></i><span>%s<small>%s</small></span></button></div></div>'
        '<div class="scene-wrap"><div class="scene">'
        '<svg class="wordmark" viewBox="0 0 841 250" aria-hidden="true" data-depth="0.12"><defs>'
        '<linearGradient id="wg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7f6f4"/><stop offset=".55" stop-color="#e9e5e1"/><stop offset="1" stop-color="#c9b5a2"/></linearGradient>'
        '<radialGradient id="wl" cx=".92" cy="1" r=".55"><stop offset="0" stop-color="#ff9a3c" stop-opacity=".75"/><stop offset="1" stop-color="#ff9a3c" stop-opacity="0"/></radialGradient></defs>'
        '<path d="%s" fill="url(#wg)"/><path d="%s" fill="url(#wl)"/></svg>'
        '<svg class="wires" viewBox="0 0 873 200" aria-hidden="true"><path d="M353 0 335 158M460 0 528 158" stroke="#17181a" stroke-width="1.4" fill="none"/></svg>'
        '<div class="lampglow" aria-hidden="true"></div>'
        '<img class="office" src="/assets/img/office.webp" width="850" height="460" alt="RITMO AI Office" fetchpriority="high">'
        '%s</div></div>'
        '<div class="rig-wrap" data-group><div class="rig">'
        '<img class="laptop-img" src="/assets/img/laptop.webp" width="428" height="426" alt="">'
        '<div class="lscreen" style="transform:%s">%s</div>'
        '<div class="switch" role="tablist" aria-label="Demo">%s</div></div></div>'
        '<div class="fade" aria-hidden="true"></div><p class="hero-note">%s</p>'
        '<ul class="dirs">%s</ul>'
        '<div class="prods">'
        '<article class="prod">%s<div class="prod-txt"><h2><a href="%s">RITMO OPS</a></h2><p>%s</p></div>%s'
        '<a class="go" href="%s" aria-label="%s">→</a></article>'
        '<article class="prod">%s<div class="prod-txt"><h2><a href="%s">RITMO DOCS</a><span class="soon">%s</span></h2><p>%s</p></div>%s'
        '<a class="go" href="%s" data-lead data-topic="docs" aria-label="%s">→</a></article>'
        '</div></div></div></section>'
    ) % (
        t(HERO["h1"]), t(HERO["subs"]), t(HERO["desc"]), btn_lead(t(UI["consult"])), t(UI["watch"]), t(UI["soon_video"]),
        wm, wm, screen_html, SCREEN_MATRIX, "".join(app_screen(i, a) for i, a in enumerate(APPS)), tabs, t(UI["demo_note"]), dirs,
        ICONS["layers"], url("ops"), t(OPS_DESC), price(249), APP_URL, t(UI["open_ops"]),
        ICONS["doc"], url("docs"), t(UI["soon"]), t(DOCS_DESC), price(149), url("docs"), t(UI["preorder"]))


# ---------- story sections ----------
def section(giant, left, right, flip=False, alt=False):
    return ('<section class="sec%s"><div class="giant" aria-hidden="true">%s</div><div class="wrap sec-grid%s">'
            '<div class="rise">%s</div><div class="rise">%s</div></div></section>') % (
        " alt" if alt else "", giant, " flip" if flip else "", left, right)


def head_block(d, link=None):
    out = '<h2>%s</h2><p class="lead">%s</p>' % (t(d["h"]), t(d["p"]))
    if link:
        out += '<div class="actions"><a class="btn btn-line" href="%s">%s →</a></div>' % (url(link), t(UI["more"]))
    return out


SITE_STYLES = [
    ("#14110e", "#f4e9da", "radial-gradient(70% 60% at 75% 35%,#c9772a,transparent 70%),linear-gradient(160deg,transparent 40%,#000)"),
    ("#e9e4dc", "#1b1a18", "linear-gradient(115deg,transparent 55%,#b9855a 55% 78%,#4a3a2e 78%)"),
    ("#1a0f0a", "#ffe7c9", "radial-gradient(45% 45% at 72% 38%,#ffb04d,#a63a08 55%,transparent 70%)"),
    ("#10191b", "#e8f1ee", "repeating-linear-gradient(90deg,transparent 0 11%,rgba(255,255,255,.06) 11% 11.3%),radial-gradient(60% 60% at 80% 20%,#2e6c68,transparent)"),
    ("#171a2a", "#f1efe8", "radial-gradient(50% 50% at 78% 30%,#e0a53b,transparent 65%)"),
    ("#151619", "#f5f5f3", "linear-gradient(#26272b,#26272b) 8% 24%/38% 22% no-repeat,linear-gradient(#26272b,#26272b) 90% 24%/38% 22% no-repeat,linear-gradient(90deg,#ff8a12,#f04a00) 50% 56%/84% 4% no-repeat"),
    ("#0e0e10", "#ffd9a8", "conic-gradient(from 210deg at 70% 35%,#ff7800,#2a1408,#0e0e10,#ff7800)"),
]


def sec_web(link=True):
    items = t(WEB["items"])
    s0 = SITE_STYLES[0]

    def site():
        return '<div class="site" style="--sbg:%s;--sfg:%s;--sart:%s"><span class="sn">%s</span><span class="st">%s</span><span class="sb">RITMO · concept</span></div>' % (
            s0[0], s0[1], esc(s0[2]), WEB["brands"][0], items[0])

    chips = "".join('<button type="button" aria-pressed="%s" data-site="%s">%s</button>' % (
        "true" if not i else "false",
        esc(json.dumps([SITE_STYLES[i][0], SITE_STYLES[i][1], SITE_STYLES[i][2], WEB["brands"][i], items[i]], ensure_ascii=False)), n)
        for i, n in enumerate(items))
    devices = ('<div class="devices"><div class="dev dev-lap">%s</div><div class="dev-base"></div>'
               '<div class="dev dev-tab">%s</div><div class="dev dev-ph">%s</div></div><p class="note">%s</p>') % (site(), site(), site(), t(WEB["note"]))
    return section(WEB["giant"], head_block(WEB, "websites" if link else None) + '<div class="chips">%s</div>' % chips,
                   devices).replace('class="sec"', 'class="sec" data-sites', 1)


def sec_control(link=True):
    rows = lambda i: '<ul class="rows" style="font-size:13px">%s</ul>' % "".join(
        "<li><span>%s</span><span>%s</span></li>" % (n, v) for n, v in zip(t(APPS[i]["nav"]), ["●●●●", "●●●○", "●●○○", "●●●●", "●○○○", "●●●○", "●●○○"]))
    names = t(TABS)
    panes = ""
    for n, i in enumerate([0, 1, 2, 4]):
        a = APPS[i]
        panes += ('<div data-pane="%d"%s><div class="kpis"><div class="kpi"><small>%s</small><b>%s</b></div>'
                  '<div class="kpi"><small>%s</small><b>%s</b></div></div><div class="chart" style="height:150px">%s</div>%s</div>') % (
            n, " hidden" if n else "", t(a["k1"]), a["v1"], t(a["k2"]), a["v2"],
            "".join('<span class="cb"><i style="--h:%d%%"></i></span>' % v for v in a["bars"]), rows(i))
    chips = "".join('<button type="button" role="tab" data-tab="%d" aria-selected="%s">%s</button>' % (n, "true" if not n else "false", names[i])
                    for n, i in enumerate([0, 1, 2, 4]))
    console = ('<div class="console" data-group><div class="console-h"><span>RITMO Control</span><span class="demo">DEMO</span></div>'
               '<div class="chips" role="tablist">%s</div>%s</div>') % (chips, panes)
    return section(CONTROL["giant"], head_block(CONTROL, "erp" if link else None) + ul(t(CONTROL["items"])), console, flip=True, alt=True)


def sec_ai(link=True):
    btns = "".join('<button type="button" role="tab" data-tab="%d" aria-selected="%s">%s <span class="demo">%s</span></button>' % (
        i, "true" if not i else "false", a[0], t(AI["status"])) for i, a in enumerate(AGENTS))
    panes = ""
    for i, (name, tasks, q, a) in enumerate(AGENTS):
        panes += ('<div class="agent-pane" data-pane="%d"%s><h3>%s</h3>%s'
                  '<div class="phone" data-group><div class="phone-in"><div class="chips" role="tablist">%s</div>'
                  '<div class="msg me">%s</div><div class="msg">%s</div></div></div></div>') % (
            i, " hidden" if i else "", name, ul(t(tasks), ""),
            "".join('<button type="button" data-ch aria-pressed="%s">%s</button>' % ("true" if not k else "false", c) for k, c in enumerate(["Telegram", "WhatsApp", "Web"])),
            t(q), t(a))
    # переключатель каналов вне data-group, чтобы не смешиваться с вкладками агентов
    panes = panes.replace('<div class="phone" data-group>', '<div class="phone">')
    widget = ('<div class="console"><div class="console-h"><span>RITMO AI Office</span><span class="demo">DEMO</span></div>'
              '<div class="agent-grid" data-group><div class="agents" role="tablist">%s</div><div>%s</div></div></div><p class="note">%s</p>') % (btns, panes, t(AI["note"]))
    return section(AI["giant"], head_block(AI, "ai-office" if link else None), widget)


def sec_data(link=True):
    chips = panes = ""
    months = t(MONTHS)
    for n, (name, kpis, fact, plan) in enumerate(CHARTS):
        chips += '<button type="button" role="tab" data-tab="%d" aria-selected="%s">%s</button>' % (n, "true" if not n else "false", t(name))
        bars = "".join('<button type="button" class="cb" aria-label="%s: %s %d, %s %d"><i class="pl" style="--p:%d%%"></i><i style="--h:%d%%"></i><span>%d / %d</span></button>' % (
            months[k], t(DATA["fact"]), f, t(DATA["plan"]), p, p, f, f, p) for k, (f, p) in enumerate(zip(fact, plan)))
        panes += ('<div data-pane="%d"%s><div class="kpis">%s</div><div class="chart">%s</div><div class="axis">%s</div></div>') % (
            n, " hidden" if n else "", "".join('<div class="kpi"><small>%s</small><b>%s</b></div>' % (t(a), b) for a, b in kpis),
            bars, "".join("<span>%s</span>" % m for m in months))
    console = ('<div class="console" data-group><div class="console-h"><span>RITMO BI</span><span class="demo">DEMO</span></div>'
               '<div class="chips" role="tablist">%s</div>%s<div class="legend"><span><i></i>%s</span><span><i class="pl"></i>%s</span></div></div>') % (
        chips, panes, t(DATA["fact"]), t(DATA["plan"]))
    return section(DATA["giant"], head_block(DATA, "analytics" if link else None) + ul(t(DATA["items"])), console, flip=True, alt=True)


def sec_connect(link=True):
    import math
    nodes = t(CONNECT["nodes"])
    lines = spans = ""
    for i, n in enumerate(nodes):
        a = -math.pi / 2 + i * 2 * math.pi / len(nodes)
        x, y = 50 + 39 * math.cos(a), 50 + 43 * math.sin(a)
        lines += '<line x1="%.1f" y1="%.1f" x2="50" y2="50"/>' % (x, y)
        spans += '<span class="node" style="left:%.1f%%;top:%.1f%%">%s</span>' % (x, y, n)
    hub = ('<div class="hub"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><defs>'
           '<linearGradient id="hubg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="100" y2="100"><stop stop-color="#ffc477"/><stop offset="1" stop-color="#f04a00"/></linearGradient></defs>%s</svg>'
           '<span class="core">RITMO<br>HUB</span>%s</div>') % (lines, spans)
    return section(CONNECT["giant"], head_block(CONNECT, "integrations" if link else None) + '<p class="note">%s</p>' % t(CONNECT["note"]), hub)


def sec_time():
    cols = "".join('<div class="col"><span class="n">0%d</span><h3>%s</h3><p>%s</p></div>' % (i + 1, t(a), t(b)) for i, (a, b) in enumerate(TIME["four"]))
    return ('<section class="sec time"><div class="giant" aria-hidden="true">TIME</div><div class="wrap"><div class="rise"><h2>%s</h2><p class="lead">%s</p>'
            '<div class="actions">%s</div></div><div class="cols rise" style="margin-top:60px">%s</div></div></section>') % (
        t(TIME["h"]), t(TIME["p"]), btn_lead(t(UI["consult"])), cols)


def cta(topic=None):
    return '<section class="sec alt cta-band"><div class="wrap"><h2>%s</h2>%s</div></section>' % (t(UI["discuss"]), btn_lead(t(UI["consult"]), topic=topic))


def phead(giant, h1, lead, art="office", actions=""):
    if art == "laptop":
        pic = ('<div class="phead-art lap" data-fit="428" aria-hidden="true"><div class="fit-in">'
               '<img src="/assets/img/laptop.webp" width="428" height="426" alt="">'
               '<div class="lscreen" style="transform:%s">%s</div></div></div>') % (SCREEN_MATRIX, app_screen(0, APPS[0]))
    else:
        screen = t(SCREEN_LIST)
        lst = '<ul class="screen-list">%s</ul>' % "".join("<li>%s</li>" % x for x in screen) if screen else ""
        pic = ('<div class="phead-art off" data-fit="850" aria-hidden="true"><div class="fit-in">'
               '<img src="/assets/img/office.webp" width="850" height="460" alt="">%s</div></div>') % lst
    return ('<section class="phead"><div class="giant" aria-hidden="true">%s</div><div class="wrap phead-grid"><div><h1>%s</h1><p class="lead">%s</p>'
            '<div class="actions">%s</div></div>%s</div></section>') % (giant, h1, lead, actions, pic)


def cols(items):
    return '<section class="sec"><div class="wrap"><div class="cols">%s</div></div></section>' % "".join(
        '<div class="col rise"><span class="n">0%d</span><h3>%s</h3><p>%s</p></div>' % (i + 1, t(a), t(b)) for i, (a, b) in enumerate(items))


from pages import PAGES, render  # noqa  (описания страниц)


def write(path, text):
    full = os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    global LI
    me = sys.modules[__name__]
    urls = []
    for LI, lg in enumerate(LANGS):
        for page, meta in PAGES.items():
            body = render(me, page)
            path = url(page)
            write(path + "index.html" if path.endswith("/") else path,
                  document(page, t(meta["title"]), t(meta["desc"]), body))
            urls.append(DOMAIN + path)
    # прежние отраслевые страницы (испанский) сохраняют свои адреса
    LI = 0
    from pages import industry
    for name in ("restaurantes", "comercio"):
        title, desc, body = industry(me, name)
        write(name + ".html", document(name, title, desc, body, alternates=False, path="/%s.html" % name))
        urls.append("%s/%s.html" % (DOMAIN, name))
    # прежние адреса языковых главных
    for lg in ("ru", "en", "uk"):
        write(lg + ".html", '<!doctype html>\n<html lang="%s"><head><meta charset="utf-8"><title>RITMO</title>'
              '<link rel="canonical" href="%s/%s/"><meta http-equiv="refresh" content="0; url=/%s/">'
              '<script>location.replace("/%s/"+location.hash)</script></head><body><a href="/%s/">RITMO</a></body></html>\n' % (lg, DOMAIN, lg, lg, lg, lg))
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' %
          "\n".join("  <url><loc>%s</loc></url>" % u for u in urls))
    write("robots.txt", "User-agent: *\nAllow: /\nDisallow: /_archive/\nSitemap: %s/sitemap.xml\n" % DOMAIN)
    print("pages:", len(urls))


if __name__ == "__main__":
    main()
