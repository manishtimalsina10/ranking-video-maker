#!/usr/bin/env python3
"""Save a free-licence photo (or a short clip with --video) from Wikipedia / Wikimedia Commons and print its credit."""
import argparse, html, json, re, shutil, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
UA = {'User-Agent': 'Mozilla/5.0 (ranking-video-skill)'}
FREE = re.compile(r'^(cc0|cc by|cc-by|public domain|pd|no restrictions)', re.I)

def get(url):
    for n in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r: return r.read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503) or n == 3: sys.exit(f'FAILED: {url[:90]} answered {e.code}. Wait a minute and try again.')
            time.sleep(4 * (n + 1))
        except OSError as e: sys.exit(f'NO CONNECTION to {urllib.parse.urlparse(url).netloc}: {e}')
def api(host, must=True, **q):
    # Wikimedia sometimes answers "busy" when asked too fast: wait and ask again
    for n in range(4):
        r = json.loads(get(f'https://{host}/w/api.php?' + urllib.parse.urlencode({'format': 'json', 'formatversion': 2, **q})))
        if 'error' not in r: return r
        time.sleep(4 * (n + 1))
    if not must: return {}
    sys.exit(f'FAILED: Wikimedia says: {r["error"].get("info", r["error"])}')
def clean(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s or ''))).strip()

def info(titles, video):
    r = api('commons.wikimedia.org', action='query', titles='|'.join(titles), prop='videoinfo' if video else 'imageinfo',
            **({'viprop': 'url|size|mime|extmetadata|derivatives'} if video else {'iiprop': 'url|size|mime|extmetadata', 'iiurlwidth': 1920}))
    pages = {p['title']: p for p in r.get('query', {}).get('pages', [])}; out = []
    for t in titles:
        i = (pages.get(t, {}).get('videoinfo' if video else 'imageinfo') or [None])[0]
        if not i: continue
        m = i.get('extmetadata', {}); lic = clean(m.get('LicenseShortName', {}).get('value'))
        if not FREE.match(lic): continue
        if not video and (i['mime'] not in ('image/jpeg', 'image/png') or min(i['width'], i['height']) < 400): continue
        out.append((t, i, lic, clean(m.get('Artist', {}).get('value'))[:80] or 'unknown author'))
    return out

def main():
    a = argparse.ArgumentParser(); a.add_argument('name'); a.add_argument('--out', default='media'); a.add_argument('--video', action='store_true')
    a.add_argument('--pick', type=int, default=1, help='take the 2nd, 3rd… result'); a.add_argument('--start', type=float, default=0); a.add_argument('--seconds', type=float, default=10)
    o = a.parse_args(); titles = []
    if not o.video:
        r = api('en.wikipedia.org', action='query', generator='search', gsrsearch=o.name, gsrlimit=1, prop='pageimages', piprop='name')
        for p in r.get('query', {}).get('pages', []):
            print('Wikipedia page:', p['title'])
            if p.get('pageimage'): titles.append('File:' + p['pageimage'].replace('_', ' '))
    r = api('commons.wikimedia.org', must=not titles, action='query', list='search', srnamespace=6, srlimit=12, srsearch=f'{o.name} filetype:{"video" if o.video else "bitmap"}')
    titles += [x['title'] for x in r.get('query', {}).get('search', []) if x['title'] not in titles]
    found = info(titles, o.video) if titles else []
    if len(found) < o.pick: sys.exit(f'NOT FOUND: no free {"clip" if o.video else "photo"} number {o.pick} for "{o.name}". Try another name.')
    for n, f in enumerate(found[:8], 1): print(f'{"->" if n == o.pick else "  "} {n}. {f[0]} ({f[2]})')
    t, i, lic, who = found[o.pick - 1]
    out = Path(o.out); out.mkdir(parents=True, exist_ok=True); stem = re.sub(r'[^\w]+', '-', o.name).strip('-')
    if o.video:
        # a 720p or 1080p copy is enough and much smaller than the original
        d = [x for x in i.get('derivatives', []) if 'webm' in x.get('type', '') and 480 <= int(x.get('height') or 0) <= 1080]
        src = max(d, key=lambda x: int(x['height']))['src'] if d else i['url']
        ff = shutil.which('ffmpeg'); raw = out / (stem + Path(urllib.parse.urlparse(src).path).suffix); raw.write_bytes(get(src)); f = raw
        if ff:
            f = out / (stem + '.mp4')
            subprocess.run([ff, '-y', '-v', 'error', '-ss', str(o.start), '-i', str(raw), '-t', str(o.seconds), '-vf', 'scale=-2:min(1080\\,trunc(ih/2)*2)', '-c:v', 'libx264', '-crf', '20', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-movflags', '+faststart', str(f)], check=True)
            raw.unlink()
    else:
        f = out / (stem + ('.png' if i['mime'] == 'image/png' else '.jpg')); f.write_bytes(get(i.get('thumburl') or i['url']))
    print(f'SAVED: {f}\nCREDIT: {who}, {lic}, Wikimedia Commons\nPAGE: {i["descriptionurl"]}\nNow look at it and check that it shows the right thing.')
main()
