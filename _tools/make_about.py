"""Build the "About the project" page: RU /o-proekte/, EN /en/about/ (style v5).
Run:  python _tools/make_about.py   then  python _tools/make_sitemap.py
Content = the launcher's "About" screen (style-v5 branch, Views/AboutView.cs), text by the Copywriter
("Контент\\Страница «О проекте» — RU и EN (27.11).md"), what goes in — Design 01.12 (agreed with Funky: "Сайт пусть делает"):
character sheet, "Hi! I'm Funky", three side quests (Follow; Rate the modlist — RU only, PlayGround pages;
Share a moment -> the bot's clip mode + Terms /legal.html#clips), no "Feedback", no donation.
"""
import html
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_modlists import ROOT, SITE, write  # noqa: E402
import v5  # noqa: E402

CLIP = "https://t.me/FunkyLauncherBot?start=clip"
SLUG = {"ru": "o-proekte", "en": "en/about"}
FOLLOW = {
    "ru": [("telegram", "Telegram", "https://t.me/FunkyPlayTV"), ("youtube", "YouTube", "https://www.youtube.com/@FunkyPlayTV"),
           ("vk", "VK", "https://vk.ru/club243387744"), ("dzen", "Дзен", "https://dzen.ru/id/6afccd95afaa4c74b7261442")],
    "en": [("telegram", "Telegram", "https://t.me/FunkyLauncher"), ("youtube", "Cyberpunk Neon Nights by Funky: the modlist", "https://www.youtube.com/@FunkyNeonNights", "Neon Nights"),
           ("youtube", "Funky Launcher: guides", "https://www.youtube.com/@FunkyLauncher", "Launcher"),
           ("instagram", "Instagram", "https://www.instagram.com/funkyneonnights/"),
           ("tiktok", "TikTok", "https://www.tiktok.com/@fynkyplaytv"),  # 10.12: new nickname from Social
           ("facebook", "Facebook", "https://www.facebook.com/profile.php?id=61596649450026")],
}
RATES = [  # quest 2, RU only (Design 01.12): the PlayGround pages, games in the home order
    ("Starfield · Nova Nights", "https://www.playground.ru/starfield/file/starfield_nova_nights_sborka_iz_380_modov-1891781"),
    ("Fallout 4 · Atomic Nights", "https://www.playground.ru/fallout_4/file/fallout_4_sborka_modov_atomic_nights_v_stile_vanilla-1891780"),
    ("Cyberpunk 2077 · Neon Nights", "https://www.playground.ru/cyberpunk_2077/file/cyberpunk_2077_bolshaya_sborka_iz_400_modov_neon_nights_0_1_3-1891778"),
]

