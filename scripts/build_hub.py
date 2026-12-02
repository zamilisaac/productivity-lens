#!/usr/bin/env python3
"""Build the Weekly News and Monthly Data Watch pages from content/hub/.

    python scripts/build_hub.py

Reads  content/hub/news/*.json        -> site/news/index.html, site/news/<id>/index.html
       content/hub/data-watch/*.json  -> site/data-watch/index.html, site/data-watch/<id>/index.html
Pages are plain static HTML (real URLs, so each edition can be shared and, after launch, indexed).
English first; a BM toggle shares the main site's `pl-lang` setting. Standard library only.
"""
import html
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "hub"
SITE = ROOT / "site"
BASE_URL = "https://productivitylens.pages.dev"

# Placeholder hub name until the final name is chosen. Change it here and re-run.
BRAND = "Productivity Pulse"
TOOL = "Productivity Lens"

UI = {
    "en": {
        "news": "Weekly News", "watch": "Data Watch", "lens": TOOL, "lens_sub": "Malaysian company stories",
        "news_h": "Weekly productivity news",
        "news_sub": "Five stories a week on how firms and economies get more from people, machines and money. Short, sourced, in plain words.",
        "watch_h": "Monthly Data Watch",
        "watch_sub": "Official productivity statistics from the OECD, ILO, APO, national statistics offices and others, collected once a month.",
        "why": "What it means for firms", "read": "Read the source", "see": "See also",
        "latest": "Latest edition", "past": "All editions", "coming": "Coming up", "also": "Also worth reading",
        "src": "Source", "rel": "Released", "back_news": "All weekly editions", "back_watch": "All Data Watch editions",
        "preview": "Preview. This section is new and not yet public.",
        "foot": "Summaries are our own words. Figures are as published by the source; follow the link for the original.",
        "sub": "Get it by email", "home": "Home", "open": "Read this edition",
    },
    "bm": {
        "news": "Berita Mingguan", "watch": "Pantau Data", "lens": TOOL, "lens_sub": "Kisah syarikat Malaysia",
        "news_h": "Berita produktiviti mingguan",
        "news_sub": "Lima berita seminggu tentang cara firma dan ekonomi mendapat lebih banyak daripada tenaga kerja, mesin dan modal. Ringkas, bersumber, dalam bahasa mudah.",
        "watch_h": "Pantau Data Bulanan",
        "watch_sub": "Statistik produktiviti rasmi daripada OECD, ILO, APO, jabatan perangkaan negara dan lain-lain, dikumpul sebulan sekali.",
        "why": "Apa maksudnya untuk firma", "read": "Baca sumber", "see": "Lihat juga",
        "latest": "Edisi terkini", "past": "Semua edisi", "coming": "Akan datang", "also": "Juga patut dibaca",
        "src": "Sumber", "rel": "Diterbitkan", "back_news": "Semua edisi mingguan", "back_watch": "Semua edisi Pantau Data",
        "preview": "Pratonton. Bahagian ini baru dan belum dibuka kepada umum.",
        "foot": "Ringkasan dalam ayat kami sendiri. Angka seperti diterbitkan oleh sumber; ikut pautan untuk yang asal.",
        "sub": "Terima melalui emel", "home": "Utama", "open": "Baca edisi ini",
    },
}
MONTHS = {
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
    "bm": ["Januari", "Februari", "Mac", "April", "Mei", "Jun", "Julai", "Ogos", "September", "Oktober", "November", "Disember"],
}

e = html.escape


def fdate(iso, lang):
    d = date.fromisoformat(iso)
    return f"{d.day} {MONTHS[lang][d.month - 1]} {d.year}"


def bi(obj, tag="span", cls=""):
    """Both languages; CSS shows the active one."""
    c = f' class="{cls}"' if cls else ""
    if isinstance(obj, str):
        return f"<{tag}{c}>{e(obj)}</{tag}>"
    return "".join(f'<{tag}{c} data-l="{l}"{" lang=\"ms\"" if l == "bm" else ""}>{e(obj[l])}</{tag}>' for l in ("en", "bm"))


