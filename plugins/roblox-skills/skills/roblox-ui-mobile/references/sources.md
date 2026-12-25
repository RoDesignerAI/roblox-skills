# Sources of roblox-ui-mobile

- Studio 0.747 Device Simulator, measured 2026-11-12 through Studio MCP execute_luau and user_mouse_input (Play, Client datamodel) on 16 presets (safe frames, touch controls, keyboard, ViewportDisplaySize); runs of scripts/panel_stage.luau and roblox-ui-layout/scripts/ui_device_check.luau; tap pass-through measured by the RoDesigner kit build (Studio 0.747, Play, Galaxy A06 preset touch and desktop mouse, 2026-11-16; result file read by us, not re-run)
- Roblox client scripts, PlayerModule ControlModule DynamicThumbstick (read from PlayerScripts in Studio 0.747); EmulatedDevices.xml (mirror MaximumADHD/Roblox-Client-Tracker branch roblox at b0b3ae8, Studio 0.746)
- creator docs performance-optimization/test-on-hardware, studio/device-simulator, input/mobile, reference BlurEffect (read 2026-11-12); Roblox built-in Studio MCP skill rbx-device-simulator-lua
- StatCounter Global Stats, October 2026 (mobile OS, phone, tablet and desktop screen resolution, vendors; web page views, top 20 rows per chart)
- Roblox FY2025 Form 10-K and Q3 2026 Form 10-Q (users and revenue by region); Counterpoint Research, best-selling smartphones of 2025; Roblox help article 203625474 (mobile system requirements, updated 2026-11-05)
- RoDesigner research library, 2026-11-12, 84 phone frames with an open panel from 28 top games, 45 phone HUD frames from 29 top games, 50 tablet frames from 17 games and 24 row-list panels from 16 games (frames private; numbers and method only)
- RoDesigner window builds, 2026-11-21 to 2026-11-22 (shop, inventory, season pass, forge, talent tree and collection log windows built by smaller models from section 4, each judged blind by two judges a sitting; the record is references/window-builds.md)
- original (test set, recipes and thresholds marked judgment)
- original motion reads, 2026-11-05 and 2026-11-19 (60 fps captures of five live games and 33 more UI clips, measured frame by frame; clips private, numbers and method only)
- ParticleEmitter2D: DevForum staff post t/4996850 (Studio beta 2026-11-19, full release 2026-12-09, read 2026-12-16), creator docs reference ParticleEmitter2D and ui/2D-particle-emitters (read 2026-11-20); property reads in Studio 0.748 with the beta off, and a five-effect HUD build run in Play with the beta on (2026-11-20)
- https://github.com/nexu-io/opengame/tree/skills/skills/openmotion-game (Apache-2.0, commit e2239d0, read 2026-11-27): references game-feel-craft and review-rubric (check the phone layout at the densest HUD state); adapted, not copied
- RoDesigner tool guide (`design_guide` topic `tools`), kit pack list and rodesigner.com (read 2026-12-23; rodesigner.com/updates read 2026-12-25)
- RoDesigner kit lint 0.1.79, rule PH-11 (`docs/KITLINT-FORMAT.md` and `docs/rules.json`, read 2026-12-02); the owner's verdict on a blind pair of HUD builds, relayed by RoDesigner the same day (panel width once the HUD has slid off)
