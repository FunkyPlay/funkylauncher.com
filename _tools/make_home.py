"""Home page in the new look (stage 1): index.html (RU + EN spans) and en/index.html made from it.

Mockup: Design, «Моддинг\\Бренд\\Стиль iOS — образцы (11.12)\\Сайт — главная (11.12)» (HTML + «Что в макете главной»).
index.html stays the single source for the admin (data-e/data-a/data-h/data-i keys kept) and for make_news
(the news block lives between <!-- news:start --> and <!-- news:end -->; make_news.home_block draws it).
The head (meta, verification, JSON-LD) is taken from the current index.html, so admin edits there survive.
Run:  python _tools/make_home.py
"""
import html
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import chrome  # noqa: E402
from make_modlists import ROOT, nodash  # noqa: E402
import make_news  # noqa: E402

E = html.escape


def t(ru, en, key=None, tag="span"):
    """Both languages; the page shows one (CSS by body[data-lang]), en/index.html keeps only EN."""
    k = f' data-e="{key}"' if key else ""
    return f'<{tag} class="ru"{k}>{ru}</{tag}><{tag} class="en"{k}>{en}</{tag}>'


def old_parts():
    src = io.open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    head = re.search(r"<head>\n(.*?)\n<style>", src, re.S).group(1)
    head = "\n".join(l for l in head.split("\n") if "fonts.googleapis" not in l and "fonts.gstatic" not in l)
    head = head.replace("игры с модами. Скачать, установить, играть", "игры с модами. Скачал, поставил, играешь")  # Advisor 11.12: tab title as the h1
    html_tag = re.search(r"<html[^>]*>", src).group(0)
    ld = re.search(r'<script type="application/ld\+json">.*?</script>', src, re.S).group(0)
    return src, html_tag, head, ld


def keep(src, key, lang):
    """Current text of an admin field (so an edit in the admin survives a rebuild)."""
    m = re.search(r'<span class="%s" data-e="%s">(.*?)</span>(?=<span class="(?:en|ru)"|</p>)' % (lang, re.escape(key)), src, re.S)
    return m.group(1) if m else None