T = {
    "ru": {
        "title": "О проекте FunkyPlay — кто делает Funky Launcher и сборки модов",
        "desc": "FunkyPlay — бесплатный Funky Launcher и сборки модов, которые делает один человек. Как помочь проекту.",
        "h1": "Кто за этим стоит", "lead": "Проект делает один человек. Поэтому честно: стабильность — это долго.",
        "k1": "Уровень 1 · Досье персонажа", "cls": "сборщик модов",
        "rows": [("Отряд", "соло, в помощниках — нейросети и бот поддержки"),
                 ("Локации", "Starfield · Fallout 4 · Cyberpunk 2077 · GTA V"),
                 ("Главный квест", "чтобы моды ставились без мучений и игра не падала"),
                 ("Цена", "лаунчер и сборки бесплатные")],
        "k2": "Уровень 2 · Что это такое", "hi": "Привет! Я Funky",
        "p": ["FunkyPlay — это бесплатный Funky Launcher и сборки модов. Знакомая история: игра пройдена, хочется нового, а вечер уходит на инструкции и «мод для мода». Чтобы убрать эту волокиту, и нужен лаунчер: скачать, установить, играть.",
              "Моды делают их авторы — им спасибо. Моя работа — собрать моды вместе, подружить между собой и проверить в игре."],
        "more": "Читать дальше", "less": "Свернуть", "more_p": "Всё это делается в одиночку, поэтому на стабильность уходит много времени: поставить, проверить, найти, что падает, поправить и проверить снова. Нейросети помогают с роликами (голос и музыка), текстами и кодом — так больше времени остаётся на сборки.",
        "k3": "Уровень 3 · Каждый день",
        "daily": ["Работаю над сборками и лаунчером: чиню вылеты, обновляю моды, добавляю новое.",
                  "Разбираем каждое обращение и стараемся помочь. Если причина в сборке или лаунчере, стараемся исправить это в обновлении.",
                  "На частые вопросы в боте может отвечать ИИ-помощник, остальное разбираем по очереди."],
        "qh": "Побочные квесты: как помочь проекту", "qlead": "Платить за это не нужно.", "quest": "Квест",
        "q1": ("Подпишись", "С каждой подпиской проекту легче расти. А ты не пропустишь обновления."),
        "site": "Сайт", "star": "поставь звезду",
        "q2": ("Оцени сборку там, где скачал", "Оценка и пара слов на странице сборки помогают другим игрокам её найти."),
        "page": "Страница сборки ↗",
        "q3": ("Поделись моментом", "Есть красивый кадр или смешной случай из игры? Пришли клип или снимок в @FunkyLauncherBot с подписью «в ролик». Бот сначала покажет условия: пока ты не нажмёшь «Согласен(на)», файл мы не сохраняем и не используем. Хочешь, чтобы тебя подписали, добавь в подпись «ник: …». Понравившийся клип может попасть в наше видео или пост."),
        "send": "Отправить клип", "small": "Условия коротко: запись твоя и тебе есть 18 лет; ты бесплатно разрешаешь FunkyPlay показывать её в своих роликах и постах (YouTube, Telegram и другие наши страницы), обрезать и монтировать, даже если ролик приносит доход. Без личных данных, чужих ников и голосов, переписок, чужой музыки и 18+. Неотобранный клип удаляется через 90 дней, отобранное и согласие храним, пока используем. Хочешь отозвать — напиши боту «убери мой клип» или на privacy@funkylauncher.com. Подробнее — в ", "terms": "политике конфиденциальности",
        "terms_href": "/legal.html#clips",
        "bye": "Спасибо, что пробуешь, пишешь и ждёшь обновления. Увидимся в игре!",
        "dl": "Скачать Funky Launcher", "dl_href": "/download/",
        "fine": "Funky Launcher — независимая неофициальная программа, сборки — фанатские. Они не одобрены и не поддерживаются CD PROJEKT RED, Bethesda Game Studios, Bethesda Softworks, ZeniMax Media, Rockstar Games, Take-Two Interactive, Nexus Mods и Wabbajack. Названия игр и товарные знаки принадлежат их владельцам. Моды принадлежат их авторам.",
    },
    "en": {
        "title": "About FunkyPlay — who makes Funky Launcher and the modlists",
        "desc": "FunkyPlay is the free Funky Launcher and modlists made by one person. How to help the project.",
        "h1": "Who's behind this", "lead": "One person makes this project. So, honestly: stability takes time.",
        "k1": "Level 1 · Character sheet", "cls": "modlist builder",
        "rows": [("Party", "solo, with AI tools and a support bot as helpers"),
                 ("Locations", "Starfield · Fallout 4 · Cyberpunk 2077 · GTA V"),
                 ("Main quest", "mods that install without pain and a game that doesn't crash"),
                 ("Price", "the launcher and the modlists are free")],
        "k2": "Level 2 · What this is", "hi": "Hi! I'm Funky",
        "p": ["FunkyPlay is the free Funky Launcher and modlists. You know the story: the game is finished, you want something new, and the whole evening goes into guides and \"a mod for a mod\". The launcher is there to cut that hassle: download, install, play.",
              "Mods are made by their authors — thanks to them. My job is to put the mods together, make them get along and test them in the game."],
        "more": "Read more", "less": "Show less", "more_p": "I do all of this alone, so stability takes a lot of time: install, test, find what crashes, fix it and test again. AI helps with the videos (voice and music), texts and code, which leaves more time for the modlists.",
        "k3": "Level 3 · Every day",
        "daily": ["I work on the modlists and the launcher: fixing crashes, updating mods, adding new things.",
                  "We look into every request and try to help. If the cause is in a modlist or the launcher, we try to fix it in an update.",
                  "Common questions in the bot may be answered by an AI assistant; we get to the rest in turn."],
        "qh": "Side quests: how to help the project", "qlead": "None of these cost money.", "quest": "Quest",
        "q1": ("Follow", "Every follower helps the project grow. And you won't miss updates."),
        "site": "Website", "star": "give it a star",
        "q3": ("Share a moment", "Got a beautiful shot or a funny moment from the game? Send a clip or a screenshot to @FunkyLauncherBot captioned \"for the video\". The bot shows the terms first: until you press \"I agree\", we do not save or use the file. Want to be credited? Add \"nick: …\" to the caption. A clip we like may end up in our video or post."),
        "send": "Send a clip", "small": "The terms in short: you recorded it yourself and you are 18 or older; you allow FunkyPlay, free of charge, to show it in its videos and posts (YouTube, Telegram and our other pages) and to trim and edit it, even if a video earns money. No personal data, other people's names or voices, chats, third-party music or adult content. A clip we do not select is deleted after 90 days; selected material and your consent are kept while we use them. Want to withdraw? Send the bot \"remove my clip\" or write to privacy@funkylauncher.com. Details: ", "terms": "privacy policy",
        "terms_href": "/legal.html#clips-en",
        "bye": "Thanks for trying, writing and waiting for updates. See you in the game!",
        "dl": "Download Funky Launcher", "dl_href": "/en/download/",
        "fine": "Funky Launcher is an independent, unofficial app; the modlists are fan-made. They are not approved or endorsed by CD PROJEKT RED, Bethesda Game Studios, Bethesda Softworks, ZeniMax Media, Rockstar Games, Take-Two Interactive, Nexus Mods or Wabbajack. All game names and trademarks belong to their owners. Mods belong to their authors.",
    },
}

