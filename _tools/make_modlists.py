"""Build modlist pages from the Copywriter's file:
    /neon-nights/  /nova-nights/  /atomic-nights/   (RU)
    /en/neon-nights/ ...                            (EN)
    /starfield/ and /en/starfield/ -> redirect to Nova Nights
Run:  python _tools/make_modlists.py [path-to-md]
Texts: Моддинг\\Контент\\Описания сборок — короткое и полное.md
(sections "# N. NAME (Game)", "## Короткое описание", "## Полное описание — RU", "## Full description — EN").
[ДОПОЛНИТЬ ...] / [УТОЧНИТЬ ...] notes are dropped automatically.
_tools/ is not published (GitHub Pages skips folders starting with "_").
"""
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.expanduser(r"~\OneDrive\Рабочий стол\CLAUDE\Моддинг\Контент\Описания сборок — выпуск 22.12 (Сайт, черновик).md")
SITE = "https://funkylauncher.com"

LISTS = [  # slug, md heading name, game (RU, EN), big image
    ("neon-nights", "NEON NIGHTS", "Neon Nights", ("Cyberpunk 2077", "Cyberpunk 2077"), "ml-neon-frame.jpg"),
    ("nova-nights", "NOVA NIGHTS", "Nova Nights", ("Starfield", "Starfield"), "ml-nova.jpg"),
    ("atomic-nights", "ATOMIC NIGHTS", "Atomic Nights", ("Fallout 4", "Fallout 4"), "ml-atomic.jpg"),
    ("runner-nights", "RUNNER NIGHTS", "Runner Nights", ("Cyberpunk 2077", "Cyberpunk 2077"), "ml-runner.jpg"),  # 22.12, cover: Funky 19.12 frame 2
]

BETA = ("gta-v", "GTA V Enhanced")  # built by make_gta.py; here only the link in "Other modlists"

UI = {
    "ru": {"badge": "Доступно в Funky Launcher", "sub": "сборка модов для {g}", "btn": "Скачать Funky Launcher",
           "btn_href": "/download/", "free": "Лаунчер бесплатный. Сборку выбираешь в библиотеке лаунчера.",
           "other": "Другие сборки", "back": "← funkylauncher.com", "home": "/", "prefix": "/",
           "title": "{n} — сборка модов для {g} | Funky Launcher"},
    "en": {"badge": "Available in Funky Launcher", "sub": "a modlist for {g}", "btn": "Download Funky Launcher",
           "btn_href": "/en/download/", "free": "The launcher is free. Pick the modlist in the launcher's library.",
           "other": "Other modlists", "back": "← funkylauncher.com", "home": "/en/", "prefix": "/en/",
           "title": "{n} — a modlist for {g} | Funky Launcher"},
}

NOTE = re.compile(r"\s*\[(?:ДОПОЛНИТЬ|УТОЧНИТЬ)[^\]]*\]")
URL = re.compile(r"(https?://[^\s<)]+?)(?=[.,;:!?»]*(?:\s|<|\)|$))")  # trailing punctuation is not part of the link


def clean(s: str) -> str:
    return NOTE.sub("", s).strip()


def inline(s: str) -> str:
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return URL.sub(lambda m: f'<a href="{m.group(1)}" rel="noopener">{m.group(1)}</a>', s)


def parse(md: str) -> dict:
    out = {}
    for _, head, *_ in LISTS:
        m = re.search(rf"^# \d+\. {head}.*?$(.*?)(?=^# \d+\. |^## Что решает|\Z)", md, re.M | re.S)
        if not m:
            sys.exit(f"section {head} not found")
        body = m.group(1)
        short = re.search(r"^\*\*RU:\*\*([^\n]+)$.*?^\*\*EN:\*\*([^\n]+)$", body, re.M | re.S)
        ru = re.search(r"^## Полное описание — RU\s*$(.*?)(?=^## )", body, re.M | re.S)
        en = re.search(r"^## Full description — EN\s*$(.*?)(?=^---|\Z)", body, re.M | re.S)
        out[head] = {"ru": (clean(short.group(1)), ru.group(1)), "en": (clean(short.group(2)), en.group(1))}
    return out


