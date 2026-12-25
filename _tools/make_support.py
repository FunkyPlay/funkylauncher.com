"""Build the "Support the project" page: RU /podderzhat-proekt/ (style v5), Russian only.
Run:  python _tools/make_support.py   then  python _tools/make_sitemap.py
A page of its own, linked from the footer and «About», not on modlist pages, not next to download buttons.
"""
import html
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_modlists import SITE, write  # noqa: E402
import v5  # noqa: E402

SLUG = {"ru": "podderzhat-proekt"}
MAIL = '<a href="mailto:support@funkylauncher.com">support@funkylauncher.com</a>'
T = {
    "ru": {
        "title": "Поддержать проект | FunkyPlay",
        "desc": "Добровольная помощь проекту FunkyPlay. Лаунчер и сборки бесплатные для всех.",
        "h1": "Поддержать проект",
        "lead": "Если хочешь помочь, кнопка ниже.",
        "p": ["Я делаю FunkyPlay один: сборки модов и Funky Launcher. Лаунчер и сборки бесплатные для всех. "
              "Поддержка идёт на расходы проекта: сервер, домен сайта, озвучка роликов, программы для работы.",
              "Поддержка ничего не покупает: ни доступа, ни бонусов, ни особых возможностей. "
              "Моды, сборки и функции лаунчера у всех одинаковые.",
              "Деньги принимает сервис Boosty. Возврата нет, кроме случаев, когда его требует закон. "
              "Это не публичная оферта."],
        "btn": ("Помочь проекту", "https://boosty.to/by.funky"),
        "under": "Откроется страница сервиса Boosty. Оплату принимает он, действуют его ",
        "terms": ("условия", "https://boosty.to/app/offer/payment-terms", "."),
        "ask": f"Есть вопросы? Пиши на {MAIL}. И спасибо!",
        "fine": "Неофициальный фанатский проект.",
    },
}

CSS = """main { padding: 18px 0 10px; }
.sup { max-width: 720px; margin-top: 22px; }
.sup p { color: var(--text2); margin: 0 0 14px; }
.sup .cta { margin: 26px 0 8px; }
.sup .under { color: var(--muted); font-size: .9rem; margin-top: 12px; }
.sup .ask { margin-top: 22px; font-weight: 600; color: var(--text); }
"""


def page(lang: str) -> str:
    t, e = T[lang], html.escape
    url = f"{SITE}/{SLUG[lang]}/"
    home = "/"
    other = "/en/"  # the EN switch goes to the English home
    paras = "\n    ".join(f"<p>{e(x) if MAIL not in x else e(x.replace(MAIL, chr(0))).replace(chr(0), MAIL)}</p>" for x in t["p"])
    under = e(t["under"]) + (f'<a href="{t["terms"][1]}" rel="noopener">{e(t["terms"][0])}</a>{e(t["terms"][2])}' if t["terms"] else "")
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(t['title'])}">
<meta property="og:description" content="{e(t['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-{lang}.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#060609">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
{v5.FONTS}
<style>
{v5.CSS}{CSS}</style>
</head>
<body>
{v5.top(lang, home, other)}
<main class="wrap">
  <h1>{e(t['h1'])}</h1>
  <p class="lead">{e(t['lead'])}</p>
  <section class="card sup">
    {paras}
    <div class="cta"><a class="btn" href="{t['btn'][1]}" rel="noopener">{e(t['btn'][0])}</a>
    <p class="under">{under}</p></div>
    <p class="ask">{t['ask']}</p>
  </section>
</main>
<footer class="wrap v5"><p class="fine">{e(t['fine'])}</p></footer>
<script src="/assets/support-chat.js" defer></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "0bbf324ca83440c693bdeb9b1338dcdc"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""


if __name__ == "__main__":
    for lang in ("ru",):
        write(f"{SLUG[lang]}/index.html", page(lang))
