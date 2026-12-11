"""Manual, allowlisted preparation only. Never commits, pushes, or syncs a repository."""
import argparse
import hashlib
import io
import json
from pathlib import Path
from PIL import Image, ImageChops
import segno

URL = 'https://guywhoknowstheguy.github.io/commonwealth/'
ROOT = Path(__file__).resolve().parents[1]
APPROVED = ['cover/commonwealth-cover.png'] + [f'pages/page-{i:02}.png' for i in range(1, 23)]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-dir', type=Path, help='Approved edition final artwork directory (read only)')
    parser.add_argument('--qr-only', action='store_true')
    args = parser.parse_args()
    qr = ROOT / 'qr'
    qr.mkdir(exist_ok=True)
    code = segno.make(URL, error='h', micro=False)
    code.save(qr / 'commonwealth.png', scale=16, border=4, dark='#000', light='#fff')
    code.save(qr / 'commonwealth.svg', scale=8, border=4, dark='#000', light='#fff')
    if args.qr_only:
        return
    if not args.source_dir:
        parser.error('--source-dir must name the approved final artwork directory')
    dest = ROOT / 'assets' / 'issue-01'
    dest.mkdir(parents=True, exist_ok=True)
    rows = []
    for i, relative in enumerate(APPROVED):
        raw = (args.source_dir / relative).read_bytes()
        image = Image.open(io.BytesIO(raw))
        assert image.format == 'PNG', f'Not a PNG: {relative}'
        image = image.convert('RGBA' if 'A' in image.getbands() else 'RGB')
        name = 'cover.webp' if i == 0 else f'page-{i:02}.webp'
        target = dest / name
        image.save(target, 'WEBP', lossless=(i == 0), quality=95, method=4, exact=True)
        with Image.open(target) as encoded:
            assert image.size == encoded.size
            from PIL import ImageStat
            import math
            rms = ImageStat.Stat(ImageChops.difference(image.convert('RGB'), encoded.convert('RGB'))).rms
            mse = sum(v*v for v in rms) / 3
            psnr = round(10 * math.log10(255**2 / mse), 2) if mse else 100
            assert psnr > 35, f'Encoding fidelity check failed: {relative}'
        rows.append({'source': relative, 'source_sha256': hashlib.sha256(raw).hexdigest(), 'asset': f'assets/issue-01/{name}', 'width': image.width, 'height': image.height, 'source_bytes': len(raw), 'webp_bytes': target.stat().st_size, 'psnr_db': psnr, 'sha256': hashlib.sha256(target.read_bytes()).hexdigest()})
        print(name, len(raw), target.stat().st_size, image.size, flush=True)
    (ROOT / 'assets' / 'manifest.json').write_text(json.dumps(rows, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'original_bytes': sum(r['source_bytes'] for r in rows), 'optimized_bytes': sum(r['webp_bytes'] for r in rows), 'count': len(rows)}))

if __name__ == '__main__':
    main()