CSS = r"""
:root { --tx: #fff; --tx2: rgba(235,235,245,.72); --tx3: rgba(235,235,245,.5); --link: #9fe9ff; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; background: #0e1020; }
body { font-family: Inter, system-ui, -apple-system, "Helvetica Neue", Arial, sans-serif; color: var(--tx); position: relative;
  -webkit-font-smoothing: antialiased; min-height: 100vh;
  background: radial-gradient(ellipse 60% 900px at 85% 0, rgba(200,90,220,.30), transparent 70%),
    radial-gradient(ellipse 50% 900px at 5% 1400px, rgba(90,110,230,.20), transparent 70%),
    radial-gradient(ellipse 45% 800px at 70% 3000px, rgba(120,90,200,.18), transparent 70%),
    linear-gradient(170deg, #1b1a2b, #121220 40%, #0e1220); }
[data-lang="en"] .ru, [data-lang="ru"] .en { display: none !important; }
body a { color: inherit; text-decoration: none; }
.glass { background: linear-gradient(160deg, rgba(255,255,255,.10), rgba(255,255,255,.04)); border: 1px solid rgba(255,255,255,.12);
  box-shadow: inset 0 1px 0 rgba(255,255,255,.14), 0 20px 60px rgba(0,0,0,.30); border-radius: 28px; }
.wrap { width: min(1200px, 100% - 48px); margin: 0 auto; }
/* shared header (chrome.py) in the glass look of the mockup */
body .sh { background: transparent; border: 0; margin: 0; padding: 16px 0; backdrop-filter: none; }
body .sh-in { max-width: 1200px; width: min(1200px, 100% - 48px); padding: 0 14px 0 18px; min-height: 68px; border-radius: 22px;
  background: rgba(28,26,44,.62); backdrop-filter: blur(24px); -webkit-backdrop-filter: blur(24px); border: 1px solid rgba(255,255,255,.12);
  box-shadow: inset 0 1px 0 rgba(255,255,255,.14), 0 20px 60px rgba(0,0,0,.30); }
body .sh-logo { font-size: 18px; font-weight: 650; }
body .sh-logo span { display: inline !important; }
body .sh-logo em { font-style: normal; font-weight: 300; color: rgba(235,235,245,.6); }
body .sh-logo img { width: 36px; height: 36px; border-radius: 10px; }
body .sh-dl { background: linear-gradient(90deg, #ff3fd2, #c77dff); color: #fff !important; font-weight: 600; padding: 10px 20px;
  box-shadow: 0 10px 30px rgba(255,63,210,.35); }
body .sh-dd ul, body .sh-mob { background: rgba(28,26,44,.96); backdrop-filter: blur(24px); }
.btn { display: inline-flex; align-items: center; justify-content: center; height: 48px; padding: 0 26px; border-radius: 24px;
  font-weight: 600; font-size: 16.5px; white-space: nowrap; }
.pri { background: linear-gradient(90deg, #ff3fd2, #c77dff); box-shadow: 0 10px 30px rgba(255,63,210,.35); }
.sec { background: rgba(255,255,255,.12); border: 1px solid rgba(255,255,255,.16); }
.hero { display: grid; grid-template-columns: 1fr 1.12fr; gap: 48px; align-items: center; padding: 54px 0 40px; }
.kick { color: var(--link); font-size: 16px; font-weight: 500; margin-bottom: 16px; }
h1 { font-size: 58px; line-height: 1.06; font-weight: 700; letter-spacing: -.025em; }
.lead { font-size: 19px; line-height: 1.5; color: var(--tx2); margin: 22px 0 30px; max-width: 500px; }
.ctas { display: flex; gap: 12px; flex-wrap: wrap; }
.small { margin-top: 16px; font-size: 14px; color: var(--tx3); line-height: 1.5; }
.shot { padding: 10px; border-radius: 26px; }
.shot img { display: block; width: 100%; height: auto; border-radius: 18px; }
section { padding: 56px 0 0; scroll-margin-top: 100px; }
h2 { font-size: 36px; font-weight: 700; letter-spacing: -.02em; margin-bottom: 24px; display: flex; justify-content: space-between;
  align-items: baseline; gap: 16px; }
h2 a { font-size: 16px; font-weight: 500; color: var(--link) !important; letter-spacing: 0; white-space: nowrap; }
.games { display: grid; grid-template-columns: repeat(5, 1fr); gap: 18px; }
.tile { position: relative; display: block; height: 380px; border-radius: 26px; overflow: hidden; border: 1px solid rgba(255,255,255,.14);
  background-size: cover; background-position: center; }
.tile:after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(10,10,20,0) 35%, rgba(10,10,20,.88)); }
.tile .tx { position: absolute; left: 22px; right: 22px; bottom: 20px; z-index: 1; }
.tile b { display: block; font-size: 24px; font-weight: 650; }
.tile em { display: block; font-style: normal; color: rgba(235,235,245,.65); font-size: 15px; margin: 2px 0 8px; }
.tile p { font-size: 14.5px; line-height: 1.4; color: rgba(245,245,250,.85); min-height: 2.8em; }
.tile .go { display: block; margin-top: 10px; color: var(--link); font-size: 14.5px; font-weight: 500; }
.badge { position: absolute; top: 16px; left: 16px; z-index: 1; font-size: 13px; font-weight: 500; padding: 5px 12px; border-radius: 12px;
  background: rgba(20,20,30,.55); border: 1px solid rgba(255,255,255,.2); backdrop-filter: blur(10px); }
.steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
.step { padding: 26px; display: flex; gap: 18px; align-items: flex-start; }
.step i { font-style: normal; font-size: 40px; font-weight: 200; line-height: 1; color: #d58bff; }
.step b { display: block; font-size: 19px; font-weight: 600; margin-bottom: 6px; }
.step span span, .step div > span { font-size: 15.5px; color: rgba(235,235,245,.65); line-height: 1.45; }
.idea { display: grid; grid-template-columns: 1fr 1.1fr; gap: 40px; align-items: center; padding: 44px; }
.idea h3 { font-size: 36px; line-height: 1.12; font-weight: 700; letter-spacing: -.02em; }
.idea p { font-size: 17.5px; line-height: 1.55; color: var(--tx2); margin: 18px 0 22px; }
.links { display: flex; gap: 24px; font-size: 16.5px; font-weight: 500; }
.links a { color: var(--link) !important; }
.crop { border-radius: 18px; overflow: hidden; height: 360px; border: 1px solid rgba(255,255,255,.12); }
.crop img { display: block; width: 100%; height: auto; }
.trust { display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; }
.tr { padding: 24px; }
.tr b { display: block; font-size: 17.5px; font-weight: 600; margin-bottom: 8px; }
.tr > span { font-size: 15px; line-height: 1.45; color: rgba(235,235,245,.65); }
.tools { padding: 22px 28px; font-size: 16.5px; line-height: 1.5; color: rgba(235,235,245,.8); }
.news { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
.nw { display: block; padding: 24px; transition: background .2s; }
.nw:hover { background: rgba(255,255,255,.12); }
.nw small { font-size: 13.5px; color: var(--tx3); }
.nw b { display: block; margin-top: 10px; font-size: 17.5px; line-height: 1.4; font-weight: 600; }
.faq { display: flex; flex-direction: column; gap: 12px; }
.q { padding: 22px 26px; }
.q summary { display: flex; justify-content: space-between; gap: 20px; font-size: 17.5px; font-weight: 600; cursor: pointer; list-style: none; }
.q summary::-webkit-details-marker { display: none; }
.q summary:after { content: "+"; color: var(--tx3); font-weight: 300; }
.q[open] summary:after { content: "−"; }
.q p { font-size: 16px; line-height: 1.55; color: var(--tx2); margin-top: 10px; }
.q p a { color: var(--link) !important; }
.hf { margin-top: 64px; padding: 40px 0 34px; border-top: 1px solid rgba(255,255,255,.08); }
.fg { display: grid; grid-template-columns: 1.4fr 1fr 1fr 1fr; gap: 30px; }
.fg h4 { font-size: 14px; text-transform: uppercase; letter-spacing: .06em; color: var(--tx3); margin-bottom: 14px; font-weight: 600; }
.fg a { display: block; font-size: 15.5px; color: rgba(245,245,250,.8); margin-bottom: 10px; }
.fg a:hover { color: #fff; }
.fg .flogo, .flogo { display: flex; margin: 0; align-items: center; gap: 12px; font-size: 20px; font-weight: 650; }
.flogo img { width: 38px; height: 38px; border-radius: 10px; }
.soc { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 18px; }
.soc a { width: 44px; height: 44px; border-radius: 22px; background: rgba(255,255,255,.08); border: 1px solid rgba(255,255,255,.12);
  display: flex; align-items: center; justify-content: center; margin: 0; }
.soc img { width: 20px; height: 20px; }
.fsub { margin-top: 26px; display: flex; flex-wrap: wrap; gap: 8px 20px; font-size: 14px; color: var(--tx3); }
.fsub a { color: var(--tx3); }
.unof { margin-top: 14px; font-size: 13.5px; color: rgba(235,235,245,.45); }
body a:focus-visible, body summary:focus-visible { outline: 2px solid var(--link); outline-offset: 3px; border-radius: 8px; }
@media (max-width: 1280px) { .games { grid-template-columns: repeat(3, 1fr); } }  /* 5 tiles since 22.12 (Runner Nights) */
@media (max-width: 1000px) {
  .games .tile:last-child:nth-child(odd) { grid-column: 1 / -1; }
  .hero { grid-template-columns: 1fr; gap: 28px; padding: 30px 0 10px; }
  .games { grid-template-columns: 1fr 1fr; }
  .trust { grid-template-columns: 1fr 1fr; }
  .idea { grid-template-columns: 1fr; }
}
@media (max-width: 700px) {
  .wrap, body .sh-in { width: calc(100% - 32px); }
  body .sh { padding: 10px 0; }
  body .sh-in { min-height: 60px; padding: 0 10px 0 12px; }
  body .sh-lang { display: none; }
  body .sh-dl { margin-left: auto; padding: 9px 16px; }
  h1 { font-size: 38px; }
  .lead { font-size: 17px; margin: 16px 0 22px; }
  .ctas .btn { flex: 1; }
  section { padding-top: 44px; }
  h2 { font-size: 28px; margin-bottom: 16px; }
  .games { gap: 12px; }
  .tile { height: 250px; border-radius: 22px; }
  .tile .tx { left: 14px; right: 14px; bottom: 14px; }
  .tile b { font-size: 18px; }
  .tile p { display: none; }
  .tile em, .tile .go { font-size: 13px; }
  .tile .go { margin-top: 4px; }
  .badge { top: 10px; left: 10px; }
  .steps, .trust, .news { grid-template-columns: 1fr; gap: 12px; }
  .step { padding: 20px; }
  .idea { padding: 24px; gap: 22px; }
  .idea h3 { font-size: 28px; }
  .crop { height: 260px; }
  .links { flex-direction: column; gap: 10px; }
  .tools { padding: 20px; }
  .fg { grid-template-columns: 1fr 1fr; gap: 22px; }
  .fg > div:first-child { grid-column: 1 / 3; }
}
@media (max-width: 400px) { body .sh-in { gap: 4px; } body .sh-logo { font-size: 16px; gap: 6px; margin-right: 4px; } body .sh-logo img { width: 32px; height: 32px; } body .sh-dl { padding: 9px 13px; } }
"""

