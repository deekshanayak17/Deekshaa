"""Wrap the generated contribution snake SVGs in a padded card."""
import re
from pathlib import Path

PAD = 28
FILES = [
    (Path("dist/github-snake.svg"), "#ffffff", "#d0d7de"),
    (Path("dist/github-snake-dark.svg"), "#0d1117", "#30363d"),
]

for path, background, border in FILES:
    if not path.exists():
        raise FileNotFoundError(f"Expected snake output was not created: {path}")
    svg = path.read_text(encoding="utf-8")
    match = re.search(r'viewBox="([^"]+)"', svg)
    if not match:
        raise ValueError(f"Missing SVG viewBox in {path}")
    x, y, width, height = map(float, match.group(1).split())
    nx, ny = x - PAD, y - PAD
    nw, nh = width + 2 * PAD, height + 2 * PAD
    svg = re.sub(
        r'<svg viewBox="[^"]+" width="[^"]+" height="[^"]+"',
        f'<svg viewBox="{nx:g} {ny:g} {nw:g} {nh:g}" width="{nw:g}" height="{nh:g}"',
        svg,
        count=1,
    )
    card = (
        f'<rect x="{nx + 1:g}" y="{ny + 1:g}" width="{nw - 2:g}" '
        f'height="{nh - 2:g}" rx="16" fill="{background}" '
        f'stroke="{border}" stroke-width="1.5"/>'
    )
    svg = re.sub(r'(<desc>.*?</desc>)', r'\1' + card, svg, count=1)
    path.write_text(svg, encoding="utf-8")
    print(f"Framed {path}")
