"""Check local Markdown links, HTML images and relative paths on Linux."""
from pathlib import Path
from urllib.parse import unquote,urlsplit
import re
import sys

base=Path(__file__).resolve().parents[1]
errors=[]
n=0
for page in [base/'README.md',*(base/'docs').glob('*.md')]:
    body=page.read_text(encoding='utf8')
    body=re.sub(r'```.*?```','',body,flags=re.S)
    for url in re.findall(r'\]\(([^)\s]+)\)|(?:href|src|srcset)="([^"]+)"',body):
        value=url[0] or url[1]
        parts=urlsplit(value)
        if parts.scheme or parts.netloc:continue
        dest=page.parent/unquote(parts.path) if parts.path else page
        n+=1
        if not dest.exists():
            errors.append(str(page.name)+' points to '+value)
        elif parts.fragment and dest.suffix.lower()=='.md':
            headings=re.findall('^#{1,6} +(.+?) *$',dest.read_text(encoding='utf8'),re.M)
            slugs={re.sub(r'[^\w -]','',t.lower()).replace(' ','-') for t in headings}
            if unquote(parts.fragment) not in slugs:errors.append('Check heading '+value)
if errors:sys.exit('\n'.join(errors))
print(n,'local links and images checked')