# Order of the tiles: Funky's rule kept from the current home ("Cyberpunk not first; GTA V fourth").
GAMES = [
    ("Starfield", "Nova Nights", "nova-nights", "/assets/home/tile-starfield.jpg", "lists.06",
     "400+ модов: корабли, аванпосты, живые города.", "400+ mods: ships, outposts, living cities."),
    ("Fallout 4", "Atomic Nights", "atomic-nights", "/assets/home/tile-fallout4.jpg", "lists.09",
     "230+ модов в стиле «ванилла+».", "230+ mods in a vanilla+ style."),
    ("Cyberpunk 2077", "Neon Nights", "neon-nights", "/assets/home/tile-cyberpunk.jpg", "lists.04",
     "500+ модов: графика и погода, живой город, квартиры и машины. Для игры 2.5.",
     "500+ mods: visuals and weather, a living city, apartments and cars. For game 2.5."),
    ("Cyberpunk 2077", "Runner Nights", "runner-nights", "/assets/home/tile-runner.jpg", "lists.10",
     "490+ модов плюс мои моды FunkyPlay. Для игры 2.51.",
     "490+ mods plus my own mods. For game 2.51."),
    ("GTA V Enhanced", None, "gta-v", "/assets/ml-gta.jpg", "lists.08",
     "Вождение, полиция, живой город. Только сюжет.", "Driving, police, a living city. Story mode only."),
]


