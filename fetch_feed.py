"""Fetch CODM patch-note discovery leads from Google News RSS.
This is not an official game API and does not verify balance changes.
"""
import json, re, urllib.parse, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

QUERIES = [
    'Call of Duty Mobile official patch notes weapon balance buff nerf',
    'COD Mobile weapon balance update damage recoil reload fire rate',
    'Call of Duty Mobile season update gunsmith weapon changes',
]
items = {}
for query in QUERIES:
    url = 'https://news.google.com/rss/search?' + urllib.parse.urlencode({'q': query, 'hl':'en-US', 'gl':'US', 'ceid':'US:en'})
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0 CODM-Intel-feed/2.0'})
    try:
        with urllib.request.urlopen(req, timeout=25) as response:
            root = ET.fromstring(response.read())
        for node in root.findall('./channel/item'):
            title = node.findtext('title') or ''
            link = node.findtext('link') or ''
            desc = re.sub(r'<[^>]+>', ' ', node.findtext('description') or '')
            desc = re.sub(r'\s+', ' ', desc).strip()
            pub = node.findtext('pubDate') or ''
            try: date = parsedate_to_datetime(pub).astimezone(timezone.utc).isoformat()
            except Exception: date = ''
            if not link or not title: continue
            items[link] = {'id':link, 'title':title, 'description':desc[:650], 'link':link, 'date':date, 'source':'Google News RSS · discovery lead'}
    except Exception as exc:
        print(f'Feed query failed: {query}: {exc}')
result = sorted(items.values(), key=lambda x:x.get('date',''), reverse=True)[:150]
Path('data').mkdir(exist_ok=True)
Path('data/latest.json').write_text(json.dumps({'checked_at':datetime.now(timezone.utc).isoformat(),'items':result}, ensure_ascii=False, indent=2), encoding='utf-8')
print(f'Wrote {len(result)} feed items')
