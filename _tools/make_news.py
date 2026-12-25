"""Build the news section (RU /novosti/, EN /en/news/) from the News chat's folder.
Run:  python _tools/make_news.py [folder]            build pages only
      python _tools/make_news.py [folder] --publish  build + sitemap + commit + push (only new/changed news)
Folder: Моддинг\\Сайт\\Новости\\входящие  (format: see _ОБРАЗЕЦ.md in that folder)

One news item = one file  ГГГГ-ММ-ДД-slug.md  + picture  ГГГГ-ММ-ДД-slug.jpg  (1600x900) next to it.
Optional English picture  ГГГГ-ММ-ДД-slug.en.jpg  (no Russian text) for /en/news/ and the EN launcher feed.
The file name (without .md) is the page address:  /novosti/<name>/  and  /en/news/<name>/.
Files starting with "_" and files with [ЧЕРНОВИК] in the first line are skipped.
Every run rebuilds every news page from the folder, so a corrected .md simply replaces its page.
"""
import datetime
import html
import json
import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_modlists import CSS, ROOT, SITE, TG_CSS, clean, inline, nodash, tg_block, write  # noqa: E402

SRC = os.path.expanduser(r"~\OneDrive\Рабочий стол\CLAUDE\Моддинг\Сайт\Новости\входящие")
# Release news wait in their own folders, so the live site's builds don't pick them up early.
# Every existing release folder is merged with «входящие» into a temp copy (the usual news stay in «входящие»).
RELEASES = [os.path.join(os.path.expanduser(r"~\OneDrive\Рабочий стол\CLAUDE\Моддинг\Сайт\Новости"), n)
            for n in ("выпуск 22.12 — ждёт сигнала (Сайт)", "выпуск 0.2.1 — ждёт сигнала (Сайт)")]
if any(os.path.isdir(r) for r in RELEASES):
    import shutil, tempfile
    _merged = os.path.join(tempfile.gettempdir(), "funky-news-release")
    shutil.rmtree(_merged, ignore_errors=True)
    shutil.copytree(SRC, _merged)
    for _r in RELEASES:
        if os.path.isdir(_r):
            for _f in os.listdir(_r):
                shutil.copy2(os.path.join(_r, _f), _merged)
    SRC = _merged
NAME = re.compile(r"^(\d{4}-\d{2}-\d{2})-[a-z0-9-]+$")
MONTHS = ["января", "февраля", "марта", "апреля", "мая", "июня", "июля", "августа", "сентября", "октября",
          "ноября", "декабря"]

UI = {
    "ru": {"home": "/", "dir": "/novosti/", "list": "Новости", "sub": "Новости игр и модов — Funky Launcher",
           "list_desc": "Короткие новости игр и модов: Cyberpunk 2077, Starfield, Fallout 4 и другие. Каждый день.",
           "src": "Источник", "more": "Все новости", "btn": "Скачать Funky Launcher", "btn_href": "/download/",
           "free": "Лаунчер и все сборки бесплатны.", "title": "Заголовок", "short": "Коротко",
           "fine": "Моды принадлежат их авторам. Независимый неофициальный проект."},
    "en": {"home": "/en/", "dir": "/en/news/", "list": "News", "sub": "Game and mod news — Funky Launcher",
           "list_desc": "Short game and mod news: Cyberpunk 2077, Starfield, Fallout 4 and more. Every day.",
           "src": "Source", "more": "All news", "btn": "Download Funky Launcher", "btn_href": "/en/download/",
           "free": "The launcher and all modlists are free.", "title": "Title", "short": "Short",
           "fine": "Mods belong to their authors. An independent, unofficial project."},
}


def fail(name, msg):
    print(f"ОШИБКА {name}: {msg}")
    return None