def tiles():
    out = []
    for game, ml, slug, img, key, ru, en in GAMES:
        sub = t(E(ml), E(ml)) if ml else t("Сборка", "Modlist")
        out.append(f'<div class="tile" style="background-image:url(\'{img}\')"><div class="tx"><b>{E(game)}</b>'
                   f'<em>{sub}</em><p>{t(ru, en, key)}</p>'
                   f'<span class="ru"><a class="go" href="/{slug}/">О сборке ›</a></span><span class="en"><a class="go" href="/en/{slug}/">About the modlist ›</a></span></div></div>')
    return "\n      ".join(out)


def news_block():
    return make_news.home_block(make_news.load_items(make_news.SRC))


def faq(src):
    qs = [("faq.02", "Это правда бесплатно?", "Is it really free?", "faq.03"),
          ("faq.04", "Нужен Nexus Premium?", "Do I need Nexus Premium?", "faq.05"),
          ("faq.06", "Windows пишет «Неизвестный издатель». Это безопасно?", 'Windows says "Unknown publisher". Is it safe?', "faq.07"),
          ("faq.10", "Что делать, если не запускается?", "What if it doesn't start?", "faq.11")]
    out = []
    for i, (qk, qru, qen, ak) in enumerate(qs):
        aru, aen = keep(src, ak, "ru"), keep(src, ak, "en")
        if ak == "faq.11":  # Advisor 11.12: no Telegram or bot on the English page
            aen = 'Press "Make an error report" in the launcher and send it to the Support chat in the launcher or to <a href="mailto:support@funkylauncher.com">support@funkylauncher.com</a>.'
        if aru is None or aen is None:
            sys.exit(f"на нынешней главной нет ответа {ak}")
        out.append(f'<details class="q glass"{" open" if i == 0 else ""}><summary>{t(qru, qen, qk)}</summary>'
                   f'<p>{t(aru, aen, ak)}</p></details>')
    return "\n      ".join(out)


