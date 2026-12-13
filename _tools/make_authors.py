"""Build the "Mod authors" page: RU /mod-authors/, EN /en/mod-authors/ (style v5).
Run:  python _tools/make_authors.py <folder with the launcher's addons>   then  python _tools/make_sitemap.py
Same selection as the launcher's "Mod authors" (Views/AuthorsView.cs): base lists (*-main.json) + *-about.json.
Left out: hidden mods, mods marked adultOnNexus (Legal 01.12, condition 6: a page cannot ask for 18+),
authors who asked to be removed (HIDDEN). Names come only from the data: "authors" (split by hand), else "author".
No donation links, no badges, no photos (Funky 01.12; Legal "«Авторы модов» — показ всех авторов, вывод (01.12)").
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_modlists import ROOT, SITE, write  # noqa: E402,F401
import v5  # noqa: E402

GAMES = [("starfield", "Starfield", "SF"), ("fallout4", "Fallout 4", "FO4"), ("neon-nights", "Cyberpunk 2077", "CP")]  # Cyberpunk not first (Funky)
# Legal 02.12: lines that are not one clear name (they were not split by hand) stay off the page, like a removal request
HIDDEN = {"cdpr and me", "crash and many others", "dear modding fo4 and doubleyouc", "nox and mrbill61 - with tpmg",
          "haplessaccreditation ghostfc3s and tenhats", "brandoman neeher and cdante", "nova and friends",
          "downfallnemesis and the great community", "thuggysmurf recluse and formado721",
          "matilija with a special thanks for inspiration from ljtiger69 and derekm17x and jmpz11 and edgiestswing23 without which this wouldnt be possible"}
# and the nicknames removed on request, lower case, go here too (Legal: within 10 working days)
# Legal 02.12: 18+ is hidden by the "adult content" mark of the mod's Nexus page (public API, saved 02.12 in authors_adult.json;
# get_authors_adult.py before every rebuild; a mod that is not in the file is not shown) and, as a second net, by words in the name
ADULT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "authors_adult.json")
ADULT = json.load(open(ADULT_FILE, encoding="utf-8"))
ADULT_WORDS = re.compile(r"lingerie|nude|naked|nsfw|sex|porn|erotic|topless|strip|adult|обнаж|эрот", re.I)
TAIL = re.compile(r"\s+\d{3,6}(?:\s+v?[\w.]+)?\s+20\d\d$")  # "Name 30777 2.0.1 2026" -> "Name"
SLUG = "mod-authors"
# Main 13.12: the 0.1.30 site goes out with the authors page still closed to search, until Funky says otherwise.
# Set to "" to open it again (Funky 11.12 «да» via the Ideas Advisor, commit dbf138d).
ROBOTS = '<meta name="robots" content="noindex">\n'
# Legal 12.12 (Cyberpunk 2.51 beta, MIT terms): our own builds of RED4ext and Mod Settings are named with the author,
# the source repository and "unofficial build". Text: Copywriter 12.12, accepted by the Ideas Advisor.
OWN = {"ru": "В бете Neon Nights для игры 2.51 RED4ext и Mod Settings это неофициальная сборка FunkyPlay из открытого кода, не выпуск автора. "
             "RED4ext: автор WopsS, github.com/wopss/RED4ext (MIT). Mod Settings: автор Jack Humbert, github.com/jackhumbert/mod_settings (MIT).",
       "en": "In the Neon Nights beta for game 2.51, RED4ext and Mod Settings are an unofficial FunkyPlay build from open source code, not a release by the author. "
             "RED4ext: by WopsS, github.com/wopss/RED4ext (MIT). Mod Settings: by Jack Humbert, github.com/jackhumbert/mod_settings (MIT)."}
REPOS = ("github.com/wopss/RED4ext", "github.com/jackhumbert/mod_settings")


def own_line(lang):
    out = html.escape(OWN[lang])
    for r in REPOS:
        assert out.count(r) == 1, r
        out = out.replace(r, f'<a href="https://{r}" rel="noopener nofollow">{r}</a>')
    return f'<p class="fine">{out}</p>'

T = {
    "ru": {"title": "Авторы модов | Funky Launcher", "desc": "Авторы модов из сборок Funky Launcher: ник, игра, моды и ссылки на страницы модов.",
           "sub": "Авторы модов из наших сборок. Сборки стоят на их работе — спасибо им.", "all": "Все игры",
           "find": "Найти автора или мод", "none": "Никого не нашли.", "more": "Все моды автора", "page": "Страница автора ↗", "mod": "Страница мода ↗",
           "ask": "Это твой мод? Вопросы и просьбы убрать — support@funkylauncher.com",
           "fine": "Список составлен по модам из наших сборок. Присутствие в нём не означает, что автор сотрудничает с FunkyPlay "
                   "или одобряет лаунчер и сборки. Исправить или убрать запись: privacy@funkylauncher.com."},
    "en": {"title": "Mod authors | Funky Launcher", "desc": "Authors of the mods in the Funky Launcher modlists: name, game, mods and links to the mod pages.",
           "sub": "Mod authors from our modlists. The modlists stand on their work — thank you.", "all": "All games",
           "find": "Find an author or a mod", "none": "No one found.", "more": "All the author's mods", "page": "Author's page ↗", "mod": "Mod page ↗",
           "ask": "Is it your mod? Questions and removal requests — support@funkylauncher.com",
           "fine": "This list is based on the mods in our modlists. Being listed does not mean the author works with FunkyPlay "
                   "or endorses the launcher or the modlists. To correct or remove an entry: privacy@funkylauncher.com."},
}

CSS = """
h1 b { background: linear-gradient(90deg, var(--pink), var(--cyan)); -webkit-background-clip: text; background-clip: text; color: transparent; }
.bar { display: flex; flex-wrap: wrap; gap: 12px; margin: 26px 0 22px; }
.bar input { flex: 1 1 260px; min-width: 0; height: 46px; padding: 0 18px; border-radius: 999px; border: 1px solid var(--line); background: var(--card); color: var(--text); font: inherit; }
.bar input:focus-visible { outline: 3px solid var(--cyan); outline-offset: 2px; }
.chips { display: inline-flex; flex-wrap: wrap; background: rgba(255,255,255,.07); border-radius: 23px; padding: 4px; }
.chips button { border: 0; background: none; color: var(--muted); font-family: inherit; font-weight: 600; font-size: .9rem; line-height: 1; padding: 11px 16px; border-radius: 999px; cursor: pointer; }
.chips button[aria-pressed=true] { background: rgba(255,255,255,.16); color: var(--text); }
.au { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }
.au .card { padding: 20px 22px; display: flex; flex-direction: column; align-items: flex-start; }
.ask { color: var(--muted); font-size: .9rem; margin-top: 6px; }
.au h2 { font-size: 1.08rem; letter-spacing: -.01em; overflow-wrap: anywhere; }
.au .n { color: var(--muted); font-size: .82rem; margin: 2px 0 8px; }
.au ul { list-style: none; }
.au li { font-size: .9rem; margin-top: 6px; overflow-wrap: anywhere; }
.au li a { color: var(--text2); }
.au li i { font-style: normal; font-weight: 700; font-size: .7rem; color: var(--cyan); margin-right: 7px; }
.au summary { margin-top: 10px; font-size: .88rem; }
.au .pg { margin-top: auto; padding-top: 12px; font-size: .86rem; color: var(--muted); }
.au [hidden], .none[hidden] { display: none; }
@media (max-width: 960px) { .au { grid-template-columns: 1fr 1fr; } }
@media (max-width: 640px) { .au { grid-template-columns: minmax(0, 1fr); } .wrap { padding-left: 16px; padding-right: 16px; } }
"""

JS = """
(function () {
  var q = document.getElementById('q'), game = '', cards = [].slice.call(document.querySelectorAll('.au .card')), none = document.querySelector('.none');
  function run() {
    var s = q.value.trim().toLowerCase(), left = 0;
    cards.forEach(function (c) {
      var ok = (!game || c.dataset.g.indexOf(game) >= 0) && (!s || c.textContent.toLowerCase().indexOf(s) >= 0);
      c.hidden = !ok; if (ok) left++;
    });
    none.hidden = left > 0;
  }
  q.addEventListener('input', run);
  document.querySelectorAll('.chips button').forEach(function (b) {
    b.addEventListener('click', function () {
      game = b.dataset.g;
      document.querySelectorAll('.chips button').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      run();
    });
  });
})();
"""


def page_id(m, about):
    """"cyberpunk2077/11398" — the mod's page, as in authors_adult.json."""
    nx = m.get("nexus") or {}
    mod_id = about.get("nexusModId") or nx.get("modId")
    return f"{nx['game']}/{mod_id}" if mod_id and nx.get("game") else ""


