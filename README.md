# Mikell Digital

Netlify publishes `public/` to https://mikell-digital.netlify.app on every push to `main`.

- `public/index.html`: the agency site.
- `public/preview/<slug>/`: concept demos for prospects (noindexed via `public/_headers` and `public/robots.txt`).
- `tools/build_demo.py <batch.json>`: builds demos from verified prospect data.
- `prospects/`: one JSON file per batch, plus details each owner must confirm before launch.
- `RUNBOOK.md`: the daily prospecting procedure.
