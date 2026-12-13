"""One header with the menu and one footer for every page (site plan stage 1, Ideas Advisor 11.12, Funky "Да, раздавай").
Texts: Копирайтер «Сайт — меню, подвал и блок Discord (11.12)», approved by the Ideas Advisor.
Self-contained CSS (classes sh-/sf-), so it looks the same on pages built by different generators.
Menu links until stage 2: "Help" -> the FAQ page, "Mods and authors" -> /mod-authors/.
"""
import html

GAMES = [("Neon Nights", "Cyberpunk 2077", "neon-nights"), ("Atomic Nights", "Fallout 4", "atomic-nights"),
         ("Nova Nights", "Starfield", "nova-nights"), ("GTA V", "GTA V", "gta-v")]

T = {
    "ru": {"p": "/", "lists": "Сборки", "install": ("Как установить", "/kak-postavit-sborku-modov/"),
           "mods": ("Моды и авторы", "/mod-authors/"), "help": ("Помощь", "/voprosy/"), "news": ("Новости", "/novosti/"),
           "about": ("О проекте", "/o-proekte/"), "dl": ("Скачать", "/download/"), "menu": "Меню",
           "support": "Поддержка", "legal": "Документы", "community": ("Telegram", "/tg/"), "yt": "/youtube/",
           "ads": "Сотрудничество", "nav": "Главное меню"},
    "en": {"p": "/en/", "lists": "Modlists", "install": ("How to install", "/en/how-to-install-a-modlist/"),
           "mods": ("Mods and authors", "/en/mod-authors/"), "help": ("Help", "/en/faq/"), "news": ("News", "/en/news/"),
           "about": ("About", "/en/about/"), "dl": ("Download", "/en/download/"), "menu": "Menu",
           "support": "Support", "legal": "Legal", "community": ("Telegram", "/telegram-en/"), "yt": "/youtube-en/",
           "ads": "Partnerships", "nav": "Main menu"},
}

# Inter (SIL OFL 1.1), self-hosted; licence: /assets/fonts/OFL.txt. Files come from Design (stage 1).
CSS = """@font-face { font-family: Inter; font-style: normal; font-weight: 100 900; font-display: swap; src: url("/assets/fonts/InterVariable.woff2") format("woff2"); }
.sh, .sf { --sh-bg: #0b0b12; --sh-line: #23232c; --sh-text: #f5f5f7; --sh-muted: #a1a1aa; --sh-pink: #ff3fd2; --sh-cyan: #7ae8ff;
  font: 15px/1.4 Inter, system-ui, -apple-system, "Helvetica Neue", Arial, sans-serif; color: var(--sh-text); }
.sh { position: sticky; top: 0; z-index: 50; background: rgba(8,8,13,.92); backdrop-filter: blur(10px); border-bottom: 1px solid var(--sh-line);
  margin: 0 0 1.4rem; }
.sh-in, .sf-in { max-width: 1180px; margin: 0 auto; padding: 0 20px; }
.sh-in { display: flex; align-items: center; gap: 6px; min-height: 60px; }
.sh a, .sf a { color: var(--sh-text); text-decoration: none; }
.sh-logo { display: inline-flex; align-items: center; gap: 8px; font-weight: 700; font-size: 16px; margin-right: 10px; white-space: nowrap; }
.sh-logo img { width: 30px; height: 30px; border-radius: 8px; }
.sh-nav { display: flex; align-items: center; gap: 2px; flex: 1; }
.sh-nav > a, .sh-dd > summary { padding: 8px 11px; border-radius: 10px; color: #d4d4dc; cursor: pointer; white-space: nowrap; list-style: none; }
.sh-nav > a:hover, .sh-dd > summary:hover, .sh-nav > a[aria-current] { background: rgba(255,255,255,.08); color: var(--sh-text); }
.sh-dd { position: relative; }
.sh-dd > summary::-webkit-details-marker { display: none; }
.sh-dd > summary::after { content: " ▾"; font-size: .8em; color: var(--sh-muted); }
.sh-dd ul { position: absolute; left: 0; top: calc(100% + 6px); min-width: 230px; list-style: none; margin: 0; padding: 6px;
  background: #14141b; border: 1px solid var(--sh-line); border-radius: 14px; box-shadow: 0 18px 40px rgba(0,0,0,.5); }
.sh-dd li a { display: block; padding: 8px 12px; border-radius: 9px; }
.sh-dd li a:hover { background: rgba(255,255,255,.08); }
.sh-dd li small { display: block; color: var(--sh-muted); font-size: 12px; }
.sh-lang { display: inline-flex; flex-shrink: 0; white-space: nowrap; background: rgba(255,255,255,.07); border-radius: 999px; padding: 3px; margin-left: auto; }
.sh-lang a, .sh-lang span { display: inline-block; margin: 0; letter-spacing: 0; padding: 4px 11px; border-radius: 999px; font-size: 13px; font-weight: 600; color: var(--sh-muted); }
.sh-lang span { background: rgba(255,255,255,.16); color: var(--sh-text); }
.sh-dl { margin-left: 8px; padding: 9px 18px; border-radius: 999px; background: var(--sh-pink); color: #12020e !important; font-weight: 700;
  white-space: nowrap; }
.sh-burger { display: none; }
.sh a:focus-visible, .sh summary:focus-visible, .sf a:focus-visible { outline: 2px solid var(--sh-cyan); outline-offset: 2px; }
@media (max-width: 1100px) {
  .sh-nav { display: none; }
  .sh-burger { display: block; margin-left: 6px; }
  .sh-burger > summary { list-style: none; cursor: pointer; padding: 8px 12px; border-radius: 10px; background: rgba(255,255,255,.08); }
  .sh-burger > summary::-webkit-details-marker { display: none; }
  .sh-burger[open] .sh-mob { display: block; }
  .sh-mob { display: none; position: absolute; left: 0; right: 0; top: 100%; background: #0d0d14; border-bottom: 1px solid var(--sh-line);
    padding: 8px 20px 16px; max-height: 80vh; overflow: auto; }
  .sh-mob a { display: block; padding: 10px 4px; border-bottom: 1px solid var(--sh-line); }
  .sh-mob .g { padding-left: 16px; color: #d4d4dc; }
  .sh-dl { padding: 8px 14px; }
  .sh-logo span { display: none; }
}
.sf { border-top: 1px solid var(--sh-line); margin-top: 3rem; padding: 28px 0 34px; background: rgba(8,8,13,.6); }
.sf-cols { display: flex; flex-wrap: wrap; gap: 10px 22px; }
.sf-cols a { color: #d4d4dc; }
.sf-cols a:hover { color: var(--sh-text); text-decoration: underline; }
.sf-sub { margin-top: 14px; display: flex; flex-wrap: wrap; gap: 8px 18px; color: var(--sh-muted); font-size: 13px; }
.sf-sub a { color: var(--sh-muted); }
"""