def collect(folder):
    people = {}  # lower-case nick -> {"nick", "id", "mods": [(game, short, title, url)]}
    ok = set(ADULT["ok"])
    skipped = {"hidden": 0, "blocked": 0, "adult": 0, "no author": 0}
    for key, game, short in GAMES:
        load = lambda kind: json.load(open(os.path.join(folder, f"{key}-{kind}.json"), encoding="utf-8"))["mods"]  # noqa: E731
        about, seen = load("about"), set()
        for m in load("main"):
            f = m.get("modFolder", "")
            if not f or f.lower() in seen:
                continue
            seen.add(f.lower())
            if m.get("blocked"):  # taken out of the modlist (Nova 0.1.4: Facial Expression Enhancement, Funky 12.12)
                skipped["blocked"] += 1
                continue
            a = about.get(f, {})
            if a.get("hidden"):
                skipped["hidden"] += 1
                continue
            if page_id(m, a) not in ok or m.get("adultOnNexus") or ADULT_WORDS.search(f):
                skipped["adult"] += 1
                continue
            names = [x.strip() for x in a.get("authors") or ([a["author"]] if a.get("author") else []) if x.strip()]
            if not names:
                skipped["no author"] += 1
                continue
            title = m.get("displayName") or f
            title = title if isinstance(title, str) else title.get("en") or f
            title = TAIL.sub("", title).replace(" прическа", "").strip() or f  # two Neon folder names carry a Russian word
            nx = m.get("nexus") or {}
            mod_id = a.get("nexusModId") or nx.get("modId")
            url = f"https://www.nexusmods.com/{nx['game']}/mods/{mod_id}" if mod_id and nx.get("game") else ""
            for nick in names:
                if nick.lower() in HIDDEN:
                    continue
                p = people.setdefault(nick.lower(), {"nick": nick, "id": 0, "mods": []})
                if len(names) == 1 and a.get("authorId") and not p["id"]:
                    p["id"] = a["authorId"]
                if not any(x[0] == game and x[2] == title for x in p["mods"]):
                    p["mods"].append((game, short, title, url))
    out = sorted(people.values(), key=lambda p: (-len(p["mods"]), p["nick"].lower()))
    return out, len({(x[0], x[2]) for p in out for x in p["mods"]}), skipped


