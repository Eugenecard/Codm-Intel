
"""Fetch Call of Duty: Mobile news only."""

import json
import re
import html
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

QUERIES = [
    '"Call of Duty Mobile" official update',
    '"COD Mobile" weapon balance update',
    '"CODM" Season update weapons patch notes',
]

CODM_PATTERN = re.compile(
    r'\bCODM\b|Call of Duty\s*:\s*Mobile|'
    r'Call of Duty Mobile|COD Mobile',
    re.IGNORECASE
)

EXCLUDED_PATTERN = re.compile(
    r'\bPUBG\b|PUBG Mobile|Battlegrounds|'
    r'Warzone|Black Ops|Modern Warfare',
    re.IGNORECASE
)

items = {}

for query in QUERIES:
    url = 'https://news.google.com/rss/search?' + urllib.parse.urlencode({
        'q': query,
        'hl': 'en-US',
        'gl': 'US',
        'ceid': 'US:en'
    })

    req = urllib.request.Request(
        url,
        headers={'User-Agent': 'Mozilla/5.0 CODM-Intel-feed/3.0'}
    )

    try:
        with urllib.request.urlopen(req, timeout=25) as response:
            root = ET.fromstring(response.read())

        for node in root.findall('./channel/item'):
            title = html.unescape(node.findtext('title') or '')
            link = node.findtext('link') or ''

            description = html.unescape(
                re.sub(
                    r'<[^>]+>',
                    ' ',
                    node.findtext('description') or ''
                )
            )
            description = re.sub(r'\s+', ' ', description).strip()

            # Require an identifiable CODM reference in the title.
            if not CODM_PATTERN.search(title):
                continue

            # Reject unrelated games identified in the title.
            if EXCLUDED_PATTERN.search(title):
                continue

            if not link:
                continue

            pub = node.findtext('pubDate') or ''

            try:
                date = parsedate_to_datetime(pub).astimezone(
                    timezone.utc
                ).isoformat()
            except Exception:
                date = ''

            items[link] = {
                'id': link,
                'title': title,
                'description': description[:650],
                'link': link,
                'date': date,
                'source': 'Google News RSS - CODM discovery lead'
            }

    except Exception as exc:
        print(f'Feed query failed: {query}: {exc}')

result = sorted(
    items.values(),
    key=lambda x: x.get('date', ''),
    reverse=True
)[:150]

Path('data').mkdir(exist_ok=True)

Path('data/latest.json').write_text(
    json.dumps({
        'checked_at': datetime.now(timezone.utc).isoformat(),
        'items': result
    }, ensure_ascii=False, indent=2),
    encoding='utf-8'
)

print(f'Wrote {len(result)} CODM-only feed items')