def parse(folder, name):
    md = open(os.path.join(folder, name + ".md"), encoding="utf-8-sig").read()
    if "ЧЕРНОВИК" in md.split("\n", 1)[0]:
        return None
    head = re.split(r"^## (?:RU|EN)\s*$", md, maxsplit=1, flags=re.M)[0]

    def field(key, text=head):
        m = re.search(rf"^{key}:\s*(.*)$", text, re.M)
        return clean(m.group(1)) if m else ""

    n = {"name": name, "game": field("Игра"), "src": field("Источник"), "time": field("Время") or "12:00"}
    if not re.fullmatch(r"\d{1,2}:\d{2}", n["time"]):
        return fail(name, "строка «Время» должна быть вида 14:30")
    n["date"] = NAME.match(name).group(1)
    n["release"] = field("Тип").lower() == "выпуск лаунчера"   # only the newest launcher release stays in the feed
    n["until"] = field("Актуально до") or None   # optional: after this date the news leaves the launcher feed
    if n["until"] and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", n["until"]):
        return fail(name, "строка «Актуально до» должна быть вида 2026-12-31")
    for lang, tag in (("ru", "RU"), ("en", "EN")):
        sec = re.search(rf"^## {tag}\s*$(.*?)(?=^## (?:RU|EN)\s*$|\Z)", md, re.M | re.S)
        if not sec:
            continue
        body, k = sec.group(1), UI[lang]
        t, s = field(k["title"], body), field(k["short"], body)
        if not t or not s:
            return fail(name, f"в разделе {tag} нет строки «{k['title']}:» или «{k['short']}:»")
        text = re.sub(rf"^(?:{k['title']}|{k['short']}):.*$", "", body, flags=re.M)
        n[lang] = {"title": t, "short": s, "text": text}
    if "ru" not in n:
        return fail(name, "нет раздела ## RU")
    return n


def render(text):
    out, ul = [], False
    for raw in text.splitlines():
        line = clean(raw)
        if not line or line.startswith("<!--"):
            continue
        if line.startswith("- "):
            if not ul:
                out.append("  <ul>")
                ul = True
            out.append(f"    <li>{inline(line[2:])}</li>")
            continue
        if ul:
            out.append("  </ul>")
            ul = False
        if re.fullmatch(r"\*\*[^*]+\*\*", line):
            out.append(f"  <h2>{html.escape(line[2:-2])}</h2>")
        else:
            out.append(f"  <p>{inline(line)}</p>")
    if ul:
        out.append("  </ul>")
    return "\n".join(out)


def human_date(lang, d):
    y, m, day = (int(x) for x in d.split("-"))
    if lang == "ru":
        return f"{day} {MONTHS[m - 1]} {y}"
    return datetime.date(y, m, day).strftime("%B ") + f"{day}, {y}"


def head(lang, title, desc, url, img, kind, alt, extra=""):
    e = html.escape
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | Funky Launcher</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{alt}<meta property="og:type" content="{kind}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:locale" content="{'ru_RU' if lang == 'ru' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
{extra}<style>
{CSS}
{TG_CSS}
h1 {{ font-size: clamp(1.6rem, 1.1rem + 2.2vw, 2.4rem); line-height: 1.1; }}
.meta {{ color: var(--muted); font-size: .9rem; margin: .2rem 0 .4rem; }}
.meta b {{ color: var(--cyan); font-weight: 600; }}
.feed {{ list-style: none; margin: 1.5rem 0 0; display: grid; gap: 1.2rem; }}
.feed li {{ max-width: none; margin: 0; display: grid; grid-template-columns: 220px 1fr; gap: 1rem; align-items: start;
  background: var(--card); border: 1px solid var(--line); border-radius: 14px; padding: .8rem; }}
.feed img {{ width: 100%; height: auto; aspect-ratio: 16/9; object-fit: cover; border-radius: 10px; display: block; }}
.feed h2 {{ font-size: 1.08rem; margin: 0 0 .3rem; line-height: 1.3; }}
.feed h2 a {{ color: var(--text); text-decoration: none; }}
.feed h2 a:hover {{ color: var(--cyan); }}
.feed p {{ margin: .2rem 0; font-size: .95rem; }}
@media (max-width: 560px) {{ .feed li {{ grid-template-columns: 1fr; }} }}
</style>
</head>
<body>
<main>
"""


def foot(lang):
    u = UI[lang]
    return f"""  <div class="cta"><a class="btn" href="{u['btn_href']}">{html.escape(u['btn'])}</a>
  <p class="free">{html.escape(u['free'])}</p></div>
  <p class="small">{html.escape(u['fine'])}</p>
