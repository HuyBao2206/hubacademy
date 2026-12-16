"""Static publishing for HUB Academy. Run with Python 3.11+ from the project root."""
import json
import re
import shutil
import subprocess
import tomllib
from html import escape as esc, unescape
from html.parser import HTMLParser
from pathlib import Path
from string import Template
from urllib.parse import unquote, urlsplit

from components import block

CONTENT, SITE, OUT = Path("content"), Path("site"), Path("dist")
PANDOC = shutil.which("pandoc")
if not PANDOC:
    import pypandoc
    PANDOC = pypandoc.get_pandoc_path()


def read(path):
    return path.read_text(encoding="utf-8")


def plain(html):
    return " ".join(unescape(re.sub("<[^>]*>", " ", html)).split())


def catalog():
    entries = {}
    for path in sorted(CONTENT.rglob("*")):
        if not path.is_file():
            continue
        slug, _, suffix = path.name.partition(".")
        if suffix not in ("field.toml", "topic.toml", "md"):
            continue
        if not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", slug) or slug in entries:
            raise ValueError(f"Slug trùng hoặc không hợp lệ: {path}")
        meta = read(path)
        kind = suffix.split(".")[0]
        body = ""
        if kind == "md":
            start, meta, body = meta.split("+++", 2)
            if start.strip() or not body.strip():
                raise ValueError(path)
            kind = "lesson"
        row = tomllib.loads(meta)
        for k in ("title", "summary"):
            if not row[k].strip():
                raise ValueError(f"{path}: {k}")
        entries[slug] = dict(row, id=slug, kind=kind, url=slug+".html", body=body)
    return sorted(entries.values(), key=lambda x: (x.get("order", 9999), x["id"]))


def render_lesson(row):
    blocks, terms = [], []

    def replace(match):
        blocks.append(block(tomllib.loads(match[1]), terms))
        return f"\n\nHUBBLOCK{len(blocks)}END\n\n"

    text = re.sub(r"^```hub[ \t]*\n(.*?)^```[ \t]*$", replace, row["body"], flags=re.M | re.S)
    if "```hub" in text:
        raise ValueError("Khối hub chưa đóng")
    result = subprocess.run([PANDOC, "-f", "markdown-raw_html-raw_tex+ascii_identifiers",
                             "-t", "html5", "--wrap=none", "--mathml", "--fail-if-warnings"],
                            input=text, capture_output=True, encoding="utf-8")
    if result.returncode:
        raise ValueError(result.stderr)
    html = result.stdout
    for i, fragment in enumerate(blocks, 1):
        token = f"<p>HUBBLOCK{i}END</p>"
        if html.count(token) != 1:
            raise ValueError("Đặt mỗi khối hub riêng ở đầu dòng")
        html = html.replace(token, fragment)
    sources = []
    for n, (name, url) in enumerate(row["sources"], 1):
        if not url.startswith("https://") or f'href="#ref-{n}"' not in html:
            raise ValueError(f"Nguồn {n} thiếu HTTPS hoặc chưa được dẫn trong bài")
        sources.append(f'<li id="ref-{n}"><a href="{esc(url)}">{esc(name)}</a></li>')
    if not sources:
        raise ValueError("Thiếu nguồn")
    row.update(terms=terms, text=plain(html))
    html += f'<h2 id="sources">Nguồn tham khảo</h2><ol class="sources">{"".join(sources)}</ol>'
    if "<h1" in html:
        raise ValueError("Dùng tiêu đề từ cấp 2")
    toc = ''.join(f'<a class="level{level}" href="#{anchor}">{esc(plain(label))}</a>'
                  for level, anchor, label in re.findall(r'<h([234]) [^>]*id="([^"]+)"[^>]*>(.*?)</h\1>', html))
    row.update(toc=toc, html=html.replace("<table", '<div class="scroll" tabindex="0"><table')
               .replace("</table>", "</table></div>"), minutes=max(1,round(len(row["text"].split()) / 200)))


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links = set(), []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            if attrs["id"] in self.ids:
                raise ValueError("ID trùng: " + attrs["id"])
            self.ids.add(attrs["id"])
        for key in ("src", "href"):
            if key in attrs:
                self.links.append(attrs[key])


