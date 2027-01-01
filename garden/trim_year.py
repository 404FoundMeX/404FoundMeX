"""Keeps only the 3D year from github-profile-3d-contrib (MIT)."""
import xml.etree.ElementTree as ET
from pathlib import Path
from draw import THEMES, text

ROOT = Path(__file__).parent.parent
NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
BACK = {"dark": "#170c10", "light": "#f8efe6"}
for theme, t in THEMES.items():
    root = ET.parse(ROOT / f"profile-3d-contrib/year-{theme}.svg").getroot()
    style, _, city, _, _, foot = list(root)
    count = f"{int(foot[0].text):,}"
    words = text("Guess when I", 800, 232, 50, t["ink"]) + text("got serious.", 800, 294, 50, t["ink"])
    inner = "".join(ET.tostring(x, encoding="unicode") for x in (style, city))
    (ROOT / f"art/year-{theme}.svg").write_text(
        f'<svg xmlns="{NS}" viewBox="0 118 1280 720" width="1280" height="720" role="img" aria-labelledby="t"><title id="t">{count} contributions in a year, drawn as a small city</title>'
        f'<rect y="118" width="1280" height="720" rx="24" fill="{BACK[theme]}"/>{inner}{words}</svg>')