</main>
<script src="/assets/support-chat.js" defer></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "0bbf324ca83440c693bdeb9b1338dcdc"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""


def header(lang, other_href=None):
    u = UI[lang]
    sw = ""
    if other_href:
        sw = (f'<span style="margin-left:auto"><a href="{other_href}" lang="{"en" if lang == "ru" else "ru"}">'
              f'{"EN" if lang == "ru" else "RU"}</a></span>')
    return (f'  <header><a href="{u["home"]}"><img src="/assets/brand/mark-68.png" alt="Funky Launcher" width="34" height="34"></a>'
            f'<a href="{u["dir"]}">← {html.escape(u["list"])}</a>\n  {sw}</header>\n')


def pic(lang, n):
    """/assets/news/<name>.jpg, or <name>.en.jpg on English pages when the news has its own English picture."""
    return f"/assets/news/{n['name']}{'.en' if lang == 'en' and n.get('en_pic') else ''}.jpg"


def item_page(lang, n):
    u, e, a = UI[lang], html.escape, n[lang]
    url = f"{SITE}{u['dir']}{n['name']}/"
    img = SITE + pic(lang, n)
    pair = "en" in n
    alt = ""
    if pair:
        ru, en = f"{SITE}/novosti/{n['name']}/", f"{SITE}/en/news/{n['name']}/"
        alt = (f'<link rel="alternate" hreflang="ru" href="{ru}">\n<link rel="alternate" hreflang="en" href="{en}">\n'
               f'<link rel="alternate" hreflang="x-default" href="{en}">\n')
    iso = f"{n['date']}T{n['time'].zfill(5)}:00+03:00"
    ld = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": a["title"], "description": a["short"],
          "inLanguage": lang, "url": url, "mainEntityOfPage": url, "image": [img], "datePublished": iso,
          "author": {"@type": "Organization", "name": "FunkyPlay", "url": SITE + "/"},
          "publisher": {"@type": "Organization", "name": "FunkyPlay", "url": SITE + "/",
                        "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/brand/mark-512.png"}}}
    extra = (f'<meta property="article:published_time" content="{iso}">\n'
             f'<script type="application/ld+json">\n{json.dumps(ld, ensure_ascii=False)}\n</script>\n')
    other = (f"/en/news/{n['name']}/" if lang == "ru" else f"/novosti/{n['name']}/") if pair else None
    game = f" · <b>{e(n['game'])}</b>" if n["game"] else ""
    src = ""
    if n["src"]:
        s = n["src"]
        link = f'<a href="{e(s)}" rel="noopener nofollow">{e(s)}</a>' if s.startswith("http") else e(s)
        src = f'  <p class="meta">{u["src"]}: {link}</p>\n'
    return (head(lang, a["title"], a["short"], url, img, "article", alt, extra) + header(lang, other) +
            f'  <p class="meta"><time datetime="{iso}">{human_date(lang, n["date"])}</time>{game}</p>\n'
            f'  <h1><span>{e(a["title"])}</span></h1>\n'
            f'  <img class="pic" src="{pic(lang, n)}" alt="{e(a["title"])}" width="1600" height="900">\n'
            f'{render(a["text"])}\n{src}' + tg_block(lang) + "\n" +
            f'  <p class="others"><a href="{u["dir"]}">{e(u["more"])} →</a></p>\n' + foot(lang))


