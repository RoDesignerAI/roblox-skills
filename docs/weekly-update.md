# Skill update runbook

Goal: keep `plugins/roblox-skills/skills/` right about what the live docs and Studio MCP do NOT carry. API signatures are not copied into the skills: they are looked up live (`roblox-dev-workflow` section 0).

## Weekly (about 30 minutes)

1. Sync: `git checkout main && git pull`; branch `docs/weekly-YYYY-MM-DD`.
2. Drift check: `python3 -I scripts/check_apis.py`. Also run `uv run --no-project --with pyyaml python -I scripts/check_frontmatter.py`, which parses every SKILL.md front matter: a plain-scalar line with ": " in `sources` breaks the whole header and the skill loses its description and triggers. It also fails when all descriptions with their names pass 8,000 characters, because Claude Code then drops some from its skill list: to add a trigger, cut another. Fix names that vanished or were deprecated; add intentional mentions to `scripts/check_apis.ignore` with a reason.
   Installer audit: since `skills` 1.12.1 (2026-12-21) one skill rated `critical` on skills.sh makes `npx skills add` stop when an agent runs it, and `No` the default answer for a person. Read the ratings: `curl -sS "https://www.skills.sh/tele/audit?source=RoDesignerAI/roblox-skills&skills=$(ls plugins/roblox-skills/skills | paste -sd, -)" | jq -r 'to_entries[]|"\(.value.snyk.risk) \(.key)"' | sort`. The reason for a rating is on skills.sh/RoDesignerAI/roblox-skills/<skill>/security/snyk; a changed skill is rated again about a day after the merge (seen 2026-12-24).
3. Research only what the reference lacks (primary sources first):
   - DevForum weekly recaps (search "Weekly Recap", last 7 days) and Studio release notes (`devforum.roblox.com/c/updates/release-notes/62`): betas and their flags, rollout dates, deprecations, policy and discovery changes, known bugs.
   - Roblox policy, creator-program or payout changes (see `roblox-design-and-launch` section 8 pages).
4. Triage: grep each item against the skills; skip what is covered or is only an API signature. Record facts you read, with date and source.
5. Test in Studio through MCP on a scratch place only (never a user's game): does it exist, is a beta flag needed, any known bug. Stop play afterwards. Note what could not be tested. Scratch place on macOS: build a blank place with `rojo build -o scratch.rbxl` (a project with a Baseplate part), start `/Applications/RobloxStudio.app/Contents/MacOS/RobloxStudio -localPlaceFile <abs path>` in the background (or `open -n -g /Applications/RobloxStudio.app --args` with the same flags; the bare name `-a RobloxStudio` starts a helper app inside it that quits), wait for it in `list_roblox_studios`, and close it by PID at the end (`roblox-game-pipeline` rule 8).
6. Edit the matching SKILL.md (smallest diff; status board in `roblox-engine-2026` section 6), mark unverified items, update `last_reviewed`. Leave RoDesigner's credits and prices out of the skills and the README (owner's decision, 2026-12-22): rodesigner.com and its tools show them. Links inside the skill files carry no tracking tags: the scanner behind skills.sh named them in all 13 skills it rated critical for promotion (read 2026-12-25). The README may keep them.
7. Commit (English, conventional commits), push, open a PR. Merge only after the user agrees. Keep `version` out of `plugins/roblox-skills/.claude-plugin/plugin.json` and out of the plugin entry in `.claude-plugin/marketplace.json`: without it installed users follow the commits, with it they stay on their cached copy until the number changes (a fixed 1.11.0 held them back from 2026-11-12 to 2026-12-22).

## Monthly

- Re-run the `roblox-launch-benchmarks` scripts (see `scripts/README.md` there) and compare with `roblox-launch-benchmarks`; update the table if a value moved by more than a quarter. Also re-check the platform play-pattern numbers in `roblox-design-and-launch` section 1a.
- Check the Studio MCP tool list (`list_roblox_skills`, `get_best_practices`, tool names) against `roblox-studio-ai-tools`.
- Refresh the snapshot in `roblox-market-research` section 7 (`market.py charts`, `history` for the top 5) and move its expiry date; re-check that each site in the section 3 catalog still loads and still allows automated reads.
- Re-read the setup pages in `roblox-project-intake` step 1c (Studio MCP, official Roblox Studio plugin README, rokit README) and fix changed menu paths or commands.
