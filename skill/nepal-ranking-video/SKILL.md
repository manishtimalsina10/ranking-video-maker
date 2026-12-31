---
name: nepal-ranking-video
description: Prepares a complete ranking, countdown or quiz video for the Ranking Video Maker tool (manishtimalsina10.github.io/ranking-video-maker). Researches real numbers with sources, collects photos, flags and short video clips, and saves one .rvm project file with everything already loaded, plus YouTube title, description and tags. Use when the user asks for a ranking video, a "top 10" or "top 15" list, a countdown video, data for "our tool", photos or videos loaded into the tool, or a video for Nepal Data Desk.
---

# Ranking video, ready to open in the tool

The result is one `.rvm` file. The user opens it in the tool with **Projects → Open file…** and everything is already there: list, numbers, photos, clips, title, colours, music and YouTube text. They then only watch, adjust and export.

Write to the user in short, simple English. They are not a programmer: don't show code or JSON.

## Steps

1. **Topic.** If the user gave one, start. Ask only if you can't tell what is being ranked. Defaults: top 15, 3D pillars, 4K, smallest first.
2. **Research real numbers.** Search the web and open the source pages.
   - Never invent, guess or fill in a number. If an item has no good source, leave it out or make the list shorter, and say so.
   - Prefer official sources (government, World Bank, UN, the company or channel page), then well-known news.
   - Use one source and one year for the whole list when possible. If years or methods differ, say so in the description.
   - Check the top 3, and anything surprising, in a second source. Note items that are close enough to swap.
   - Look for items that are missing from the source but should be on the list.
3. **Show the list before building**: rank, name, number, source, year, and any doubts. Continue unless the user asked to approve it first, or a doubt could change the top 3.
4. **Get pictures or clips.** Make a working folder in the user's current folder, named after the topic.
   - Countries: put `"flag": true` on the item. The builder downloads the flag.
   - People, places, things: `python3 scripts/find_media.py "Name" --out FOLDER/media`. It saves a free-licence photo from Wikipedia or Wikimedia Commons and prints its credit line. For a clip add `--video`.
   - **Look at every picture** before using it. It must show the right thing, clearly. If the search found the wrong one, try a more exact name, or ask the user for a photo.
   - The user's own photos or videos: use those files directly.
   - Don't download or copy video or music from YouTube, TikTok, Facebook or TV. Don't use stock-site pictures with a watermark.
   - Don't decide who a person is from their face. Rely on the page the picture came from.
5. **Write `project.json`** (format below) and build:
   `python3 scripts/build_rvm.py FOLDER/project.json`
   Fix every ERROR. Read each WARNING and fix it or tell the user.
6. **Deliver.** Give the user the `.rvm` file and say:
   - Open https://manishtimalsina10.github.io/ranking-video-maker/ in Chrome or Edge → **Projects → Open file…** → choose the file.
   - Press **Play** and watch it all, then **Export**.
   - What is uncertain about the numbers, and any item without a picture.
   - The title, description and tags (also saved inside the file, under **YouTube**).

The channel logo, intro and outro are not in this file. They come from the brand kit, loaded once in the tool: **Channel → Load brand kit…**.

## project.json

```json
{
  "settings": {
    "mode": "pillars",
    "title": "NEPALIS ABROAD",
    "sub": "Top 15 countries where Nepalis live",
    "topicText": "Where do Nepalis live?",
    "unit": "Nepalis",
    "prefix": "",
    "theme": "nepal",
    "endText": "Which country are you in? Comment below!",
    "credit": "Data: Foreign Ministry of Nepal, 2026",
    "ytTitle": "…", "ytDesc": "…", "ytTags": "tag one, tag two"
  },
  "music": "Cut and Run",
  "background": "media/background.jpg",
  "items": [
    {"name": "Japan", "value": 342000, "fact": "Embassy of Nepal, 2026", "flag": true, "source": "https://…"},
    {"name": "Mount Everest", "value": 8849, "photo": "media/everest.jpg", "credit": "Photo: name, CC BY 4.0", "source": "https://…"},
    {"name": "Pokhara", "value": 500000, "video": "media/pokhara.mp4", "start": 2, "length": 6, "sound": false, "source": "https://…"}
  ]
}
```

File paths are relative to `project.json`. `music`, `background`, `photo`, `video`, `flag`, `fact` and `credit` are optional. `source` is required for every item (it is checked, not shown in the video).

**Settings**
- `mode`: `pillars` (default, best), `map` (countries only), `versus` (2 to 5 items), `guess` (picture quiz), `swipe` (higher or lower). For other types (bar race, timeline, tier list, fact or myth, MCQ quiz, then vs now), don't build a file: give the user the finished list to paste in **List → Paste or import**, after they choose the type in **Type**, which shows how to write each line.
- `theme`: pink, gold, city3d, neon, space, sunset, flags, stadium, cricket, peaks, nepal, snow, field. `flags` shows real flags on poles and needs no pictures. `nepal` suits Nepal topics.
- `unit`: the word under the number. `prefix`: such as `$` or `Rs `.
- `numfmt`: `short` (403M), `full` (403,000,000), `np` (Lakh, Crore, Arba), `typed` (shows the item's `"raw"` text).
- `order`: `asc` (winner last, default), `desc`, `list`.
- `per`: seconds per item, default 4.5.
- `title`: 1 to 4 words, capitals. `topicText`: the small line at the top, up to about 25 letters. Nepali text works.
- `fact`: up to about 40 letters.

**Music** (Kevin MacLeod, free with credit; the builder adds the credit): Heroic Age, Rising Game, Movement Proposition, Volatile Reaction, Hitman, Cut and Run, Five Armies, Exhilarate (epic); Monkeys Spinning Monkeys, Fluffing a Duck, Sneaky Snitch, Run Amok, Hyperfun, Itty Bitty 8 Bit (fun); Wallpaper, Carefree, Local Forecast - Elevator, Life of Riley, Cipher, Werq, Easy Lemon (calm); Investigations, Impact Prelude, Crusade (mystery). A path to the user's own music file also works.

## YouTube text

- **Title:** under 70 characters, a question or a surprise, with the year. It must be true.
- **Description:** two lines on what the video shows, one line in Nepali for Nepal topics, a question for comments, an "About the numbers" part with source, year and limits, then "Subscribe to Nepal Data Desk", then 3 hashtags. Don't add the music or photo credits yourself: the builder does.
- **Tags:** 12 to 20, English and Nepali.

## If something fails

- **No internet for the scripts** (common in Claude chat on the web): build without the flags, photos and music, using `"theme": "flags"` for countries, because the tool then loads flags itself. Tell the user to use **List → Auto-find photos** and **Music** in the tool.
- **Python is missing:** ask the user before installing it.
- **ffmpeg is missing:** clips still work, but stay full length and can be large.
