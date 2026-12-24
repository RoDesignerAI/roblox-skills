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

Nothing for advice, planning and code. To let Claude work in your place, connect Roblox Studio's built-in MCP server; the skills walk you through it. Some helper scripts need tools that you install yourself: Python 3 for most of them, and for a few also Pillow, numpy, scipy, Blender, yt-dlp or ffmpeg.

## What it runs, sends and fetches

The plugin has no hooks, no MCP server and nothing that runs by itself. It collects no data and sends nothing to its makers.

**Helper scripts.** Claude may run these when a task calls for them:

| Script | Connects to | Sends |
|---|---|---|
| Market research, launch benchmarks, reference sheets | Roblox's public web APIs (charts, search, games, badges, passes, products, thumbnails and the images they link to) and rolimons.com | Search words, a random session id, and the ids of games: the ones you named and the ones on the charts |
| Store icon search | Roblox's public Creator Store search and thumbnails | The search words |
| UI reference frames | YouTube, through the yt-dlp you installed | The game names you asked about |
| Translation sync (`l10n_sync.py`) | Roblox Open Cloud and gameinternationalization.roblox.com, for your own game only | Your game's id, and the texts it finds in your scripts with the file and line of each. It picks texts by a rule of thumb: run it with `--dry-run --list` first to read them, which uploads nothing. It takes the key from your `ROBLOX_API_KEY` variable and never prints it |
| Icon preview server | Your own computer (127.0.0.1) | Nothing |

All other scripts work on local files. The Luau scripts run in your own Roblox Studio. One of them, `ui_style_mock.luau`, turns on the open place's HTTP requests while it loads icons from your computer, then sets them back.

**Actions on your Roblox account.** When you ask for a release or an update, Claude can publish your place, upload images, meshes and sounds, change the game's settings, passes and products, send messages to its live servers and restart them. It does this through Roblox Open Cloud with your API key, through Studio's own connection, or, for thumbnails, in the browser you are signed in to. The skills tell Claude to ask you before it uploads or makes a game public.

**Pages Claude reads.** The skills point Claude to public pages such as the Roblox docs, the Developer Forum and GitHub. One optional source, RoTerminal, needs your own free account there and gets the game names and words you ask about.

Some skills name the RoDesigner MCP, a separate paid service from the same makers. It is optional, and nothing connects to it unless you set it up.

## Help

Questions, wrong facts and security reports: https://github.com/RoDesignerAI/roblox-skills/issues