def list_page(lang, items):
    u, e = UI[lang], html.escape
    url = f"{SITE}{u['dir']}"
    alt = (f'<link rel="alternate" hreflang="ru" href="{SITE}/novosti/">\n'
           f'<link rel="alternate" hreflang="en" href="{SITE}/en/news/">\n'
           f'<link rel="alternate" hreflang="x-default" href="{SITE}/en/news/">\n')
    rows = []
    for n in items:
        a, href = n[lang], f"{u['dir']}{n['name']}/"
        game = f" · <b>{e(n['game'])}</b>" if n["game"] else ""
        rows.append(f'    <li><a href="{href}" tabindex="-1" aria-hidden="true"><img src="{pic(lang, n)}" '
                    f'alt="" width="1600" height="900" loading="lazy"></a>\n'
                    f'      <div><p class="meta">{human_date(lang, n["date"])}{game}</p>\n'
                    f'      <h2><a href="{href}">{e(a["title"])}</a></h2>\n      <p>{e(a["short"])}</p></div></li>')
    if not rows:
        rows.append(f'    <li><p>{"Первые новости появятся здесь сегодня." if lang == "ru" else "The first news will appear here today."}</p></li>')
    other = "/en/news/" if lang == "ru" else "/novosti/"
    return (head(lang, u["list"], u["list_desc"], url, f"{SITE}/assets/og-{'en' if lang == 'en' else 'ru'}.jpg", "website", alt) +
            header(lang, other).replace(f'<a href="{u["dir"]}">← {e(u["list"])}</a>',
                                        f'<a href="{u["home"]}">← funkylauncher.com</a>') +
            f'  <p class="sub">{e(u["sub"])}</p>\n  <h1><span>{e(u["list"])}</span></h1>\n' +
            tg_block(lang) + "\n" +
            f'  <ul class="feed">\n' + "\n".join(rows) + "\n  </ul>\n" + foot(lang))


def build(folder):
    items, bad = [], 0
    for f in sorted(os.listdir(folder)):
        name, ext = os.path.splitext(f)
        if ext.lower() != ".md" or name.startswith("_"):
            continue
        if not NAME.match(name):
            print(f"ОШИБКА {f}: имя должно быть ГГГГ-ММ-ДД-латиница-через-дефис.md")
            bad += 1
            continue
        jpg = os.path.join(folder, name + ".jpg")
        if not os.path.exists(jpg):
            print(f"ОШИБКА {name}: нет картинки {name}.jpg рядом")
            bad += 1
            continue
        n = parse(folder, name)
        if n is None:
            bad += 1 if "ЧЕРНОВИК" not in open(os.path.join(folder, f), encoding="utf-8-sig").readline() else 0
            continue
        try:
            from PIL import Image
            w, h = Image.open(jpg).size
            if (w, h) != (1600, 900):
                print(f"внимание {name}: картинка {w}×{h}, нужна 1600×900 (страница всё равно собрана)")
        except ImportError:
            pass
        dst = os.path.join(ROOT, "assets", "news", name + ".jpg")
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(jpg, dst)
        en_jpg = os.path.join(folder, name + ".en.jpg")
        n["en_pic"] = os.path.exists(en_jpg)
        if n["en_pic"]:
            shutil.copyfile(en_jpg, os.path.join(ROOT, "assets", "news", name + ".en.jpg"))
        items.append(n)
    items.sort(key=lambda n: (n["date"], n["time"].zfill(5)), reverse=True)
    # Launcher feed must be the same in RU and EN (Funky 17.12 via Main): a news item without EN stops the build
    lone = [n["name"] for n in items if "en" not in n]
    if lone:
        for name in lone:
            print(f"ОШИБКА {name}: нет раздела ## EN. Лента лаунчера должна быть одинаковой на русском и английском, "
                  f"допишите ## EN (Title:, Short:) или поставьте [ЧЕРНОВИК] в первую строку")
        print(f"сборка новостей остановлена: без пары на английском {len(lone)}")
        return bad + len(lone)
    for n in items:
        write(f"novosti/{n['name']}/index.html", item_page("ru", n))
        if "en" in n:
            write(f"en/news/{n['name']}/index.html", item_page("en", n))
    write("novosti/index.html", list_page("ru", items))
    write("en/news/index.html", list_page("en", [n for n in items if "en" in n]))
    update_home(items)
    write_feeds(folder, items)
    for n in items:
        print(f"ok  {SITE}/novosti/{n['name']}/" + (f"   {SITE}/en/news/{n['name']}/" if "en" in n else ""))
    print(f"новостей: {len(items)}, с ошибками: {bad}")
    return bad