def footer():
    soc_ru = [("/tg/", "telegram.svg", "Telegram"), ("/youtube/", "youtube.svg", "YouTube"), ("/vk-group/", "vk.svg", "VK"),
    # Discord stays out until Funky says so (Main 13.12); was ("/discord/", "/assets/home/discord-white.svg", "Discord").
              ("/dzen-channel/", "dzen.png", "Дзен"), ("https://github.com/FunkyPlay/FunkyLauncher", "github.svg", "GitHub")]
    # No English Telegram any more (Funky 13.12, via Main)
    soc_en = [("/discord/", "discord.svg", "Discord"),  # EN community: Discord, opens with launcher 0.2.0 (Main 22.12)
              ("/youtube-en/", "youtube.svg", "YouTube: Neon Nights"),
              # both English YouTube channels, as in the footer since 10.12 (commit 82d5160); Main 13.12
              ("/youtube-launcher/", "youtube.svg", "YouTube: launcher guides"),
              ("/ig-en/", "instagram.svg", "Instagram"), ("/tiktok-en/", "tiktok.svg", "TikTok"),
              ("https://github.com/FunkyPlay/FunkyLauncher", "github.svg", "GitHub")]

    def icons(lst):
        return "".join(f'<a href="{h}" aria-label="{E(n)}" title="{E(n)}"><img src="{i if i.startswith("/") else "/assets/v5/" + i}" alt="" width="20" height="20"></a>'
                       for h, i, n in lst)

    def col(lang):
        p = "/" if lang == "ru" else "/en/"
        if lang == "ru":
            help_ = [("Как установить", "/kak-postavit-sborku-modov/"), ("Частые вопросы", "/voprosy/"),
                     ("Как убрать моды", "/kak-udalit-mody/"), ("Поддержка", "https://t.me/FunkyLauncherBot")]
            proj = [("Моды и авторы", "/mod-authors/"), ("Новости", "/novosti/"), ("О проекте", "/o-proekte/"), ("Поддержать проект", "/podderzhat-proekt/"), ("Документы", "/legal.html")]
            h = ("Сборки", "Помощь", "Проект")
        else:
            help_ = [("How to install", "/en/how-to-install-a-modlist/"), ("FAQ", "/en/faq/"),
                     ("How to remove mods", "/en/how-to-remove-mods/"), ("Support", "mailto:support@funkylauncher.com")]
            proj = [("Mods and authors", "/en/mod-authors/"), ("News", "/en/news/"), ("About", "/en/about/"), ("Legal", "/legal.html")]
            h = ("Modlists", "Help", "Project")
        lists = [(n, f"{p}{s}/") for n, _, s in [("Neon Nights", 0, "neon-nights"), ("Runner Nights", 0, "runner-nights"), ("Nova Nights", 0, "nova-nights"),
                                                   ("Atomic Nights", 0, "atomic-nights"), ("GTA V", 0, "gta-v")]]
        cols = "".join(f'<div><h4>{E(hh)}</h4>' + "".join(f'<a href="{u}">{E(n)}</a>' for n, u in items) + "</div>"
                       for hh, items in zip(h, (lists, help_, proj)))
        soc = icons(soc_ru if lang == "ru" else soc_en)
        sub = ('<a href="mailto:support@funkylauncher.com">support@funkylauncher.com</a>'
               f'<a href="mailto:ads@funkylauncher.com">{"Сотрудничество" if lang == "ru" else "Partnerships"}</a>'
               f'<span>{"© 2026 FunkyPlay · FunkyPlay™ и Funky Launcher™ · Код: GPL-3.0 · Названия и логотип лицензией не передаются" if lang == "ru" else "© 2026 FunkyPlay · FunkyPlay™ and Funky Launcher™ · Code: GPL-3.0 · Names and logo are not covered by the license"}</span>')
        return (f'<div class="fg"><div><a class="flogo" href="{p}"><img src="/assets/brand/mark-128.png" alt="" width="38" height="38">Funky Launcher</a>'
                f'<div class="soc">{soc}</div></div>{cols}</div><div class="fsub">{sub}</div>')

    return (f'<footer class="hf"><div class="wrap"><div class="ru">{col("ru")}</div><div class="en">{col("en")}</div>'
            f'<p class="unof">{t("Моды принадлежат их авторам. Неофициальный фанатский проект.", "Mods belong to their authors. Unofficial fan project.")}</p>'
            '</div></footer>')


