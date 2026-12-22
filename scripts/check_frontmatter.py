"""Fail if a SKILL.md frontmatter is not valid YAML or breaks the Agent Skills limits, or if the descriptions
together outgrow the skill list."""
import glob
import sys

import yaml

# Claude Code gives the descriptions of all skills together 1% of the context window (8,000 characters at 200K tokens) and
# drops whole descriptions past that, so that skill is less likely to start on its own.
LIST_LIMIT = 8000

bad = 0
listed = 0
for p in sorted(glob.glob("plugins/roblox-skills/skills/*/SKILL.md")):
    text = open(p, encoding="utf-8").read()
    try:
        d = yaml.safe_load(text.split("---", 2)[1])
        name, desc = d["name"], d["description"]
    except Exception as e:
        print(f"{p}: {e}")
        bad += 1
        continue
    listed += len(f"- roblox-skills:{name}: {desc}\n")
    if name != p.split("/")[-2]:
        print(f"{p}: name {name!r} does not match the folder")
        bad += 1
    if not 0 < len(desc) <= 1024:
        print(f"{p}: description is {len(desc)} chars (limit 1024)")
        bad += 1
if listed > LIST_LIMIT:
    print(f"all descriptions with their names are {listed} chars (limit {LIST_LIMIT}): shorten some")
    bad += 1
print(f"{'FAIL' if bad else 'ok'}: {bad} problem(s)")
sys.exit(1 if bad else 0)
