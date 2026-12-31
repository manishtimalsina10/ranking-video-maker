#!/usr/bin/env python3
"""Make one offline copy of the tool: python3 tools/build_offline.py [output.html]"""
import re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent; B = 'https://manishtimalsina10.github.io/ranking-video-maker/'
out = Path(sys.argv[1]) if len(sys.argv) > 1 else R / 'ranking-video-maker.html'
s = (R / 'index.html').read_text(encoding='utf-8')
s = re.sub(r'(href=")((?:photos\.html|[\w-]+\.xlsx|[\w-]+\.csv)")', lambda m: m[1] + B + m[2], s)
s = s.replace("'music/' + tr.f;", "'" + B + "music/' + encodeURIComponent(tr.f);")
s = re.sub(r'<script src="(lib/[^"]+\.js)"></script>', lambda m: '<script>' + (R / m[1]).read_text(encoding='utf-8') + '</script>', s)
out.write_text(s, encoding='utf-8'); print('Saved', out)
