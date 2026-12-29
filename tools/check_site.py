"""Static local-link checks for the GitHub Pages source. Standard library only."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    'index.html', 'hel/index.html', 'hel/slides/gvs-research-slides/index.html',
    'hel/gvsg/index.html', 'assets/css/site.css', 'assets/images/gvs-cover.png',
    '.nojekyll', 'AGENTS.md', 'README.md',
]

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids = [], set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get('id'):
            self.ids.add(attrs['id'])
        for a in ('href', 'src'):
            if attrs.get(a):
                self.links.append(attrs[a])

def parse(path):
    obj = Links()
    obj.feed(path.read_text(encoding='utf-8-sig'))
    return obj

def main():
    errors = [f'Missing: {item}' for item in REQUIRED if not (ROOT / item).is_file()]
    pages = sorted(p for p in ROOT.rglob('*.html') if not any(part.startswith('.') for part in p.relative_to(ROOT).parts))
    parsed = {p: parse(p) for p in pages}
    local_count = 0
    for page, data in parsed.items():
        for link in data.links:
            u = urlsplit(link)
            if u.scheme or u.netloc or not link:
                continue
            local_count += 1
            path = unquote(u.path)
            dest = (ROOT / path.lstrip('/') if path.startswith('/') else page.parent / path).resolve() if path else page
            if not dest.is_relative_to(ROOT):
                errors.append(f'Outside site: {page.relative_to(ROOT)}: {link}')
                continue
            if dest.is_dir():
                dest /= 'index.html'
            if not dest.is_file():
                errors.append(f'Missing target: {page.relative_to(ROOT)}: {link}')
            elif u.fragment and dest in parsed and unquote(u.fragment) not in parsed[dest].ids:
                errors.append(f'Missing fragment: {page.relative_to(ROOT)}: {link}')
    # Preserve the nine known original slide anchors.
    deck = ROOT / 'hel/slides/gvs-research-slides/index.html'
    if deck in parsed:
        for n in range(1, 10):
            if f'slide-{n}' not in parsed[deck].ids:
                errors.append(f'Missing slide-{n}')
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print(f'OK: {len(pages)} HTML pages, {local_count} local links, all 9 slide anchors.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