FEED_SIZE = 10          # news in the launcher feed
FEED_FORMAT = 1         # raise only on a change that breaks older launchers; new fields keep the number
FEED_IMG = (1280, 720)  # launcher card is ~1700 px wide on 4K (Technician 17.12)


def feed_image(folder, name, suffix=""):
    """assets/news/feed/<name><suffix>.jpg, 1280x720, ~100-200 KB; rewritten only when the bytes change."""
    import io
    from PIL import Image
    im = Image.open(os.path.join(folder, name + suffix + ".jpg")).convert("RGB")
    w, h = im.size
    tw, th = FEED_IMG
    if w * th > h * tw:      # wider than 16:9: cut the sides
        nw = h * tw // th
        im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    elif w * th < h * tw:    # taller: cut top and bottom
        nh = w * th // tw
        im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    im = im.resize(FEED_IMG, Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=80, optimize=True, progressive=True)
    dst = os.path.join(ROOT, "assets", "news", "feed", name + suffix + ".jpg")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if not os.path.exists(dst) or open(dst, "rb").read() != buf.getvalue():
        with open(dst, "wb") as f:
            f.write(buf.getvalue())
    return f"{SITE}/assets/news/feed/{name}{suffix}.jpg"


def feed_text(s):
    """Plain text for the launcher feed: no long dash (site rule 06.12), same as nodash() on the pages,
    but without HTML entities; the hyphen is glued to the word before it."""
    return s.replace(" \u2014 ", "\u00a0- ").replace("\u2014", "-")


def write_feeds(folder, items):
    """feed/news-ru.json and feed/news-en.json for the launcher: the last 10 news, same ids in the same order.
    Built from the same sources as /novosti/ and /en/news/; never edit the files by hand."""
    today = datetime.date.today().isoformat()
    newest_release = next((n["name"] for n in items if n["release"]), None)
    top = [n for n in items
           if (not n["until"] or n["until"] >= today)                    # past news stay on the site only
           and (not n["release"] or n["name"] == newest_release)][:FEED_SIZE]  # older launcher releases too
    # a picture for every news, not only the 10: a news can come back into the feed, and nothing gets deleted
    imgs = {n["name"]: feed_image(folder, n["name"]) for n in items}
    imgs_en = {n["name"]: feed_image(folder, n["name"], ".en") for n in items if n.get("en_pic")}
    for lang in ("ru", "en"):
        feed = {
            "format": FEED_FORMAT,
            "lang": lang,
            "updated": top[0]["date"] if top else "",
            "items": [{
                "id": n["name"],
                "date": n["date"],
                "until": n["until"],   # null = no end date; the launcher hides the item after this day itself
                "game": n["game"],
                "title": feed_text(n[lang]["title"]),
                "summary": feed_text(n[lang]["short"]),
                "url": f"{SITE}{UI[lang]['dir']}{n['name']}/",
                "image": imgs_en.get(n["name"], imgs[n["name"]]) if lang == "en" else imgs[n["name"]],
            } for n in top],
        }
        text = json.dumps(feed, ensure_ascii=False, indent=1) + "\n"
        path = os.path.join(ROOT, "feed", f"news-{lang}.json")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if not os.path.exists(path) or open(path, encoding="utf-8").read() != text:
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
    print(f"лента лаунчера: feed/news-ru.json и feed/news-en.json, новостей {len(top)}")


HOME_UI = {"ru": {"h": "Новости", "all": "Все новости ›", "dir": "/novosti/"},
           "en": {"h": "News", "all": "All news ›", "dir": "/en/news/"}}


