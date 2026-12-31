#!/usr/bin/env python3
"""Build a .rvm project for the Ranking Video Maker from project.json. Only needs Python 3.8+."""
import base64, json, re, struct, sys, urllib.request, urllib.parse
from pathlib import Path

SITE = 'https://manishtimalsina10.github.io/ranking-video-maker/'
UA = {'User-Agent': 'Mozilla/5.0 (ranking-video-skill)'}
def T(bg, color, labelc, unitc, card, pillar='solid'): return dict(bg=bg, color=color, labelc=labelc, unitc=unitc, card=card, pillar=pillar)
THEMES = {
 'pink': T('desert','#e0587a','#000000','#f7b98f','classic'), 'gold': T('city','#d6a23e','#161616','#ffe2a0','dark'),
 'city3d': T('city3d','#5b6cff','#0d1030','#ffd27a','dark'), 'neon': T('neon','#ff2bd6','#0a0014','#3cf2ff','dark','neon'),
 'space': T('space','#3f6fd8','#0b1230','#9fd0ff','classic'), 'sunset': T('sunset','#ef7440','#2a0f1c','#ffd29a','classic'),
 'flags': T('night','#3c3c41','#000000','#ffffff','classic','flag'), 'stadium': T('stadium','#2f7de1','#06142b','#9fd3ff','dark'),
 'cricket': T('pitch','#1f6fb8','#0b1e33','#ffe27a','classic'), 'peaks': T('mountains','#4a6fa5','#0e1a2e','#ffffff','classic'),
 'nepal': T('nepal','#c8102e','#1a0610','#ffd08a','dark'), 'snow': T('snow','#7fb0e8','#0a1a33','#dff0ff','dark'),
 'field': T('field','#38a169','#0f2a1a','#e2ffd0','minimal')}
MUSIC = ['Heroic Age','Rising Game','Movement Proposition','Volatile Reaction','Hitman','Cut and Run','Five Armies','Exhilarate',
 'Monkeys Spinning Monkeys','Fluffing a Duck','Sneaky Snitch','Run Amok','Hyperfun','Itty Bitty 8 Bit','Wallpaper','Carefree',
 'Local Forecast - Elevator','Life of Riley','Cipher','Werq','Easy Lemon','Investigations','Impact Prelude','Crusade']
MODES = ['pillars','map','versus','guess','swipe']
KNOWN = set('''mode title sub unit prefix numfmt rank endText subscribe theme bg card pillar color labelc unitc blur dim per intro outro mvol sfx order
 aspect res fps topicText credit photoCredits ytTitle ytDesc ytTags ytComment ytsTitle ytsDesc thumbText sthumbText shortTop guessAsk guessClue guessSec hook hookText'''.split())
errors, warns = [], []

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r: return r.read()

def sniff(b):
    if b[:4] == b'<svg': return 'image/svg+xml', '.svg'
    if b[:3] == b'\xff\xd8\xff': return 'image/jpeg', '.jpg'
    if b[:8] == b'\x89PNG\r\n\x1a\n': return 'image/png', '.png'
    if b[:4] == b'RIFF' and b[8:12] == b'WEBP': return 'image/webp', '.webp'
    if b[:4] == b'GIF8': return 'image/gif', '.gif'
    if b[4:8] == b'ftyp': return ('image/heic', '.heic') if b[8:12] in (b'heic', b'heix', b'mif1') else ('video/mp4', '.mp4')
    if b[:4] == b'\x1aE\xdf\xa3': return 'video/webm', '.webm'
    if b[:3] == b'ID3' or b[:2] in (b'\xff\xfb', b'\xff\xf3', b'\xff\xf2'): return 'audio/mpeg', '.mp3'
    if b[:4] == b'RIFF' and b[8:12] == b'WAVE': return 'audio/wav', '.wav'
    return None, ''

