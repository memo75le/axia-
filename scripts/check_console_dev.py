#!/usr/bin/env python3
"""Static integrity checks for AXIA Console-Dev."""
from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
app=root/"apps"/"axia-console-dev"
html=(app/"index.html").read_text(encoding="utf-8")
css=(app/"console-dev.css").read_text(encoding="utf-8")
js=(app/"console-dev.js").read_text(encoding="utf-8")
required={"overview","platforms","apps","websites","apis","lab","agents","environments","deployments","logs","security","infrastructure","team","settings"}
views=set(re.findall(r'id="view-([a-z-]+)"',html))
nav=set(re.findall(r'data-view="([a-z-]+)"',html))
assert required <= views, f"Missing views: {required-views}"
assert required <= nav, f"Missing nav items: {required-nav}"
assert len(re.findall(r'\["MP\d{2}"',js))==20, "Expected exactly 20 platform records"
assert all(x in js for x in ['"MP01","Finance"','"MP14","Mobilité"','"MP16","Commerce"'])
assert "Environnement de démonstration" in html and "Aucun déploiement confirmé" in html
assert "prefers-reduced-motion" in css and "@media(max-width:540px)" in css
assert "noopener noreferrer" in html
assert "non production" in (app/"README.md").read_text(encoding="utf-8").lower()
print("AXIA Console-Dev static checks: OK")
print(f"Views: {len(required)} | Platforms: 20 | Responsive + demo safeguards: OK")