def load_items(folder):
    """The published news, newest first, without writing anything (for the home page builder)."""
    items = []
    for f in sorted(os.listdir(folder)):
        name, ext = os.path.splitext(f)
        if ext.lower() != ".md" or name.startswith("_") or not NAME.match(name):
            continue
        if not os.path.exists(os.path.join(folder, name + ".jpg")):
            continue
        n = parse(folder, name)
        if n is not None:
            items.append(n)
    items.sort(key=lambda n: (n["date"], n["time"].zfill(5)), reverse=True)
    return items


def home_block(items):
    """Three latest news for the home page (stage 1 look: glass cards, no picture), RU and EN in ru/en wrappers."""
    e = html.escape
    this_year = str(datetime.date.today().year)
    parts = []
    for lang in ("ru", "en"):
        u = HOME_UI[lang]
        cards = []
        for n in [n for n in items if lang in n][:3]:
            a, href = n[lang], f"{u['dir']}{n['name']}/"
            d = human_date(lang, n["date"])
            if d.endswith(this_year):
                d = d[: -len(this_year)].rstrip(", ")
            game = f" · {e(n['game'])}" if n["game"] else ""
            cards.append(f'      <a class="nw glass" href="{href}"><small>{d}{game}</small><b>{e(a["title"])}</b></a>')
        if not cards:
            return ""
        parts.append(f'    <div class="{lang}"><div class="news">\n' + "\n".join(cards) + "\n    </div></div>")
    ru, en = HOME_UI["ru"], HOME_UI["en"]
    return ('  <section class="wrap" id="news">\n'
            f'    <h2><span class="ru">{ru["h"]}</span><span class="en">{en["h"]}</span>'
            f'<a class="ru" href="{ru["dir"]}">{ru["all"]}</a><a class="en" href="{en["dir"]}">{en["all"]}</a></h2>\n'
            + "\n".join(parts) + "\n"
            '  </section>\n')


def update_home(items):
    """Put the three latest news between <!-- news:start/end --> on index.html and rebuild en/index.html."""
    path = os.path.join(ROOT, "index.html")
    if not os.path.exists(path):
        return
    page = open(path, encoding="utf-8").read()
    pat = re.compile(r"(<!-- news:start -->\n).*?(  <!-- news:end -->)", re.S)
    if not pat.search(page):
        print("внимание: на главной нет меток news:start/end — блок новостей не обновлён")
        return
    import ty  # stage 1 draft (Main 11.12)
    new = nodash(ty.apply_html_all(pat.sub(lambda m: m.group(1) + home_block(items) + m.group(2), page, count=1)))
    if new != page:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(new)
    try:
        sys.path.insert(0, r"C:\Dev\funkyadmin")
        from funkyadmin.en_page import make_en
    except ImportError:
        print("внимание: нет funkyadmin — английская главная не пересобрана")
        return
    en = nodash(ty.apply_html_all(make_en(new))).replace("/assets/og-ru.jpg", "/assets/og-en.jpg")
    en_path = os.path.join(ROOT, "en", "index.html")
    if not os.path.exists(en_path) or open(en_path, encoding="utf-8").read() != en:
        with open(en_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(en)


def publish():
    run = lambda *a: subprocess.run(a, cwd=ROOT, check=True)  # noqa: E731
    subprocess.run([sys.executable, os.path.join(ROOT, "_tools", "make_sitemap.py")], cwd=ROOT, check=True)
    run("git", "add", "-A", "--", *[p for p in ("novosti", "en/news", "assets/news", "feed", "sitemap.xml",
                                                                 "index.html", "en/index.html")
                                    if os.path.exists(os.path.join(ROOT, p))])
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT).returncode == 0:
        print("нового нет — ничего не выкладываю")
        return
    run("git", "commit", "-q", "-m", "news: update " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M"))
    run("git", "push", "-q")
    print("выложено, на сайте через ~2 минуты")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    errors = build(args[0] if args else SRC)
    if "--publish" in sys.argv:
        publish()
    sys.exit(1 if errors else 0)
