"""Check every skills/<name>/SKILL.md: frontmatter name and description, sizes."""

import re
import sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".") / "skills"
bad = []
for d in sorted(p for p in root.iterdir() if p.is_dir()):
    f = d / "SKILL.md"
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", d.name):
        bad.append(f"{d.name}: names are lowercase letters, digits and dashes")
    if not f.is_file():
        bad.append(f"{d.name}: no SKILL.md")
        continue
    text = f.read_text()
    head = text[3:].partition("\n---")[0] if text.startswith("---") else ""
    if not re.search(rf"(?m)^name: {re.escape(d.name)}\s*$", head):
        bad.append(f"{d.name}: frontmatter name isn't {d.name}")
    if not re.search(r"(?m)^description: *\S", head):
        bad.append(f"{d.name}: no description")
    if re.search(r"(?m)^allowed-tools:", head) or re.search(r"!`[^`]*`", text):
        bad.append(f"{d.name}: allowed-tools and !`cmd` aren't used here")
    if len(text) > 30000 or sum(p.stat().st_size for p in d.rglob("*") if p.is_file()) > 1 << 20:
        bad.append(f"{d.name}: too big (30000 characters of SKILL.md, 1 MB in all)")
print("\n".join(bad) or f"{len(list(root.iterdir()))} skills ok")
sys.exit(1 if bad else 0)
