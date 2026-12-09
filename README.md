# Shattered World

Europa Universalis V mod. Every province in Europe, North Africa, the Levant and Anatolia
starts as an independent monarchy named after the province. The major nations of 1337
can be reforged through formation decisions.

The repo root is the mod root. Clone it into
`Documents/Paradox Interactive/Europa Universalis V/mod/_dev/Shattered World`, then run
`mod/_dev/sync.py` (or `sync.bat`), which copies only the game files (`.metadata`, `in_game`,
`main_menu`) to `mod/Shattered World`, the clean folder the launcher loads and uploads.
Run it again after every change.

## Layout

| Path | Purpose |
|---|---|
| `.metadata/metadata.json` | Mod metadata (required by the launcher) |
| `.metadata/thumbnail.png` | Launcher thumbnail, 512x512, under 1 MB |
| `in_game/setup/countries/` | Country definitions (tag, colour, culture/religion definition). UTF-8 **with** BOM |
| `main_menu/setup/1337/` | Filtered copies of vanilla 1337 start files (generated) |
| `in_game/localization/english/` | Country names (generated) |
| `tools/` | Generator script that builds the setup files from vanilla data |
| `docs/PLAN.md` | Design and generation plan |

Generated files are committed, so the mod works without running the tools.

## Regenerating (after a game patch)

1. Copy these folders from `<Steam>/steamapps/common/Europa Universalis V/game/` into
   `vanilla/` (inside this folder, git-ignored, or next to it in `mod/`), keeping the paths:
   `in_game/map_data`, `in_game/setup`, `in_game/localization/english`, `main_menu/setup`.
2. Run `python tools/generate.py` (Python 3, no extra packages), then
   `python tools/generate.py --variant europe` and `--variant asia` for the submods
   (written to `../Shattered World - Europe` and `../Shattered World - Asia`), and
   `--bookmark areas`, `--bookmark europe` and `--bookmark asia` for the extra bookmarks
   (written to `main_menu/setup/sw_*`).
3. Run `../sync.py`, check `docs/GENERATED.md` and the game's `error.log`, then commit.

Scope (which regions become nations / go barren) is set in `tools/scope.py`.
Tags are kept stable in `tools/tags.txt`.
