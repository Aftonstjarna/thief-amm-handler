# Thief: The Dark Project Remastered — Amethyst Mod Manager Handler

Custom game definition (`root` deployment) for using [Amethyst Mod Manager](https://github.com/ChrisDKN/Amethyst-Mod-Manager) with *Thief: The Dark Project Remastered*.

## Supported Features

- **Store & Mod Portal Metadata:** Steam App ID `4200960` and Nexus Mods domain `thiefthedarkprojectremastered`.
- **Root Deployment (`mods/`, `local/`, `res/`, `fms/`):** Deploys archives with matching root folders directly into the game folder while keeping `mods/`, `local/`, `res/`, and `fms/` lowercase on Linux filesystems.
- **Loose File Routing:** Routes standalone `.kpf` packages into `mods/` and standalone 64-bit OSM script modules (`*-windows-x86_64.dll`) into the game root, while filtering stray root-level text and image files (`*.txt`, `*.md`, `*.png`, `*.jpg`, `*.jpeg`).
- **Launch & Framework Integration:** Passes `-local` automatically when launched from AMM and detects **Mod Configuration Menu (MCM)** when `local/menu/mcm.rml` is present.
- **Restore Protection:** Whitelists vanilla packages (`base.kpf`, `thief.kpf`, `t1vault.kpf`, `cam_mod.ini`) and stock packs in `mods/` (`t1rsfx.kpf`, `thiefee.kpf`, `t1fixed.kpf`, `ttm_hd.kpf`) during restore.

## Installation

### Option A: Add as an AMM Custom Handler Repository

Add `https://github.com/Aftonstjarna/thief-amm-handler` in Amethyst Mod Manager's handler repository sources and leave the branch and folder fields blank so AMM reads from the `main` root.

### Option B: Import via Share Code

In Amethyst Mod Manager, open **Define Custom Game** and paste this `AMMGAME1:` share code:

```text
AMMGAME1:eNqNVMlu2zAQ_RWBpzZwlLgIgtbX9GqgKHIrDGIiDiXGXFRqGCs18u8davGWtihggJ6F7z3Oor3w4FCsxGNjUK-KxwaLrxC3xbcYnrGi4js66AgjKrEQ2KM8zV8eoyXHTjIkWOrE6sdmIRS2NrxKem3zvRgCcZ4LSiogkC1Qw252MQ44aRRbd59ub7_c37LTY586WWdEFRwYz1HK1NSgYp3tKDOeqgSlDJngwcrx-nhzkmMc1ChTtCOrQg3JkrSQfNVIiHXOE9c2VGDFZlSqg1UYZUfRtLKNqE2PE9xfw7INHR1zmJ_A2ik8cmd_xJ_JsG5JoZUWX9BOcIMMzug4cRSzEBGzpV03C4NEYeJNnow9wIkVxYQXFNpYHPowYJfbVosLddBJwz8tfZAOqGpmHGamEFE-oc7H2NM56EN0YM0vnCtRQYdzMJM6aLPP-JofbsMOo7gMyHbo0P5tIargtTUVSVP7TJYT80xNFce-sknxc2wI3XlUXJXU5_G6Kp0ajpYp8_nczifW-dEHDoXE88PT8ic2cRUR1Aw2_s8E_wYYanAi-N17LhN2xnNJufzhBWM0CudCJC66kzEkyhWKyQ439jy0ebTm6cCe0Hes4KytY3WCt4c2aQvEmaP5tjjATL04PvqaBamw6677z_fy_q5kaf-DuDmOya4xhNYMC7AX045Pcs-4aBk73Q-aF-NiI87WMu-Rmi1yshmNTdZ-_G6c4T3x5J2iHbBe8pZPVsXfGRZTGm8YbHMotI4Mswtxm-sv1kEVD9w6U6cIucHFGn0qPqwf1h-HMeadvHHsunGVK6OzglvGDcydEKsl94U_Q_Bkp014-w3vXOyn
```

If you edit [Thief__The_Dark_Project_Remastered.json](Thief__The_Dark_Project_Remastered.json) locally, run `python3 encode_share_code.py` to regenerate the code.

### Option C: Copy the JSON Definition

Copy [Thief__The_Dark_Project_Remastered.json](Thief__The_Dark_Project_Remastered.json) into AMM's `custom_games/` directory and restart AMM:

- **Native install:** `~/.config/AmethystModManager/custom_games/`
- **Flatpak install:** `~/.var/app/io.github.Amethyst.ModManager/config/AmethystModManager/custom_games/`

### Option D: Submit to Upstream AMM Resources

To contribute the handler for all AMM users, set `"editable": false` and submit `Thief__The_Dark_Project_Remastered.json` to the `Custom Handlers/` folder on the `Resources` branch of `ChrisDKN/Amethyst-Mod-Manager`.

## Notes

- Because this JSON handler only deploys files on disk, `.kpf` mods under `mods/` still need to be enabled and ordered in-game under **Extras → Mods**.
- If you launch the game directly from Steam instead of AMM's Play button, add `-local` to Steam **Properties → General → Launch Options** so `local/` menu mods load.

## Changelog

### v1.0.0
- Initial release: Amethyst Mod Manager `root` custom game handler for *Thief: The Dark Project Remastered* (Steam App ID `4200960`, Nexus domain `thiefthedarkprojectremastered`).
- Supports root deployment across `mods/`, `local/`, `res/`, and `fms/` with lowercase folder casing, automatic routing of loose `.kpf` files to `mods/` and `*-windows-x86_64.dll` script modules to the game root, and filtering of stray loose text/image files.
- Adds `-local` as the default AMM launch argument, detects Mod Configuration Menu (`local/menu/mcm.rml`), and protects vanilla `.kpf` archives and `cam_mod.ini` during restore.

## AI Notice

This repository and its documentation were created with AI assistance; the maintainer reviews and tests all output.
