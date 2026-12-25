# Sources of roblox-ui-layout

- Roblox client scripts, mirror MaximumADHD/Roblox-Client-Tracker branch roblox at b0b3ae8 (Studio 0.746, 2026-11-03): PlayerModule ControlModule TouchJump.lua, DynamicThumbstick.lua, ClassicThumbstick.lua; CoreScripts BackpackScript, PlayerList, EmotesMenu, TopBar Constants.lua (Studio 0.745 install)
- https://create.roblox.com/docs (creator-docs main 76167c1, 2026-11-03): ScreenGui, ScreenInsets, SafeAreaCompatibility, GuiService (GetGuiInset, TopbarInset, GetInsetArea, ViewportDisplaySize), UIScale, UISizeConstraint, UITextSizeConstraint, TextLabel.TextScaled, input/mobile, production/publishing/cross-platform, console guidelines, ui/adaptive-design, studio/testing-modes (Device Emulator)
- DevForum staff posts on experience controls (t/2567355, 2023-08-28; 2024-09-17 and 2024-10-15 live), notched screen support (t/2074324), GuiInset timing (t/2973508), platform-integrated chat (2026-10-21)
- creator docs input/mobile, production/game-design/design-for-roblox, performance-optimization/test-on-hardware (mobile majority, read 2026-11-12); PocketGamer.biz 2024 platform split (press); GameAnalytics 2026 Roblox Benchmark Report (device combinations)
- Roblox built-in Studio MCP skill rbx-device-simulator-lua (StudioDeviceSimulatorService, read 2026-11-12); RoDesigner phone UI spec (same 23 frames, 2026-11-12)
- phone HUD sizes measured on 23 in-play phone HUD frames from 20 top games (2026-11-09; frames private, numbers and method only)
- Studio 0.747 Device Simulator measurements, 2026-11-12 (safe frames, touch controls and thumbstick input on preset devices; details in roblox-ui-mobile); RoDesigner research library, 2026-11-12 (45 phone HUD frames from 29 games, 58 framed phone panels from 22 games; frames private)
- https://create.roblox.com/docs/reference/engine/classes/ChatWindowConfiguration (AbsolutePosition, AbsoluteSize, read 2026-11-13); default chat window box measured in Studio 0.747, 2026-11-13
- RoDesigner kit lint 0.1.24 format doc (transient effects judged at full scale, KitMinScale; read 2026-11-13) and one game's effect measurements relayed by RoDesigner (2026-11-13)
- UIPadding and CanvasSize in a ScrollingFrame measured in Studio 0.747 (Edit), 2026-11-14; https://create.roblox.com/docs/reference/engine/classes/ScrollingFrame (AbsoluteWindowSize, read 2026-11-14); RoDesigner kit lint 0.1.28 rule texts and its comparison with the sweep (relayed by RoDesigner, 2026-11-14)
- https://create.roblox.com/docs/release-notes/release-notes-742 and -748 (Pending entries, read 2026-11-20); Studio MCP tool list (get_roblox_skill, read 2026-11-20)
- original (zone map, sizes marked judgment; ui_device_check.luau rewritten as a Device Simulator sweep and tested 2026-11-12 in Studio 0.747, Play and Edit)
- RoDesigner tool guide (`design_guide` topic `tools`), kit pack list and rodesigner.com (read 2026-12-22; rodesigner.com/updates read 2026-12-25)
- Roblox Studio Play, one player, 2026-12-15: the PlayerList frame's Children in CoreGui on a 1920x1080 device (viewport 1919x1079) and a custom desktop device of 1288x646 (viewport 1287x645)