def _links(t, lang):
    return [t["install"], t["mods"], t["help"], t["news"], t["about"]]


def header(lang: str, other_href: str | None, current: str = "") -> str:
    """current: the path of this page, to mark the menu item."""
    e = html.escape
    t = T[lang]
    p = t["p"]
    games = "".join(f'<li><a href="{p}{slug}/">{e(n)}<small>{e(g)}</small></a></li>' for n, g, slug in GAMES)
    items = "".join(f'<a href="{h}"{" aria-current=\"page\"" if current == h else ""}>{e(n)}</a>' for n, h in _links(t, lang))
    mob = "".join(f'<a class="g" href="{p}{slug}/">{e(n)}</a>' for n, g, slug in GAMES)
    mob = f'<a href="{p}#lists">{e(t["lists"])}</a>{mob}' + "".join(f'<a href="{h}">{e(n)}</a>' for n, h in _links(t, lang))
    if other_href:
        o = e(other_href)
        lang_sw = ('<span>RU</span><a href="%s" lang="en">EN</a>' % o) if lang == "ru" else ('<a href="%s" lang="ru">RU</a><span>EN</span>' % o)
        lang_sw = f'<nav class="sh-lang" aria-label="Language">{lang_sw}</nav>'
    else:
        lang_sw = '<span style="margin-left:auto"></span>'
    return (f'<header class="sh"><div class="sh-in">'
            f'<a class="sh-logo" href="{p}"><img src="/assets/brand/mark-68.png" alt="" width="30" height="30"><span>Funky Launcher</span></a>'
            f'<nav class="sh-nav" aria-label="{e(t["nav"])}"><details class="sh-dd"><summary>{e(t["lists"])}</summary><ul>{games}</ul></details>{items}</nav>'
            f'{lang_sw}<a class="sh-dl" href="{t["dl"][1]}" data-h="download">{e(t["dl"][0])}</a>'
            f'<details class="sh-burger"><summary aria-label="{e(t["menu"])}">☰</summary><div class="sh-mob">{mob}</div></details>'
            f'</div></header>')