CSS = """main { padding: 18px 0 10px; }
.grid2 { display: grid; grid-template-columns: 1fr 1.25fr; gap: 18px; margin-top: 26px; align-items: start; }
.hero { display: flex; align-items: center; gap: 16px; margin-bottom: 8px; }
.hero img { width: 76px; height: 76px; border-radius: 18px; border: 1px solid rgba(255,63,210,.5); }
.hero b { display: block; font: 700 1.9rem/1.1 "Segoe UI Variable Display", "Segoe UI", system-ui, sans-serif; letter-spacing: -.02em; }
.hero span { color: var(--cyan); font-weight: 600; }
.rows div { display: flex; gap: 16px; justify-content: space-between; padding: 11px 0; border-top: 1px solid var(--line); }
.rows dt { color: var(--muted); flex: none; }
.rows dd { text-align: right; color: var(--text2); }
.card h3 { font-size: 1.3rem; margin-bottom: 10px; }
.card p { color: var(--text2); margin: 0 0 12px; }
.daily { margin: 6px 0 10px 1.1rem; color: var(--text2); }
.daily li { margin: 6px 0; }
details[open] > .more .o { display: none; } details:not([open]) > .more .c { display: none; }
.qs { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; margin-top: 18px; }
.qs.two { grid-template-columns: repeat(2, 1fr); }
.q { display: flex; flex-direction: column; }
.q .grow { flex: 1; }
.q h3 { font-size: 1.2rem; margin-bottom: 8px; }
.icons { display: flex; flex-wrap: wrap; gap: 12px; margin: 6px 0 16px; }
.icons a { width: 50px; height: 50px; border-radius: 50%; background: rgba(255,255,255,.08); display: grid; place-items: center; }
.icons a:hover { background: rgba(255,255,255,.14); }
.icons img { width: 26px; height: 26px; }
.icons img.round { border-radius: 50%; }
.icons.capped { row-gap: 30px; margin-bottom: 30px; }  /* 10.12 Design: small captions under the two YouTube icons */
.icons a { position: relative; }
.icons .cap { position: absolute; top: 100%; left: 50%; transform: translateX(-50%); margin-top: 4px; font-size: .72rem; line-height: 1.2; color: var(--muted); white-space: nowrap; }
.sub { border-top: 1px solid var(--line); padding-top: 14px; color: var(--muted); font-size: .95rem; }
.sub a { font-weight: 600; }
.pick { position: relative; }
.pick ul { list-style: none; margin-top: 10px; background: var(--card2); border: 1px solid var(--line); border-radius: 16px; padding: 6px; }
.pick li a { display: block; padding: 9px 12px; border-radius: 10px; color: var(--text); }
.pick li a:hover { background: rgba(255,255,255,.08); text-decoration: none; }
.small { color: var(--muted); font-size: .82rem; margin-top: 12px; }
.bye { font-weight: 600; margin: 30px 0 14px; }
.bye a { margin-left: 6px; }
@media (max-width: 900px) { .grid2, .qs, .qs.two { grid-template-columns: 1fr; } }
@media (max-width: 560px) { .card { padding: 20px; border-radius: 22px; } .rows div { flex-direction: column; gap: 2px; } .rows dd { text-align: left; } }
"""


def icon(name: str) -> str:
    if name == "dzen":
        return '<img class="round" src="/assets/v5/dzen.png" alt="" width="26" height="26">'
    return f'<img src="/assets/v5/{name}.svg" alt="" width="26" height="26">'


