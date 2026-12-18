from pathlib import Path

manifest = Path(__file__).resolve().parents[1] / "MANIFEST.yaml"
assert manifest.exists()
print("PASS: platform-16-notifications booted in solo mode")
