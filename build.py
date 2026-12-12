from html import escape
import json
from pathlib import Path
import re
from string import Template

data = json.loads(Path("session.json").read_text())
def link(url, label, css=""):
    assert url.startswith("https://") and "discord.gg/" not in url
    return f'<a class="{css}" href="{escape(url)}" target="_blank" rel="noopener">{label}</a>'

def resources(items):
    return "".join(link(url, f"<strong>{escape(name)}</strong><span>{escape(note)}</span>", "resource")
                   for name, note, url in items)

nav, cards, posts = [], [], []
for number, label, caption, url in data["reading"]:
    raw = Path(f"articles/{number}.txt").read_text()
    title, body = raw.split("\n", 1)
    body = re.sub(r'https://lnkd.in/[^\s)]+', lambda m: link(m[0], m[0]), escape(body))
    anchor = f"post-{number}"
    label = escape(label)
    nav.append(f'<a href="#{anchor}">{label}</a>')
    cards.append(f'<a class="read" href="#{anchor}"><span>{label}</span><strong>{escape(caption)}</strong></a>')
    posts.append(f"""<article id="{anchor}">
    <small>{label}</small><h2>{escape(title)}</h2>
    <div class="author">Sanggyu Lee　 ·　 {link(url, "LinkedIn 원문")}</div>
    <div class="body">{body}</div>
    <div class="source">LinkedIn 원문<br>{link(url, url)}</div></article>""")

page = Template(Path("layout.html").read_text()).substitute(
    title=escape(data["title"]), when=escape(data["when"]), where=escape(data["where"]),
    address=escape(data["address"]), map=link(data["map"],"네이버 지도"),
    event=link(data["event"],"일정과 현장 안내"), nav="".join(nav), cards="".join(cards),
    prepare="".join(f"<li>{escape(line)}</li>" for line in data["prepare"]),
    posts="".join(posts), **{k:resources(data[k]) for k in ("slides","courses","channels")})
assert "discord.gg/" not in page
Path("docs/index.html").write_text(page)
