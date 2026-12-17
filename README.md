# LeadGeneratingTool

Agentor AutoPilot lead generation for Saudi/GCC businesses that fit [Agentor](https://agentor.sa).

> **Private repo.** The run folders hold business contact data. Keep this repository private.

## Layout

- `styles/` : Lead Book HTML styles and the restyle scripts. `style_3_ksa.html` is the default. See `styles/README.md`.
- `autopilot-YYYY-MM-DD/` : one folder per AutoPilot run, with the Lead Book HTML, the CRM CSV and (newer runs) a pipeline CSV and `records.json`.

## Restyle a Lead Book

```
python3 -I styles/restyle_to_professional.py in.html out.html [YYYY-MM-DD]          # KSA style (default)
python3 -I styles/restyle_to_professional.py in.html out.html [YYYY-MM-DD] --plain  # neutral professional
```

## Runs

| Run | Contents |
|---|---|
| 2026-12-12 | Lead Book (original, professional, Saudi styles), leads CSV |
| 2026-12-16 | Lead Book, leads CSV, pipeline CSV, records.json |
