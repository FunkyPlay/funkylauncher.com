"""Stage 1 draft: the instructions and crash pages say «ты» (Копирайтер 11.12, approved by the Ideas Advisor).
Until the stage goes live the pairs are applied at build time in this branch only; on release day they go into the
source texts and this file is removed."""
import html, os, re

SRC = os.path.expanduser(r"~\OneDrive\Рабочий стол\CLAUDE\Моддинг\Контент\Сайт — инструкции на «ты» (Копирайтер, 11.12).md")


def pairs():
    out, page = {}, None
    text = open(SRC, encoding="utf-8").read()
    for line in text.splitlines():
        m = re.match(r"## .*\((/[^)]+/)\)", line)
        if m:
            page = m.group(1).strip("/"); out.setdefault(page, []); continue
        m = re.match(r"\s*\d+\.\s*было:\s*(.*)$", line)
        if m and page:
            out[page].append([m.group(1).strip(), None]); continue
        m = re.match(r"\s*стало:\s*(.*)$", line)
        if m and page and out[page] and out[page][-1][1] is None:
            out[page][-1][1] = m.group(1).strip()
    return out


TRANSFORMS = [lambda s: s, lambda s: html.escape(s, quote=False),
              lambda s: s.replace(" - ", "&nbsp;- "), lambda s: html.escape(s, quote=False).replace(" - ", "&nbsp;- "),
              lambda s: s.replace(" — ", "&nbsp;- ").replace(" - ", "&nbsp;- "),
              lambda s: s.replace(" - ", " — "), lambda s: html.escape(s, quote=False).replace(" - ", " — "),
              lambda s: html.escape(s).replace(" - ", "&nbsp;- "), lambda s: html.escape(s).replace(" - ", " — "),
              lambda s: html.escape(s)]
MISSES = []


def apply(rel, page):
    slug = rel.replace("\\", "/").split("/")[0]
    for old, new in pairs().get(slug, []):
        for t in TRANSFORMS:
            if t(old) in page:
                page = page.replace(t(old), t(new)); break
        else:
            MISSES.append((slug, old[:80]))
    return page


def apply_source(md):
    """Apply all pairs to the source text of the articles (before it becomes HTML). Returns (text, misses)."""
    miss = []
    ts = [lambda x: x, lambda x: x.replace(" - ", "\u00a0- "), lambda x: x.replace("\u00a0- ", " — ").replace(" - ", " — "),
          lambda x: x.replace(" - ", " — ")]
    allp = sorted(((s, o, n) for s, prs in pairs().items() for o, n in prs), key=lambda x: -len(x[1]))  # longest first
    for slug, old, new in allp:
        if True:
            for t in ts:
                if t(old) in md:
                    md = md.replace(t(old), t(new)); break
            else:
                miss.append((slug, old))
    return md, miss


SRC2 = os.path.expanduser(r"~\OneDrive\Рабочий стол\CLAUDE\Моддинг\Контент\Сайт — «ты» на остальных страницах (Сайт, 11.12).md")


def pairs2():
    out, cur = [], None
    for line in open(SRC2, encoding="utf-8").read().splitlines():
        m = re.match(r"\s*\d+\.\s*было:\s*(.*)$", line)
        if m:
            cur = [m.group(1).strip(), None]; out.append(cur); continue
        m = re.match(r"\s*стало:\s*(.*)$", line)
        if m and cur and cur[1] is None:
            cur[1] = m.group(1).strip()
    return [p for p in out if p[1]]


SRC3 = SRC2.replace("«ты» на остальных страницах", "дефис вместо тире")


def pairs3():
    """Stage 1 draft: ' - ' between words -> comma, colon or full stop (Main 11.12). Not legal.html, not /mod-authors/."""
    keep = SRC2
    try:
        globals()["SRC2"] = SRC3
        return pairs2()
    finally:
        globals()["SRC2"] = keep


RAW3 = [("</b>&nbsp;- ", "</b>: "), ("</b> — ", "</b>: "), ("</b> - ", "</b>: "),
        ("@FunkyLauncherBot</a>&nbsp;- ", "@FunkyLauncherBot</a>, "),
        ("</a>)&nbsp;- стороннее", "</a>): стороннее"), ("</a>) - стороннее", "</a>): стороннее"),
        ("Новости о модах и играх&nbsp;- в Telegram", "Новости о модах и играх в Telegram"),
        ("Свежие новости о модах и играх&nbsp;- каждый день", "Свежие новости о модах и играх каждый день"),
        ("Подробнее&nbsp;- в ", "Подробнее в "), ("одробно&nbsp;- на странице", "одробно на странице"),
        ("при поломке&nbsp;- в Telegram", "при поломке: в Telegram")]
# Applied last, after the text pairs (they still hold the old count). Atomic Nights 0.1.6 passport (Fallout 4 12.12): 230 mods in the base, write «230» (Copywriter 13.12, was «230+»); 244 is the launcher record count, not for people
COUNTS = [("170+ модов", "230 модов"), ("170+ mods", "230 mods"), ("180+ модов", "230 модов"), ("180+ mods", "230 mods"),
          ("230+ модов", "230 модов"), ("230+ mods", "230 mods")]


def apply_html_all(page):
    """Stage 1 draft: the rest of the Russian pages on «ты» (Main 11.12) and the hyphen fix. Applied to built HTML of every page."""
    pp = pairs2()
    canon = re.search(r'rel="canonical" href="([^"]*)"', page)
    if not (canon and ("mod-authors" in canon.group(1) or "legal" in canon.group(1))):
        pp = pp + pairs3()
        for a, b in RAW3:  # hyphens right after a tag: «<b>Neon Nights</b> - сборка» etc.
            page = page.replace(a, b)
    for old, new in sorted(pp, key=lambda x: -len(x[0])):
        for t in TRANSFORMS:
            if t(old) in page:
                page = page.replace(t(old), t(new))
    for a, b in COUNTS:
        page = page.replace(a, b)
    return page