def check_links():
    pages = {}
    for file in OUT.glob("*.html"):
        pages[file.name] = parsed = Links()
        parsed.feed(read(file))
    for name, parsed in pages.items():
        for link in parsed.links:
            u = urlsplit(link)
            if u.scheme in ("https", "http", "mailto"):
                continue
            target = unquote(u.path) or name
            path = (OUT / target).resolve()
            if (u.scheme or u.netloc or not path.is_relative_to(OUT.resolve()) or not path.is_file()
                    or u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids):
                raise ValueError(f"{name}: liên kết không hợp lệ {link}")


def link(row):
    return f'<a href="{row["url"]}">{esc(row["title"])}</a>'


def lesson_card(row):
    cover = f'<img alt="" src="media/{esc(row["cover"])}">' if row.get("cover") else ""
    return f'''<article class="card">{cover}<div>
    <small>{esc(row["domain"])}</small><h3>{link(row)}</h3>
    <p>{esc(row["summary"])}</p><span class="readtime">{row["minutes"]} phút đọc</span>
    </div><button class="bookmark" data-save="{row["id"]}" aria-label="Lưu bài {esc(row["title"])}"></button></article>'''


def cards(rows):
    return '<div class="cards">' + ''.join(map(lesson_card, rows)) + '</div>'


def fields_list(fields):
    return '<div class="fields">' + ''.join(
        f'<a href="{f["url"]}"><span>{i:02}</span>{esc(f["title"])}</a>'
        for i,f in enumerate(fields, 1)) + '</div>'


def contents(fields, current):
    return '<details class="side"><summary>Lĩnh vực</summary><nav>' + ''.join(
        f'<a href="{f["url"]}" class="{"active" if current==f else ""}">{esc(f["title"])}</a>'
        for f in fields) + '</nav></details>'


def searchbox():
    return '''<form class="search" action="tim-kiem.html" role="search">
    <svg width="23" height="23" viewBox="0 0 24 24" aria-hidden="true"><circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/></svg>
    <input name="q" type="search" placeholder="Tìm bài học, chuyên đề, thuật ngữ…" aria-label="Tìm kiếm">
    <button aria-label="Tìm kiếm">→</button></form>'''


