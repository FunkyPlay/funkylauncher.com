"""One header with the menu and one footer for every page (site plan stage 1, Ideas Advisor 11.12, Funky "Да, раздавай").
Texts: Копирайтер «Сайт — меню, подвал и блок Discord (11.12)», approved by the Ideas Advisor.
Self-contained CSS (classes sh-/sf-), so it looks the same on pages built by different generators.
Menu links until stage 2: "Help" -> the FAQ page, "Mods and authors" -> /mod-authors/.
"""
import html

GAMES = [("Neon Nights", "Cyberpunk 2077", "neon-nights"), ("Runner Nights", "Cyberpunk 2077", "runner-nights"), ("Atomic Nights", "Fallout 4", "atomic-nights"),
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
           "support": "Support", "legal": "Legal", "community": ("Discord", "/discord/"), "yt": "/youtube-en/",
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
/* the glass look of the home page (Design's mockup), the same on every page (Main 13.12) */
.sh { background: transparent; border: 0; margin: 0 0 1.4rem; padding: 16px 0; backdrop-filter: none; -webkit-backdrop-filter: none; }
.sh-in { max-width: 1200px; width: min(1200px, 100% - 48px); padding: 0 14px 0 18px; min-height: 68px; border-radius: 22px; position: relative;
  background: rgba(28,26,44,.62); backdrop-filter: blur(24px); -webkit-backdrop-filter: blur(24px); border: 1px solid rgba(255,255,255,.12);
  box-shadow: inset 0 1px 0 rgba(255,255,255,.14), 0 20px 60px rgba(0,0,0,.30); }
.sh-logo { font-size: 18px; font-weight: 650; }
.sh-logo em { font-style: normal; font-weight: 300; color: rgba(235,235,245,.6); }
.sh-logo img { width: 36px; height: 36px; border-radius: 10px; }
.sh-dl { background: linear-gradient(90deg, #ff3fd2, #c77dff); color: #fff !important; font-weight: 600; padding: 10px 20px;
  box-shadow: 0 10px 30px rgba(255,63,210,.35); }
.sh-dd ul, .sh-mob { background: rgba(28,26,44,.96); backdrop-filter: blur(24px); -webkit-backdrop-filter: blur(24px); }
@media (max-width: 1100px) { .sh-logo span { display: inline; } .sh-mob { border-radius: 0 0 18px 18px; } }
@media (max-width: 700px) {
  .sh-in { width: min(100%, 100vw - 32px); min-height: 60px; padding: 0 10px 0 12px; }
  .sh { padding: 10px 0; }
  .sh-lang { display: none; }
  .sh-dl { margin-left: auto; padding: 9px 16px; }
}
/* narrow phones: the English «Download» is wider, so the row must shrink a little to keep the menu button inside (Main 13.12) */
@media (max-width: 400px) { .sh-in { gap: 4px; } .sh-logo { font-size: 16px; gap: 6px; margin-right: 4px; } .sh-logo img { width: 32px; height: 32px; } .sh-dl { padding: 9px 13px; } }
.sf { margin-top: 64px; padding: 40px 0 34px; border-top: 1px solid rgba(255,255,255,.08); }
.sf-in { max-width: 1200px; width: min(1200px, 100% - 48px); padding: 0; }
.sf-fg { display: grid; grid-template-columns: 1.4fr 1fr 1fr 1fr; gap: 30px; }
.sf-fg h4 { margin: 0 0 14px; font-size: 14px; text-transform: uppercase; letter-spacing: .06em; color: rgba(235,235,245,.5); font-weight: 600; }
.sf-fg a { display: block; font-size: 15.5px; color: rgba(245,245,250,.8); margin-bottom: 10px; }
.sf-fg a:hover { color: #fff; }
.sf-fg .sf-logo { display: flex; margin: 0; align-items: center; gap: 12px; font-size: 20px; font-weight: 650; color: #fff; }
.sf-logo img { width: 38px; height: 38px; border-radius: 10px; }
.sf-soc { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 18px; }
.sf-fg .sf-soc a { width: 44px; height: 44px; margin: 0; border-radius: 22px; background: rgba(255,255,255,.08); border: 1px solid rgba(255,255,255,.12);
  display: grid; place-items: center; }
.sf-soc img { width: 20px; height: 20px; }
.sf-sub { margin-top: 26px; display: flex; flex-wrap: wrap; gap: 8px 20px; font-size: 14px; color: rgba(235,235,245,.5); }
.sf-sub a { color: rgba(235,235,245,.5); }
@media (max-width: 700px) { .sf-in { width: min(100%, 100vw - 32px); } .sf-fg { grid-template-columns: 1fr 1fr; gap: 22px; } .sf-fg > div:first-child { grid-column: 1 / 3; } }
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
            f'<a class="sh-logo" href="{p}"><img src="/assets/brand/mark-68.png" alt="" width="30" height="30"><span>Funky <em>Launcher</em></span></a>'
            f'<nav class="sh-nav" aria-label="{e(t["nav"])}"><details class="sh-dd"><summary>{e(t["lists"])}</summary><ul>{games}</ul></details>{items}</nav>'
            f'{lang_sw}<a class="sh-dl" href="{t["dl"][1]}" data-h="download">{e(t["dl"][0])}</a>'
            f'<details class="sh-burger"><summary aria-label="{e(t["menu"])}">☰</summary><div class="sh-mob">{mob}</div></details>'
            f'</div></header>')


# «Поддержать проект» (Legal 23.12): not on modlist pages and not next to download buttons
NO_SUPPORT = {"neon-nights", "runner-nights", "nova-nights", "atomic-nights", "gta-v", "download"}  # last part of the address


def footer(lang: str, cur: str = "") -> str:
    """The footer of the home page (Design's mockup): logo with the social icons, three columns, the small line.
    Discord stays out until Funky says so (Main 13.12)."""
    e = html.escape
    t = T[lang]
    p = t["p"]
    if lang == "ru":
        soc = [("/tg/", "telegram.svg", "Telegram"), ("/youtube/", "youtube.svg", "YouTube"), ("/vk-group/", "vk.svg", "VK"),
               ("/dzen-channel/", "dzen.png", "Дзен"), ("https://github.com/FunkyPlay/FunkyLauncher", "github.svg", "GitHub")]
        help_ = [("Как установить", "/kak-postavit-sborku-modov/"), ("Частые вопросы", "/voprosy/"),
                 ("Как убрать моды", "/kak-udalit-mody/"), ("Поддержка", "https://t.me/FunkyLauncherBot")]
        proj = [("Моды и авторы", "/mod-authors/"), ("Новости", "/novosti/"), ("О проекте", "/o-proekte/"), ("Поддержать проект", "/podderzhat-proekt/"), ("Документы", "/legal.html")]
        heads = ("Сборки", "Помощь", "Проект")
    else:
        # No English Telegram any more (Funky 13.12 «да убирай», via Main); /telegram-en/ redirect stays, only links removed
        soc = [("/discord/", "discord.svg", "Discord"),  # EN community: Discord, opens with launcher 0.2.0 (Main 22.12)
               ("/youtube-en/", "youtube.svg", "YouTube: Neon Nights"),
              # both English YouTube channels, as in the footer since 10.12 (commit 82d5160); Main 13.12
              ("/youtube-launcher/", "youtube.svg", "YouTube: launcher guides"),
               ("/ig-en/", "instagram.svg", "Instagram"), ("/tiktok-en/", "tiktok.svg", "TikTok"),
               ("https://github.com/FunkyPlay/FunkyLauncher", "github.svg", "GitHub")]
        help_ = [("How to install", "/en/how-to-install-a-modlist/"), ("FAQ", "/en/faq/"),
                 ("How to remove mods", "/en/how-to-remove-mods/"), ("Support", "mailto:support@funkylauncher.com")]
        proj = [("Mods and authors", "/en/mod-authors/"), ("News", "/en/news/"), ("About", "/en/about/"), ("Legal", "/legal.html")]
        heads = ("Modlists", "Help", "Project")
    if cur.rstrip("/").rsplit("/", 1)[-1] in NO_SUPPORT:
        proj = [x for x in proj if "support-the-project" not in x[1] and "podderzhat" not in x[1]]
    lists = [(n, f"{p}{slug}/") for n, slug in (("Neon Nights", "neon-nights"), ("Runner Nights", "runner-nights"), ("Nova Nights", "nova-nights"), ("Atomic Nights", "atomic-nights"), ("GTA V", "gta-v"))]
    icons = "".join(f'<a href="{h}" aria-label="{e(n)}" title="{e(n)}"><img src="/assets/v5/{i}" alt="" width="20" height="20"></a>' for h, i, n in soc)
    cols = "".join(f'<div><h4>{e(hh)}</h4>' + "".join(f'<a href="{u}">{e(n)}</a>' for n, u in items) + "</div>"
                   for hh, items in zip(heads, (lists, help_, proj)))
    sub = ('<a href="mailto:support@funkylauncher.com">support@funkylauncher.com</a>'
           f'<a href="mailto:ads@funkylauncher.com">{e(t["ads"])}</a><span>{"© 2026 FunkyPlay · FunkyPlay™ и Funky Launcher™ · Код: GPL-3.0 · Названия и логотип лицензией не передаются" if lang == "ru" else "© 2026 FunkyPlay · FunkyPlay™ and Funky Launcher™ · Code: GPL-3.0 · Names and logo are not covered by the license"}</span>')
    return (f'<footer class="sf"><div class="sf-in"><div class="sf-fg"><div><a class="sf-logo" href="{p}">'
            f'<img src="/assets/brand/mark-128.png" alt="" width="38" height="38">Funky Launcher</a><div class="sf-soc">{icons}</div></div>'
            f'{cols}</div><div class="sf-sub">{sub}</div></div></footer>')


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
        page = page[:j] + "\n" + footer(lang, cur) + page[j:]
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