SCRIPT = """<script>
(function () {
  // language = page (/ is Russian, /en/ is English); the choice is remembered.
  // Only the Russian page redirects: an /en/ link always opens in English.
  var page = document.body.getAttribute('data-lang'), saved = null,
      q = new URLSearchParams(location.search).get('lang');
  try { saved = localStorage.getItem('fl-lang'); } catch (e) {}
  if (q === 'en' || q === 'ru') saved = q;
  if (!saved && !/bot|crawl|spider|slurp|preview/i.test(navigator.userAgent)) {
    var nav = (navigator.language || 'ru').slice(0, 2);
    saved = ['ru', 'uk', 'be', 'kk'].indexOf(nav) >= 0 ? 'ru' : 'en';
  }
  if (page === 'ru' && saved === 'en') { location.replace('/en/' + location.hash); return; }
  document.querySelectorAll('.sh-lang a').forEach(function (a) {
    a.addEventListener('click', function () { try { localStorage.setItem('fl-lang', page === 'ru' ? 'en' : 'ru'); } catch (e) {} });
  });
})();
</script>
<script src="/assets/support-chat.js" defer></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "0bbf324ca83440c693bdeb9b1338dcdc"}'></script><!-- End Cloudflare Web Analytics -->"""


def page():
    src, html_tag, head, ld = old_parts()
    hdr = f'<div class="ru">{chrome.header("ru", "/en/", "/")}</div><div class="en">{chrome.header("en", "/", "/en/")}</div>'
    body = f"""<main id="top">
  <section class="wrap hero">
    <div>
      <div class="kick">{t("Бесплатный лаунчер и сборки модов", "A free launcher and modlists", "hero.01")}</div>
      <h1>{t("Игры с модами.<br>Скачал, поставил, играешь.", "Games with mods.<br>Download, install, play.", "hero.02")}</h1>
      <p class="lead">{t("Выбери игру, поставь готовую сборку по шагам и играй. Лаунчер и сборки бесплатные.", "Pick a game, install a ready modlist step by step and play. The launcher and the modlists are free.", "hero.03")}</p>
      <div class="ctas"><a class="btn pri" href="/download/" data-h="download">{t("Скачать бесплатно", "Download free", "hero.04")}</a><a class="btn sec" href="#how">{t("Как это работает", "How it works")}</a></div>
      <p class="small">{t("Windows 10/11 · без установки · открытый код", "Windows 10/11 · no installation · open source", "hero.05")}<br>{t("Нужны сама игра и дополнения, указанные у сборки.", "You need the game itself and the DLC listed for the modlist.")}</p>
    </div>
    <div class="shot glass">{t('<img src="/assets/home/shot-home-ru.webp" data-i="shot-hero" alt="Funky Launcher: главная" width="1600" height="810">', '<img src="/assets/home/shot-home-en.webp" alt="Funky Launcher: home" width="1600" height="810">')}</div>
  </section>

  <section class="wrap" id="lists">
    <h2>{t("Четыре игры. Один лаунчер.", "Four games. One launcher.", "lists.02")}</h2>
    <div class="games">
      {tiles()}
    </div>
  </section>

  <section class="wrap" id="how">
    <h2>{t("Три шага до игры", "Three steps to the game", "how.02")}</h2>
    <div class="steps">
      <div class="step glass"><i>1</i><div><b>{t("Скачай лаунчер", "Download the launcher")}</b>{t("Один файл, устанавливать не нужно.", "One file, no installation needed.")}</div></div>
      <div class="step glass"><i>2</i><div><b>{t("Выбери сборку", "Pick a modlist")}</b>{t("Лаунчер проверит игру и место на диске.", "The launcher checks your game and disk space.")}</div></div>
      <div class="step glass"><i>3</i><div><b>{t("Нажми «Установить»", 'Press "Install"')}</b>{t("Потом «Играть». Вот и всё.", 'Then "Play". That\'s it.')}</div></div>
    </div>
  </section>

  <section class="wrap" id="mods">
    <div class="idea glass">
      <div><h3>{t("Моды видно заранее.<br>Лишнее выключаешь сам.", "See the mods first.<br>Turn off what you don't want.")}</h3>
        <p>{t("Ещё до установки открой список: у каждого мода автор и строка, что он делает. Не нравится мод, выключи его. Свои наборы можно сохранить и переключаться между ними.", "Open the list before you install: every mod has its author and one line on what it does. Don't like a mod? Turn it off. Save your own sets and switch between them.")}</p>
        <div class="links"><a class="ru" href="/neon-nights/">Моды Neon Nights ›</a><a class="en" href="/en/neon-nights/">Neon Nights mods ›</a><a class="ru" href="/mod-authors/">Авторы модов ›</a><a class="en" href="/en/mod-authors/">Mod authors ›</a></div></div>
      <div class="crop">{t('<img src="/assets/home/shot-mods-ru.webp" alt="Окно «Моды сборки» в лаунчере" width="1152" height="1112" loading="lazy">', '<img src="/assets/home/shot-mods-en.webp" alt="The modlist mods window in the launcher" width="1152" height="1112" loading="lazy">')}</div>
    </div>
  </section>

  <section class="wrap">
    <h2>{t("Честно и открыто", "Honest and open", "trust.02")}</h2>
    <div class="trust">
      <div class="tr glass"><b>{t("Открытый код", "Open source", "trust.03")}</b>{t("Код лаунчера лежит на GitHub, файл собирается из него на серверах GitHub.", "The launcher's code is on GitHub, and the file is built from it on GitHub's servers.", "trust.04")}</div>
      <div class="tr glass"><b>{t("Моды со страниц авторов", "Mods from the authors' pages", "trust.05")}</b>{t("Каждый мод скачивается со страницы своего автора.", "Each mod downloads from its author's own page.", "trust.06")}</div>
      <div class="tr glass"><b>{t("Чистая игра одной кнопкой", "A clean game in one click", "trust.07")}</b>{t("Кнопка «Вернуть чистую игру» убирает всё, что поставил лаунчер.", '"Restore clean game" removes everything the launcher added.', "trust.08")}</div>
      <div class="tr glass"><b>{t("Статистика только с разрешения", "Statistics only if you allow it", "trust.09")}</b>{t("Пока не разрешишь, статистика не отправляется. Аккаунтов нет.", "Statistics are not sent until you allow it. No accounts.", "trust.10")}</div>
    </div>
  </section>

  <section class="wrap" id="tools">
    <div class="tools glass">{t("Ещё в лаунчере, тоже бесплатно: «Потянет ли сборку?», бэкап сохранений, режим съёмки, игровой режим, Funky Плеер и Funky Скрин.", "Also in the launcher, free too: \"Can my PC run it?\", save backup, recording mode, game mode, Funky Player and Funky Screen.", "tools.01")}</div>
  </section>

  <!-- news:start -->
{news_block()}  <!-- news:end -->

  <section class="wrap" id="faq">
    <h2>{t("Частые вопросы", "Quick answers", "faq.01")}<a class="ru" href="/voprosy/">Все вопросы ›</a><a class="en" href="/en/faq/">All questions ›</a></h2>
    <div class="faq">
      {faq(src)}
    </div>
  </section>
</main>
"""
    hdr = hdr.replace('<span>Funky Launcher</span>', '<span>Funky <em>Launcher</em></span>')
    out = (f"<!DOCTYPE html>\n{html_tag}\n<head>\n{head}\n<style>\n{chrome.CSS}{CSS}</style>\n{ld}\n</head>\n"
           f'<body data-lang="ru">\n{hdr}\n{body}\n{footer()}\n\n{SCRIPT}\n</body>\n</html>\n')
    import ty  # stage 1 draft: «ты» and the hyphen fix (Main 11.12)
    return nodash(ty.apply_html_all(out))


def ty_all(p):
    import ty
    return ty.apply_html_all(p)


def main():
    ru = page()
    io.open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8", newline="\n").write(ru)
    sys.path.insert(0, r"C:\Dev\funkyadmin")
    from funkyadmin.en_page import make_en
    en = nodash(ty_all(make_en(ru)))
    io.open(os.path.join(ROOT, "en", "index.html"), "w", encoding="utf-8", newline="\n").write(en)
    print("главная собрана: index.html, en/index.html")


if __name__ == "__main__":
    main()
