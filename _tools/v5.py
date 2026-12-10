"""Style v5 for the site (Design 01.12.2026, "Стиль v5 — правила (01.12).md"; Funky: "Тоже приступай").
Shared pieces for pages built in the new look: CSS, the logo, the header.
Rules: bg #060609, cards #16161B with a #232329 border and radius 24-30, pill buttons (one pink per screen),
headings without caps, logo = icon tile instead of the letter F + UNKY + LAUNCHER plate, no slanted neon lines.
"""
import html

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@1,800&display=swap" rel="stylesheet">')

CSS = """:root { --bg: #060609; --panel: #111116; --card: #16161B; --card2: #22222A; --line: #232329; --text: #F5F5F7;
  --text2: #D4D4DC; --muted: #A1A1AA; --pink: #FF3FD2; --cyan: #7AE8FF; --onpink: #12020E; --ok: #34D399; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html { background: var(--bg); }
body { min-height: 100vh; color: var(--text); background: var(--bg);
  background-image: radial-gradient(900px 520px at 85% -8%, rgba(255,63,210,.20), transparent 70%),
                    radial-gradient(800px 520px at 5% 105%, rgba(122,232,255,.13), transparent 70%);
  background-attachment: fixed;
  font: 16px/1.55 "Segoe UI Variable Text", "Segoe UI", system-ui, -apple-system, "Helvetica Neue", Arial, sans-serif;
  -webkit-font-smoothing: antialiased; }
a { color: var(--cyan); text-decoration: none; }
a:hover { text-decoration: underline; }
a:focus-visible, button:focus-visible, summary:focus-visible { outline: 3px solid var(--cyan); outline-offset: 3px; border-radius: 8px; }
.wrap { max-width: 1180px; margin: 0 auto; padding: 0 24px; }
h1, h2, h3 { font-family: "Segoe UI Variable Display", "Segoe UI", system-ui, -apple-system, sans-serif; letter-spacing: -.02em; line-height: 1.12; }
h1 { font-size: clamp(2.1rem, 1.4rem + 3vw, 3.4rem); font-weight: 700; }
h2 { font-size: clamp(1.45rem, 1.1rem + 1.4vw, 2rem); font-weight: 700; }
.lead { color: var(--muted); font-size: 1.05rem; margin-top: .5rem; }
.top { display: flex; align-items: center; gap: 14px; padding-top: 22px; padding-bottom: 10px; flex-wrap: wrap; }
.logo { display: inline-flex; align-items: center; color: var(--text); font: italic 800 22px "Barlow Condensed", "Segoe UI", sans-serif;
  letter-spacing: .05em; white-space: nowrap; text-decoration: none !important; }
.logo img { width: 32px; height: 32px; border-radius: 9px; margin-right: 3px; }
.logo i { background: linear-gradient(90deg, var(--pink), var(--cyan)); color: var(--bg); padding: 0 7px; border-radius: 6px; margin-left: 8px; }
.top .sp { flex: 1; }
.seg { display: inline-flex; background: rgba(255,255,255,.07); border-radius: 999px; padding: 3px; }
.seg a, .seg span { padding: 5px 13px; border-radius: 999px; color: var(--muted); font-size: .9rem; font-weight: 600; }
.seg span { background: rgba(255,255,255,.16); color: var(--text); }
.seg a:hover { text-decoration: none; color: var(--text); }
.back { color: var(--muted); font-size: .92rem; }
.card { background: var(--card); border: 1px solid var(--line); border-radius: 26px; padding: 24px 26px; }
.card.special { background: linear-gradient(135deg, rgba(255,63,210,.15), rgba(122,232,255,.07)), var(--card); }
.kick { color: var(--pink); font-size: .8rem; font-weight: 700; letter-spacing: .02em; margin-bottom: 10px; }
.btn { display: inline-block; padding: 13px 28px; border-radius: 999px; background: var(--pink); color: var(--onpink); font-weight: 600;
  font-size: 1rem; box-shadow: 0 10px 40px -6px rgba(255,63,210,.35); text-decoration: none !important; border: 0; cursor: pointer; }
.btn2 { display: inline-block; padding: 10px 20px; border-radius: 999px; background: rgba(255,255,255,.11); color: var(--text);
  font-weight: 600; font-size: .95rem; text-decoration: none !important; border: 0; cursor: pointer; list-style: none; }
.btn2:hover { background: rgba(255,255,255,.16); }
.more { color: var(--cyan); font-weight: 600; cursor: pointer; list-style: none; }
.more::-webkit-details-marker, .btn2::-webkit-details-marker { display: none; }
.fine { color: var(--muted); font-size: .8rem; line-height: 1.5; }
footer.v5 { padding-top: 34px; padding-bottom: 40px; }
"""


def logo(href: str) -> str:
    return (f'<a class="logo" href="{href}" aria-label="Funky Launcher"><img src="/assets/brand/mark-128.png" alt="" width="32" height="32">'
            f'UNKY<i>LAUNCHER</i></a>')


def top(lang: str, home: str, other_href: str) -> str:
    e = html.escape
    seg = ('<span>RU</span><a href="{o}" lang="en">EN</a>' if lang == "ru" else '<a href="{o}" lang="ru">RU</a><span>EN</span>').format(o=e(other_href))
    back = "← на главную" if lang == "ru" else "← home"
    return (f'<header class="wrap top">{logo(home)}<span class="sp"></span>'
            f'<a class="back" href="{home}">{back}</a><nav class="seg" aria-label="Language">{seg}</nav></header>')