def build():
    rows = catalog()
    by_id = {r["id"]:r for r in rows}
    fields, topics, lessons = ([r for r in rows if r["kind"]==k] for k in ("field","topic","lesson"))
    for t in topics:
        if by_id[t["field"]]["kind"] != "field":
            raise ValueError(t["id"])
    for r in lessons:
        try:
            t = by_id[r["topic"]]
            if t["kind"] != "topic" or any(by_id[i]["kind"]!="lesson" for i in r.get("related",[])):
                raise ValueError("Kiểm tra chuyên đề và bài liên quan")
            r.update(field=t["field"], domain=by_id[t["field"]]["title"])
            render_lesson(r)
        except Exception as error:
            raise ValueError(f'{r["id"]}: {error}') from error

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for file in SITE.iterdir():
        if file.suffix in (".css",".js",".svg"):
            shutil.copy(file, OUT)
    if Path("media").is_dir():
        shutil.copytree("media", OUT/"media")
    (OUT/".nojekyll").touch()
    template = Template(read(SITE/"layout.html"))
    navigation = {"index":"Trang chủ", "thu-vien":"Thư viện", "thuat-ngu":"Thuật ngữ", "da-luu":"Đã lưu"}

    def page(slug, title, body, active=None, kind=""):
        path = OUT/(slug+".html")
        if path.exists():
            raise ValueError(f"Trùng trang {slug}")
        nav = "".join(f'<a href="{key}.html" ' + ('aria-current="page"' if key==(active or slug) else '') +
                      f'>{label}</a>' for key,label in navigation.items())
        path.write_text(template.substitute(title=esc(title), nav=nav, body=body, kind=kind, slug=slug),
                        encoding="utf-8")

    chosen = sorted((r for r in lessons if r.get("featured")), key=lambda r:r["featured"])[:2] or lessons[:2]
    page("index","Thư viện tri thức ứng dụng",f'''
    <section class="hero"><div class="wrap">
    <div class="intro"><small class="kicker">HUB Academy</small>
    <h1>Thư viện tri thức<br><em>ứng dụng</em></h1>
    <p>Khám phá kiến thức về tư duy, con người và kinh tế<br class="wide"> để ra quyết định tốt hơn trong công việc và đời sống.</p>
    {searchbox()}</div><img src="academy.svg" alt=""></div></section>
    <div class="wrap"><div id="resume"></div><section class="section">
    <div class="row"><h2>Bài đọc chọn lọc</h2><a href="thu-vien.html">Xem thư viện →</a></div>
    {cards(chosen)}</section><section class="section"><h2>Khám phá theo lĩnh vực</h2>
    {fields_list(fields)}</section></div>''')
    page("thu-vien","Thư viện",f'''<div class="wrap listing">
    <h1>Thư viện tri thức</h1>{searchbox()}<h2>Lĩnh vực</h2>{fields_list(fields)}
    <h2>Tất cả bài học</h2>{cards(lessons)}</div>''')
    crumbs = '<a href="thu-vien.html">Thư viện</a>'
    for f in fields:
        children = [t for t in topics if t["field"]==f["id"]]
        sections = "".join(f'<section class="chapter"><h2>{link(t)}</h2><p>{esc(t["summary"])}</p>'
                           + "".join(link(r) for r in lessons if r["topic"]==t["id"]) + '</section>' for t in children)
        if not sections:
            sections = '<p>Chưa có bài học trong lĩnh vực này. <a href="thu-vien.html">Xem các lĩnh vực khác →</a></p>'
        page(f["id"],f["title"],f'''<div class="wrap layout">{contents(fields,f)}
        <section><nav class="crumbs">{crumbs}</nav><h1>{esc(f["title"])}</h1>
        <p class="lead">{esc(f["summary"])}</p>{sections}</section></div>''',"thu-vien")
    for t in topics:
        f = by_id[t["field"]]
        siblings = [r for r in lessons if r["topic"]==t["id"]]
        trail = crumbs + ' / ' + link(f)
        page(t["id"],t["title"],f'''<div class="wrap layout">{contents(fields,f)}
        <section><nav class="crumbs">{trail}</nav><h1>{esc(t["title"])}</h1>
        <p class="lead">{esc(t["summary"])}</p>{cards(siblings)}</section></div>''',"thu-vien")
        for i,r in enumerate(siblings):
            adjacent = (("Bài trước",siblings[i-1] if i else None),
                        ("Bài sau",siblings[i+1] if i+1<len(siblings) else None))
            turns = "".join(f'<div><small>{label}</small>{link(x)}</div>' for label,x in adjacent if x)
            more = "".join(link(by_id[key]) for key in r.get("related",[]))
            page(r["id"],r["title"],f'''<div class="wrap layout reading">{contents(fields,f)}
            <article><nav class="crumbs">{trail} / {link(t)}</nav><h1>{esc(r["title"])}</h1>
            <p class="lead">{esc(r["summary"])}</p>
            <div class="tools"><span>{r["minutes"]} phút đọc</span>
            <button data-save="{r["id"]}">Lưu bài</button><button id="annotate">Ghi chú</button></div>
            <details class="toc"><summary>Mục lục</summary><nav>{r["toc"]}</nav></details>
            <div class="prose">{r["html"]}</div><nav class="adjacent">{turns}</nav>
            {f'<section class="related"><h2>Đọc thêm</h2>{more}</section>' if more else ''}
            </article></div>''',"thu-vien","lesson")

    index = []
    for r in rows:
        index.append({k:r[k] for k in ("id","title","url","kind","summary","text","domain") if k in r})
        for term in r.get("terms",[]):
            index.append(dict(term, kind="term", url=r["url"]+"#"+term["anchor"], domain=r["title"]))
    for slug,title in [("tim-kiem","Tìm kiếm"),("thuat-ngu","Thuật ngữ"),("da-luu","Kiến thức đã lưu")]:
        box = searchbox() if slug!="da-luu" else '<p>Bài đã đánh dấu và ghi chú trên trình duyệt này.</p>'
        page(slug,title,f'''<section class="wrap listing narrow"><h1>{title}</h1>{box}
        <p id="count" role="status"></p><div id="results"></div>
        <noscript>Hãy bật JavaScript để sử dụng tính năng này.</noscript></section>''')
    (OUT/"index.json").write_text(json.dumps(index,ensure_ascii=False),encoding="utf-8")
    check_links()
    print(f"{len(fields)} lĩnh vực, {len(topics)} chuyên đề, {len(lessons)} bài. Đã kiểm tra các liên kết nội bộ.")


if __name__ == "__main__":
    build()
