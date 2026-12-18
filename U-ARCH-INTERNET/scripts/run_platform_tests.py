import subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[1]
for platform in sorted((root / "PLATFORMS").iterdir()):
    subprocess.run(["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_*.py"], cwd=platform, check=True)
    subprocess.run(["python3", "scripts/independence_audit.py"], cwd=platform, check=True)
print("PASS: all 20 platforms tested in solo mode")
