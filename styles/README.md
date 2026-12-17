# Lead Book styles

- **style_3_ksa.html** — DEFAULT. Built-for-Saudi version of style_2: Saudi green accent (#0b5d3b) with a sand-gold detail, warm sand background, bilingual Arabic/English headings and cover, IBM Plex Sans Arabic, a faint geometric pattern in the header, Riyadh time and the Hijri (Umm al-Qura) date.
- **style_2_professional.html** — neutral professional (navy accent, no KSA touches).
- **style_1.html** — original colorful design. Reference only.

All three share the same HTML structure and JS; only CSS and labels differ, so the lead data is identical.

Convert any Lead Book built by the autopilot skill:
`python3 -I restyle_to_professional.py in.html out.html [YYYY-MM-DD]` → style_3_ksa (default)
add `--plain` → style_2. (Uses restyle_style2.py and restyle_ksa.py in this folder.)
