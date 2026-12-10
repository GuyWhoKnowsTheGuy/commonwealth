"""Generate static HTML from the reviewed artwork manifest. No runtime JavaScript."""
import html
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
rows = json.loads((root / 'assets/manifest.json').read_text(encoding='utf-8'))
assert len(rows) == 22
assert [r['asset'] for r in rows] == ['assets/issue-01/cover.webp'] + [f'assets/issue-01/page-{i:02}.webp' for i in range(1, 22)]
images = []
for i, row in enumerate(rows):
    label = 'Commonwealth — Issue 1 cover' if i == 0 else f'Commonwealth — story page {i} of 21'
    loading = 'fetchpriority="high"' if i == 0 else 'loading="lazy"'
    images.append(f'''    <figure id="{'cover' if i == 0 else f'page-{i:02}'}" class="{'cover' if i == 0 else 'page'}">
      <img src="{html.escape(row['asset'])}?v={row['sha256'][:12]}" alt="{label}" width="{row['width']}" height="{row['height']}" {loading} decoding="async">
      <figcaption>{'Cover' if i == 0 else f'{i} / 21'}</figcaption>
    </figure>''')
text = '''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex, nofollow, noarchive, noimageindex">
  <meta name="referrer" content="no-referrer">
  <meta name="theme-color" content="#141414">
  <meta name="description" content="Commonwealth. Issue #1 — Early Preview. A comic by Jerome Bell.">
  <title>COMMONWEALTH — Issue #1 · Early Preview</title>
  <link rel="icon" href="data:,">
  <link rel="stylesheet" href="style.css">
</head>
<body id="top">
  <header>
    <h1>COMMONWEALTH</h1>
    <p class="subtitle">Issue #1 — Early Preview</p>
    <a class="begin" href="#page-01">Begin reading <span aria-hidden="true">↓</span></a>
  </header>
  <main aria-label="Commonwealth comic reader">
''' + '\n'.join(images) + '''
  </main>
  <footer>
    <a href="#top">Back to the beginning ↑</a>
    <p>© 2026 Jerome Bell. All rights reserved.</p>
    <p class="notice">An early preview of a work in progress. Please do not redistribute without permission.</p>
  </footer>
  <a class="back" href="#top" aria-label="Back to the beginning">↑ <span>Top</span></a>
</body>
</html>
'''
(root / 'index.html').write_text(text, encoding='utf-8')
print('Rendered cover and 21 story pages.')
