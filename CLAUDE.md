# Ranking Video Maker: guide for Claude

A free browser tool that makes ranking videos, used for the channel "Nepal Data Desk".
Live: https://manishtimalsina10.github.io/ranking-video-maker/ · Photo downloader: `/photos.html`

GitHub Pages publishes the `main` branch as it is. There is no build step. **A push to `main` changes the live tool for everyone who uses it.**

## Working with the owner
- They are not a programmer. Use short, simple English, no code or jargon. Say what changed and where to click.
- Main features stay at the front; everything else goes under "More options".
- Always use real numbers with a source. Never invent data.
- Say plainly what was tested and what was not.
- This project is public. Never put keys, passwords, emails or private files in it.

## Files
- `index.html`: the whole tool (HTML, CSS and JavaScript in one file). Edit it directly.
- `photos.html`: photo downloader. `old.html`: previous design, keep as it is. `new.html`: forwards old links.
- `lib/`: three.js, MP4 writer, map shapes. `music/`: free songs by Kevin MacLeod (CC BY 4.0, credit needed).
- `brand/nepal-data-desk.rvb`: logo, name, intro and outro. The link `…/#kit=nepal-data-desk` loads it on a new device.
- `skill/nepal-ranking-video/`: how to prepare a video (research, photos, clips) and build a `.rvm` project file. **When asked for a ranking video or data for the tool, read its `SKILL.md` and follow it.**
- `tools/check.py`: checks before publishing. `tools/build_offline.py`: one-file offline copy.

## How index.html works
- The main script runs in a private block, so page JavaScript can't reach `S`, `items`, `L` or `cur`. In tests, use the page's buttons and fields.
- Find parts by their comment headings: `grep -n "^/\* ---" index.html`.
- `DEF` holds every default setting. `S` is the open project's settings, `items` its list. A new setting needs: a default in `DEF`, a field in the page with the same id, and its name in `FIELDS` or `CHECKS` (and `AUDIO_KEYS` if it changes timing or sound).
- Projects are saved in the visitor's own browser (IndexedDB `rpvm`). **Old projects must keep opening**: `restore()` merges them over `DEF`. When a default changes for old projects too, use a marker saved in `S`, as `qset` does for quality.
- `.rvm` project file: `RVM1`, a 4-byte little-endian header length, a JSON header (`S`, `items`, `sizes`, `types`), then the files one after another. `.rvb` brand kit: the same with `RVB1`.
- Shorts (9:16) start straight on the countdown: no title card or intro clip unless `shortIntro` is on. No outro clip either unless `clipsShorts` is on (`noOutro()`). Use `introSec()`, not `S.intro`, for timing.
- File size defaults to Maximum in every export.
- Photo crop: `media.crop` = {x, y, z}, saved in the project. `cover()` uses it through `el._crop`, which `syncCrops()` sets. Without a choice, tall pictures keep the top so heads are not cut off.
- Video export needs Chrome or Edge (WebCodecs).
- Export method (Export → More options, saved per computer): Automatic uses the graphics chip on Macs only and the software encoder elsewhere, because a Windows laptop's chip scrambled a video whose preview was perfect. Do not change that default back.

## Change, test, publish
1. `git pull` first: changes may have come from another device.
2. Make the change.
3. Start a server in this folder: `python3 -m http.server 8765`, and open http://localhost:8765/ in a browser.
4. Test what you changed in 16:9 and 9:16, look at the picture, and check the browser console. **Quick draft** makes a fast small export. A new address such as http://test.localhost:8765/ starts with nothing saved, like a new visitor. Put test files in `_t/` and delete it afterwards.
5. `python3 tools/check.py`
6. Commit and push to `main` when the owner has asked for the change to go live. The live page updates in about a minute: check that it matches.

To undo a bad update: `git revert <commit>`, then push.
