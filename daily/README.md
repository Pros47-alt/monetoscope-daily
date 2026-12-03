# monetoscope-daily

Hostinger auto-deploys this repository into `monetoscope.geopolitheos.com/daily/` on every push to `main`.

- `markets/`: daily markets briefing (refreshed by a scheduled Claude run)
- `africa/`: business and investment news, sub-Saharan Africa focus (refreshed daily)
- `wisdom/`: daily biblical financial wisdom by Dr. Prosper Stephane Ateba Bouli
- `_build/`: the page generator (blocked from the web by `.htaccess`)

## Post a daily wisdom entry
Open `wisdom/entries.json` on GitHub, click the pencil icon, add a block at the top of the list, and commit:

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