def footer(lang: str) -> str:
    e = html.escape
    t = T[lang]
    p = t["p"]
    main = [(t["lists"], f"{p}#lists")] + _links(t, lang) + [t["dl"]]
    sub = [(t["support"], "https://t.me/FunkyLauncherBot"), (t["legal"], "/legal.html"), t["community"], ("YouTube", t["yt"]),
           ("support@funkylauncher.com", "mailto:support@funkylauncher.com"), (t["ads"], "mailto:ads@funkylauncher.com"),
           ("GitHub", "https://github.com/FunkyPlay/FunkyLauncher")]
    return (f'<footer class="sf"><div class="sf-in"><nav class="sf-cols" aria-label="{e(t["nav"])}">'
            + "".join(f'<a href="{h}">{e(n)}</a>' for n, h in main) + '</nav><div class="sf-sub">'
            + "".join(f'<a href="{h}">{e(n)}</a>' for n, h in sub) + f'<span>© 2026 FunkyPlay</span></div></div></footer>')


import re as _re


def apply(page: str) -> str:
    """Put the shared header/footer on a built page: the old header goes, the new one comes right after <body>,
    the footer before the closing scripts. Pages without <main> (redirects) are left as they are. Safe to run twice."""
    if "<main" not in page:
        return page
    page = fine_and_endorse(page)
    import ty  # stage 1 draft: «ты» on the remaining Russian pages
    page = ty.apply_html_all(page)
    if 'class="sh"' in page:
        return page
    m = _re.search(r'<html lang="(ru|en)"', page)
    lang = m.group(1) if m else "ru"
    old = _re.search(r"<header\b.*?</header>", page, _re.S)
    other = None
    if old:
        a = _re.search(r'<a href="([^"]+)" lang="(?:ru|en)"', old.group(0))
        other = a.group(1) if a else None
        page = page[:old.start()] + page[old.end():]
    c = _re.search(r'<link rel="canonical" href="https://funkylauncher\.com([^"]*)"', page)
    cur = c.group(1) if c else ""
    page = page.replace("</head>", f"<style>\n{CSS}</style>\n</head>", 1)
    page = _re.sub(r"<body([^>]*)>", lambda b: f"<body{b.group(1)}>\n{header(lang, other, cur)}", page, count=1)
    i = page.rfind("</main>")
    if i != -1:
        j = i + len("</main>")
        page = page[:j] + "\n" + footer(lang) + page[j:]
    return page


# Last line and the Endorse block (Legal via the Ideas Advisor, 11.12): one short line on every page,
# the request to endorse authors goes up into a visible block on the modlist pages. /mod-authors/ keeps its own bottom.
FINE = {"ru": "Моды принадлежат их авторам. Неофициальный фанатский проект.",
        "en": "Mods belong to their authors. Unofficial fan project."}
ENDORSE = {"ru": "Моды скачиваются со страниц авторов. Понравился мод, поставь автору Endorse на его странице.",
           "en": "Mods are downloaded from their authors' pages. Like a mod? Endorse it on the author's page."}
ENDORSE_CSS = """.endorse { margin: 1.6rem 0; padding: 1rem 1.2rem; border-radius: 14px; border: 1px solid #2a2a33;
  border-left: 4px solid #ff3fd2; background: rgba(255,63,210,.07); font-weight: 600; }"""
_FINE_RE = _re.compile(r'<p class="(small|fine)">([^<]*?(?:[Нн]еофициальн|[Uu]nofficial)[^<]*)</p>')
_INSTALL_RE = _re.compile(r"  <h2>(Как ставится|How it installs|How to install the [^<]* mods)</h2>")


def fine_and_endorse(page: str) -> str:
    if "/mod-authors/" in (_re.search(r'<link rel="canonical" href="([^"]*)"', page) or [None, ""])[1]:
        return page
    m = _re.search(r'<html lang="(ru|en)"', page)
    lang = m.group(1) if m else "ru"
    page, n = _FINE_RE.subn(lambda x: f'<p class="{x.group(1)}">{html.escape(FINE[lang])}</p>', page)
    is_modlist = 'class="badge"' in page and _INSTALL_RE.search(page)
    if is_modlist and 'class="endorse"' not in page:
        page = _INSTALL_RE.sub(lambda x: f'  <p class="endorse">{html.escape(ENDORSE[lang])}</p>\n{x.group(0)}', page, count=1)
        page = page.replace("</head>", f"<style>\n{ENDORSE_CSS}\n</style>\n</head>", 1)
    return page