def whole_flag(png):
    # cards are square and would cut the sides off a flag: show the whole flag on a blurred copy of itself
    u = 'data:image/png;base64,' + base64.b64encode(png).decode()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="900" viewBox="0 0 900 900"><defs><filter id="b" x="0" y="0" width="1" height="1"><feGaussianBlur stdDeviation="28"/></filter></defs>'
            f'<rect width="900" height="900" fill="#1a1216"/><image href="{u}" x="-60" y="-60" width="1020" height="1020" preserveAspectRatio="xMidYMid slice" filter="url(#b)" opacity=".55"/>'
            f'<image href="{u}" x="20" y="20" width="860" height="860" preserveAspectRatio="xMidYMid meet"/></svg>').encode()

def slug(s): return re.sub(r'-+', '-', re.sub(r'[^\w]+', '-', s)).strip('-')

def main():
    if len(sys.argv) < 2: sys.exit('Use: python3 build_rvm.py project.json [output.rvm]')
    pj = Path(sys.argv[1]).resolve(); base = pj.parent
    p = json.loads(pj.read_text(encoding='utf-8')); st = dict(p.get('settings', {})); blobs, types = [], []
    def add(data, name, kinds):
        t, ext = sniff(data)
        if not t or t.split('/')[0] not in kinds or t == 'image/heic':
            errors.append(f'{name}: not a file the tool can use (needs {" or ".join(kinds)}; photos as JPG, PNG or WebP)'); return None
        blobs.append(data); types.append(t); return {'i': len(blobs) - 1, 'name': name if Path(name).suffix else name + ext}
    def local(path, kinds):
        f = (base / path).resolve()
        if not f.is_file(): errors.append(f'File not found: {path}'); return None
        return add(f.read_bytes(), f.name, kinds)

    for k in st:
        if k not in KNOWN: errors.append(f'Unknown setting: {k}')
    for k in ('title', 'sub', 'ytTitle', 'ytDesc', 'ytTags', 'credit'):
        if not st.get(k): warns.append(f'Setting "{k}" is empty')
    mode = st.setdefault('mode', 'pillars'); theme = st.get('theme', 'nepal')
    if mode not in MODES: errors.append(f'mode must be one of {", ".join(MODES)}')
    if theme not in THEMES: errors.append(f'theme must be one of {", ".join(THEMES)}'); theme = 'nepal'
    S = {'unit': '', 'prefix': '', 'numfmt': 'short', 'rank': True, 'per': 4.5, 'res': '2160', 'order': 'asc', 'quality': 'max', 'qset': True, 'theme': theme, **THEMES[theme], **st}
    if len(S.get('topicText', '')) > 32: warns.append('topicText is long and may be small on screen')
    if len(S.get('ytTitle', '')) > 100: errors.append('ytTitle is over 100 characters: YouTube will refuse it')
    if len(S.get('ytTags', '')) > 480: warns.append('ytTags is close to or over the 500 character limit')

    head = {'v': 2, 'S': S, 'items': [], 'raceLabels': []}
    if p.get('background'):
        head['bg'] = local(p['background'], ['image', 'video']); S['bg'] = 'image'; S.setdefault('blur', 2)
        if S['pillar'] == 'flag': warns.append('Flag poles hide most of a background picture')
    codes = {}
    if any(i.get('flag') for i in p.get('items', [])):
        try: codes = {v.lower(): k for k, v in json.loads(get('https://flagcdn.com/en/codes.json')).items()}
        except Exception as e: errors.append(f'Could not load flags ({e}). Use "theme": "flags" and remove "flag" if there is no internet')
    codes.update({k: v for k, v in {'uae': 'ae', 'usa': 'us', 'uk': 'gb', 'turkey': 'tr', 'czech republic': 'cz', 'ivory coast': 'ci', 'vatican': 'va', 'burma': 'mm'}.items() if codes})
    seen, credits = set(), []
    for n, it in enumerate(p.get('items', []), 1):
        name = str(it.get('name', '')).strip(); v = it.get('value')
        if not name: errors.append(f'Item {n} has no name'); continue
        if name.lower() in seen: errors.append(f'{name} is in the list twice')
        seen.add(name.lower())
        if isinstance(v, bool) or not isinstance(v, (int, float)): errors.append(f'{name}: value must be a plain number, such as 342000'); v = 0
        if not it.get('source'): errors.append(f'{name}: no source')
        if len(it.get('fact', '')) > 45: warns.append(f'{name}: the fact is long and may be small')
        media = None
        if it.get('video'):
            media = local(it['video'], ['video'])
            if media:
                media.update(start=float(it.get('start', 0)), len=float(it.get('length', 0)), snd=bool(it.get('sound')))
                if len(blobs[media['i']]) > 60e6: warns.append(f'{name}: the clip is over 60 MB. Cut it shorter')
        elif it.get('photo'): media = local(it['photo'], ['image'])
        elif it.get('flag') and codes and mode in ('pillars', 'versus', 'map') and S['pillar'] != 'flag':  # the other types load the flag by themselves
            c = codes.get(str(it.get('country') or name).lower())
            if not c: errors.append(f'{name}: no flag found. Add "country" with the full English country name')
            else:
                try: media = add(whole_flag(get(f'https://flagcdn.com/w1280/{c}.png')), slug(name) + '-flag.svg', ['image'])
                except Exception as e: errors.append(f'{name}: flag download failed ({e})')
        if not media and not it.get('flag') and mode in ('pillars', 'guess', 'versus', 'swipe') and S['pillar'] != 'flag': warns.append(f'{name}: no picture')
        if it.get('credit'): credits.append(f'{name}: {it["credit"]}')
        elif it.get('photo') or it.get('video'): warns.append(f'{name}: no photo credit (fine if it is your own)')
        head['items'].append({'name': name, 'raw': str(it.get('raw', v)), 'value': v, 'fact': it.get('fact', ''), 'country': it.get('country', ''), **({'media': media} if media else {})})
    if not head['items']: errors.append('There are no items')
    if mode == 'versus' and not 2 <= len(head['items']) <= 5: errors.append('versus needs 2 to 5 items')
    if credits and not S.get('photoCredits'): S['photoCredits'] = '\n'.join(credits)
    extra = ''
    if S.get('photoCredits'): extra += '\n\n📷 Photos\n' + S['photoCredits']
    if p.get('music'):
        t = next((m for m in MUSIC if m.lower() == str(p['music']).lower()), None)
        if t:
            try:
                head['music'] = add(get(SITE + 'music/' + slug(t).lower() + '.mp3'), f'{t} (Kevin MacLeod)', ['audio'])
                if head['music']: head['music']['name'] = f'{t} (Kevin MacLeod)'
                lic = f'"{t}" Kevin MacLeod (incompetech.com)\nLicensed under Creative Commons: By Attribution 4.0 License\nhttp://creativecommons.org/licenses/by/4.0/'
                S['musicCredit'] = lic; extra += '\n\n🎵 Music: ' + lic
            except Exception as e: errors.append(f'Music download failed ({e})')
        else: head['music'] = local(p['music'], ['audio', 'video'])
    if S.get('ytDesc'): S['ytDesc'] += extra
    if len(S.get('ytDesc', '')) > 5000: errors.append('The description with credits is over 5000 characters: shorten it')

    for w in warns: print('WARNING:', w)
    for e in errors: print('ERROR:', e)
    if errors: sys.exit(1)
    head['sizes'] = [len(b) for b in blobs]; head['types'] = types
    j = json.dumps(head, ensure_ascii=False).encode('utf-8')
    out = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else base / f'{slug(S["title"] + " " + S.get("sub", ""))[:70] or "video"}.rvm'
    with open(out, 'wb') as f:
        f.write(b'RVM1' + struct.pack('<I', len(j)) + j)
        for b in blobs: f.write(b)
    txt = out.with_name(out.stem + ' - YouTube text.txt')
    txt.write_text(f'TITLE\n{S.get("ytTitle","")}\n\nDESCRIPTION\n{S.get("ytDesc","")}\n\nTAGS\n{S.get("ytTags","")}\n\nSOURCES\n' + '\n'.join(f'{i.get("name")}: {i.get("value")} - {i.get("source")}' for i in p['items']) + '\n', encoding='utf-8')
    print(f'OK: {out} ({out.stat().st_size/1e6:.1f} MB, {len(head["items"])} items, {sum("media" in i for i in head["items"])} with a picture or clip)')
    print(f'OK: {txt}')
main()