def render(body: str) -> str:
    html_out, ul = [], False
    for raw in body.splitlines():
        line = clean(raw)
        if not line:
            continue
        if line.startswith("- "):
            if not ul:
                html_out.append("  <ul>")
                ul = True
            html_out.append(f"    <li>{inline(line[2:])}</li>")
            continue
        if ul:
            html_out.append("  </ul>")
            ul = False
        if re.fullmatch(r"\*\*[^*]+\*\*", line):
            html_out.append(f"  <h2>{html.escape(line[2:-2])}</h2>")
        else:
            html_out.append(f"  <p>{inline(line)}</p>")
    if ul:
        html_out.append("  </ul>")
    return "\n".join(html_out)


CSS = """:root { --bg: #07070d; --card: #11111c; --line: #24243a; --text: #fff; --muted: #b3b3c6; --pink: #ff3fd2; --cyan: #7ae8ff; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { min-height: 100vh; color: var(--text); font: 1.02rem/1.6 Inter, system-ui, -apple-system, "Helvetica Neue", Arial, sans-serif; padding: 1.5rem 16px 3rem;
  background:
    radial-gradient(60vw 50vh at 100% 0%, rgba(255,63,210,.18), transparent 70%),
    radial-gradient(50vw 50vh at 0% 100%, rgba(122,232,255,.13), transparent 70%),
    var(--bg); background-attachment: fixed; }
main { max-width: 52rem; margin: 0 auto; }
header { display: flex; align-items: center; gap: .7rem; margin-bottom: 2rem; }
header img { width: 34px; height: 34px; }
a { color: var(--cyan); text-underline-offset: 3px; overflow-wrap: anywhere; }
.badge { display: inline-block; padding: .25rem .7rem; border: 1px solid var(--cyan); border-radius: 999px; color: var(--cyan);
  font-weight: 700; font-size: .8rem; letter-spacing: .08em; text-transform: uppercase; margin-bottom: 1rem; }
h1 { font: 700 clamp(2.2rem, 1.4rem + 4vw, 3.6rem)/1 "Bahnschrift", "Arial Narrow", sans-serif; font-stretch: 75%;
  text-transform: uppercase; transform: skewX(-9deg); margin-bottom: .5rem; }
h1 span { background: linear-gradient(90deg, var(--pink), var(--cyan)); -webkit-background-clip: text; background-clip: text; color: transparent; padding-right: .06em; }
.sub { color: var(--muted); font-size: 1.1rem; margin-bottom: 1.2rem; }
h2 { font-size: 1.25rem; margin: 1.8rem 0 .6rem; }
.pic { width: 100%; height: auto; border-radius: 16px; border: 1px solid var(--line); margin: 1.2rem 0 .5rem; }
p, li { color: var(--muted); max-width: 72ch; margin: .5rem 0; }
p b, li b { color: var(--text); }
ul { margin-left: 1.3rem; }
.cta { margin: 1.4rem 0; }
.btn { display: inline-block; margin: .3rem 0 .6rem; padding: 1rem 1.8rem; border-radius: 12px; background: var(--pink); color: #14000f;
  font-weight: 800; text-decoration: none; box-shadow: 0 10px 40px -10px rgba(255,63,210,.8); }
.btn:focus-visible, a:focus-visible { outline: 3px solid var(--cyan); outline-offset: 3px; }
.free { font-size: .92rem; margin-top: 0; }
.others { display: flex; flex-wrap: wrap; gap: .6rem 1.2rem; margin-top: .4rem; }
.gal { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }
.vid { margin-top: .9rem; font-weight: 600; }
.gal img { display: block; width: 100%; height: auto; border-radius: 12px; border: 1px solid var(--line); }
.gal:focus-visible, .gal a:focus-visible { outline: 3px solid var(--cyan); outline-offset: 3px; border-radius: 12px; }
@media (max-width: 640px) { .gal { grid-template-columns: none; grid-auto-flow: column; grid-auto-columns: 86%; overflow-x: auto;
  scroll-snap-type: x mandatory; padding-bottom: 8px; } .gal a { scroll-snap-align: start; } }
.small { font-size: .8rem; opacity: .8; margin-top: 2.5rem; }"""

