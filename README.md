# monetoscope-daily

This repository is the whole of monetoscope.geopolitheos.com. Hostinger auto-deploys it on every push to `main`.
The magazine pages (`index.html`, `issues/`, `_astro/`) were imported from the live site; the daily pages live in `daily/`.

- `daily/markets/`: daily markets briefing (refreshed by a scheduled Claude run)
- `daily/africa/`: business and investment news, sub-Saharan Africa focus (refreshed daily)
- `daily/wisdom/`: daily biblical financial wisdom by Dr. Prosper Stephane Ateba Bouli
- `daily/_build/`: the page generator (blocked from the web by `.htaccess`)

## Post a daily wisdom entry
Open `daily/wisdom/entries.json` on GitHub, click the pencil icon, add a block at the top of the list, and commit:

```json
{
  "date": "2026-12-04",
  "title": "Your title",
  "scripture": "The verse text.",
  "reference": "Book 1:2 (KJV)",
  "reflection": [
    "First paragraph.",
    "Second paragraph."
  ],
  "principle": "One sentence to remember."
},
```

Blocks are separated by commas, with no comma after the last one. The page shows the newest entry dated today or earlier, so you can write ahead. Delete the sample entry (`"placeholder": true`) once your first real one is in.

Optional extras in an entry: `"series": "Divine Financial Nuggets"` shows a label above the title. Inside `reflection`, `**text**` is bold, a paragraph starting with `- ` becomes a bullet point, and one starting with `## ` becomes a subheading.

To add the day's song, put the MP3 in `daily/wisdom/audio/` and add to the entry:
`"audio": {"src": "audio/2026-12-16-your-ways-are-sure.mp3", "title": "Song title", "note": "excerpt"}`. A player then appears under the verse. `note` is optional.
