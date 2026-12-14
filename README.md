# Commonwealth — publishing repository

Reader: https://guywhoknowstheguy.github.io/commonwealth/

Issue #1 — Early Preview. © 2026 Jerome Bell. All rights reserved.
An early preview of a work in progress. Please do not redistribute without permission.

Current edition: Revision 03 story pages with the approved v2 cover, 23 total
pages (one cover and 22 story pages).
Artwork URLs include content-hash query strings so revised pages do not reuse
stale browser caches. The earlier published edition remains in Git history;
its extra pages are removed from the current deployment.

## Separation and rights

This public repository distributes only the approved pilot cover and 22 story
pages, plus website-specific files. The private `comic` repository is the
authoritative creative archive; its original artwork and Git history stay there.
Do not fork, mirror, copy its history, copy directories wholesale, or set up
automatic synchronization. Never publish prompts, production notes, scripts,
reference material, rejected artwork, secrets, or the original PDF.
The comic is NOT open source or Creative Commons licensed. See COPYRIGHT.txt.

## Structure

- index.html: generated, complete static vertical reader; works without JavaScript
- style.css: responsive presentation; native browser zoom remains available
- assets/issue-01/: approved WebP artwork
- assets/manifest.json: exact ordered asset list, dimensions, sizes, encoding comparison and hashes
- qr/commonwealth.png and qr/commonwealth.svg: permanent-URL QR code
- tools/prepare.py: manual allowlisted encoding and QR generation; never pushes
- tools/render.py: generates HTML from the reviewed manifest
- robots.txt and robots metadata: discourage indexing, NOT access controls
- .nojekyll: serve static files without Jekyll processing

## Explicit approved source files

The approved local Revision 03 final artwork directory contains
`cover/commonwealth-cover.png` and precisely `pages/page-01.png` through
`pages/page-22.png`. These PNGs were verified pixel-for-pixel against the images
embedded in `COMMONWEALTH-ISSUE-01-23-PAGES-REV03.pdf` before web encoding.
The PDF SHA256 is `59df97754b14859aa8feed201fe73882d4acbfe9cda78c03cf94633679e19c16`.
The executable allowlist is `APPROVED` in tools/prepare.py. Only these finished
images are read. The PDF, source PNGs, scripts and production evidence remain
outside this public repository. Ancillary image metadata is not copied.
The manifest records source PNG hashes and optimized WebP hashes.

The current cover supersedes the PDF cover: `commonwealth-cover-v2.png`,
explicitly approved separately by Jerome Bell, is encoded as lossless WebP at
its original 936×1024 dimensions. Its source SHA256 is
`0a43b71bc1d23597f2f48d0ea29370cb112fcd149e1c6c6640600ef18aa8633e`.
The 22 Revision 03 story assets are unchanged. The full-edition preparation
command below would restore the older cover unless the approved replacement
is supplied at its allowlisted cover path; retain the v2 source provenance
in the manifest when preparing this mixed edition.

## Repeatable manual update

Use Python 3.12+ with Pillow 13.0.0 and segno 1.6.6 in an environment OUTSIDE
this publishing repository (for example via uv). There are no browser/runtime
dependencies and no build service.

1. Review the exact replacement artwork and confirm it is approved for publication.
2. Run `python tools/prepare.py --source-dir PATH_TO_APPROVED_FINAL_ARTWORK`
   to read only the allowlisted cover and pages. Verify the selected edition
   against its approved PDF before encoding; do not substitute another edition.
3. Run `python tools/render.py`.
4. Compare the generated artwork with the source, including lettering at phone
   zoom. Inspect the manifest, every changed file, and `git diff --stat`.
5. Preview locally with `python -m http.server 8000` and test desktop/mobile.
6. Stage only reviewed website files. Inspect `git diff --cached --name-only`
   and `git diff --cached`. Commit and push to main.
7. Wait for GitHub Pages deployment, then inspect the actual permanent URL.

Encoding retains original dimensions and composition: lossless WebP cover,
quality-95 WebP story pages, method 4. No cropping, resizing, drawing, retouching,
or lettering changes. All output is decoded and compared against its source;
the script rejects an image with PSNR <=35 dB. Lossy WebP is not pixel-identical;
visual review remains required. The full 1980×3060 story resolution is retained
for pinch zoom and small lettering. All pages except the cover use native lazy
loading with explicit dimensions to avoid layout shifts. Browsers may preload
nearby pages. The reader never requests the PDF or private repository.

Replacing approved pages uses the same workflow. To add pages, first explicitly
approve their exact source paths, then change the allowlist and the count/order
checks and labels in tools/render.py. Do not replace the allowlist with a glob.
No unneeded multi-issue platform or automated source synchronization is provided.

## Deployment

GitHub Pages serves main, root (/), over HTTPS. Pushes to main automatically
update the site. No custom Actions workflow, framework, database, external fonts,
analytics, or paid hosting is required. Relative paths work under /commonwealth/.

## Stay connected

The reader footer offers an email-only Mailchimp signup and the approved Discord
invite. The form posts directly to Mailchimp in a new tab without JavaScript;
retain its audience identifiers, tag, anti-bot field, and referral branding.
The branding image is loaded from Intuit's CDN. Discord opens in a new tab.
Edit the footer in `tools/render.py`, not only the generated HTML; run
`python tools/render.py` and `python tools/test_reader.py` before publishing.
Tests do not submit emails. Subscriber confirmation and unsubscribe delivery
require a separately authorized real-address test.

## QR code

Download from `qr/commonwealth.png` or `qr/commonwealth.svg`. Black on white,
error correction H, four-module quiet zone. PNG scale 16; SVG scale 8.
It encodes only https://guywhoknowstheguy.github.io/commonwealth/ and keeps working
after content updates. To change the URL, edit URL in tools/prepare.py and run
`python tools/prepare.py --qr-only`. Decode and test before printing. Preserve
the white quiet zone; use SVG for arbitrary print sizes.

## Public preview, not private hosting

Robots metadata discourages indexing; crawlers may ignore it. On project Pages,
this repository's robots.txt is at /commonwealth/robots.txt; only a host-root
/robots.txt is authoritative to crawlers. The HTML noindex metadata is the primary
indexing control here. This site and repository are publicly accessible and are
not confidential or technically restricted. Browser zoom, copying, right-click,
and screenshots are not blocked. Image-only artwork has page labels, not a
transcription; this pilot is not a fully screen-reader-accessible comic edition.