# Telegram news channels (Design, agreed with Funky 01.12.2026): RU @FunkyPlayTV, EN @FunkyLauncher.
# The pink button stays the only one on a page ("Download"), so the channel button is an outline one.
TG = {"ru": ("/tg/", "@FunkyPlayTV", "Новости выходят в Telegram",
             "Свежие новости о модах и играх — каждый день в канале", "Открыть канал в Telegram",
             "Новости о модах и играх — в Telegram:"),
      # EN: Discord instead of Telegram (Funky 11.12; opens together with launcher 0.2.0, Main 22.12).
      # Texts: Ideas Advisor 11.12, Copywriter 22.12 (no "us").
      "en": ("/discord/", "Funky Launcher", "Join the Discord",
             "New modlist versions, help with installs and crashes, and screenshots from other players.", "Open Discord",
             "Questions or screenshots to share? Join the Discord:")}
TG_CSS = """.tg { margin: 1.6rem 0; padding: 1.1rem 1.2rem; border: 1px solid var(--line); border-left: 4px solid var(--cyan);
  border-radius: 14px; background: var(--card); }
.tg h2 { font-size: 1.15rem; margin: 0 0 .3rem; }
.tg p { margin: 0 0 .7rem; }
.btn2 { display: inline-block; padding: .75rem 1.4rem; border-radius: 12px; border: 2px solid var(--cyan); color: var(--cyan);
  font-weight: 700; text-decoration: none; }
.btn2:hover { background: rgba(122,232,255,.1); }
.tgline { margin-top: 1.4rem; }"""


def tg_block(lang) -> str:
    if lang == "en":  # Discord blocks off until Funky gives the permanent link (Funky via Main 23.12: «блоки Discord убери»)
        return ""
    href, handle, title, text, btn, _ = TG[lang]
    para = text if lang == "en" else f'{text} <a href="{href}" rel="noopener">{handle}</a>.'  # EN Discord text is a full sentence
    return (f'  <div class="tg"><h2>{title}</h2>\n  <p>{para}</p>\n'
            f'  <a class="btn2" href="{href}" rel="noopener">{btn}</a></div>')


def tg_line(lang) -> str:
    if lang == "en":  # Discord blocks off until Funky gives the permanent link (Funky via Main 23.12: «блоки Discord убери»)
        return ""
    href, handle, *_, line = TG[lang]
    return f'  <p class="tgline">{line} <a href="{href}" rel="noopener">{handle}</a></p>'


# "How the modlist looks": three frames per page (Design 02.12; frames: Моддинг\Сайт\Кадры для страниц (02.12))
GALLERY = {
    "nova-nights": ("nova", [("Starfield с модами: неоновые улицы города Неон", "Starfield with mods: the neon streets of the city of Neon"),
                             ("Starfield со сборкой модов Nova Nights: Неон ночью, вывеска Welcome to Neon", "Starfield with the Nova Nights modlist: Neon at night, the Welcome to Neon sign"),
                             ("Starfield с модами: корабль в гравитационном прыжке", "Starfield with mods: a ship in a grav jump")]),
    "neon-nights": ("neon", [("Cyberpunk 2077 с модами: поездка по ночному Найт-Сити", "Cyberpunk 2077 with mods: driving through Night City at night"),
                             ("Найт-Сити под дождём и суперкар, графика из сборки модов Neon Nights", "Night City in the rain and a supercar, graphics from the Neon Nights modlist"),
                             ("Неоновые улицы Найт-Сити и суперкар на мокром асфальте", "Neon streets of Night City and a supercar on wet asphalt")]),
    "atomic-nights": ("atomic", [("Fallout 4 с модами: пустошь Содружества и ржавый грузовик у дороги", "Fallout 4 with mods: the Commonwealth wasteland and a rusty truck by the road"),
                                 ("Fallout 4 со сборкой модов Atomic Nights: выживший у ржавой машины в Содружестве", "Fallout 4 with the Atomic Nights modlist: a survivor by a rusty car in the Commonwealth"),
                                 ("Fallout 4 с модами: ядерный взрыв на горизонте в начале игры", "Fallout 4 with mods: a nuclear blast on the horizon at the start of the game")]),
}

