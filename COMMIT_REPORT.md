# Commit Report

## Overview
- Provides a static preview workflow for the landing page via `/preview/` route and `render_preview` management command.
- Adds offline/proxy-friendly installation helpers and wheel-based install script.
- Documents the asset checklist for bees, product shots, and before/after visuals used by the landing.

## How to preview
1. Install deps from local wheels to bypass proxies:
   ```bash
   scripts/install_from_wheels.sh path/to/wheels
   ```
2. Generate a static HTML preview without touching the database:
   ```bash
   python manage.py render_preview --output preview.html
   ```
3. Or run the in-app preview endpoint:
   ```bash
   python manage.py runserver 0.0.0.0:8000
   # open http://localhost:8000/preview/
   ```

## Asset checklist
- Place required visuals under `static/landing-assets/` following `landing/ASSET_CHECKLIST.md` so parallax bees, before/after photos, cellular illustrations, testimonials, production shots, and product images load correctly.

## Notes
- If network is blocked, install Pillow and other deps from your wheel directory; see `scripts/clear_proxy_env.sh`/`.ps1` for clearing proxy vars before installs.
- To push these commits to the shared repo from this environment, ensure you're on the target branch (e.g., `front`) and run `git push origin front`; other machines can then pull with `git fetch && git checkout front`.
- If pushing is impossible, export a bundle and move it to another machine:
  ```bash
  scripts/export_branch_bundle.sh front ./front.bundle
  # then transfer front.bundle and apply it from another clone:
  git bundle unbundle front.bundle
  git checkout front
  ```
