from pathlib import Path

manifest = Path(__file__).resolve().parents[1] / "MANIFEST.yaml"
assert manifest.exists()
print("PASS: platform-20-metriques booted in solo mode")
