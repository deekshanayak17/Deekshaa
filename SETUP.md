# Deeksha Nayak — GitHub profile assets

This repository contains a resume-based profile README and personalized SVG assets in dark and light variants.

## Regenerate the assets

Requirements: Python 3.9+ (standard library only).

Run from the repository root:

```bash
python3 generator/generate.py
```

The script regenerates the terminal header, about, skills, experience, credentials, section dividers, contact badges and project cards under `assets/dark/` and `assets/light/`.

## Contribution snake workflow

`.github/workflows/snake.yml` generates contribution-snake SVGs in the `output` branch. It runs on pushes, daily, or manually from the Actions tab. In repository Settings → Actions → General, ensure workflows have read and write permissions for repository contents.

The README is intentionally kept simple and does not require these decorative assets to render.
