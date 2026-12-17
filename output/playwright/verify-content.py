from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
pages = ['index.html', 'privacy_policy.html', 'data_deletion.html', 'terms-of-service.html']

class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.ids, self.links, self.assets = [], [], []
        self.feed(source)
    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        if tag == 'a':
            self.links.append(attrs.get('href', ''))
        if tag in ('img', 'script'):
            self.assets.append(attrs.get('src', ''))
        if tag == 'link':
            self.assets.append(attrs.get('href', ''))

parsed = {filename: Page((ROOT / filename).read_text(encoding='utf-8')) for filename in pages}
for filename, page in parsed.items():
    assert len(page.ids) == len(set(page.ids)), f'Duplicate IDs: {filename}'
    for link in page.links + page.assets:
        url = urlsplit(link)
        if url.scheme or url.netloc:
            continue
        target = unquote(url.path) or filename
        assert (ROOT / target).is_file(), f'Missing file: {filename} -> {target}'
        if url.fragment:
            assert url.fragment in parsed[target].ids, f'Missing anchor: {filename} -> {link}'
    print(f'{filename}: all local links, section anchors, assets, and IDs valid')

total = 0
for filename in pages[1:]:
    before = subprocess.check_output(['git', 'show', f'HEAD:{filename}'], cwd=ROOT).decode('utf-8')
    after = (ROOT / filename).read_text(encoding='utf-8')
    sections = lambda source: [re.sub(r'\s+', ' ', block).strip() for block in re.findall(r'<section\b.*?</section>', source, re.S)]
    assert sections(before) == sections(after), f'Legal section content changed: {filename}'
    for metadata in re.findall(r'<(?:p class="updated"|div class="metadata")>.*?</(?:p|div)>', before, re.S):
        assert metadata in after, f'Metadata changed: {filename}'
    original_mailto = re.findall(r'href="(mailto:[^"]+)"', before)
    assert all(link in after for link in original_mailto), f'Email draft changed: {filename}'
    total += len(sections(before))
    print(f'{filename}: {len(sections(before))} legal sections, revision metadata, and email links unchanged')
print(f'PASS: {total} original legal sections preserved')
