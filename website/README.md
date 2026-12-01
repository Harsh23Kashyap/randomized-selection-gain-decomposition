# website

Static Vite and TypeScript site for this study.

- `npm ci`, then `npm run build` (runs build/project_data.py, which copies per-set values from results/runs/eval-1/progress.jsonl into public/data.json, then writes dist/).
- `npm run check`: build/check_projection.py compares the site data with the run output.
- `npm run preview`: serves dist/ on 127.0.0.1.
- SITE_BASE sets the base path (default `./`).
- tools/check_export.py checks an exported case note: `python3 website/tools/check_export.py <case-note.json>` from the package folder.

Design notes: UI-SPEC.md, palette.json, UNSLOP_REVIEW.md.