def page(lang: str) -> str:
    t, e = T[lang], html.escape
    url = f"{SITE}/{SLUG[lang]}/"
    home = "/" if lang == "ru" else "/en/"
    other = f"/{SLUG['en' if lang == 'ru' else 'ru']}/"
    rows = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in t["rows"])
    daily = "".join(f"<li>{e(x)}</li>" for x in t["daily"])
    icons = "".join(f'<a href="{e(f[2])}" rel="noopener" title="{e(f[1])}" aria-label="{e(f[1])}">{icon(f[0])}'
                    + (f'<span class="cap" aria-hidden="true">{e(f[3])}</span>' if len(f) > 3 else "") + "</a>" for f in FOLLOW[lang])
    capped = " capped" if any(len(f) > 3 for f in FOLLOW[lang]) else ""
    quests = [f"""<article class="card q"><div class="kick">{t['quest']} 1</div><h3>{e(t['q1'][0])}</h3>
      <p class="grow">{e(t['q1'][1])}</p>
      <div class="icons{capped}">{icons}</div>
      <p class="sub"><a href="{home}">{t['site']}</a> · <a href="https://github.com/FunkyPlay/FunkyLauncher" rel="noopener">GitHub</a> ⭐ {t['star']}</p></article>"""]
    if "q2" in t:
        links = "".join(f'<li><a href="{e(u)}" rel="noopener">{e(n)}</a></li>' for n, u in RATES)
        quests.append(f"""<article class="card q"><div class="kick">{t['quest']} {len(quests) + 1}</div><h3>{e(t['q2'][0])}</h3>
      <p class="grow">{e(t['q2'][1])}</p>
      <details class="pick"><summary class="btn2">{e(t['page'])}</summary><ul>{links}</ul></details></article>""")
    quests.append(f"""<article class="card q special"><div class="kick">{t['quest']} {len(quests) + 1}</div><h3>{e(t['q3'][0])}</h3>
      <p class="grow">{e(t['q3'][1])}</p>
      <div><a class="btn" href="{CLIP}" rel="noopener">{e(t['send'])}</a>
      <p class="small">{e(t['small'])}<a href="{t['terms_href']}">{e(t['terms'])}</a>.</p></div></article>""")
    ld = {"@context": "https://schema.org", "@type": "AboutPage", "name": t["title"], "description": t["desc"], "url": url,
          "inLanguage": lang, "publisher": {"@type": "Organization", "name": "FunkyPlay", "url": SITE + "/",
                                            "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/icon.png"}}}
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ru" href="{SITE}/{SLUG['ru']}/">
<link rel="alternate" hreflang="en" href="{SITE}/{SLUG['en']}/">
<link rel="alternate" hreflang="x-default" href="{SITE}/{SLUG['en']}/">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(t['title'])}">
<meta property="og:description" content="{e(t['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-{'en' if lang == 'en' else 'ru'}.jpg">
<meta property="og:locale" content="{'ru_RU' if lang == 'ru' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#060609">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
{v5.FONTS}
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False)}
</script>
<style>
{v5.CSS}{CSS}</style>
</head>
<body>
{v5.top(lang, home, other)}
<main class="wrap">
  <h1>{e(t['h1'])}</h1>
  <p class="lead">{e(t['lead'])}</p>
  <div class="grid2">
    <section class="card special">
      <div class="kick">{e(t['k1'])}</div>
      <div class="hero"><img src="/assets/v5/icon-tile.png" alt="" width="76" height="76"><div><b>Funky</b><span>{e(t['cls'])}</span></div></div>
      <dl class="rows">{rows}</dl>
    </section>
    <section class="card">
      <div class="kick">{e(t['k2'])}</div>
      <h3>{e(t['hi'])}</h3>
      {''.join(f'<p>{e(x)}</p>' for x in t['p'])}
      <details><summary class="more"><span class="o">{e(t['more'])} ▾</span><span class="c">{e(t["less"])} ▴</span></summary>
        <p>{e(t['more_p'])}</p>
        <div class="kick" style="margin-top:16px">{e(t['k3'])}</div>
        <ul class="daily">{daily}</ul>
      </details>
    </section>
  </div>
  <h2 style="margin-top:44px">{e(t['qh'])}</h2>
  <p class="lead" style="margin-top:4px">{e(t['qlead'])}</p>
  <div class="qs{'' if len(quests) == 3 else ' two'}">
    {chr(10).join(quests)}
  </div>
  <p class="bye">{e(t['bye'])} <a href="{t['dl_href']}">{e(t['dl'])} ›</a></p>
</main>
<footer class="wrap v5"><p class="fine">{e(t['fine'])}</p></footer>
<script src="/assets/support-chat.js" defer></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "0bbf324ca83440c693bdeb9b1338dcdc"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""


if __name__ == "__main__":
    for lang in ("ru", "en"):
        write(f"{SLUG[lang]}/index.html", page(lang))
