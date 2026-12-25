# Deeksha Nayak — GitHub profile repository

This repository contains a simple resume-based README, dark/light terminal header assets, and the script used to regenerate those headers.

## Regenerate the header images

Requirements: Python 3.9+ (standard library only).

From the repository root:

```bash
python3 generator/generate.py
```

The README loads the generated images from `assets/dark/header.svg` and `assets/light/header.svg` on the `main` branch.

## Optional contribution-snake workflow

The workflow in `.github/workflows/snake.yml` generates contribution-snake SVGs in an `output` branch. It is independent of the README layout. Run it manually from the repository's Actions tab or let its schedule run. The repository's Actions settings must allow workflows to write repository contents.
