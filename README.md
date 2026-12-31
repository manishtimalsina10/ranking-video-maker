# Ranking pillars video maker

Make ranking videos in your browser: 3D pillar countdowns, bar races over the years, and head-to-head comparisons.

**Use it:** https://manishtimalsina10.github.io/ranking-video-maker/ (Chrome or Edge)

- Templates: most viewed songs, richest people, country comparison, cricket stats, channel bar race, X vs Y
- Three video types: 3D pillars countdown, bar race (paste a table of yearly numbers), head-to-head (2–5 items)
- Paste a list (`Name - 403M`, optional YouTube link and `[fact line]` at the end), import CSV or Excel, or paste only YouTube links and fill names, today's views and thumbnails from YouTube
- Honourable mentions strip before the countdown
- Pictures, video clips, or YouTube thumbnails fetched automatically
- Themes including neon and a 3D night city, card styles, your own pillar texture, rainbow colours
- Captions per item; your own recorded or uploaded voiceover; AI voice (OpenAI, your own key, kept only in your browser)
- Music, a sound per item, whoosh and boom effects, music dips under voices
- Channel name/logo, ending text and Subscribe button
- Bar race in a clean infographic style: country flags, rank numbers, value scale, timeline, data credit, side panel (#1 right now, total and share, key moments with automatic "X passes Y")
- Scenes after a bar race: then vs now, biggest climbers, final podium; YouTube chapters by decade
- Flag poles look: dark pillars with the name and number printed on them, a waving flag on a pole on top, brick floor and night sky (theme "Flag poles")
- Intro hook: a 2-second teaser at the start with a blurred #1, so viewers keep watching
- Ready-to-pin comment written with the title and description
- Templates grouped by video type, with a warning when the list does not fit the video type
- World map countdown: the map flies to each country, lights it up and shows its card, then zooms out to all of them
- Line chart race: lines growing over the years (choose Lines under Bar race look)
- Quiz: pause before the #1 with a countdown so viewers guess in the comments (pillars and map)
- Thumbnail designer: top 3 pictures, big #1, or hidden "Guess the #1" layouts with big text and an arrow
- Get any table from Wikipedia (cricket records, most-subscribed channels, box office…): pick the table and columns, pictures from each item's page; year columns become a bar race
- Rank YouTube channels (subscribers, views, videos) or the most viewed videos of a channel or a search, with today's numbers and pictures
- Get real data from the World Bank (GDP, population, GDP per person, military spending, exports, life expectancy) in one click
- Several channels: each has its own name, logo, intro/outro clips and linked YouTube channel; projects belong to a channel
- Channel intro and outro clips: upload once per channel, added to every export (optional for Shorts)
- Picture for each item from your computer, a pasted copied picture, or any link: YouTube, image links, Google Images, Google Photos/Drive, Dropbox, Imgur, Wikipedia or any web page with a preview picture
- Recent projects list (saved in your browser), plus project files (.rvm) you can reopen anywhere
- MP4 export: 16:9, 9:16 or 1:1, 720p to 4K, 30/60 fps; quick 360p draft; full video + 9:16 Short of the top N in one go
- YouTube thumbnail (1280×720 PNG), ready title, description with timestamps, tags and subtitles (.srt)
- Room for YouTube end-screen boxes at the end
- Upload straight to YouTube (needs your own Google Cloud OAuth client ID; see the setup steps in the tool)
- Undo/redo, works on phones

Everything runs in your browser. Nothing is uploaded, except the item texts sent to OpenAI when you generate an AI voice, and what you send to YouTube when you fill from or upload to it.

## New video types and extras
- **Guess the … quiz**: rounds with a blurred, zoomed or pixelated clue, a countdown and the answer (countries get their flag automatically).
- **Higher or lower?**: two items at a time; the next number is revealed with HIGHER or LOWER.
- **One number climbing**: a big counter through time with milestones and a growing line.
- **Bar race charts**: bubbles that grow and push each other, and a 2–3 way head-to-head with lead changes.
- **Drops**: show losses in red with a minus.
- **Backgrounds**: football stadium, cricket ground, snowy mountains, Nepal city at sunset, snowy night with falling snow.
- **Cut into Shorts**: split a ranking into 2–4 vertical parts, each with its own hook and a "Part 2 is next" ending.
- **Trending ideas**: turn today's YouTube trending videos in a country into a ranking.
- **Share link**: copy a link that opens the project (list, look and settings) for someone else.

## Bar races from Excel

- `bar-race-template.xlsx`: an empty template. Fill in the **Data** sheet (Name, optional Country / Picture / Colour, then one column per year), change **Settings** and **Key moments**, then use **Import CSV / Excel…**.
- `example-international-goals.xlsx`: a filled-in example with real data: men's international goals 2000–2026, from Wikipedia (December 2026). It is also the template "Most international goals 2000 → 2026".
- Empty cells keep the number from the year before. Set "Numbers in the table are" to "Amount each year" to have the app add up yearly numbers.

## Change the tool from another computer
Everything is in this repository. Clone it, open the folder in Claude Code and say what you want changed. `CLAUDE.md` tells Claude how the tool works, how to test it and how to publish it.