def plural(n, one, few, many):
    if n % 10 == 1 and n % 100 != 11:
        return one
    return few if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14 else many


def mods_word(lang, n):
    return ("mod" if n == 1 else "mods") if lang == "en" else plural(n, "мод", "мода", "модов")


def card(lang, p):
    e, t = html.escape, T[lang]

    def li(x):
        name = f'<a href="{e(x[3])}" rel="noopener nofollow">{e(x[2])}</a>' if x[3] else e(x[2])
        return f"<li><i>{x[1]}</i>{name}</li>"
    games = list(dict.fromkeys(x[0] for x in p["mods"]))
    rest = "".join(li(x) for x in p["mods"][3:])
    more = f'<details><summary class="more">{t["more"]}</summary><ul>{rest}</ul></details>' if rest else ""
    link = f'<a class="pg" href="https://www.nexusmods.com/users/{p["id"]}" rel="noopener nofollow">{t["page"]}</a>' if p["id"] else (
        f'<a class="pg" href="{e(p["mods"][0][3])}" rel="noopener nofollow">{t["mod"]}</a>' if p["mods"][0][3] else "")
    return (f'<article class="card" data-g="{e("|".join(games))}"><h2>{e(p["nick"])}</h2>'
            f'<p class="n">{len(p["mods"])} {mods_word(lang, len(p["mods"]))} · {e(", ".join(games))}</p>'
            f'<ul>{"".join(li(x) for x in p["mods"][:3])}</ul>{more}{link}</article>')


def page(lang, people, total):
    e, t = html.escape, T[lang]
    url = f"{SITE}/{SLUG}/" if lang == "ru" else f"{SITE}/en/{SLUG}/"
    other = f"/en/{SLUG}/" if lang == "ru" else f"/{SLUG}/"
    home, n = ("/" if lang == "ru" else "/en/"), len(people)
    if lang == "ru":
        h1 = f'<b>{total}</b> {mods_word(lang, total)} от <b>{n}</b> {"автора" if n % 10 == 1 and n % 100 != 11 else "авторов"}'
    else:
        h1 = f'<b>{total}</b> {mods_word(lang, total)} by <b>{n}</b> {"author" if n == 1 else "authors"}'
    chips = f'<button type="button" data-g="" aria-pressed="true">{t["all"]}</button>' + "".join(
        f'<button type="button" data-g="{e(g)}" aria-pressed="false">{e(g)}</button>' for _, g, _ in GAMES)
    cards = "\n".join(card(lang, p) for p in people)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
{ROBOTS}<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ru" href="{SITE}/{SLUG}/">
<link rel="alternate" hreflang="en" href="{SITE}/en/{SLUG}/">
<link rel="alternate" hreflang="x-default" href="{SITE}/en/{SLUG}/">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(t['title'])}">
<meta property="og:description" content="{e(t['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-{'en' if lang == 'en' else 'ru'}.jpg">
<meta property="og:locale" content="{'ru_RU' if lang == 'ru' else 'en_US'}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
{v5.FONTS}
<style>
{v5.CSS}{CSS}</style>
</head>
<body>
{v5.top(lang, home, other)}
<main class="wrap">
  <h1>{h1}</h1>
  <p class="lead">{e(t['sub'])}</p>
  <p class="ask">{e(t['ask']).replace("support@funkylauncher.com", '<a href="mailto:support@funkylauncher.com">support@funkylauncher.com</a>')}</p>
  <div class="bar"><input id="q" type="search" placeholder="{e(t['find'])}" aria-label="{e(t['find'])}"><div class="chips">{chips}</div></div>
  <div class="au">
{cards}
  </div>
  <p class="none lead" hidden>{e(t['none'])}</p>
</main>
<footer class="wrap v5">{own_line(lang)}<p class="fine">{e(t['fine'])}</p></footer>
<script>{JS}</script>
<script src="/assets/support-chat.js" defer></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "0bbf324ca83440c693bdeb9b1338dcdc"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("нужна папка addons лаунчера")
    people, total, skipped = collect(sys.argv[1])
    write(f"{SLUG}/index.html", page("ru", people, total))
    write(f"en/{SLUG}/index.html", page("en", people, total))
    print(f"модов {total}, авторов {len(people)}, пропущено: {skipped}")
