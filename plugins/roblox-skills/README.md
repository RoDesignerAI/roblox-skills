# Roblox skills

27 skills that teach Claude how to build a Roblox game, from the first idea to a live game: market research, game design, Luau and engine rules, game UI for every screen size, skill effects, sound, characters and animation, Blender export, saves, matchmaking, store art and release. They come from shipping test games and carry what the Roblox docs do not: measured layouts, field-tested pitfalls and current rollout status.

Made by [RoDesigner](https://rodesigner.com). MIT license. Source: https://github.com/RoDesignerAI/roblox-skills

## Install in Claude Code

```
/plugin install roblox-skills --marketplace RoDesignerAI/roblox-skills
```

## Try it

- "I want to make a Roblox game about running a night market. Is that a good idea, and what should I build first?"
- "My shop window covers the whole screen on a phone. Fix my Roblox UI."
- "Players lose their coins when they leave. Check how my game saves."

Claude loads the skill that fits by itself. For a new game, start with `/roblox-skills:roblox-game-pipeline`.

## What you need

Nothing for advice, planning and code. To let Claude work in your place, connect Roblox Studio's built-in MCP server; the skills walk you through it. Some helper scripts need Python 3, and a few of them Pillow, yt-dlp or ffmpeg: Claude asks before anything is installed.

## What it runs, sends and fetches

The plugin has no hooks, no MCP server and nothing that runs by itself. It collects no data and sends nothing to its makers. Claude may run these helper scripts when a task calls for them:

| Script | Connects to | Sends |
|---|---|---|
| Market research, launch benchmarks, reference sheets | Roblox's public web APIs (games, badges, thumbnails, search) and rolimons.com | The game name or id you asked about |
| Store icon search | Roblox's public Creator Store search and thumbnails | The search words |
| UI reference frames | YouTube, through the yt-dlp you installed | The game names you asked about |
| Translation sync (`l10n_sync.py`) | Roblox Open Cloud, for your own game only | Your game's UI texts, with the key in your `ROBLOX_API_KEY` variable. It has a dry run and never prints the key |
| Icon preview server | Your own computer (127.0.0.1) | Nothing |

All other scripts work on local files. The Luau scripts run in your own Roblox Studio.

Some skills name the RoDesigner MCP, a separate paid service with free starting credits from the same makers. It is optional: every step has a way without it, and nothing connects to it unless you set it up.

## Help

Questions, wrong facts and security reports: https://github.com/RoDesignerAI/roblox-skills/issues
