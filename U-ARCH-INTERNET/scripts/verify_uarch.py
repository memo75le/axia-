from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
platforms = sorted((root / "PLATFORMS").iterdir())
assert len(platforms) == 20, len(platforms)
for platform in platforms:
    manifest = platform / "MANIFEST.yaml"
    assert manifest.exists()
    assert not list((platform / "interface-hooks" / "ui").glob("*.html"))
    assert not list((platform / "interface-hooks" / "frontend").glob("*.html"))
    assert not list((platform / "interface-hooks" / "api-publique").glob("*.py"))
    independence = (platform / "INDEPENDENCE.yaml").read_text()
    assert "inter_platform_contracts: []" in independence
print("PASS: exactly 20 platforms")
print("PASS: no UI or public API implementation")
print("PASS: empty inter-platform contract matrix")
