import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
forbidden = re.compile(r"platform-(?:0[1-9]|1[0-9]|20)-(?:[a-z-]+)")
violations = []
for path in root.rglob("*"):
    if path.is_file() and ".git" not in path.parts:
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for match in forbidden.findall(text):
            if match != "platform-18-facturation-interne":
                violations.append((path, match))
if violations:
    raise SystemExit("cross-platform references: " + repr(violations[:20]))
print("PASS: no cross-platform dependency")
