#!/usr/bin/env python3
"""Quick check before publishing: scripts parse, files that the pages need exist. Run from anywhere: python3 tools/check.py"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parent.parent; bad = []
node = shutil.which('node')
if not node: print('Node.js is not installed: the JavaScript syntax was NOT checked')
for page in ('index.html', 'photos.html'):
    s = (R / page).read_text(encoding='utf-8')
    if node:
        for n, js in enumerate(re.findall(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>', s, re.S), 1):
            with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as f: f.write(js)
            r = subprocess.run([node, '--check', f.name], capture_output=True, text=True); Path(f.name).unlink()
            if r.returncode: bad.append(f'{page}, script {n}: {r.stderr.strip()[:600]}')
    for ref in set(re.findall(r'(?:src|href)="([\w./-]+\.(?:js|html|xlsx|csv))"', s)) | {'music/' + m for m in re.findall(r'"f": "([\w-]+\.mp3)"', s)}:
        if not (R / ref).is_file(): bad.append(f'{page} needs {ref}, which is missing')
if (R / '_t').exists(): bad.append('the test folder _t is still here: delete it')
print('\n'.join('PROBLEM: ' + b for b in bad) or 'OK'); sys.exit(bool(bad))
