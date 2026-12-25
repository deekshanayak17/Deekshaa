"""Generate the dark and light terminal headers used by README.md.

Requirements: Python 3.9+; standard library only.
Run from the repository root: python generator/generate.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PALETTES = {
    "dark": {
        "bg": "#0d1117", "panel": "#161b22", "border": "#30363d",
        "text": "#e6edf3", "muted": "#8b949e", "accent": "#2dd4bf",
        "blue": "#38bdf8", "lime": "#a3e635",
    },
    "light": {
        "bg": "#ffffff", "panel": "#f6f8fa", "border": "#d0d7de",
        "text": "#1f2328", "muted": "#59636e", "accent": "#0d9488",
        "blue": "#0284c7", "lime": "#4d7c0f",
    },
}

def make_header(c: dict[str, str]) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="260" viewBox="0 0 900 260" role="img" aria-label="Deeksha Nayak — AWS Cloud and DevOps">
  <rect width="900" height="260" rx="14" fill="{c['bg']}" stroke="{c['border']}" stroke-width="2"/>
  <path d="M0 42H900" stroke="{c['border']}"/>
  <path d="M0 14Q0 0 14 0H886Q900 0 900 14V42H0Z" fill="{c['panel']}"/>
  <circle cx="25" cy="21" r="6" fill="#ff5f56"/>
  <circle cx="47" cy="21" r="6" fill="#ffbd2e"/>
  <circle cx="69" cy="21" r="6" fill="#27c93f"/>
  <text x="450" y="26" text-anchor="middle" font-family="monospace" font-size="12" fill="{c['muted']}">deeksha@cloud: ~/portfolio</text>
  <text x="32" y="91" font-family="monospace" font-size="16" font-weight="700" fill="{c['accent']}">$ whoami</text>
  <text x="32" y="132" font-family="Arial, sans-serif" font-size="30" font-weight="700" fill="{c['text']}">Deeksha Nayak</text>
  <text x="32" y="165" font-family="monospace" font-size="18" fill="{c['blue']}">AWS Cloud &amp; DevOps</text>
  <text x="32" y="205" font-family="monospace" font-size="14" fill="{c['muted']}">$ cat focus.txt</text>
  <text x="32" y="230" font-family="monospace" font-size="15" fill="{c['lime']}">Build. Automate. Scale. Secure.</text>
  <text x="820" y="185" text-anchor="middle" font-family="monospace" font-size="86" font-weight="700" fill="{c['accent']}" opacity="0.10">&gt;_</text>
</svg>'''

for theme, colors in PALETTES.items():
    folder = ROOT / "assets" / theme
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "header.svg").write_text(make_header(colors), encoding="utf-8")
    print(f"Generated assets/{theme}/header.svg")
