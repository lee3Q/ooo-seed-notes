from pathlib import Path
from html import escape
import re
def render(i):
    raw=Path(f'articles/{i}.txt').read_text()
    title,body=raw.split('\n',1)
    body=re.sub(r'https://lnkd.in/[^\s)]+',lambda m:f'<a href="{m[0]}" target="_blank" rel="noopener">{m[0]}</a>',escape(body))
    url=['gYFGZAab','gp8ay9j3'][i-1]
    return f'<article id="post-{i}"><small>OOO SEED　/　0{i}</small><h1>{title}</h1><div class="author">Sanggyu Lee　 ·　 <a href="https://lnkd.in/p/{url}" target="_blank" rel="noopener">LinkedIn 원문</a></div><div class="body">{body}</div></article>'
Path('docs/index.html').write_text(Path('layout.html').read_text().replace('<!--posts-->',render(1)+render(2)))
