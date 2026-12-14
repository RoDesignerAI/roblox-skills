"""Fail if a SKILL.md frontmatter is not valid YAML or breaks the Agent Skills limits."""
import glob
import sys

import yaml

bad = 0
for p in sorted(glob.glob("plugins/roblox-skills/skills/*/SKILL.md")):
    text = open(p, encoding="utf-8").read()
    try:
        d = yaml.safe_load(text.split("---", 2)[1])
        name, desc = d["name"], d["description"]
    except Exception as e:
        print(f"{p}: {e}")
        bad += 1
        continue
    if name != p.split("/")[-2]:
        print(f"{p}: name {name!r} does not match the folder")
        bad += 1
    if not 0 < len(desc) <= 1024:
        print(f"{p}: description is {len(desc)} chars (limit 1024)")
        bad += 1
print(f"{'FAIL' if bad else 'ok'}: {bad} problem(s)")
sys.exit(1 if bad else 0)
