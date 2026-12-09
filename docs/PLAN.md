# Shattered World: generation plan

## Rules (agreed)

- **Scope:** Europe, North Africa, the Levant and Anatolia. Every EU5 *province* (not location)
  in scope becomes one independent country named after the province.
- **Identity:** each country takes the majority culture and religion of its province capital
  (the location that vanilla uses as the province's main/capital location, else the most
  populous location).
- **Government:** all start as monarchies with `ruler = random` and a generated dynasty.
- **Rest of Asia:** vanilla countries removed, land barren and uncolonizable.
- **New World:** untouched (vanilla).
- **Formables:** major 1337 nations (Castile, Aragon, Portugal, France, England, Bohemia,
  Austria, Brandenburg, Sweden, Poland, Hungary, ...) plus vanilla formables. Small minors are
  skipped unless they gate unique advancements.
  - Requirement: own the nation's 1337 capital + 60-70% of its 1337 core locations
    (subject/vassal land counts).
  - France: 60-70% of the whole France region, Gascony included.
  - England: England only (not Gascony).
  - Republic formables (e.g. Venice) switch government type on formation.

## How it works now

`tools/generate.py` reads a vanilla copy and writes:

| Output | Kind |
|---|---|
| `in_game/setup/countries/sw_countries.txt` | new file (additive) |
| `in_game/localization/english/sw_countries_l_english.yml` | new file (additive) |
| `main_menu/setup/1337/10_countries.txt` | full override: vanilla minus removed countries, plus our nations |
| `main_menu/setup/1337/{05,07,11,12,13,15,16,18,20,23,25,26,27}_*.txt` | filtered copies: entries for removed countries dropped |

Vanilla country definitions are left alone, so nothing that only names a tag breaks.

Rules the generator applies:
- A province becomes a nation if it has populated land. Capital = its highest-ranked town
  (then a vanilla capital, then most people). Culture/religion = majority pops in the capital.
- A vanilla country is removed if its capital is in scope or in the barren area.
  Its characters move to the new nation holding its old capital (keeps family trees intact);
  characters of removed Asian countries are deleted along with references to them.
- Buildings follow their location's new owner. Wars, subjects, rivalries, opinions, armies
  and colonies involving removed countries are dropped (everyone starts independent).
- International organisations: religious ones and the HRE are kept. HRE members = every
  nation with its capital in vanilla HRE land; leader = the nation holding the old
  emperor's capital. Political IOs (Tatar Yoke, Ilkhanate, Lordship of Ireland, ...) are removed.
- Government template: inherited from the 1337 owner of the capital if it is a monarchy
  template of the same religion (subject templates excluded), else by religion; `_no_coast`
  variant for landlocked provinces. Government `monarchy`, `ruler = random`.

- Everywhere: only land held by a real state in 1337 becomes nations; tribal (pop-type) and
  empty land stays vanilla, and those tribes are kept.

## Variants (built 2026-12-05)

Base mod = whole settled world shattered. Two submods sit next to it in `mod/` and have a
`dependency` on `shattered_world` in their metadata.json (plus Workshop "Required items"; all
three go in a Workshop collection). Scopes are `VARIANTS` in `tools/scope.py`.

| Mod | Folder | Nations | Barren |
|---|---|---|---|
| Base | Shattered World | 2599 | none |
| Europe | Shattered World - Europe | 1611 | Asia continent except Anatolia, Levant, Arabia, Crescent, Persia, Khorasan |
| Asia | Shattered World - Asia | 1661 | Europe continent except the Caucasus (border Urals, Bosporus, Gibraltar) |

- Run `generate.py` (base) first, then `--variant europe` and `--variant asia`. Tags come from
  the base run (`tools/tags.txt`), so submods add no country definitions or names.
- Each submod holds only generated files: every setup/1337 file the base overrides (same names,
  so they replace the base's) plus `in_game/map_data/location_templates.txt`.
- Barren: land topography becomes the matching `*_wasteland`, and all start data on those
  locations (pops, buildings, markets, roads, town rights, institutions...) is removed.
  Wasteland is permanent; a player setting for later colonisation is not possible with this
  method (colonising is a country modifier, it can't be limited to regions).
- IOs that lose their leader get their first remaining member as leader, or are removed when
  empty. Asia mode has no Catholic country in 1337 (Cyprus is in EU5's Europe), so the Catholic
  Church IO is removed there.
- New nations inherit their old owner's starting technology level (first-era advances) and
  societal values, resolved through its setup templates.
- Formables (57, incl. 14 Asian; Naples is duchy tier and excluded by Two Sicilies), papal
  state, hidden tithe block, start event sw.1 (+3 ducats/month for 50 years or 600 ducats) and
  names live in the base only.

## Bookmarks (2026-12-09)

Extra start bookmarks in the base mod, all on 1337.4.1, each with its own setup folder
(`main_menu/setup/sw_<name>`; files it does not change are `include`s of `setup/1337`).
Plan: the submods become bookmarks and are retired later; for now they stay as they are.

| Bookmark | Built with | Start |
|---|---|---|
| Areas | `--bookmark areas` | every area is a nation (own tags, `sw_area_countries.txt`) |
| Europe | `--bookmark europe` | the Europe submod's start (same nations and tags, Asia barren) |
| Asia | `--bookmark asia` | the Asia submod's start (same nations and tags, Europe barren) |

- Barren land in a bookmark: its nations carry the country variable `sw_bookmark_<name>` from
  the setup; `on_game_start` turns it into the global variable `sw_barren_<name>`, and
  `sw_is_barren_location` checks that variable first. Nothing is barren in the normal 1337
  start or Areas, so running saves of those are unaffected.
- August 2026-12-09: no nation starts as a vanilla country any more (`TAKE_OVER_VANILLA_TAGS = False`), in
  every bookmark: each nation is named after its own province/area. Only Yamato in Kyoto stays
  (`START_TAG_OVERRIDES`). The submods were not regenerated and still use the old rule.
- The game rule "The Empty Half of the World" now sits in the base mod and shows in every game
  setup; it only does something in the Europe/Asia bookmarks.
- With a submod enabled, its `sw_barren.txt` files (same names) replace the base mod's, so the
  submod's barren land applies in every bookmark. Do not combine a submod with these bookmarks.

## Next steps

1. Test in game, fix `error.log` issues.
2. Barren Asia: countries are already removed, but the land still has pops and can be colonised.
   Options: make locations wasteland (override `location_templates.txt`), or remove pops
   (override `06_pops.txt`) and block colonisation by trigger.
3. Formable decisions for major nations (65% of 1337 core + capital, France/England overrides,
   republics switch government).
4. 1658 bookmark is untouched for now.

## Open questions

- Scope edges: Iraq/Jazira (now barren), Arabia (barren), Caucasus, Urals, Greenland/Iceland
  (now nations).
- Formation threshold: fixed 65% or per nation.