def ui(key, tag="span", cls=""):
    return bi({l: UI[l][key] for l in ("en", "bm")}, tag, cls)


def bidate(iso, tag="span"):
    return bi({l: fdate(iso, l) for l in ("en", "bm")}, tag)


MARK = ('<svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="#0B0B0F"/>'
        '<path d="M8 34h12l5-12 8 22 6-16 4 6h13" fill="none" stroke="#D4F542" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def page(title, desc, path, body, active):
    nav = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if key == active else ""}>{ui(key)}</a>'
        for key, href in (("news", "/news/"), ("watch", "/data-watch/"), ("lens", "/"))
    )
    url = f"{BASE_URL}{path}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)} · {e(BRAND)}</title>
<meta name="description" content="{e(desc)}">
<!-- Draft: keep out of search results until launch (same rule as site/index.html). -->
<meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#0B0B0F">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{e(BRAND)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE_URL}/assets/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/hub.css">
<script>try{{var s=localStorage.getItem("pl-lang");if(s==="bm"){{document.documentElement.dataset.lang="bm";document.documentElement.lang="ms";}}}}catch(e){{}}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
  <a class="brand" href="/news/">{MARK}<span>{e(BRAND)}</span></a>
  <nav aria-label="Main">{nav}</nav>
  <div class="lang" role="group" aria-label="Language"><button type="button" data-set="en">EN</button><button type="button" data-set="bm">BM</button></div>
</div></header>
<main id="main" class="wrap">
<p class="draft">{ui("preview")}</p>
{body}
</main>
<footer class="foot"><div class="wrap">
  <p><b>{e(BRAND)}</b> · {ui("foot")}</p>
  <p><a href="/news/">{ui("news")}</a> · <a href="/data-watch/">{ui("watch")}</a> · <a href="/">{e(TOOL)}</a> · <a href="/#subscribe">{ui("sub")}</a></p>
</div></footer>
<script>
(function(){{var r=document.documentElement;function set(l){{r.dataset.lang=l;r.lang=l==="bm"?"ms":"en";
document.querySelectorAll("[data-set]").forEach(function(b){{b.setAttribute("aria-pressed",b.dataset.set===l);}});
try{{localStorage.setItem("pl-lang",l);}}catch(e){{}}}}
document.querySelectorAll("[data-set]").forEach(function(b){{b.addEventListener("click",function(){{set(b.dataset.set);}});}});
set(r.dataset.lang==="bm"?"bm":"en");}})();
</script>
</body>
</html>
"""


def load(kind):
    eds = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((CONTENT / kind).glob("*.json"))]
    return sorted(eds, key=lambda d: d["id"], reverse=True)


def news_item(it, n):
    lens = ""
    if it.get("lens"):
        lens = f'<p class="lensl">{ui("see")}: <a href="{e(it["lens"]["href"])}">{bi(it["lens"]["label"])}</a></p>'
    return f"""<article class="item">
  <p class="tag"><span class="n">{n:02d}</span>{bi(it["tag"])}</p>
  {bi(it["title"], "h2")}
  {bi(it["summary"], "p", "sum")}
  <div class="why"><p class="whyh">{ui("why")}</p>{bi(it["why"], "p")}</div>
  <p class="src">{ui("src")}: <a href="{e(it["url"])}" rel="noopener" target="_blank">{e(it["source"])}</a>, {bidate(it["source_date"])}</p>
  {lens}
</article>"""


def edition_head(ed, kind_key):
    return f"""<header class="ed">
  <p class="ey">{ui(kind_key)} · {bi(ed["label"])}</p>
  {bi(ed["title"], "h1")}
  {bi(ed["intro"], "p", "lede")}
  <p class="meta">{bidate(ed["date"])}</p>
</header>"""


def news_page(ed):
    items = "\n".join(news_item(it, i + 1) for i, it in enumerate(ed["items"]))
    body = f"""{edition_head(ed, "news")}
