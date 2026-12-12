# Thief: The Dark Project Remastered — Amethyst Mod Manager Handler

Custom game definition (`root` deployment) for using [Amethyst Mod Manager](https://github.com/ChrisDKN/Amethyst-Mod-Manager) with *Thief: The Dark Project Remastered*.

## Supported Features

- **Store & Mod Portal Metadata:** Steam App ID `4200960` and Nexus Mods domain `thiefthedarkprojectremastered`.
- **Root Deployment (`mods/`, `local/`, `res/`, `FMs/`):** Deploys archives with matching root folders directly into the game folder while pinning `FMs/` casing and keeping `mods/`, `local/`, and `res/` lowercase on Linux filesystems.
- **Loose File Routing:** Routes standalone `.kpf` packages into `mods/` and standalone 64-bit OSM script modules (`*-windows-x86_64.dll`) into the game root, while filtering stray root-level text and image files (`*.txt`, `*.md`, `*.png`, `*.jpg`, `*.jpeg`).
- **Launch & Framework Integration:** Passes `-local` automatically when launched from AMM and detects **Mod Configuration Menu (MCM)** when `local/menu/mcm.rml` is present.
- **Restore Protection:** Whitelists vanilla packages (`base.kpf`, `thief.kpf`, `t1vault.kpf`, `cam_mod.ini`) and stock packs in `mods/` (`t1rsfx.kpf`, `thiefee.kpf`, `t1fixed.kpf`, `ttm_hd.kpf`) during restore.

## Installation

### Option A: Import via Share Code

1. Generate the share code with `python3 encode_share_code.py`.
2. In Amethyst Mod Manager, open **Define Custom Game** and paste the `AMMGAME1:...` code.

### Option B: Copy the JSON Definition

Copy [Thief__The_Dark_Project_Remastered.json](Thief__The_Dark_Project_Remastered.json) into AMM's `custom_games/` directory and restart AMM:

- **Native install:** `~/.config/AmethystModManager/custom_games/`
- **Flatpak install:** `~/.var/app/io.github.Amethyst.ModManager/config/AmethystModManager/custom_games/`

### Option C: Submit to Upstream AMM Resources

To contribute the handler for all AMM users, set `"editable": false` and submit `Thief__The_Dark_Project_Remastered.json` to the `Custom Handlers/` folder on the `Resources` branch of `ChrisDKN/Amethyst-Mod-Manager`.

## Notes

- Because this JSON handler only deploys files on disk, `.kpf` mods under `mods/` still need to be enabled and ordered in-game under **Extras → Mods**.
- If you launch the game directly from Steam instead of AMM's Play button, add `-local` to Steam **Properties → General → Launch Options** so `local/` menu mods load.
