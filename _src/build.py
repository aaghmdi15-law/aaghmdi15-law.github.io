"""Builds the site: python3 _src/build.py

Articles live in _src/articles/YYYY-MM-DD-slug.html (header fields, then ---, then the body).
Pages starting with an underscore are not served by GitHub Pages.
"""
import html
import json
import re
import shutil
from datetime import date
from pathlib import Path

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent
URL = "https://aaghmdi15-law.github.io/"
PHONE = "0580595848"
EMAIL = "a.aghmdi15@gmail.com"
WA = ("https://wa.me/966580595848?text=%D8%A7%D9%84%D8%B3%D9%84%D8%A7%D9%85%20%D8%B9%D9%84%D9%8A%D9%83%D9%85"
      "%D8%8C%20%D8%A3%D8%B1%D8%BA%D8%A8%20%D9%81%D9%8A%20%D8%A7%D8%B3%D8%AA%D8%B4%D8%A7%D8%B1%D8%A9%20"
      "%D9%82%D8%A7%D9%86%D9%88%D9%86%D9%8A%D8%A9")
MONTHS = "يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر".split()
LOGO = (SRC / "logo-path.txt").read_text().strip()
esc = html.escape

WA_ICON = re.search(r'<symbol id="wai".*?</symbol>', (SRC / "whatsapp.svg").read_text(), re.S).group(0)
SPRITE = f'<svg width="0" height="0" style="position:absolute" aria-hidden="true">{WA_ICON}<symbol id="logo" viewBox="0 0 299 290"><path d="{LOGO}"/></symbol></svg>'


def use(name):
    return f'<svg aria-hidden="true" fill="currentColor"><use href="#{name}"/></svg>'


def wa(text, cls="btn"):
    return f'<a class="{cls}" href="{WA}" target="_blank" rel="noopener">{use("wai")}{text}</a>'


def load():
    items = []
    for f in sorted((SRC / "articles").glob("*.html")):
        head, body = f.read_text(encoding="utf-8").split("\n---\n", 1)
        a = dict(line.split(": ", 1) for line in head.splitlines())
        missing = {"title", "category", "date", "source", "summary"} - a.keys()
        if missing:
            raise SystemExit(f"{f.name}: missing {missing}")
        a.update(body=body.strip(), slug=f.stem[11:])
        d = date.fromisoformat(a["date"])
        a["nice"] = f"{d.day} {MONTHS[d.month - 1]} {d.year}"
        items.append(a)
    return sorted(items, key=lambda a: (a["date"], a.get("order", "")), reverse=True)


def meta(a):
    return f'<span class="meta"><span>{esc(a["category"])}</span><time datetime="{a["date"]}">{a["nice"]}</time></span>'


def row(a, base):
    return (f'<a class="row" href="{base}articles/{a["slug"]}.html">{meta(a)}'
            f'<h3>{esc(a["title"])}</h3><p>{esc(a["summary"])}</p></a>')


def page(path, title, desc, main, base="", ld=None, kind="website"):
    nav = [("مجالات الممارسة", "index.html#areas"), ("الخدمات", "index.html#services"),
           ("معلومات قانونية", "articles/"), ("من أنا", "index.html#about"), ("تواصل", "index.html#contact")]
    links = "".join(
        f'<a href="{base}{h}"{" aria-current=true" if h == "articles/" and path.startswith("articles/") else ""}>{t}</a>'
        for t, h in nav)
    canonical = URL + path.replace("index.html", "")
    data = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    out = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{kind}">
