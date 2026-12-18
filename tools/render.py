"""Generate static HTML from the reviewed artwork manifest. No runtime JavaScript."""
import html
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
rows = json.loads((root / 'assets/manifest.json').read_text(encoding='utf-8'))
assert len(rows) == 23
assert [r['asset'] for r in rows] == ['assets/issue-01/cover.webp'] + [f'assets/issue-01/page-{i:02}.webp' for i in range(1, 23)]
images = []
for i, row in enumerate(rows):
    label = 'Commonwealth — Issue 1 cover' if i == 0 else f'Commonwealth — story page {i} of 22'
    loading = 'fetchpriority="high"' if i == 0 else 'loading="lazy"'
    images.append(f'''    <figure id="{'cover' if i == 0 else f'page-{i:02}'}" class="{'cover' if i == 0 else 'page'}">
      <img src="{html.escape(row['asset'])}?v={row['sha256'][:12]}" alt="{label}" width="{row['width']}" height="{row['height']}" {loading} decoding="async">
      <figcaption>{'Cover' if i == 0 else f'{i} / 22'}</figcaption>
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
    <p class="referral">Know an illustrator? We’re looking for one.<br>
      <a href="#illustrator">More information below ↓</a></p>
    <a class="begin" href="#page-01">Begin reading <span aria-hidden="true">↓</span></a>
  </header>
  <main aria-label="Commonwealth comic reader">
''' + '\n'.join(images) + '''
  </main>
  <section class="illustrator" id="illustrator" aria-labelledby="illustrator-title">
    <h2 id="illustrator-title">Looking for an illustrator</h2>
    <p>I’m looking for an illustrator to help shape Commonwealth’s visual storytelling. If this preview speaks to you, I’d love to see your work and talk about the comic’s next stage.</p>
    <a class="portfolio-link" href="mailto:jeromebell@gmail.com?subject=Commonwealth%20-%20Illustrator%20inquiry">Send a portfolio <span aria-hidden="true">→</span></a>
  </section>
  <section class="connect" id="stay-connected" aria-label="Stay connected">
    <h2>Stay connected</h2>
    <p>Get an email when new Commonwealth pages or issues are ready.</p>
    <form class="signup" action="https://gmail.us9.list-manage.com/subscribe/post?u=9b210412efc60ff70db5f038d&amp;id=5e39d3b3a8&amp;f_id=007858e1f0" method="post" id="mc-embedded-subscribe-form" name="mc-embedded-subscribe-form" target="_blank" rel="noopener noreferrer">
    <input type="email" name="EMAIL" id="mce-EMAIL" aria-label="Your email address" placeholder="Your email address" autocomplete="email" required>
    <input type="hidden" name="tags" value="2611732">
    <div aria-hidden="true" style="position:absolute;left:-5000px;">
    <!-- Anti-bot field: leave empty. -->
    <input type="text" name="b_9b210412efc60ff70db5f038d_5e39d3b3a8" tabindex="-1" autocomplete="off" value="">
    </div>
    <button type="submit" name="subscribe" id="mc-embedded-subscribe">Keep me updated</button>
    </form>
    <p class="small">Comic updates only. Unsubscribe anytime.</p>
    <p>
    <a href="http://eepurl.com/mofpypiV6r" title="Mailchimp - email marketing made easy and fun">
    <span style="display:inline-block;background:#fff;border-radius:4px;padding:2px;">
    <img src="https://digitalasset.intuit.com/render/content/dam/intuit/mc-fe/en_us/images/intuit-mc-rewards-text-dark.svg" alt="Intuit Mailchimp" width="220" height="40" style="width:220px;height:40px;background:transparent;">
    </span>
    </a>
    </p>
    <p class="discord">Want to talk about the comic? <a href="https://discord.gg/MxVrgFTzH" target="_blank" rel="noopener noreferrer">Join the Discord</a>
    </p>
    </section>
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
print('Rendered cover and 22 story pages.')
