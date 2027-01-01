#!/usr/bin/env python3
"""Validate the public AXIA catalogue snapshot and its local logo assets."""

import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "apps" / "axia-catalogue"
REGISTRY = CATALOGUE / "platforms.json"
ALLOWED_STATUSES = {"planned", "development", "beta", "operational"}
EXPECTED_CODES = {f"MP{number:02d}" for number in range(1, 21)}
SAFE_LOGO = re.compile(r"^\./assets/platform-logos/[a-z0-9-]+\.svg$")


def main() -> None:
    payload = json.loads(REGISTRY.read_text(encoding="utf-8"))
    items = payload.get("items")
    assert isinstance(items, list), "Le registre doit contenir une liste items."
    assert len(items) == 20, f"20 plateformes attendues, {len(items)} trouvées."

    codes = [item.get("code") for item in items]
    assert set(codes) == EXPECTED_CODES, "Les codes MP01 à MP20 doivent être présents une seule fois."
    assert len(codes) == len(set(codes)), "Les codes plateformes doivent être uniques."

    for item in items:
        code = item["code"]
        assert item.get("name"), f"{code}: nom manquant."
        assert item.get("status") in ALLOWED_STATUSES, f"{code}: statut invalide."
        logo = item.get("logo")
        assert isinstance(logo, str) and SAFE_LOGO.fullmatch(logo), f"{code}: chemin de logo non autorisé."
        logo_path = (CATALOGUE / logo.removeprefix("./")).resolve()
        assert logo_path.is_relative_to(CATALOGUE.resolve()), f"{code}: logo hors du catalogue."
        assert logo_path.is_file(), f"{code}: fichier logo absent ({logo})."
        root = ET.parse(logo_path).getroot()
        assert root.tag.endswith("svg"), f"{code}: le fichier logo n'est pas un SVG."
        assert any(element.tag.endswith("title") and (element.text or "").strip() for element in root), (
            f"{code}: titre accessible manquant dans le SVG."
        )

    fallback = CATALOGUE / "assets" / "platform-logos" / "axia-mark.svg"
    assert fallback.is_file(), "Logo de secours AXIA manquant."
    ET.parse(fallback)

    catalogue_js = (CATALOGUE / "catalogue.js").read_text(encoding="utf-8")
    assert "fallbackLogo" in catalogue_js, "Le catalogue doit prévoir un logo de secours."
    assert "loading = \"lazy\"" in catalogue_js, "Les logos doivent être chargés de façon différée."

    index_html = (CATALOGUE / "index.html").read_text(encoding="utf-8")
    platform_html = (CATALOGUE / "platform.html").read_text(encoding="utf-8")
    platform_js = (CATALOGUE / "platform.js").read_text(encoding="utf-8")
    assert 'src="./catalogue.js"' in index_html, "Le catalogue doit charger son script local."
    assert 'src="./platform.js"' in platform_html, "La fiche plateforme doit charger son script local."
    assert 'href="./"' in index_html and 'href="./"' in platform_html, (
        "Les retours à l’accueil doivent fonctionner à la racine et sous un sous-chemin."
    )
    assert 'href="/catalogue/"' not in index_html + platform_html, (
        "Les liens absolus /catalogue/ cassent sur un hébergement statique à la racine."
    )
    assert 'href="/health/live"' not in platform_html, (
        "La vitrine statique ne doit pas exposer un endpoint backend inexistant."
    )
    assert './platform.html?code=${encodeURIComponent(platform.code)}' in catalogue_js, "Les fiches doivent utiliser une navigation relative."
    assert 'fetch("./platforms.json"' in catalogue_js and 'readJson("./platforms.json")' in platform_js, (
        "Le registre statique doit rester disponible sans API."
    )
    print("Navigation statique validée : accueil, fiches et repli sans API.")
    print("Catalogue AXIA valide : 20 plateformes, statuts autorisés, 20 SVG accessibles et logo de secours.")


if __name__ == "__main__":
    main()