# Published videos, RU / EN (Social 02.12). A plain link, not an embed: the page loads nothing from YouTube by itself.
VIDEO = {
    # EN Nova short ubkTjITZkew was hidden (Russian on screen, 09.12): no EN video link until a public one is named.
    "nova-nights": ("https://youtu.be/fowCyq6HQX4", ""),
    "neon-nights": ("https://youtu.be/fV1Kl6o7K7o", "https://youtube.com/shorts/EQ3I9orUWiE"),
    "atomic-nights": ("https://youtube.com/shorts/C5JDkKOFfsg", "https://youtube.com/shorts/-5NKgOyjVMA"),
}


def gallery(lang, slug) -> str:
    if slug not in GALLERY:
        return ""
    name, alts = GALLERY[slug]
    i = 0 if lang == "ru" else 1
    title = ("Как выглядит сборка", "How the modlist looks")[i]
    items = "".join(f'<a href="/assets/gallery/{name}-{n}.jpg"><img src="/assets/gallery/{name}-{n}.jpg" '
                    f'srcset="/assets/gallery/{name}-{n}-800.jpg 800w, /assets/gallery/{name}-{n}.jpg 1600w" '
                    f'sizes="(max-width: 640px) 86vw, 17rem" alt="{html.escape(a[i])}" '
                    f'width="1600" height="900" loading="lazy" decoding="async"></a>' for n, a in enumerate(alts, 1))
    vid = VIDEO[slug][i]
    return (f'  <h2>{title}</h2>\n  <div class="gal" tabindex="0" role="group" aria-label="{title}">{items}</div>\n'
            + (f'  <p class="vid"><a href="{vid}" rel="noopener">{("▶ Смотреть ролик на YouTube", "▶ Watch the video on YouTube")[i]}</a></p>\n' if vid else ''))


def ld(lang, url, name, game, img, short) -> str:
    import json
    return json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication",
        "name": f"{name} ({game})", "url": url, "inLanguage": lang,
        "description": short, "image": f"{SITE}/assets/{img}",
        "applicationCategory": "GameApplication", "operatingSystem": "Windows 10, Windows 11",
        "downloadUrl": f"{SITE}{UI[lang]['btn_href']}",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "isPartOf": {"@type": "SoftwareApplication", "name": "Funky Launcher", "url": SITE + UI[lang]["home"]},
    }, ensure_ascii=False)


# Search wording for one page (Funky 10.12 «Да, ставьте», via Ideas Advisor). Only EN Neon Nights:
# RU and the other modlists stay as they are until a separate word.
SEO = {
    ("en", "neon-nights"): {
        "title": "Neon Nights: Cyberpunk 2077 mod list for PC, 500+ mods | Funky Launcher",
        "desc": ("Cyberpunk 2077 mod list for PC (with Phantom Liberty): 500+ mods with realistic graphics and weather, "
                 "a third-person view, a livelier Night City, outfits, romances and cars. The free Funky Launcher installs it for you."),
        "sub": "a Cyberpunk 2077 mod list for PC",
        "h2": ("How it installs", "How to install the Neon Nights mods"),
        "follow": ("More modded gameplay:", [("YouTube", "/youtube-en/"), ("TikTok", "/tiktok-en/"), ("Instagram", "/ig-en/")]),
    },
}


