"""Build the GTA V modlist page: /gta-v/ and /en/gta-v/.
Text: Моддинг\\Сайт\\Страница GTA V — лаунчер 0.2.1 (Сайт, как внесено, 25.12).md  (Copywriter, checked by Legal).
Run:  python _tools/make_gta.py [file]
Same look as the other modlist pages (make_modlists.page), plus small headings for the questions.
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_modlists as M  # noqa: E402

SRC = os.path.expanduser(r"~\OneDrive\Рабочий стол\CLAUDE\Моддинг\Сайт\Страница GTA V — лаунчер 0.2.1 (Сайт, как внесено, 25.12).md")
SLUG, NAME, GAME, IMG = "gta-v", "GTA V Enhanced", "Grand Theft Auto V Enhanced", "ml-gta.jpg"  # frame from Design 02.12
KEYS = {"ru": ("Заголовок вкладки", "Описание", "Бейдж", "Подзаголовок", "Под кнопкой", "Мелко", "Другие сборки"),
        "en": ("Tab title", "Description", "Badge", "Subtitle", "Under the button", "Fine print", "Other modlists")}


def section(md, tag):
    m = re.search(rf"^## {tag}\s*$(.*?)(?=^---\s*$|\Z)", md, re.M | re.S)
    if not m:
        sys.exit(f"нет раздела ## {tag}")
    return m.group(1)


def field(text, key):
    m = re.search(rf"^{re.escape(key)}:\s*(.+)$", text, re.M)
    if not m:
        sys.exit(f"нет строки «{key}:»")
    return m.group(1).strip()


def body_html(text, lang):
    title, desc, badge, sub, under, fine, other = KEYS[lang]
    out, ul = [], False
    start = text.index("\n", text.index("\n# ") + 1)  # after "# GTA V Enhanced"
    for raw in text[start:].splitlines():
        line = M.clean(raw)
        if not line or re.match(rf"^({sub}|{other}|Кнопка|Button):", line):
            continue
        if line.startswith("- "):
            if not ul:
                out.append("  <ul>")
                ul = True
            out.append(f"    <li>{M.inline(line[2:])}</li>")
            continue
        if ul:
            out.append("  </ul>")
            ul = False
        if line.startswith("### "):
            out.append(f"  <h3>{html.escape(line[4:])}</h3>")
        elif line.startswith("## "):
            out.append(f"  <h2>{html.escape(line[3:])}</h2>")
        elif line.startswith(f"{under}:"):
            continue
        elif line.startswith(f"{fine}:"):
            out.append(f'  <p class="small">{M.inline(line[len(fine) + 1:].strip())}</p>')
        else:
            out.append(f"  <p>{M.inline(line)}</p>")
    if ul:
        out.append("  </ul>")
    return "\n".join(out)


def build(md):
    for lang, tag in (("ru", "RU"), ("en", "EN")):
        t = section(md, tag)
        title, desc, badge, sub, under, *_ = (field(t, k) if k not in ("Мелко", "Fine print", "Другие сборки", "Other modlists") else None
                                              for k in KEYS[lang])
        u = M.UI[lang]
        page = M.page(lang, SLUG, NAME, GAME, IMG, desc, "")
        e = html.escape
        # page() renders an empty body; put ours in, with the download button after the first paragraph
        body = body_html(t, lang)
        cta = (f'  <div class="cta"><a class="btn" href="{u["btn_href"]}">{e(u["btn"])}</a>\n'
               f'  <p class="free">{e(under)}</p></div>')
        body = body.replace("  <h2>", cta + "\n  <h2>", 1)
        page = re.sub(r'  <div class="cta">.*?</div>\n', lambda m: body + "\n", page, count=1, flags=re.S)
        page = page.replace(f"<title>{e(u['title'].format(n=NAME, g=GAME))}</title>", f"<title>{e(title)}</title>")
        page = page.replace(f'content="{e(u["title"].format(n=NAME, g=GAME))}"', f'content="{e(title)}"')
        page = page.replace(f'<div class="badge">{e(u["badge"])}</div>', f'<div class="badge">{e(badge)}</div>')
        page = page.replace(f'<p class="sub">{e(u["sub"].format(g=GAME))}</p>', f'<p class="sub">{e(sub)}</p>')
        page = page.replace(f'alt="{e(NAME)} — {e(GAME)}" width="1600" height="900"', f'alt="" width="1600" height="900"')
        page = page.replace(".small {", "h3 { font-size: 1.05rem; margin: 1.1rem 0 .3rem; }\n.small {", 1)
        page = page.replace("http://www.dev-c.com/", "https://www.dev-c.com/")
        M.write(f"{SLUG}/index.html" if lang == "ru" else f"en/{SLUG}/index.html", page)


if __name__ == "__main__":
    build(open(sys.argv[1] if len(sys.argv) > 1 else SRC, encoding="utf-8-sig").read())