<meta property="og:locale" content="ar_SA">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{URL}og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#3a0d15">
<link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Tajawal:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{base}style.css">
{data}
</head>
<body>
{SPRITE}
<header class="top"><div class="in">
<a class="brand" href="{base}index.html">{use("logo")}<span><b>عبدالرحمن الغامدي</b><small>للمحاماة والاستشارات القانونية</small></span></a>
<button class="menu" id="menu" aria-label="القائمة" aria-expanded="false" aria-controls="nav"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
<nav id="nav">{links}</nav>
{wa("احجز استشارة")}
</div></header>
<main>
{main}
</main>
<footer class="foot"><div class="in"><span>© <span id="yr">2026</span> مكتب المحامي عبدالرحمن الغامدي. جميع الحقوق محفوظة.</span><span>المدينة المنورة، المملكة العربية السعودية</span></div></footer>
<a class="fab" href="{WA}" target="_blank" rel="noopener" aria-label="تواصل عبر واتساب">{use("wai")}</a>
<script src="{base}site.js"></script>
<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "1c48fb23be7f446f92b404542a8fa6d3"}}'></script>
</body>
</html>
'''
    dest = ROOT / path
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(out, encoding="utf-8")


def main():
    arts = load()
    shutil.rmtree(ROOT / "articles", ignore_errors=True)

    first, rest = arts[0], arts[1:5]
    home = (SRC / "home.html").read_text(encoding="utf-8")
    fill = {
        "PLAQUE": (SRC / "plaque.svg").read_text(encoding="utf-8").replace("LOGO_PATH", LOGO),
        "WA_BTN": wa("تواصل عبر واتساب"),
        "WA_CTA": wa("ابدأ المحادثة على واتساب", "btn brass"),
        "WA_URL": WA, "PHONE": PHONE, "EMAIL": EMAIL,
        "FIRST": (f'<a class="first" href="articles/{first["slug"]}.html">{use("logo")}{meta(first)}'
                  f'<h3>{esc(first["title"])}</h3><p>{esc(first["summary"])}</p></a>'),
        "ROWS": "\n".join(row(a, "") for a in rest),
    }
    home = re.sub(r"\{\{(\w+)\}\}", lambda m: fill[m.group(1)], home)
    page("index.html", "المحامي عبدالرحمن الغامدي | محاماة واستشارات قانونية في المدينة المنورة",
         "محامٍ ومستشار قانوني وموثّق معتمد في المدينة المنورة. قضايا إدارية وتجارية وجزائية وعقار وتنفيذ، واستشارات وصياغة عقود.",
         home, ld={"@context": "https://schema.org", "@type": "LegalService",
                   "name": "مكتب عبدالرحمن الغامدي للمحاماة والاستشارات القانونية", "url": URL,
                   "image": URL + "og.png", "telephone": "+966580595848", "email": EMAIL,
                   "address": {"@type": "PostalAddress", "addressLocality": "المدينة المنورة", "addressCountry": "SA"}})

    page("articles/index.html", "معلومات قانونية | المحامي عبدالرحمن الغامدي",
         "مقالات قصيرة تشرح مسائل يكثر السؤال عنها في الأنظمة السعودية.",
         f'''<div class="arthead"><div class="in"><h1>معلومات قانونية</h1><p class="lead">مقالات قصيرة تشرح مسائل يكثر السؤال عنها في الأنظمة السعودية.</p></div></div>
<div class="artwrap"><div class="in list">
<label class="find">ابحث في المقالات<input id="q" type="search" placeholder="مثال: إجازة، عقد، استئناف"></label>
<div id="list">{"".join(row(a, "../") for a in arts)}</div>
<p id="none" hidden>ما فيه مقالة بهذه الكلمة. جرّب كلمة ثانية.</p>
</div></div>''', base="../")

    for i, a in enumerate(arts):
        others = [x for x in arts if x is not a]
        others = sorted(others, key=lambda x: x["category"] != a["category"])[:3]
        source = f'<p><b>المرجع:</b> {esc(a["source"])}.</p>' if a["source"] else ""
        page(f'articles/{a["slug"]}.html', f'{a["title"]} | المحامي عبدالرحمن الغامدي', a["summary"],
             f'''<article>
<div class="arthead"><div class="in"><p class="crumb"><a href="./">معلومات قانونية</a></p>{meta(a)}<h1>{esc(a["title"])}</h1><p class="lead">{esc(a["summary"])}</p></div></div>
<div class="artwrap"><div class="art">
{a["body"]}
<div class="src">{source}<p>هذه معلومات عامة للتوعية، ولا تغني عن الاستشارة القانونية في حالتك الخاصة.</p></div>
<div class="acts">{wa("اسأل عن حالتك في واتساب")}</div>
</div></div>
</article>
<section class="band ivory"><div class="in list"><div class="hd"><h2>مقالات أخرى</h2><a class="more" href="./">كل المقالات</a></div>{"".join(row(x, "../") for x in others)}</div></section>''',
             base="../", kind="article",
             ld={"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "inLanguage": "ar",
                 "datePublished": a["date"], "description": a["summary"], "image": URL + "og.png",
                 "author": {"@type": "Person", "name": "عبدالرحمن الغامدي", "url": URL}})

    urls = [URL, URL + "articles/"] + [f'{URL}articles/{a["slug"]}.html' for a in arts]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (ROOT / "favicon.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 340"><rect width="340" height="340" rx="60" fill="#3a0d15"/>'
        f'<path transform="translate(20 28)" fill="#d9b765" d="{LOGO}"/></svg>\n')
    print(f"{len(arts)} articles built")


main()