def page(lang, slug, name, game, img, short, body) -> str:
    u, e = UI[lang], html.escape
    o = SEO.get((lang, slug), {})
    short = o.get("desc", short)
    url = f"{SITE}{u['prefix']}{slug}/"
    others = " ".join(f'<a href="{u["prefix"]}{s}/">{n}</a>' for s, n in [(x[0], x[2]) for x in LISTS] + [BETA] if s != slug)
    content = render(body)
    # the last paragraph is the disclaimer: show it small
    content = re.sub(r"  <p>([^\n]*?(?:[Нн]еофициальн|[Uu]nofficial)[^\n]*)</p>\s*$", r'  <p class="small">\1</p>', content)
    cta = (f'  <div class="cta"><a class="btn" href="{u["btn_href"]}">{e(u["btn"])}</a>\n'
           f'  <p class="free">{e(u["free"])}</p></div>')
    content = content.replace("  <h2>", cta + "\n" + gallery(lang, slug) + "  <h2>", 1) if "<h2>" in content else content + "\n" + cta
    title = o.get("title") or u["title"].format(n=name, g=game)
    if "h2" in o:
        a, b = o["h2"]
        assert content.count(f"<h2>{a}</h2>") == 1, a
        content = content.replace(f"<h2>{a}</h2>", f"<h2>{e(b)}</h2>")
    if "follow" in o:
        lead, links = o["follow"]
        line = f'  <p class="follow">{e(lead)} ' + " · ".join(f'<a href="{h}" rel="noopener">{e(t)}</a>' for t, h in links) + "</p>\n"
        content, n = re.subn(r'(  <p class="vid">.*?</p>\n)', lambda m: m.group(1) + line, content, count=1)
        assert n == 1
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(short)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ru" href="{SITE}/{slug}/">
<link rel="alternate" hreflang="en" href="{SITE}/en/{slug}/">
<link rel="alternate" hreflang="x-default" href="{SITE}/en/{slug}/">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(short)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/{img}">
<meta property="og:locale" content="{'ru_RU' if lang == 'ru' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<script type="application/ld+json">
{ld(lang, url, name, game, img, short)}
</script>
<style>
{CSS}
</style>
</head>
<body>
<main>
  <header><a href="{u['home']}"><img src="/assets/brand/mark-68.png" alt="Funky Launcher" width="34" height="34"></a><a href="{u['home']}">{e(u['back'])}</a>
  <span style="margin-left:auto"><a href="{'/en/' if lang == 'ru' else '/'}{slug}/" lang="{'en' if lang == 'ru' else 'ru'}">{'EN' if lang == 'ru' else 'RU'}</a></span></header>
  <div class="badge">{e(u['badge'])}</div>
  <h1><span>{e(name)}</span></h1>
  <p class="sub">{e(o.get("sub") or u['sub'].format(g=game))}</p>
  <img class="pic" src="/assets/{img}" srcset="/assets/{img[:-4]}-800.jpg 800w, /assets/{img} 1600w" sizes="(max-width: 860px) 100vw, 52rem" alt="{e(name)} — {e(game)}" width="1600" height="900" fetchpriority="high">
{content}
  <h2>{e(u['other'])}</h2>
  <p class="others">{others}</p>
</main>
<script src="/assets/support-chat.js" defer></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "0bbf324ca83440c693bdeb9b1338dcdc"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""


def redirect(to: str) -> str:
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Nova Nights</title>
<link rel="canonical" href="{SITE}{to}"><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={to}"></head>
<body><p><a href="{to}">Nova Nights</a></p></body></html>
"""


_NODASH_SKIP = re.compile(r"(<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)", re.S | re.I)
_NODASH_GLUE = re.compile(r"(?:^|(?<=\S))[ \t]+-(?=[ \t])")


def nodash(text: str) -> str:
    """Site rule 06.12 (Funky): no long dash on public pages; a short hyphen instead.
    In visible text the hyphen is glued to the word before it (&nbsp;), so a wrapped
    line never starts with '- ' and does not look like a list item."""
    text = text.replace("\u2014", "-").replace("&mdash;", "-")
    parts = _NODASH_SKIP.split(text)
    for i in range(0, len(parts), 2):
        parts[i] = _NODASH_GLUE.sub("&nbsp;-", parts[i])
    return "".join(parts)


def write(rel: str, text: str):
    text = nodash(text)
    if rel.endswith(".html"):
        import chrome  # shared header and footer (site plan stage 1, 11.12)
        text = chrome.apply(text)
    out = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("written", rel)


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else SRC
    data = parse(open(src, encoding="utf-8").read())
    for slug, head, name, games, img in LISTS:
        for i, lang in enumerate(("ru", "en")):
            short, body = data[head][lang]
            rel = f"{slug}/index.html" if lang == "ru" else f"en/{slug}/index.html"
            write(rel, page(lang, slug, name, games[i], img, short, body))
    write("starfield/index.html", redirect("/nova-nights/"))
    write("en/starfield/index.html", redirect("/en/nova-nights/"))
    import make_search_blocks  # search text (26.11) goes back onto the rebuilt pages
    make_search_blocks.run()