<div class="items">{items}</div>
<p class="back"><a href="/news/">← {ui("back_news")}</a></p>"""
    return page(ed["title"]["en"], ed["intro"]["en"], f"/news/{ed['id']}/", body, "news")


def release(r):
    figs = "".join(f'<div class="fig"><dt>{bi(f["label"])}</dt><dd>{e(f["value"])}</dd></div>' for f in r["figures"])
    link = bi(r["url_label"]) if r.get("url_label") else ui("read")
    return f"""<article class="rel">
  <p class="tag">{e(r["publisher"])}</p>
  {bi(r["name"], "h2")}
  <p class="meta">{ui("rel")}: {bidate(r["released"])}</p>
  <dl class="figs">{figs}</dl>
  {bi(r["note"], "p", "note")}
  <p class="src"><a href="{e(r["url"])}" rel="noopener" target="_blank">{link} ↗</a></p>
</article>"""


def watch_page(ed):
    rels = "\n".join(release(r) for r in ed["releases"])
    coming = "".join(f'<li><b>{bidate(c["date"])}</b> {bi(c["what"])}</li>' for c in ed.get("coming", []))
    also = "".join(
        f'<li><a href="{e(a["url"])}" rel="noopener" target="_blank">{bi(a["name"])}</a> ({e(a["publisher"])}). {bi(a["note"])}</li>'
        for a in ed.get("also", []))
    extra = ""
    if coming:
        extra += f'<section class="box"><h2>{ui("coming")}</h2><ul>{coming}</ul></section>'
    if also:
        extra += f'<section class="box"><h2>{ui("also")}</h2><ul>{also}</ul></section>'
    body = f"""{edition_head(ed, "watch")}
<div class="rels">{rels}</div>
{extra}
<p class="back"><a href="/data-watch/">← {ui("back_watch")}</a></p>"""
    return page(f'Data Watch: {ed["label"]["en"]}', ed["intro"]["en"], f"/data-watch/{ed['id']}/", body, "watch")


def index_page(eds, kind):
    k = "news" if kind == "news" else "watch"
    path = "/news/" if kind == "news" else "/data-watch/"
    latest = eds[0]
    if kind == "news":
        teaser = "".join(f'<li>{bi(it["title"])}</li>' for it in latest["items"])
    else:
        teaser = "".join(f'<li>{bi(r["name"])} <span class="muted">({e(r["publisher"])})</span></li>' for r in latest["releases"])
    rows = "".join(
        f'<li><a href="{path}{ed["id"]}/"><span class="d">{bi(ed["label"])}</span>{bi(ed["title"])}</a></li>' for ed in eds)
    body = f"""<header class="ed">
  {ui(k + "_h", "h1")}
  {ui(k + "_sub", "p", "lede")}
</header>
<section class="latest">
  <p class="ey">{ui("latest")} · {bi(latest["label"])}</p>
  <h2><a href="{path}{latest["id"]}/">{bi(latest["title"])}</a></h2>
  <ul class="teaser">{teaser}</ul>
  <p><a class="pill" href="{path}{latest["id"]}/">{ui("open")} →</a></p>
</section>
<section><h2 class="sec">{ui("past")}</h2><ul class="eds">{rows}</ul></section>
<section class="lensbox"><p class="ey">{e(TOOL)}</p><p>{ui("lens_sub")}: <a href="/#stories">{e(TOOL)} →</a></p></section>"""
    return page(UI["en"][k + "_h"], UI["en"][k + "_sub"], path, body, k)


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print("wrote", path.relative_to(ROOT))


def main():
    news, watch = load("news"), load("data-watch")
    for ed in news:
        write(SITE / "news" / ed["id"] / "index.html", news_page(ed))
    for ed in watch:
        write(SITE / "data-watch" / ed["id"] / "index.html", watch_page(ed))
    if news:
        write(SITE / "news" / "index.html", index_page(news, "news"))
    if watch:
        write(SITE / "data-watch" / "index.html", index_page(watch, "data-watch"))


if __name__ == "__main__":
    main()
