"""Draw the link-preview cards (1200 x 630) shown when a page is shared.

    python3 scripts/make_social_cards.py      # needs Google Chrome (macOS path below)

Writes PNGs to assets/social/. Pages point to them with `image:` in their front matter;
the molecule viewer (separate repository) uses molecule-viewer.png.
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil
import subprocess
import tempfile

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
OUT = ASSETS / "social"

# file name: (title, line below it, picture)
CARDS = {
    "home": ("Shihab Ahmed", "Machine learning for chemistry &amp; materials science", "profile.jpg"),
    "research": ("Research", "Generative AI, molecular simulation, and lubricant chemistry", "projects/hindered-phenol.svg"),
    "publications": ("Publications", "Papers, talks, and posters", "projects/hindered-phenol.svg"),
    "playground": ("ML playground", "Machine-learning challenges beyond my research", "pets/nox-idle.png"),
    "blog": ("Blog", "Short reviews and project notes on simulation and ML", "projects/additive-pair.svg"),
    "digest": ("Research digest", "AI-written summaries of new papers in chemistry and materials", "projects/literature-antioxidants.svg"),
    "molecule-viewer": ("Molecule viewer", "Explore molecules and LAMMPS structures in your browser", "projects/additive-pair.svg"),
}

PAGE = """<!DOCTYPE html><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=block">
<style>
* {{ box-sizing: border-box; margin: 0; }}
body {{ width: 1200px; height: 630px; overflow: hidden; display: grid; grid-template-columns: 1fr 400px; gap: 56px; align-items: center;
  padding: 70px; background: #f6faf5; color: #1f1f1f; border-left: 18px solid #1d4f91; font-family: "Source Serif 4", Georgia, serif; }}
h1 {{ font-size: 84px; line-height: 1.08; font-weight: 600; }}
p {{ font-size: 36px; line-height: 1.35; margin-top: 26px; color: #1d4f91; }}
.site {{ font-size: 28px; color: #5e5e5e; margin-top: 54px; }}
.picture {{ height: 400px; display: flex; align-items: center; justify-content: center; background: #fff; border: 1px solid #e1e8df; border-radius: 12px; overflow: hidden; }}
img {{ width: {width}; height: {width}; object-fit: {fit}; }}
</style>
<div><h1>{title}</h1><p>{line}</p><p class="site">{site}</p></div>
<div class="picture"><img src="{picture}" alt=""></div>"""


def make(name):
    title, line, picture = CARDS[name]
    photo = picture.endswith(".jpg")
    folder = tempfile.mkdtemp()
    try:
        page = Path(folder) / "card.html"
        page.write_text(PAGE.format(
            title=title, line=line, picture=(ASSETS / picture).as_uri(), width="100%" if photo else "86%",
            fit="cover" if photo else "contain", site="shihabahmed.com" if name == "home" else "Shihab Ahmed · shihabahmed.com"))
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                        f"--user-data-dir={folder}/profile", "--window-size=1200,630", "--virtual-time-budget=5000",
                        f"--screenshot={OUT / (name + '.png')}", page.as_uri()], check=True, capture_output=True, timeout=50)
    finally:
        shutil.rmtree(folder, ignore_errors=True)  # Chrome may still be closing its profile
    print("wrote", f"assets/social/{name}.png")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(make, CARDS))
