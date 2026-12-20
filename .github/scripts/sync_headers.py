"""Run after generating pages or changing the homepage navigation."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[2]
header = re.compile(r'<header (?:id="club-header" )?class="top">.*?</header>', re.S)
template = header.search((root / 'index.html').read_text())[0]
assets = '<link rel="stylesheet" href="/club-header.css">\n<script defer src="/club-header.js"></script>\n'


def navigation(route):
    persian = route.startswith('/fa/')
    english = route[3:] if persian else route
    translated = '/fa' + english if english in ('/', '/online/', '/book-club/', '/debate/') else '/fa/'
    html = template.replace('class="top"', 'class="club-nav"')
    html = html.replace('href="#', 'href="/#').replace('href="blog/', 'href="/blog/').replace('href="online/', 'href="/online/')
    html = html.replace('href="fa/"', f'href="{translated}"')
    current = {'blog': '/blog/', 'sessions': '/#archive', 'online': '/online/',
               'book-club': '/#clubs', 'debate': '/#clubs'}.get(english.split('/')[1])
    if persian:
        html = html.replace('Tehran English<br>Discussion', 'باشگاه گفتگوی<br>انگلیسی تهران')
        html = html.replace('TED logo', 'لوگوی TED').replace('Sections', 'بخش‌ها')
        html = html.replace('Join us ↗', 'عضویت ↖').replace('Join us', 'عضویت').replace('/#join', '/fa/#join')
        start = html.index('      <a', html.index('<nav'))
        end = html.index('      <a href="https://instagram')
        html = html[:start] + f'''      <a href="/fa/">خانه</a>
      <a href="/fa/#fridays">جمعه‌ها</a>
      <a href="/sessions/">آرشیو</a>
      <a href="/fa/online/">آنلاین</a>
      <a href="/fa/book-club/">کتاب</a>
      <a href="/fa/debate/">مناظره</a>
      <a href="/blog/">وبلاگ</a>
      <a href="{english}" lang="en" hreflang="en">English</a>
''' + html[end:]
        html = html.replace('href="/#home"', 'href="/fa/"')
        current = route
    if current:
        html = html.replace(f'      <a href="{current}"', f'      <a aria-current="page" href="{current}"')
    return html


for page in [root / '404.html', *root.glob('*/**/index.html')]:
    route = '/' + page.parent.relative_to(root).as_posix() + '/'
    source = page.read_text()
    old = re.search(r'<header (?:id="club-header" class="club-nav"|class="top")>.*?</header>|<nav(?: aria-label="Main")?>.*?</nav>', source, re.S)
    new = navigation(route)
    if page.name == '404.html' and 'id="club-header"' not in source:
        source = source.replace('<body>', '<body>\n' + new)
    else:
        if 'id="club-header"' not in source and not route.startswith('/fa/'):
            # Retain in-page shortcuts below the shared menu.
            links = re.findall(r'<a href="(#[^"]+|../debate/)"[^>]*>(.*?)</a>', old[0])
            controls = ''.join(re.findall(r'<button .*?</button>', old[0], re.S))
            if links or controls:
                new += '\n<div id="page-links">' + ''.join(f'<a href="{url}">{label}</a>' for url, label in links) + controls + '</div>'
        source = source[:old.start()] + new + source[old.end():]
    if '/club-header.css' not in source:
        source = source.replace('</head>', assets + '</head>')
    page.write_text(source)
