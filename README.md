# LeadGeneratingTool

Agentor AutoPilot lead generation for Saudi/GCC businesses that fit [Agentor](https://agentor.sa).

> **Password protected.** The lead data and Lead Book pages here are encrypted with [StatiCrypt](https://github.com/robinmoisson/staticrypt). The plain Lead Books, CSVs and records.json are kept in the Claude project files, not in this repo.

## Layout

- `styles/` : Lead Book HTML styles and the restyle scripts. `style_3_ksa.html` is the default. See `styles/README.md`.
- `index.html`, `assets/`, `data/` : the home page, a React app. It holds no lead data; the `.enc` files in `data/` are encrypted and load after the password is entered.
- `autopilot-YYYY-MM-DD/` : one folder per AutoPilot run, with its encrypted Lead Book HTML. Each Lead Book has an Export CSV button once unlocked.
- `.github/ISSUE_TEMPLATE/request-leads.yml` : the "Request leads" form linked from the site.
- Live site: https://hardikbhojak.github.io/LeadGeneratingTool/ (home page is the combined All leads book)

## Restyle a Lead Book

```
python3 -I styles/restyle_to_professional.py in.html out.html [YYYY-MM-DD]          # KSA style (default)
python3 -I styles/restyle_to_professional.py in.html out.html [YYYY-MM-DD] --plain  # neutral professional
```
