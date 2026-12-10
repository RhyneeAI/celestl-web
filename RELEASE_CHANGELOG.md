# Arcelest Client & Server Release Versioning Policy

This document defines the mandatory app versioning policy and release history for the **Arcelest (`moe.cel.arc`)** patched Android client and server assets.

---

## Mandatory Version Bump Rule

**Every change to the following areas MUST bump the Arcelest app release version (`arcelest_<MAJOR.MINOR.PATCH>_release.apk`):**

1. **Songs / Charts (`ArcaeaServerFork/database/songs/<song_id>/`)**:
   - Adding, removing, or modifying `.aff` charts, audio (`base.ogg`, `preview.ogg`, custom `.wav`), jackets, or song backgrounds.
2. **Metadata (`ArcaeaServerFork/database/songs/`)**:
   - Editing `songlist`, `unlocks`, or `packlist` (including BPM, `bpm_base`, ratings/constants, chart designers, `version`, `side`, or `date` fields — remember the APK bundles `assets/songs/songlist` and `assets/songs/unlocks` directly inside the client).
3. **Native Libraries & Patcher (`libcocos2dcpp.so` / `patch_arcaea.py`)**:
   - Any modification to ARM64 binary hooks, code caves, package/manifest patching, `resources.arsc`, icons, or `patch_arcaea.py`.

### Version Numbering Standard (`MAJOR.MINOR.PATCH`)
- **`PATCH` (`1.5.3` → `1.5.4`)**: Chart fixes/experiments, BPM/rating/metadata corrections, audio/jacket refinements, or targeted bugfixes.
- **`MINOR` (`1.5.x` → `1.6.0`)**: New song import batches, new packs/partners, or major native `libcocos2dcpp.so` feature hooks.
- **`MAJOR` (`1.x.x` → `2.0.0`)**: Base Arcaea APK version upgrade (e.g., `7.1.0c` → newer client) or breaking architectural changes.

### Mandatory Release Checklist
Before distributing or installing a new build:
1. Run `celest-audit --fix` (all 8 verification points must report `[PASSED]`).
2. Sync server file cache if songs/charts changed: `from core.download import SongFileCache; SongFileCache.sync_all()`.
3. Bump `DEFAULT_OUTPUT_APK` in `ArcaeaServerFork/tools/patch_arcaea.py` to `arcelest_<NEW_VERSION>_release.apk`.
4. Update the active release target in `AGENTS.md`, `ArcaeaServerFork/AGENTS.md`, `CLAUDE.md`, and this `RELEASE_CHANGELOG.md`.
5. Rebuild the APK:
   ```bash
   cd /home/luhung/Documents/project/Celestl
   /home/luhung/.venvs/arcaea-server/bin/python ArcaeaServerFork/tools/patch_arcaea.py
   ```
6. Verify the generated APK manifest (`moe.cel.arc`) and bundled `assets/songs/songlist`, then install (`celest-apk-update` or `adb install -r --no-incremental arcelest_<NEW_VERSION>_release.apk`).

---

## Release History

### `v2.4.13` — 2026-12-11
- **Galaxy Collapse Track, 6K `enwidenlanes` Fix & World Map Step 75 Refinement**:
  - Updated `galaxycollapse` `"track"` in [`songlist`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/songlist) from `"tempestissimo"` to **`"pentiment"`**.
  - Updated step `75` (`capture: 130` spike) of [`chapter1_galaxycollapse.json`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/map/chapter1_galaxycollapse.json) to restrict **`restrict_difficulty: 3`** (Beyond/Inscribed) to the **35 charts rated `11+` or higher** (`11+`, `12`, `12+`, `13`; including `deinosphainein` `12.0` & `immaculate` `12.1` Inscribed).
  - Fixed [`galaxycollapse/3.aff`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/galaxycollapse/3.aff) pre-ending 6K transition (`356921,enwidenlanes,0.00,0` $\to$ `30.00,0`, `356967,enwidenlanes,2200.00,1` $\to$ `356962,enwidenlanes,100.00,1` after `356921`, and `408402,enwidenlanes,0.00,0` $\to$ `200.00,0`).
  - Synced updated `3.aff`, `songlist` (`date` bumped for hot-reload), & `chapter1_galaxycollapse.json` to VPS (`celest-arcaea-server`) and rebuilt **`arcelest_2.4.13_release.apk`**.

### `v2.4.12` — 2026-12-11
- **Permanent Chapter 1 World Map (`Galaxy Collapse`)**:
  - Created [`chapter1_galaxycollapse.json`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/map/chapter1_galaxycollapse.json) (`chapter: 1`, `available_from: -1`, `available_to: 2106124800000`, `coordinate: "-400,0"` to the left of `chapter1_tokonagi.json`, `step_count: 77`): `5`–`13` progress per step with a single `130`-step spike at `pos 75`, `+2` stamina (`plusstamina`) every `4` steps, random `speedlimit` (`25`–`60`) every `12` steps, Beyond-only (`restrict_difficulty: 3`) every `10` steps (restricting step `70` to the `80` Lv. `11+` Beyond charts), and reward tile `76` (`capture: 0`) unlocking `world_song` **`galaxycollapse`**.
  - Updated `galaxycollapse` in [`songlist`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/songlist) to `world_unlock: true` (`set: "yue"`, `purchase: "yue"`), registered `('galaxycollapse', 'world_song', 1)` in local & VPS SQLite `item`, synced `SongFileCache`, and restarted `celest-arcaea-server`.
- Bumped `DEFAULT_OUTPUT_APK` to **`arcelest_2.4.12_release.apk`**.

### `v2.4.11` — 2026-12-11
- **Chart Constant Calibrations & Official Arcaea Wiki Parity**:
  - Updated official Arcaea chart constants on **`grievouslady`** `[0..2]` to match Arcaea Wiki: PST `6.0` $\to$ **`6.5`** (`6`), PRS `9.0` $\to$ **`9.3`** (`9`), FTR `11.0` $\to$ **`11.1`** (`11`, preserving custom BYD `11.8` `11+` by SyNNerZy; verified all remaining 13 official Arcaea chart sets in [`songlist`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/songlist) match Wiki).
  - Applied custom chart constant updates in [`songlist`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/songlist), [`unlocks`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/unlocks), and SQLite `chart`: `entrancetothechaos` ETR `11.4` $\to$ **`11.5`** (`11`), `artemiguration` FTR `10.9` $\to$ **`10.8`** (`10+`), `lunatixxx` ETR `10.7` $\to$ **`10.8`** (`10+`), `adam` FTR `10.2` $\to$ **`10.3`** (`10`), `terabyteconnection` FTR `11.6` $\to$ **`11.5`** (`11`), `42flux` FTR `11.4` $\to$ **`11.3`** (`11`), and `desultorysignals` FTR `12.5` $\to$ **`12.4`** (`12`).
  - Audited all `11.7` vs `11+` entries across `songlist`, SQLite `chart`, `web_nuxt`, and APK `assets/songs/songlist` (all 14 `11.7` charts correctly have `rating: 11, ratingPlus: false`; all 25 `11+` charts are `11.8`–`11.9`).
- **Permanent Chapter 1 World Map (`Re:World`) & Mock `user_save` Sync**:
  - Created [`chapter1_reworld.json`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/map/chapter1_reworld.json) (`chapter: 1`, `available_from: -1`, `available_to: 2106124800000`, `coordinate: "400,0"`, `step_count: 12`): unrestricted steps `0..9` with randomized progress (`10`–`100`) and full `+12` added stamina (`plusstamina`) across intermediate tiles `1..9`, final restricted barrier step `10` at exact **`100`** steps restricted to all 13 **`Dream`** (`ratingClass: 2`, `legacyftr: "dream"`) charts, and goal tile `11` (`capture: 0`) unlocking `world_song` **`reworld`** (updated in `songlist` to `world_unlock: true`, `purchase: ""`).
  - Synchronized `user_save` (`scores_data`, `clearlamps_data`) on live VPS for mock accounts `Lunaris` (`2000002`, `59` scores), `edward021` (`2000003`, `58` scores), and `zeroichimonrke` (`2000004`, `58` scores), recalculated B50 PTTs via [`recalculate_ratings.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/recalculate_ratings.py), and restarted `celest-arcaea-server`.
- Bumped `DEFAULT_OUTPUT_APK` to **`arcelest_2.4.11_release.apk`**.

### `v2.4.10` — 2026-12-10
- **Patch 54 (`Galaxy` Difficulty Alias `ratingClass: 3`, `ratingClassAlias: 2`) & Batch 12 Final Chart (`Galaxy Collapse`)**:
  - **Patch 54 (`patch_galaxy_difficulty` & `_generate_galaxy_assets` in [`patch_arcaea.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/patch_arcaea.py))**:
    - Added `"legacybyd": "galaxy"` $\to$ `"ratingClassAlias": 2` automatic `songlist` normalization alongside `"legacyftr": "dream"`.
    - Installed `392B` RX cave (`0x01C0B280..0x01C0B408` in `PHDR[4]`) hooking 8 native `ratingClass == 3` UI routines: `Difficulty::getDisplayName` (`0x00807158` $\to$ `"Galaxy"`), `Difficulty::getShortTag` (`0x00DF27EC` $\to$ `"[GLX]"`), `Difficulty::getColor` (`0x0176A1B4` $\to$ Dark Galaxy `#261146`), `SongSelect` 4th-diff selector (`0x014220E0` $\to$ `'g'` path bypassing Inscribed `3-1`), `SongCell` card corner (`0x008F970C` $\to$ `song_cell_corner_g.png`), `IngameUIRight` level outline (`0x00F27A10` $\to$ `#180B34`), `IngameUIRight` cutoff ribbon chaining `Cave_Cutoff` (`0x0122BAE8` $\to$ `cutoff_dia_g.png`), and all 7 Results `max-recall-byd.png` builders (`0x00AC437C`, `0x012576FC`, `0x012CB76C`, `0x012DA808`, `0x013503D8`, `0x016F1788`, `0x01965900` $\to$ `max-recall-glx.png`).
    - Generated and bundled 8 Dark Galaxy PNG textures (`assets/layouts/1080/songselect/difficulty_selector_g{,_selected,_locked,_locked_visible}.png`, `assets/img/songselect/1080/song_cell_corner_g.png`, `assets/img/cutoff_dia_g.png`, `assets/layouts/ingame/cutoff_dia_g.png`, `assets/layouts/1080/results/max-recall-glx.png`).
  - **Batch 12 Final Import — `Galaxy Collapse` ([`execute_import_galaxycollapse.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/execute_import_galaxycollapse.py))**:
    - Imported `galaxycollapse` (**黒皇帝**, `135-520` BPM, base `270`) into pack **`yue`** with **`side: 4`**, **`track: "tempestissimo"`**, **`bg: "touhou_boss"`** (`1920×1440` RGB JPEG upscaled from `Scenecontrol/touhou_boss.jpg`), and **`Galaxy` `[GLX]` rating `13` (`13.5`, `ratingPlus: false`)** using `"legacybyd": "galaxy"` / `"ratingClassAlias": 2`.
    - Normalized `3.aff` (`9575` lines kept, stripping `117` non-native ArcCreate SceneControls, typo `enwidenlane`, and `name="$zero.blink"`), added `[0, 1, 2].aff` placeholders & `[0, 1, 2]` `unlocks` entries only (zero `ratingClass: 3`), generated 4 RGB JPEG jackets, trimmed `preview.ogg` (`329021–349021`, `20.0s`), added `galaxycollapse` to `chapter1_tokonagi.json` restriction tiles `62, 64, 65, 66, 67, 68` (60s non-exclusive tiles), unified **`coldsea`** jackets across all difficulties using the BYD/INS `Jacket_coldsea` art (removing the old FTR/PST/PRS `IMG_3275` base jackets & `"jacketOverride": true`), synced SQLite `chart` table (`556` songs), `SongFileCache`, and Batch 12 + binary docs.
  - Bumped `DEFAULT_OUTPUT_APK` to **`arcelest_2.4.10_release.apk`**.

### `v2.4.9` — 2026-12-08
- **Unlimited Stamina Refill (`Patch 53` + Server Cooldown Removal), `bg_inverse` Updates & `viyellasmelancholy` Constant Bump**:
  - **Patch 53 (`patch_unlimited_stamina_refill` in [`patch_arcaea.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/patch_arcaea.py))**:
    - Keeps passive stamina regeneration cap at `12` (`MAX_STAMINA = 12`) so the countdown timer behaves normally below 12, while keeping the World Mode **`button_refill`** button visible & enabled even when `stamina >= max_stamina` (`0x017AC834` $\to$ RX cave `0x01C0B200`, `44B`; condensed `StaminaBarStyle == 1` still hides the button) and removing the disable check in the overload refill dialog (`0x01302684`).
  - **Server Fragment Refill Cooldown Removal ([`constant.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/core/constant.py), [`purchase.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/server/purchase.py), [`user.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/core/user.py))**:
    - Set `Constant.FRAGSTAM_RECOVER_TICK = 0` (removing the 23h cooldown on `/purchase/me/stamina/fragment`) and forced `next_fragstam_ts = 0` in both `/user/me` and `/purchase/me/stamina/fragment` responses when cooldown is disabled.
  - **Songlist Metadata Updates ([`songlist`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/songlist))**:
    - Added `"bg_inverse": "testify"` to `deicide` and `"bg_inverse": "yugamu"` to `aragami` & `chounightofknights` (pairing with `"bg": "rei"`).
    - Updated `30` non-custom `set: "single"` BYD songs (excluding `byd_light`/`byd_conflict`, `byd_2_*`, and `rei`/`yugamu`) to `byd_2_light` / `byd_2_conflict` (`side` `0`/`2`/`3` $\to$ `byd_2_light`, `side` `1`/`4` $\to$ `byd_2_conflict`) with default inverse track (`track` overrides removed on `superemulator` & `marenolfinal`).
    - Raised `viyellasmelancholy` FTR (`ratingClass: 2`) constant `10.7` $\to$ `10.8`, and lowered `marenolfinal` (`MARENOL`) BYD (`ratingClass: 3`) constant `10.5` $\to$ `10.2` (`chart` table & PTT recalculated on local + VPS DB).
  - Bumped `DEFAULT_OUTPUT_APK` to **`arcelest_2.4.9_release.apk`**.

### `v2.4.8` — 2026-12-08
- **`tsunagite/4.aff` BPM ×2 & `ificanstoponeheart/2.aff` AffParser Crash Fix**:
  - **`tsunagite/4.aff`**: Multiplied all `46` `timing()` BPM entries across root and all `3` timinggroups by `2.0` (`88.80 -> 177.60` base, `44.40 -> 88.80` slow gimmicks, `710.20 -> 1420.40` scroll spike), matching `songlist`'s `bpm_base: 177.6`.
  - **`ificanstoponeheart/2.aff` Crash Fix**: Replaced dot-separated hitsound `bubble.wav` with native `bubble_wav` on lines `420`, `856`, and `916` (native `AffParser` split `.wav` at `.` as `FLOAT:0.000000` + `IDENTIFIER:wav`, throwing `expected RPAREN, got FLOAT:0.000000 instead` -> `SIGABRT`). Verified live gameplay load & completion in Waydroid without crash.
  - **`test_03_aff_syntax.py`**: Added automated dot-hitsound detection & `--fix` repair (`<name>.wav` $\to$ `<name>_wav`) so `.wav` hitsounds cannot pass `celest-audit` silently.
  - Synced both updated charts and bumped `songlist` timestamps (`1796733077`) to live VPS + `SongFileCache`, and bumped `DEFAULT_OUTPUT_APK` to **`arcelest_2.4.8_release.apk`**.

### `v2.4.7` — 2026-12-08
- **Cloud Sync RapidJSON Escape Table Fix (Patch 41-F2 Cave Relocation `0x004ECC70` $\to$ `0x01C0B100`)**:
  - **Root Cause**: The `AnomalyUnlock` persistence cave (`persist_cave_va = 0x004ECC70`, `140B`) placed in `v2.3.8` overlapped zero bytes in `.rodata` belonging to RapidJSON `Writer<StringBuffer>::WriteString`'s 256-byte escape lookup table (`0x004ECC0F..0x004ECD0F`, referenced at `0x0102D9C4`), causing lowercase JSON keys/values (`a, b, d, e, h, i, l, m, r, s, t, u, v, w, x, y`) in `scores_data`, `clearlamps_data`, `clearedsongs_data`, `unlocklist_data`, and `story_data` to be emitted as `\` + raw byte (`\%9F`, `\q`, `\-`, `\x14`, etc.) and rejected with `108|-100` (`Hash value of cloud save data mismatches`).
  - **Fix (`patch_asmodeus_persist_cave` in [`patch_arcaea.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/patch_arcaea.py))**: Relocated the persistence cave from `0x004ECC70` to **`0x01C0B100`** (`0x01C0B100..0x01C0B200` inside `PHDR[4]` RX) with an explicit `0x004ECC70..0x004ECD10 == bytes(0xA0)` guard, leaving RapidJSON's escape table intact while keeping Asmodeus anomaly unlock persistence functional.
  - Bumped `DEFAULT_OUTPUT_APK` to **`arcelest_2.4.7_release.apk`**.

### `v2.4.6` — 2026-12-08
- **Customize Full Unlock (`Patch 52`), Partners `100` & `101`, and `unwelcomeschoolmrmremix` Duration Outlier Fix**:
  - **Patch 52 (`patch_customize_full_unlock` in [`patch_arcaea.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/patch_arcaea.py))**:
    - Unlocked all **Title Screens** (`0x00E01574` $\to$ `mov w0, #1; ret`), enabling both display and selection across all title themes.
    - Unlocked all **Customize Themes** `0..9` (`0x0146A27C`, keeping `w1 == 10` sentinel `0`) so previously hidden themes (`1`, `3`, `9`) appear unlocked and persist cleanly across launches (`0x00D80C68`).
    - Unlocked all registered **Song BGMs** (`0x01040290`: replaced `bl SaveData::isUnlocked` `0x816b10` with `mov w0, #1` inside `0x0104006C`), preserving BGM registry validation across Main Menu and Customize.
  - **Partners `100` & `101` (`Ilith (Hallows' Eve)` & `NENE & silky6`)**:
    - Inserted missing official 7.1.0c partner definitions into `character` and populated `user_char_full` for all accounts on both local [`arcaea_database.db`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/arcaea_database.db) and live VPS DB (online SQLite `.backup()` created first):
      - `100`: `Ilith (Hallows' Eve)` (`skill_ilith_halloween`, Challenge, Lv1 `39.5 / 67.0 / 39.5` $\to$ Lv20 `60.0 / 101.0 / 60.0`)
      - `101`: `NENE & silky6` (`skill_stream_palette`, Balance, Lv1 `45.0 / 39.5 / 41.5` $\to$ Lv20 `72.0 / 63.0 / 66.0`)
  - **`unwelcomeschoolmrmremix` Outlier Cleanup & Duration Outlier Tool**:
    - Removed outlier `arc(312182,312183,...)` line at L2331 of [`unwelcomeschoolmrmremix/2.aff`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/unwelcomeschoolmrmremix/2.aff), bumped `date` (`1796728758`), synced live VPS + `SongFileCache`.
    - Added [`normalize_duration_outliers.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/normalize_duration_outliers.py), integrated into `test_05_arc_hold_normalization.py`, and documented in `CHART_FIX_DOCUMENTATION.md` Section `5.7`.
  - Bumped `DEFAULT_OUTPUT_APK` to **`arcelest_2.4.6_release.apk`**.

### `v2.4.5` — 2026-12-08
- **Pack Background Standardization for `virtualsingers` & `cytusii` (`13` Songs)**:
  - Replaced generic/borrowed vanilla backgrounds on all `13` non-custom songs in [`songlist`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/songlist) with their native pack `bg` + `bg_inverse` pairs (and stripped `"track": "arcana"` on `monitoring` per `test_02_song_assets.py` rule `3b`):
    - **`virtualsingers` (`10` songs → `virtualsingers_light` / `virtualsingers_conflict`)**: `phony` (`side=0`), `bokuranowars` (`0`), `dame` (`0`), `lagtrain` (`0`), `weleavetheworldtogether` (`0`), `tetorisu` (`0`), `gimme` (`0`); `monitoring` (`1`), `hiasobi` (`1`), `sixtrillionyears` (`1`).
    - **`cytusii` (`3` songs → `cytus_light` / `cytus_conflict`)**: `lamentation` (`side=0`), `rebirth` (`0`); `instinct` (`1`).
  - Preserved dedicated custom `.jpg` backgrounds (`loopingtheroom`, `daybreakfrontline`, `sigmachuni`, `lunarmare`, `aya`), CYTUS II boss BG (`hyouryuu` → `cytus_boss`), and songs already on pack BGs (`futureeve`, `shoushitsu`, `hydra`).
  - Bumped `DEFAULT_OUTPUT_APK` to **`arcelest_2.4.5_release.apk`** and verified all 8 suites via `celest-audit --fix`.

### `v2.4.4` — 2026-12-07
- **Extended `coldsea` (`Cold Sea`) `preview.ogg` (`1.02s` $\to$ `24.00s`)**:
  - Regenerated [`coldsea/preview.ogg`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/coldsea/preview.ogg) (`24.000s`, `468,334 B`) via clean PCM WAV intermediate decode (eliminating source Vorbis non-monotonic DTS truncation at `1.02s`), covering `113,103 ms` $\to$ `137,103 ms` (`afade` in/out).
  - Updated `audioPreview` (`113103`), `audioPreviewEnd` (`137103`), and bumped `date` (`1796651314`) for `coldsea` in [`songlist`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/songlist), synced live VPS + `SongFileCache`, and rebuilt **`arcelest_2.4.4_release.apk`**.

### `v2.4.3` — 2026-12-07
- **`Chronophobia` Colored Jacket, `nisemono` BG Assignments, & Default Track Rule for `bg_inverse` Songs**:
  - **Colored `chronophobia` Jackets**: Replaced greyscale `old ver` jackets in [`chronophobia/`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/chronophobia) (`1080_base.jpg` `768×768`, `base.jpg` `512×512`, `1080_base_256.jpg` `384×384`, `base_256.jpg` `256×256`) using the full-color artwork from `yryryr.chronophobi4`.
  - **Shared `nisemono` BG Assignments**:
    - Promoted `nisemono_light.jpg` and `nisemono_conflict.jpg` from `evanescent_leaf/` to shared [`ArcaeaServerFork/database/songs/`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs) root assets.
    - Updated `ascensiontoheaven` in [`songlist`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/songlist) from `bg: "lethaeus"` to **`bg: "nisemono_light"`** (no `bg_inverse`).
    - Updated `chaoticsacredgod` in [`songlist`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/songlist) from `single_conflict`/`single_light` to **`bg: "nisemono_conflict"`**, **`bg_inverse: "nisemono_light"`**.
  - **Enforce Default Track on Songs with `bg_inverse`**:
    - Stripped `"track"` overrides from all `26` [`songlist`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/songlist) entries that declare `"bg_inverse"` (`lirile`, `snowmagic`, `cyberneticvampire`, `triplesix`, `inandesu`, `dangeroooous`, `futureeve`, `hananoshuuraku`, `symphonyop1chaos`, `jedagjedugepilepsy`, `superreactorx`, `millionpp`, `dextroy`, `ephemeralization`, `flay`, `khymexa`, `kai_`, `apocalypseray`, `bayonex`, `calamitytempest`, `vector`, `avenoir`, `heavenlywhispers`, `rei`, `hypermemories`, `unmeiron`) so Light/Conflict partner track switching uses native defaults cleanly.
    - Added rule `3b` in [`test_02_song_assets.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tests/test_02_song_assets.py#L253-L265) to automatically audit and strip `"track"` overrides when `"bg_inverse"` is set.
  - Rebuilt and released **`arcelest_2.4.3_release.apk`**, synced [`songlist`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/songlist) and shared `nisemono` assets on live VPS.

### `v2.4.2` — 2026-12-07
- **Packlist Crash Fix (`Patch 49b` `anima` Register Clobber) & Batch 12 Wave 2 Constant Adjustments**:
  - **Fixed `PackListLayer` `SIGSEGV` crash in `Patch 49b` (`_patch_alt_pack_banner`, `0x01C0A178` $\leftarrow$ `0x00F6FFEC`)**: Adding `"anima"` to `database/songs/packlist` routed `sub_f6fd1c(Pack*)` through its native `anima` branch (`0x00F6FFF4..0x00F700D0`), which overwrites `w20` with a `0`/`1` boolean before branching back to `0x00F6FFEC`, causing `entry_state` (`ldrb w10, [x20]`) to dereference `0x0` (`x30 = 0x00F700CC`). Updated `entry_state` in [`ArcaeaServerFork/tools/patch_arcaea.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/patch_arcaea.py#L2782-L2787) to guard `cbz x19, state_zero` and read `add x11, x19, #8` (`Pack->id`) safely. Verified Packlist (`PACKS 37`), `Main Story`, `Side Story`, `Collaboration`, and `Variety` (`Extant Anima` & `Arcaea Next Stage`) on Waydroid without crash.
  - **Adjusted Batch 12 Wave 2 Constants & Synced Live VPS**:
    - `destruction321`: `[3]` BYD `13.4 -> 13.0` (`"rating": 13, "ratingPlus": false, "constant": 13.0`).
    - `supernova`: `[3]` BYD/Encore `13.3 -> 13.1` (`"rating": 13, "ratingPlus": false, "constant": 13.1`; `[4]` ETR stays `12.3`).
    - Updated [`songlist`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/songlist), [`identifikasi_chart_batch12.md`](file:///home/luhung/Documents/project/Celestl/identifikasi_chart_batch12.md), live VPS `arcaea_database.db` (`chart`, `best_score`, `recent30`, `user.rating_ptt` via `recalculate_ratings.py` + `sqlite3.backup()`), and `SongFileCache`.
  - Rebuilt and released **`arcelest_2.4.2_release.apk`**.

### `v2.4.1` — 2026-12-07
- **Batch 12 Wave 2 Import & Chart Mergers (`DESTRUCTION 3,2,1`, `SUPERNOVA`, `Achromatic City`, `HE4VEN`, `終望`)**:
  - Executed via [`ArcaeaServerFork/tools/execute_import_batch12_wave2.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/execute_import_batch12_wave2.py) (`554` total songs, `808` rated charts):
    - `destruction321` (`phigros`): merged `[3]` BYD `13` (`13.4`, `M.O.P.E vs. pMEo.(Frowre)`) alongside existing FTR `11.5`, aligned `+4 ms` to shared server `base.ogg` (`angley` scaled `×10`, `enwidenlane -> enwidenlanes`, duplicate ArcTap fixed).
    - `supernova` (`vstasis`): moved existing BYD `12.3` (`3.aff`, `Cycle Count:8266`) to **`[4]` ETR `12` (`12.3`)**, and imported `NOITACRETLA`'s `[0..3]` charts (`7.0 / 9.8 / 11.8 / 13.3` Encore `13`) aligned `+5 ms` to shared server `base.ogg` (stripped `<color>` tags & `max=miss` wrapper).
    - `achromaticcity` (`sdvx`): `[2]` FTR `10+` (`10.9`, `MitsuneMuko`), `side: 0`, `bg: "sdvx_light"`, `bg_inverse: "sdvx_conflict"`.
    - `he4ven` (`sdvx`): `[2]` FTR `11` (`11.0`, `MitsuneMuko`), `side: 0`, `bg: "sdvx_light"`, `bg_inverse: "sdvx_conflict"`, audio boosted `+1.90 dB`.
    - `tsuimochi` (`single`): `[2]` FTR `9` (`9.4`, `pMEo.(Frowre)` / `Fl00t`), `side: 1`, `bg: "bloom_conflict"`, `bg_inverse: "bloom_light"`, audio boosted `+6.50 dB`.
  - Added Level `13` / `13+` table buckets to [`test_08_progression_statistics.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tests/test_08_progression_statistics.py), audited cleanly via `celest-audit --fix` (`[PASSED]` Poin 1–8, `0` errors), and bumped release APK to **`arcelest_2.4.1_release.apk`**.

### `v2.4.0` — 2026-12-07
- **Batch 12 Import, Official Chart Mergers (`Factorder`, `MARENYX`), Pack Reactivations, & World Restrictions**:
  - Imported/merged all 10 Batch 12 entries via [`ArcaeaServerFork/tools/execute_import_batch12.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/execute_import_batch12.py) (`551` total songs, `800` rated charts):
    - `chronophobia` (`infalsus`): `[3]` BYD `11.9` (`11+`, `yryryr`) with `2000×2000` jacket from `old ver`, `side: 1`, `bg: "arcanaeden"`, `track: "arcana"`.
    - `memoire` (`infalsus`): `2.aff` remapped to `[3]` BYD `11.4` (`11`, `Jotar069`), `side: 2`, `bg: "eden_light"`, `bg_inverse: "eden_conflict"`.
    - `coldsea` (`infalsus`): `[0..3]` PST `5.5` / PRS `7.8` / FTR `9.8` (`9+`) / INS `10.8` (`10+`, `ratingClassAlias: 1`, `jacketOverride: true`), `side: 3`, `bg: "lephon"`, audio normalized `+3.60 dB`.
    - `factorder` (`anima` — *Extant Anima* reactivated): merged official `[0, 1, 2, 4]` verbatim (`2.5 / 6.5 / 8.6 / 9.6` per Arcaea Wiki) + Batch 12 `[3]` BYD `10.5` (`audioOverride: true` for `-714ms` audio master), `side: 1`, `bg: "anima_conflict"`, `bg_inverse: "anima_light"`.
    - `marenyx` (`nextstage` — *Arcaea Next Stage* reactivated): merged official `[0, 1, 2, 4]` verbatim (`4.5 / 7.8 / 9.5 / 10.8` per Arcaea Wiki) + Batch 12 `[3]` Inscribed `11` (`11.4`, `legacy11: true, ratingClassAlias: 1`), `side: 1`, `bg: "nextstage_conflict"`, `bg_inverse: "nextstage_light"`.
    - `emma` (`taiko`): merged `[4]` ETR `10.9` (`10+`, `audioOverride: true`) into existing `emma`.
    - `endtime` (`single`): merged `[0, 1, 2]` (`2.5 / 6.5 / 9.1`) alongside `Xitryne`'s `[3]` BYD `10.5` (moved old audio to `3.ogg`/`3_preview.ogg` with `audioOverride: true`), updated to `side: 0`, `bg: "bloom_light"`, and AI-generated Conflict inverse `bg_inverse: "bloom_conflict"` (`1920×1440` RGB JPEG).
    - `evanescent_leaf` (`single`, distinct from existing `evanescent`): `[0, 1, 2, 4]` (`3.5 / 5.5 / 8.4 / 9.5`), Swin2SR x4 upscaled `384→1536` jacket, `side: 0`, `bg: "nisemono_light"`, and AI-generated Conflict inverse `bg_inverse: "nisemono_conflict"` (`1920×1440` RGB JPEG).
    - `marenoia` (`single`): `[0, 1, 2]` (`4.0 / 6.0 / 9.0`), Swin2SR x4 upscaled `500→2000` jacket, `side: 4`, `bg: "malefisole"`, `track: "tempestissimo"`; updated existing `marenol` and `marenolfinal` in `songlist` to also use shared `bg: "malefisole"`.
    - `aya` (`cytusii`): `[2]` FTR `10.9` (`10+`), `side: 0`, `bg: "aya"` (`1920×1440` RGB JPEG).
  - Updated `ArcaeaServerFork/database/songs/packlist`, `ArcaeaServerFork/tests/context.py` (`OFFICIAL_CHART_DIFFS` for `factorder` & `marenyx` `[0, 1, 2, 4]`), `ArcaeaServerFork/tools/patch_arcaea.py` (`1080_select_anima*.png` & `1080_select_nextstage.png` banner retention), and [`chapter1_tokonagi.json`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/map/chapter1_tokonagi.json) (`chronophobia`, `memoire`, `coldsea` added to In Falsus restriction steps `6, 20, 34, 48, 64, 65, 66, 67, 68`).
  - Audited cleanly via `celest-audit --fix` (`[PASSED]` Poin 1–8, `0` errors), synced `unlocks`, SQLite `arcaea_database.db`, and `SongFileCache`.
  - Bumped release build to **`arcelest_2.4.0_release.apk`**.

### `v2.3.10` — 2026-12-07
- **Chart Updates & Re-Download Sync (`stellarfragment`, `straysoularound`, `jouou`, `ificanstoponeheart`)**:
  - Updated `stellarfragment/2.aff`, `straysoularound/2.aff`, `jouou/3.aff`, and restored/updated `ificanstoponeheart/2.aff` (from `Yue.IfICanStopOneHeartFromBreaking`), then ran `celest-audit --fix` (all 4 songs `[PASSED]` Poin 1–8 cleanly, stripping non-native ArcCreate `SceneControl` calls in `jouou/3.aff` and normalizing syntax).
  - Updated `"date"` timestamps in `ArcaeaServerFork/database/songs/songlist` and synced `database/song_cache.db` via `SongFileCache.sync_all()` so connected clients detect the update and re-download the refreshed charts.
  - Restored `database/songs/avataar/2.aff` to clean `HEAD` after source partition NTFS corruption (to be updated later once a clean copy is supplied).
  - Added `nz: bool = False` parity to `_arm64_cbz_w` in `ArcaeaServerFork/tools/patch_arcaea.py` (`_CaveAsm.cbz` static type fix).
  - Bumped release build to **`arcelest_2.3.10_release.apk`**.

### `v2.3.9` — 2026-12-06
- **Background Polish (`heptagramme`, `wewanttorun`, & `sdvx` Pack)**:
  - Gently darkened the bright white central top diamond (`▽`, center at `x=959, y_tip=444`) in `ArcaeaServerFork/database/songs/heptagramme/heptagramme.jpg` using a warm rose-plum curve so the diamond contour stands out clearly against the portal glow.
  - Updated `wewanttorun` in `ArcaeaServerFork/database/songs/songlist` from `aegleseeker_grey` to `"bg": "vivid_light"` and `"bg_inverse": "vivid_conflict"` (reusing `evenattheend/vivid_*.jpg`).
  - Standardized all 12 generic/non-custom-BG songs in the `sdvx` (*SOUND VOLTEX*) pack in `songlist` to `sdvx_light` / `sdvx_conflict` matching each song's `side` (`side: 0` $\to$ `sdvx_light`/`sdvx_conflict`: `suddendeath`, `avalanx`, `flugel`, `guinevere`, `oniichanhitech`, `vvelcome`; `side: 1/4` $\to$ `sdvx_conflict`/`sdvx_light`: `apocalypseray`, `bayonex`, `calamitytempest`, `failnaught`, `outerheaven`, `xeroa`), while keeping all 11 song-specific custom BGs and 3 existing `sdvx_*` entries untouched.
  - Bumped release build to **`arcelest_2.3.9_release.apk`**.

### `v2.3.8` — 2026-12-06
- **Practice Mod `"C"` Trigger Visibility Matching `folder-jump-up` (`practice_mod.py`)**:
  - Fixed the Practice Mod `"C"` chevron button re-appearing on Pack Selection because `[SongSelectScene + 0x338]` remained `0` there.
  - Moved `HOOK_SONGSELECT_UPD` from function prologue `0x01600738` to **`0x01600938`** (`orig: ldr x8, [x19, #0x3e0]`, directly after `SongSelectScene::update` computes `w22` and sets `folder-jump-up->setEnabled(w22)`) and updated `fn_ss_sync_state()` to hide `"C"` unless `folder-jump-up->_enabled` (`[[PS_SS_SCENE + 0x3F8] + 0x312] != 0`) and Link Play is inactive.
- **Asmodeus (`42flux` FTR $\to$ `asmodeus`) Replay Trigger, Unlock Persistence, `songlist` & Anomaly Visual Fix (`Patch 41` in `patch_arcaea.py` & `songlist`)**:
  - **Eliminated Ether Strike Visual Leakage**: Extended `patch_arcaea.py` Section 6b to replace **all** Fracture Ray anomaly transition assets (`etherstrike.jpg`, `etherstrike_.png`, `etherstrike_2.png` preserving shard alpha, and `etherstrike_o.png` with boosted alpha `>= 192`) in `assets/img/bg/` & `assets/img/bg/1080/` with resized `asmodeus.jpg` derivatives.
  - **Restored Replay Anomaly Trigger (`0x008332BC..0x008332CC`)**: Patched `SpecialSceneFractureRayTrigger::init` (`mov w20, #1; nop; nop` at `0x008332C0`) to bypass the missing Luminous Sky `[SaveData + 0x96]` story flag once `asmodeus` is unlocked and Hikari Zero (`character_id == 14`) with unsealed skill is equipped.
  - **Fixed Unlock Persistence (`0x004ECC70` cave $\leftarrow$ `0x0106BE58` / `0x0106C1BC`)**: Added the `AnomalyUnlock` persistence cave calling `SaveData` type-101 sync (`0x00D498A0`), `SaveData + 0x30` unlocklist update (`0x0147A8F0("asmodeus", diff)`), and `SaveData::save()` (`0x009FC9E8`) on both `w28 == 3` unlock and clear paths, and removed `"hidden_until": "song"` from `"asmodeus"` `[0, 1, 2]` in [`songlist`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/songlist) (matching vanilla `fractureray` and `grievouslady`) so `asmodeus` never re-hides after unlocking.
  - Verified with `celest-audit --fix`, Capstone disassembly, Unicorn ARM64 emulation (PT_LOAD-accurate), and bumped release build to **`arcelest_2.3.8_release.apk`**.

### `v2.3.7` — 2026-12-06
- **SongSelect Admin Leaderboard Cap & Settings Stutter Fix (`Patch 51` in `patch_arcaea.py` + server `ADMIN_MAX_FRIEND_COUNT`)**:
  - Fixed ~9.1s freeze when entering `SongSelectScene` on admin accounts (`1nne`, `Beef`) and per-frame stuttering when opening Main Settings (`SettingsLayerV2`) over `SongSelectScene` on high-refresh-rate devices (Poco Pad 120Hz): `ADMIN_MAX_FRIEND_COUNT = 9999` caused `0x0196B2D0` (`0x0196B938..0x0196BC60`) to synchronously allocate and keep mounted `10,000` LeaderboardCell node subtrees (~40,000 Cocos2d-x nodes).
  - Added **Patch 51** capping the pre-allocated SongSelect leaderboard cell pool (`0x0196B954`, `[20..100]`) and `/score/song/friend` fetch limit (`0x00E3C70C` -> cave `0x007809C0`, `<= 100`) on the client, and lowered server `ADMIN_MAX_FRIEND_COUNT` from `9999` to `100` in `core/config_manager.py`, `core/constant.py`, and `core/user.py`.
- **Fix Patch 50 `.data.rel.ro` Cave Collision (`Tokens::LBRACK` Crash on `suito` FTR/ETR & `[arctap(...)]` Charts)**:
  - Relocated **Patch 50** (`patch_etr_audio_override`) code cave from raw offset `0x01A78760` (which collided with the start of `.data.rel.ro` / `VA 0x01A7C760` right after `.text + .plt` ended at `0x01A78760`, corrupting the `offset_to_top` header `0x01A7C9D0` of `Tokens::LBRACK` vtable `0x01A7C9E0` and breaking `Tokens::LBRACK::equals` on `arc(...)[arctap(...)];` lines with `expected SEMI, got LBRACK instead.`) to verified empty RX padding at **`0x01C0A800`** inside `PHDR[4]` (`via va_to_off`).
- **Tokonagi Song Select Sealed-Skill Trigger & In-Game BGA Activation (`Patch 41b`)**:
  - Moved `songselect_entry` hook from `0x00D0AB10` up to `0x00D0AAB0` (before vanilla `w24` partner `97`/`98` Fatalis Hikari gate) inside `Cave W` (`0x00780570..0x007809B4`), so selecting Play on `tokonagi` in Song Select with **any** skill-sealed partner launches `tokonagi/video.mp4` (`g_tokonagiPending = 1`) and `ChallengeDialog` difficulty selector (with `0x017969E4` `world_diff_unlock` inspecting `Chart->songId` at `[x0+0xB8]` to expose `FTR 11` & `BYD 12+` while hiding dummy `PST`/`PRS` placeholders).
  - Fixed `tokonagi/video_1080.mp4` in-game BGA not playing after launching from `ChallengeDialog`: `ChallengeDialog` pre-populates `[GameScene+0x308]` (`DeinosFirstPlay*`), causing vanilla `TriggerFactory` (`0x00A856A0: cbnz x19, #0xa85930`) to bypass `0x00A85F5C` (`Cave B`). Added `tf_entry_clear` (`0x00A85640`) and `tf_prepopulated` (`0x00A856A0`) in `Cave A` (`0x0DE8CA4..0x0DE8D40`) to reset `g_tokonagiActive` on entry and activate `g_tokonagiActive = 1` + `g_lastSeekTarget = -5.0f` when `[GameScene+0x318] == "tokonagi"` with a skill-sealed partner.
- **Hide Practice `"C"` Button in Pack Select (`practice_mod.py`)**:
  - Updated `fn_ss_sync_state()` (`0x01C01EF4`) to read `SongSelectScene::_inPackSelect` (`[PS_SS_SCENE + 0x338]`, set at `0x00EEF038` when `PackSelectionLayer` opens and cleared at `0x00F4D7AC` on close), auto-closing any open Practice popup and hiding the `"C"` trigger + status pill whenever Pack Select is active, while preserving armed speed/autoplay state when returning to Song Select.
  - Bumped release build to **`arcelest_2.3.7_release.apk`**.

### `v2.3.6` — 2026-12-06
- **Native ETR `4.ogg` (`_audio_4`) AudioOverride Fix (`Patch 50` in `patch_arcaea.py`)**:
  - Fixed vanilla `libcocos2dcpp.so` (`7.1.0c`) hardcoding `audioOverride` (`"3"`, `"3.ogg"`, `"_audio_3"`) exclusively to Beyond (`ratingClass == 3`) across required-file checks, download metadata parsing, URL task queuing, and `additional_files` filename mapping—causing `*_audio_4` (`4.ogg`) to never download, triggering endless download loops (`rotaeno` / `suito` ETR), and blocking Play/Start (`"Unable to start song due to missing files"`) on ETR `audioOverride: true` songs (`suito`, `braveroad`, `leporteurdombre`, `dangeroooous`).
  - Added **Patch 50** (`patch_etr_audio_override`, initially `@ 0x01A78760`, relocated in `v2.3.7` to `0x01C0A800` in `PHDR[4]`) hooking 4 sites (`0x0144B720` `getRequiredFileKeys`, `0x013B9388` `DownloadList` parser, `0x011DF804` URL resolver, `0x013BA5CC` `additional_files` `"4.ogg"` mapper) so `Chart(4)->audioOverride` (`<song>_audio_4`) downloads, checksum-verifies, caches, and launches identically to BYD `3.ogg`.
  - Bumped release build to **`arcelest_2.3.6_release.apk`**.

### `v2.3.5` — 2026-12-06
- **Songlist Metadata, Side/BG Polarity Audit & Custom Inverse Backgrounds**:
  - Updated chart constants & BPM overrides in `database/songs/songlist` and synced `chart` ratings (`mixxion` BYD `12.0 → 12.2`, `calamitytempest` FTR `12.4 → 12.3`, `disorder` ETR `11.0 → 10.5`, `abyssalduality` `side: 3 → 4`, `fracturedangel` top `bpm: "73-301"` / `bpm_base: 150` + BYD override `bpm: "301"` / `bpm_base: 301`).
  - Aligned `side` ↔ `bg` polarity (`arcaeamashup`, `worldsendloneliness`, `fracturedangel` → `side: 0`; `trainnozero1` → `finale_conflict`/`finale_light`) and paired vanilla/non-vanilla `bg_inverse` (`flay`, `atamawarui`, `fuckinghigh`, `grenade`, `hardcoresyndrome`, `hypermemories`, `hoshifuri`, `leadlight`, `avys`, `evenattheend`, `triplesix`, `zenith`, `lachrymare`, `reetenshi`).
  - Generated and polished custom `1920×1440` RGB inverse BGs (`evenattheend/vivid_conflict.jpg`, `sdvx_light.jpg`) plus shared `ebulition_light.jpg` / `ebulition_conflict.jpg`.
  - Bumped release build to **`arcelest_2.3.5_release.apk`**.

### `v2.3.4` — 2026-12-06
- **Native Anomaly Client — Fix World Mode `tokonagi` Auto-Trigger Preview Unlock Scene (`Patch 41b`)**:
  - Replaced dead `0x016E3080` (`ItemType == 2`) World Mode hook with `Cave W` (`0x0780570`, `world_obtained` hooked from `0x016E301C: bl #0x16E622C`), catching `ItemType == 1` (`"world_song"`/`"single"`) when `Item->item_id == "tokonagi"`.
  - After the step arrival delay (`s8`), `world_toko_start` fades in `BlackCurtain` (`0.4s`) on the active `WorldMapScene` and launches `SongSelect`'s `SpecialSceneVideoChallenge` flow (`0x017968BC` + `ChallengeListener` thunk -> `0x00AE93AC`), immediately playing `tokonagi/video.mp4` followed by the `ChallengeDialog` difficulty selector (`FTR 11` & `BYD 12` exposed cleanly via `world_diff_unlock` at `0x017969E4`, and cleaned up via `world_clear_fromworld` at `0x01796A88`).
  - Restored vanilla `0x016E3080` bytes and bumped release build to **`arcelest_2.3.4_release.apk`**.

### `v2.3.3` — 2026-12-05
- **Practice Mod UI — Match `folder-jump` Button Scale/Gap & Hide `AUTOPLAY` Badge on Admin `Upload=ON`**:
  - Moved `celest_practice_hex*.png` out of `/1080/` into `assets/img/songselect/` (matching `folder-jump-up.png` / `folder-jump-down.png` so Cocos does not apply `2/3` `ContentScaleFactor` downscaling), and anchored it in unscaled `SongSelectScene` units (`x = visW - 237.0, y = 33.5, scale = 0.94`, status pill `y = 79.0`) directly beside `folder-jump-up` (`visW - 140.0, 38.0`), matching both the `44pt` visual height and the `~21–24pt` interlocking chevron gap across all aspect ratios.
  - Updated `hook_result_fmt_badge` in [`practice_mod.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/practice_mod.py#L2680-L2715) to suppress the Result Screen `"AUTOPLAY"` badge whenever an admin has **`Upload=ON`** (`PS_IS_ADMIN != 0 && PS_ADMIN_UPLOAD != 0`).
  - Bumped release build to **`arcelest_2.3.3_release.apk`**.

### `v2.3.2` — 2026-12-05
- **Practice Mod UI — Reposition Result Screen `AUTOPLAY` Indicator Under Grade Score**:
  - Moved the Result Screen cyan `"AUTOPLAY"` pill in [`fn_result_build_ui`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/practice_mod.py#L2620-L2665) from under the top-left navbar (`135*scale, visH - 122*scale`) to directly beneath the Grade Score panel (`visW * 0.5, visH * 0.5 - 167*scale`), centered between `EX+` / card bottom border and the `PURE` judge row (`12408B / 49152B`).
  - Bumped release build to **`arcelest_2.3.2_release.apk`**.

### `v2.3.1` — 2026-12-05
- **Practice Mod UI Assets & Result Screen `AUTOPLAY` Indicator**:
  - **Custom Song Select Trigger Icons (`practice.png` / `practice-pressed.png`)**:
    - Replaced generated hexagon placeholder textures in [`patch_arcaea.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/patch_arcaea.py) with user-authored chevron wing textures [`ArcaeaServerFork/tools/assets/practice.png`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/assets/practice.png) (`125x70`) and [`practice-pressed.png`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/assets/practice-pressed.png) (`123x69`), aligned flush to the left of `folder-jump-up` (`^`) (`x = visW - 266*scale, y = 43.0`, `sx = sy = 0.96*scale`, status pill `y = 84.0`).
  - **Result Screen `"AUTOPLAY"` Badge (`M4_RESULT_UI_SITES` / `hook_result_fmt_badge`)**:
    - Hooked all 8 `ResultScene` variants' score-formatting callsites (`0x007C81C8`, `0x00A93EBC`, `0x00BAE0D0`, `0x00CF2388`, `0x01025AB0`, `0x01194F10`, `0x013F4BA0`, `0x01A58890` $\to$ `fn_result_build_ui` in [`practice_mod.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/practice_mod.py), cave `12400B / 49152B`).
    - Latches `PS_RESULT_AUTO` (`PS_BASE + 0x134`) during gameplay ticks whenever Autoplay runs, rendering a bright cyan (`#66E3FF`) `"AUTOPLAY"` indicator pill below the Result TopBar (`x = 135*scale, y = visH - 122*scale`) when Autoplay was active (suppressed on manual speed-only runs and Link Play).
  - Verified with `celest-audit --fix` (7/8 `[PASSED]`, Poin 3 expected `[WARNING]`, zero fatal errors), Unicorn ARM64 emulation (4 ResultScene cases + `x0` preservation), and live Waydroid verification on **`arcelest_2.3.1_release.apk`** (*Daijobu desu ka?* `[FTR 11]` `AUTO 2.00x` $\to$ ResultScreen `"AUTOPLAY"` badge + `PURE MEMORY 10'001'391` + `PM:m2_blk_local`/`PM:m2_blk_net`, clean reset upon returning to Song Select, and flush `practice.png` alignment left of `^`).
  - Bumped release build to **`arcelest_2.3.1_release.apk`**.

### `v2.3.0` — 2026-12-05
- **Practice Mod M4 — Global Song Select Popup, Autoplay Stability Fix & Game Screen UI Removal**:
  - **Bottom-Right Song Select Trigger (`SongSelectScene` @ `0x00B48A54`, `0x01934410`, `0x01600738`)**:
    - Generated standalone hexagon slider icon assets (`assets/img/songselect/1080/celest_practice_hex.png` and `celest_practice_hex_pressed.png`) from `songfilter-filter-button.png` and placed the trigger to the left of `folder-jump-up` (`^`) (`x = visW - 275*scale, y = 43.0`), completely clear of the top navbar `"Select a Song"`.
    - Added a compact dark pill status indicator (`PS_SS_TRIG_BG` / `PS_SS_TRIG_TXT`) right above the hexagon icon (`y = 86.0`) that appears only when Practice settings are armed (`AUTO` or `SPD != 1.00x`) and stays hidden when idle or inside Link Play.
  - **Refined Global Practice Modal (`fn_open_practice_popup`)**:
    - Enlarged the `pause_backing.png` modal wrapper (`sx = 0.56*scale, sy = 1.38*scale`) to cleanly frame all controls top-to-bottom.
    - Removed `"CELEST PRACTICE MOD"` title header and all 5 speed preset shortcut chips (`0.25x`–`2.00x`), keeping the `-0.05` / `1.00x` / `+0.05` stepper under **`Chart SPD`**, **`PITCH LOCK`**, **`AUTOPLAY`**, Admin-only **`Upload`** (hidden + non-admin blocked with info notice), **`RESET ALL`**, and **`CLOSE`** (dark high-contrast labels).
  - **Clean Vanilla Game Screen & Scudo Scene-Transition Fix**:
    - Removed `PauseLayer` Practice trigger injection (`HOOK_PAUSELAYER_EPILOG`) and `GameScene` HUD badge overlay during active gameplay so Gameplay & Pause screens stay clean vanilla while configured Practice audio speed (`0.25x–2.00x`), `FMOD_DSP_TYPE_PITCHSHIFT`, `MusicTimer` scaling, `Autoplay`, Link Play guards, and M2 save/upload isolation run silently in the background.
    - Replaced shared `Node::onExit` hook (`0x019D7EB4`) with `GameScene::~GameScene` (`0x009C1FC4`) and removed `FN_TEXT_OUTLINE` from `fn_make_text`, resolving the scene-transition `Scudo ERROR: invalid chunk state` crash on song start.
  - Verified with `celest-audit --fix` (7/8 `[PASSED]`, Section 3 expected `[WARNING]` for extended/custom syntax; 0 fatal issues), Unicorn ARM64 logic/UI tests, and live Waydroid verification (`Ogyarinizer`, `daijobudesuka`, Link Play room trigger hiding + reset, and quit reset) on **`arcelest_2.3.0_release.apk`**.

### `v2.2.2` — 2026-12-04
- **Fix `infalsus` Pack Switch (`toggle_packimage_button`) Visibility & Persisted Toggle State**:
  - Extended **Patch 49b** (`_patch_alt_pack_banner` @ `0x01C0A100`) in [patch_arcaea.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/patch_arcaea.py#L2353-L2419) to hook all three required sites in `libcocos2dcpp.so`:
    1. `0x0152D804` (`getAltBannerPath`): returns `songs/pack/select_infalsus_alt.png` for `infalsus`.
    2. `0x0192F5E0` (`PackSelectCell::updateTogglePackImageButton`): returns `1` for `infalsus` so `toggle_packimage_button` is visible, enabled, and fades in cleanly just like *Lasting Eden* / *Severed Eden*.
    3. `0x00F6FFEC` (initial banner state getter): queries `0x013F7010` (`packimg_infalsus` user pref) so `infalsus` defaults to `select_infalsus.png` and persists the toggled `select_infalsus_alt.png` choice across restarts (all 3 hooks verified via Unicorn ARM64 emulation).
  - Bumped release build to **`arcelest_2.2.2_release.apk`**.

### `v2.2.1` — 2026-12-04
- **Batch 11 Revisions, Pack Layout & Dual Banner, Dream Diffs, Rinka BYD Restoration & Chart/Preview Updates**:
  - **Patch 49b (`_patch_alt_pack_banner` @ `0x01C0A100`)**: Hooked `getAltBannerPath(Pack*)` (`0x0152D804`) in `libcocos2dcpp.so` so **`infalsus`** (*In Falsus*) supports dual-image pack banner switching ([select_infalsus_alt.png](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/select_infalsus_alt.png) / `1080_select_infalsus_alt.png`) while keeping the pack title `"In Falsus"` unchanged.
  - **Pack Organization & Main Story Chapters**: Moved `tokonagi` into `infalsus`, restored `chronomia` back to `yue` and `ordirehv` back to `kurumi` (and updated VPS/local store prices: `infalsus=400`, `yue=700`, `kurumi=2900`, removed `tokonagi` single purchase), and removed the `konzetsu` Main Story override in `patch_arcaea.py` (`konzetsu` restored to `mainstory2`, keeping `yugamu` in **Main Story Chapter 1** `mainstory`).
  - **Rinka BYD Restoration & Marenol Final Gray Arc**: Restored [rinka/3.aff](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/rinka/3.aff) (`rating: 12`, `constant: 12.2`, `legacy11: true`), converted `rinka/0.aff`–`2.aff` to placeholders (`rating: 0, constant: 0`), and changed the final playable blue arc (`142265..146551`, color `0` $\to$ `3`) in [marenolfinal/3.aff](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/marenolfinal/3.aff) to grey (`rei`-style).
  - **Metadata, Side, Dream Diff, Audio Preview & Jacket Fixes**:
    - Set `side: 3` on `happyend`, `ascensiontoheaven` (no inverse), and `aragami` (removed `bg_inverse` / no inverse).
    - Applied `Dream` difficulty alias (`legacyftr: "dream"`, `ratingClassAlias: 2`) to `iwannabeagirl`, `fable`, `euphoria`, `reworld`, `daichinisakusenritsu`, and `postliminium`.
    - Standardized composer display `"Camellia"` $\to$ `"かめりあ"` on `mobius`, `spineternally`, `theatorecreatore`, `thekingoflions`, `hollow`, and `slimeincident` (keeping `"Camellia"` searchable in `search_artist`).
    - Regenerated `nonmelodicragez` 4 RGB JPEG jackets via 4× Swin2SR from `原版.jpg`, unified `suito/4_preview.ogg` with `suito/preview.ogg`, and re-sliced `mysticlightquest/preview.ogg` cleanly to `0:35–1:15` (`35000..75000` ms, `40.0s`).
  - Audited with `celest-audit --fix` (`[PASSED]`), synced VPS `celest-server` `/songs` + live DB migration, and built **`arcelest_2.2.1_release.apk`**.

### `v2.2.0` — 2026-12-04
- **Batch 11 Charts, Official `Grievous Lady` + Laur Remix, New Side Story Pack `In Falsus`, Re-enabled `Vicious Labyrinth` & Tokonagi Chapter 1 Update**:
  - Imported **15 new Batch 11 songs**, merged `SyNNerZy` ETR `10.7` into existing `suito` (`rotaeno`, `audioOverride: true` boosted `+9.00 dB`), unified official `lowiro.grievouslady` `[0..2]` (verbatim via `OFFICIAL_CHART_DIFFS`, exempted from mutative chart normalization) with `SyNNerZy`'s *Grievous Lady (Laur Remix)* (`[3]` BYD `11.8`, `audioOverride: true`, `jacketOverride: true`, custom BG `grievouslaur.jpg`) in reopened pack **`yugamu`** (*Vicious Labyrinth*), and skipped 100% server duplicate `Amorgz.BokuranoWars` (`543` total songs, `775` rated charts).
  - Created new Side Story pack **`infalsus`** (*In Falsus*, using updated `select_infalsus.png` + `1080_select_infalsus.png` banners), moved existing *In Falsus* songs (`codeleviathan`, `hollow`, `ordirehv`, `chronomia`) into `infalsus`, and added `latentduality` (BYD `11.5`, custom BG `latentduality.jpg`).
  - Finalized user-confirmed mappings: `leporteurdombre` (`orzmic`, `Inseki` FTR `10.7` + `UltraDark` ETR `11.7`, BG `leporteur.jpg`, `track: dark_vs`), `viyellasmelancholy` (`10+` `10.7`, `+11.60 dB` audio boost, `noinput` decoy trace group + `-16M` BPM clamp), `happyend` (`phigros` Inscribed `11` `11.6`, BG `benevolessence.jpg`), `hyouryuu` (`cytusii`, `cytus_boss`), `nonbreathoblige` (`proseka`, `virtualsingers_light`/`virtualsingers_conflict`), and `ressistance` (`kalpa`, Swin2SR 4× jacket).
  - Updated World Chapter 1 (`chapter1_tokonagi.json`) **Steps 65–68** (kept cap at Step 69) with *In Falsus* restrict songs and removed Step 68's `restrict_difficulty: 2` restriction.
  - Synchronized VPS `celest-server` `/songs`, `chapter1_tokonagi.json`, and live SQLite DB migrations (`arcaea_database.db`), and rebuilt **`arcelest_2.2.0_release.apk`**.

### `v2.1.3` — 2026-12-04
- **Patch 40b Custom Partner Display Names & Sheila PNG Canvas Crop Optimization**:
  - Added **Patch 40b** (`_patch_partner_names` @ `0x01C0A000`) in `ArcaeaServerFork/tools/patch_arcaea.py`, hooking `Character::getLocalizedName` (`0x00ECB078`) and `Character::getName` (`0x0141B60C`) fallback branches (`w0 > 101`) to return **`Aru`** (`102`), **`Kalpa`** (`103`), **`Miell`** (`104`), and **`Sheila`** (`105`) instead of empty string `""` at `0x5877D3` (verified for IDs `102..106` across both getters via Unicorn ARM64 emulation).
  - Updated `generate_partner_assets()` scaling in `patch_arcaea.py` so cropped partner silhouettes fill the `1800×1800` (`assets/char/1080/<id>.png`, `min(1760/h, 1780/w)`) and `895×873` (`assets/char/<id>_mp.png`, `min(800/h, 840/w)`) canvases tightly instead of leaving excessive empty top/side margins on **Sheila** (`105.png`).
  - Rebuilt patched client APK `arcelest_2.1.3_release.apk` (`moe.cel.arc`).

### `v2.1.2` — 2026-12-04
- **Fix `paraboot` Download Permission Error, Pack Names & `Immaculate` Artist Metadata**:
  - Fixed `0600` (`-rw-------`) file permissions on `cyberneticvampire/base.ogg` and `observatory/base.ogg` (`paraboot` / *Paradigm: Reboot* pack) both locally and on VPS `139.190.96.194` (`chmod 644`), resolving Nginx `X-Accel-Redirect` `(13: Permission denied)` (`An error occurred downloading the song`).
  - Renamed pack titles in [packlist](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/packlist): `taiko` $\to$ `"Taiko no Tatsujin"`, `liminality` $\to$ `"Liminality"`.
  - Updated `immaculate` in [songlist](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/songlist) with `artist: "ぺのれり"` and synchronized `search_artist` (`"ぺのれり"`, `"penoreri"`).

### `v2.1.1` — 2026-12-04
- **Background Contrast Refinement (`thecoloroftaintedsorrow`)**:
  - Recolored and darkened the top-center diamond crest in [thecoloroftaintedsorrow.jpg](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/thecoloroftaintedsorrow/thecoloroftaintedsorrow.jpg) (`1920x1440` RGB) from bright salmon-pink to deep cool midnight-slate (`#1E1C2E`–`#524A6C`, preserving the lace/dot texture and crimson border) so pink/red right arcs and blue left arcs remain clearly legible.

### `v2.1.0` — 2026-12-04
- **Batch 10 Song Import, Existing Multi-Diff Merges & Practice Mod Client Bundle (`2.1`)**:
  - Added and executed [execute_import_batch10.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/execute_import_batch10.py) per [identifikasi_chart_batch10.md](file:///home/luhung/Documents/project/Celestl/identifikasi_chart_batch10.md):
    - **28 new songs** (`527` total songs in `songlist`):
      - `lanota` (`+3`): `ascensiontoheaven` (`FTR 12.0` `Dream`), `immaculate` (`Dream` FTR `10.8` + `Inscribed` BYD `12.1`, `exoplanetarymirage`, `audioOverride` + `jacketOverride`), `picasso` (`FTR 11.2`).
      - `phigros` (`+3`): `fracturedangel` (`FTR 10.9` + `BYD 10.5`, `finale_light`/`finale_conflict`, `audioOverride`), `igallta` (`ETR 11.2`), `nonmelodicragez` (`BYD 10.6` gimmick).
      - `milthm` (`+1`): `fragmentofmemories` (`FTR 10.3` `Dream`).
      - `kalpa` (`+1`): `theangelsmessage` (`FTR 11.3`, custom `theangelsmessage.jpg` `1920x1440` RGB).
      - `takumi3` (`+1`): `traxxendenza` (`FTR 11.4`).
      - `paraboot` (`+1`): `xenolith` (`FTR 9.9`).
      - `vstasis` (`+1`): `wewanttorun` (`FTR 10.9`).
      - `single` (`+17`): `marenolfinal` (`Arthas` `FTR 9.7` `Dream` + `LightPlay` `BYD 10.5` with `max=miss`/`miss=max` $\to$ `noinput`, `anglex/y` $\times 10$, `color=3` $\to$ `,designant`, `bg: tokonagi`, `track: tempestissimo`, `audioOverride`), `whatisviyelladreaming`, `9876734123`, `determination`, `forsakentale`, `hollow`, `mutation`, `viyellasdestiny`, `viyellasnightmare`, `viyellasscream`, `firebird`, `christmasnante`, `meme` (`BYD 8.9`), `skibiditoilettakeover`, `hardcoresyndrome`, `codeleviathan` (`BYD 11.5`), and `slimeincident` (`BYD 11.4`).
    - **4 merges into existing songs** (skipping exact server duplicates `n1d.ethersecond` and `Kiitsusha.ViyellasMalice`): `viyellasmalice` (`+FTR 10.7`, `track: "arcana"`), `ultimateforce` (`+BYD 11.4`, `AudioOffset:42` aligned to server `base.ogg`), `dangeroooous` (`+ETR 10.8`, `audioOverride: true`), and `superemulator` (`+BYD 11.1`, `chartDesigner: ""`, `audioOverride: true`).
  - Swin2SR x4 upscaled `11` sub-520px jackets, audio-boosted `8` quiet tracks with peak limiter, generated `15–25s` `preview.ogg` clips, verified all charts via `celest-audit --fix` (`[PASSED]`, `754` rated charts, `Theoretical Max B50: 14.310`, `0` missing BGs), and bumped release build from `v2.0.0` (Practice Mod client) to `arcelest_2.1.0_release.apk`.

### `v1.10.20` — 2026-12-03
- **Chart Constant Rebalance, Rinka Placeholder Reset & Fractured Skies Side Update**:
  - Updated constants and `ratingPlus` flags in [songlist](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/songlist) & server `chart` table (both local & live VPS with `recalculate_ratings.py`):
    - `tokonagi` BYD (`ratingClass: 3`): `12.8 -> 12.7`.
    - `nyarlathotepsdreamland` Dream (`ratingClass: 2`): `11.3 -> 11.4`.
    - Replaced `rinka` `1.aff`, `2.aff`, `3.aff` with minimal valid placeholder `.aff` files while preserving level labels (`9`, `11`, `12`) and clearing server constants (`constant: 0` $\to$ `-10` in `chart`, updated `recalculate_ratings.py` so explicit `0` never falls back to `rating * 10`), keeping `0.aff` (`7.5`) intact.
    - Raised constants by `+0.1` (capped at `12.9`, applying `ratingPlus` threshold rules) for all Lv.11–12 charts on tracks exceeding 6 minutes (`>360s`): `lirile` FTR (`11.5 -> 11.6`), `arcaeamashup` BYD (`12.1 -> 12.2`), `lostrequiem` FTR (`12.6 -> 12.7` `12+`, BYD capped `12.9`), `angledust` FTR (`11.7 -> 11.8` `11+`), `fallensymphony` BYD (`12.4 -> 12.5`), `kousokusoryushi` FTR/BYD (`11.5 -> 11.6`, `12.5 -> 12.6`), `millionpp` FTR (`11.1 -> 11.2`, BYD capped `12.9`), `alterstrife` FTR (`11.5 -> 11.6`), and `zirnitra` FTR (`11.7 -> 11.8` `11+`).
  - Changed `flay` (`Fractured Skies`) `side: 1 -> 4` (Lephon Dark) while keeping `bg: "rotaeno_conflict"` and removing `bg_inverse`.

### `v1.10.19` — 2026-12-03
- **Patch 48 Polish Fix: Song Select Cell Corner & Results Diamond Byte Offsets + Register Fix**:
  - Fixed `Cave_SongCell` (`0x0098D884`) string overwrite offset `0x26 -> 0x25` (`'2'` in 42-byte `img/songselect/1080/song_cell_corner_2.png` $\to$ `song_cell_corner_d.png`).
  - Fixed `Cave_Results` (`0x0098DB94`) `DifficultyInfo*` register `x20 -> x21` (`[x21, #0x128]`, since `x20` holds `Result*`) and string overwrite offsets `0x1f..0x21 -> 0x20..0x22` (`"ftr"` in 39-byte `layouts/1080/results/max-recall-ftr.png` $\to$ `max-recall-drm.png`).

### `v1.10.18` — 2026-12-02
- **Patch 48 Polish: Complete Dream UI Palette Across Song Select, Gameplay HUD & Results Screen**:
  - Added `_apply_patch48_dream_ui_polish` in [patch_arcaea.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/patch_arcaea.py) using 5 alignment-NOP code caves (`Cave_SongCell` @ `0x0098D884`, `Cave_Results` @ `0x0098DB94`, `Cave_Helper` `is_x24_dream` @ `0x0181C7D4`, `Cave_Outline` @ `0x0181C64C`, `Cave_Cutoff` @ `0x0122BAC8`) across 9 ARM64 hook sites:
    - **Song Select cell corner (`0x008F95FC`)**: swaps `song_cell_corner_2.png` $\to$ `song_cell_corner_d.png` (`[sp+0x10]` heap string byte `0x26`: `'2' -> 'd'`) when difficulty `2` has `ratingClassAlias == 2`.
    - **Gameplay HUD (`0x00F279A8` & `0x00F27B9C`)**: changes `"Dream 11"` text outline from `#52184D` to Dream deep indigo `#342B7A` and swaps SSO `[x29, #-0xe0]` `cutoff_dia_2.png` $\to$ `cutoff_dia_d.png`.
    - **Results screen diamond (6 call sites: `0x00AC429C`, `0x0125761C`, `0x012CB68C`, `0x012DA728`, `0x013502F8`, `0x016F16A8`)**: swaps `max-recall-ftr.png` $\to$ `max-recall-drm.png` (`[buf+0x1f..0x21]`: `"ftr" -> "drm"`) via shared tail-jump thunk.
  - Added `_generate_dream_ui_polish_assets` (merged into `dream_assets`) to generate and bundle `assets/img/songselect/1080/song_cell_corner_d.png` (`167x105`), `assets/img/cutoff_dia_d.png` & `assets/layouts/ingame/cutoff_dia_d.png` (`226x49`), and `assets/layouts/1080/results/max-recall-drm.png` (`391x110`), keeping non-Dream Future songs untouched.

### `v1.10.17` — 2026-12-02
- **Patch 48: Custom `Dream` Difficulty Alias (`ratingClass: 2`, `ratingClassAlias: 2` / `"legacyftr": "dream"`) & Tokonagi Chapter 1 World Map Update**:
  - Migrated `hopeisthething` (`9+`, `9.7`) and `ificanstoponeheart` (`10`, `10.1`) from `4.aff` (`ratingClass: 4`) to `2.aff` (`ratingClass: 2`), and configured `nyarlathotepsdreamland` (`11`, `11.3`) with `"legacyftr": "dream"` and `"ratingClassAlias": 2` across `songlist`, `unlocks`, local SQLite, and live VPS (`139.190.96.194`) via `sqlite3.backup()` + in-place `best_score`/`recent30`/`user_save` migration and `recalculate_ratings.py`.
  - Added `patch_dream_difficulty` in [patch_arcaea.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/patch_arcaea.py) using 7 pure-`.text` caves (`0x0780EB4`, `0x0780B14`, `0x0A46C08`, `0x0A46DE8`, `0x122A8D4`, `0x0780FB4`, `0x0780C38`) for `getDisplayName` (`"Dream"`), `getShortTag` (`"[DRM]"`), `getColor` (`#463AA0`), and zero-realloc `'2' -> 'd'` button texture path swaps at `[buf + 0x2C]`.
  - Added `_generate_dream_selector_assets` (precomputed on `z_meta` prior to `ZipInfo` repackaging) to deterministically render and bundle all 4 `assets/layouts/1080/songselect/difficulty_selector_d*.png` assets (`218x124` RGBA) using vanilla selectors and `L2-Semibold.ttf`.
  - Updated [chapter1_tokonagi.json](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/map/chapter1_tokonagi.json) from `tokonagi_world_map_template.md` (`All Songs` BYD restrictions on positions `0,4,9,14,19,24,29,39,44,49,54,59`, `+1` stamina tiles at positions `31`/`56`, Kurumi & Yue BYD/ETR pool at pos `62` with `fragment:150`, and unrestricted-diff boss pool at pos `67`), synced to live VPS, and restarted `celest-arcaea-server`.
  - Documented Patch 47 & Patch 48 in [APK_PATCH_DOCUMENTATION.md](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/APK_PATCH_DOCUMENTATION.md) and rebuilt `arcelest_1.10.17_release.apk`.

### `v1.10.16` — 2026-12-02
- **Patch 47 Polish: Subtle Gameplay Vignette & Deep Final Outro (`deinos_vignette.fsh` + `TIMELINE`)**:
  - Widened vignette ramp in `assets/img/deinos_vignette.fsh` to `smoothstep(0.55, 1.65, r)` linear falloff (`max 0.90`) to remove any noticeable oval/circle border.
  - Lowered gameplay vignette intensity `s10` to subtle `4..9` milli-units (`0..8070`, `24211..28467`, `72981..73684`, `98245..99298`) while keeping a deep `10..26` vignette only during the final outro (`144561..152000`).
  - Rebuilt `arcelest_1.10.16_release.apk`.

### `v1.10.15` — 2026-12-02
- **Patch 47 Polish: Soft Elliptical Vignette (`assets/img/deinos_vignette.fsh`)**:
  - Replaced vanilla pixel-radius hard circular spotlight (`distance - iResolution.y * radius`) in `deinos_vignette.fsh` with a smooth aspect-adaptive elliptical vignette (`smoothstep(0.35, 1.45, length((v_texCoord - 0.5) * 2.0))`, quadratic falloff, capped at `0.88` corner darkness) so Tokonagi vignette segments frame the viewport softly without a sharp circular mask.
  - Rebuilt `arcelest_1.10.15_release.apk`.

### `v1.10.14` — 2026-12-02
- **Patch 47: Tokonagi 4 Anomaly Shaders + BGA2-Aligned Timeline & Permanent HUD Wipe**:
  - Upgraded `DeinosFirstPlay::update` shader timeline hook (`0x0D54D34` -> `Cave G` `0x0780A3C`, `Cave H1` `0x0A46D7C`, `Cave H2` `0x14EF128`, all in `.text`) to drive 28 BGA-aligned 20B segments (`Cave D` `0x04E5E80..0x04E6278`, derived from `tokonagi_bga2_raw.mp4` @ `-1766.7ms` offset) using verified `0x0F669FC` shader IDs (`1=deinos_glitch`, `2=deinos_glitch_focus`, `3=deinos_vignette`, `4=deinos_chromatic`).
  - Patched GLSL shaders during APK bundling: `assets/img/deinos_vignette.fsh` (`clamp(..., 0.0, 1.0)`) and `assets/img/deinos_glitch_focus.fsh` (`params.w` directional chromatic aberration + `params.x` crimson surge).
  - Added `u_progress` (`glitch_image_in.fsh`) HUD glitch omen (`0.10f` at `29433..29825ms`), blackout stop wipe sweep (`0.30f -> -0.15f` at `98245..99649ms`), and permanent Score/Gauge/Pause HUD hide (`-1.0f >= 99649ms`), branching back to `0x0D54EEC` (skipping `movi d10, #0`).
  - Rebuilt `arcelest_1.10.14_release.apk`.

### `v1.10.13` — 2026-12-02
- **Patch 46 Complete: Global `AffParser` Retention for `arc(..., designant)` Redarcs & Rednotes**:
  - Root-caused missing `designant` Redarcs and Rednotes in `tokonagi` (`2.aff`) and non-`designant` songs via runtime tracing (`parseArc` -> `LogicChart::loadChart` -> `createRenderNotes` -> `RenderArc::init`): `AffParser` unconditionally destroyed parsed `AstArc(traceType == 2)` nodes at parse time unless `allowDesignant` (`0x19AA7B0`, checking `song_id == "designant"`) was set.
  - Added two unconditional parser retention branches in [patch_arcaea.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/patch_arcaea.py) alongside the existing `Patch 46` alpha overrides:
    - `0x118BBB0` (root `AffParser` statement loop): `b #0x118BBC8` replacing `cbnz w21, #0x118BBC8` so `AstArc(traceType == 2)` is retained instead of calling `~AstArc()`.
    - `0x145BC28` (`timinggroup` `AffParser` statement loop): `b #0x145B69C` replacing `cbnz w8, #0x145B69C` so `AstArc(traceType == 2)` inside `timinggroup(...)` blocks is retained across all songs/sides (`0..4`).
  - Rebuilt `arcelest_1.10.13_release.apk`.

### `v1.10.12` — 2026-12-02
- **Tokonagi (`▓`) Songlist `date` Cache Refresh & VPS Sync**:
  - Bumped `tokonagi` top-level `date` and `difficulties[2..3].date` in [songlist](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/songlist) (`1795936220` → `1796195806`), synced to VPS `celest-arcaea-server` container, and rebuilt `arcelest_1.10.12_release.apk` so cached clients invalidate stale pre-`designant` `tokonagi/2.aff` files and re-download the `433`-trace `designant` chart.

### `v1.10.11` — 2026-12-02
- **Patch 46 Complete: Global Designant Rednote (`0x1BDA8A0`) & Redarc (`0x1BDAC40`) Unlock**:
  - Added global Redarc (`traceType == 2`) alpha unlock (`g_designantArcAlpha` at `0x1BDAC40`) alongside Rednote (`g_designantArcTapAlpha` at `0x1BDA8A0`) in [patch_arcaea.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/patch_arcaea.py) so all `arc(..., designant)` red arcs and `arc(..., designant)[arctap(t)]` red sky notes render across all songs and sides (`0..4`) regardless of partner skill sealing:
    - `0x14F2504` (`ArcMesh::init`): `fmov s0, #1.0` (`0x1E2E1000`) replacing `ldr s0, [x8, #0xc40]` (initial Redarc alpha `125` instead of `0`).
    - `0x1515D14` (`ArcRenderer::update`): `fmov s0, #1.0` (`0x1E2E1000`) replacing `ldr s0, [x9, #0xc40]` (per-frame Redarc segment alpha `225` instead of `0`).
    - `0x0B8A428` (`Designant::getArcAlpha`): `fmov s0, #1.0` (`0x1E2E1000`) replacing `ldr s0, [x8, #0xc40]`.
    - `0x0F98468` (`DesignantLayer::onEnter`): `fmov s8, #1.0` (`0x1E2E1008`) instead of `NOP` so `side == 0` (`0x0F983C8: b 0xF98468`) no longer leaves `s8` uninitialized when writing `[0x1BDA8A0]`/`[0x1BDAC40]`.
    - Kept `0x0AC5C90` (`ArcTapMesh::update`, `fmov s8, #1.0`), `0x19A8A68` (`DesignantLayer::update`, `b 0x19A8C7C; nop`), `0x152D564` (`DeinosLayer::onEnter`, `fmov s0, #1.0`), and `0x0D7E104` (`DeinosLayer::update`, `b 0x0D7E15C; nop`); removed dead `Cave D`/`Cave F` stubs and duplicate Reff 1 CA shadow segment.

### `v1.10.10` — 2026-11-29
- **Global `arctap(..., designant)` Rednote Unlock (Patch 46), Tokonagi Reff 1 Glitch+Chromatic & AFF Test 3 (Overlap Notes)**:
  - **Global Designant Rednote Unlock (`Patch 46`)**: Removed `Designant`/`Tokonagi`-only gating from `g_designantArcTapAlpha` (`0x1BDA8A0`) and `ArcTapMesh::update` so `arctap(..., designant)` renders across all songs and sides (`0..4`):
    - `0x0AC5C90` (`ArcTapMesh::update`): replaced `ldr s8, [x8, #0x8a0]` with `fmov s8, #1.0` (`0x1E2E1008`).
    - `0x152D564` (`DeinosLayer::onEnter`): `fmov s0, #1.0` (`0x1E2E1000`) instead of `0.0f` / Tokonagi-only branch.
    - `0x0D7E104` (`DeinosLayer::update`): `b 0x0D7E15C; nop` to never zero out `[0x1BDA8A0]`/`[0x1BDAC40]`.
    - `0x0F98468` (`DesignantLayer::onEnter`): `NOP` (`movi d8, #0` removed).
    - `0x19A8A68` (`DesignantLayer::update`): `b 0x19A8C7C; nop` to skip hardcoded Designant timeline alpha fade unconditionally.
  - **Tokonagi (`▓`) Reff 1 Entry Combined Glitch + Chromatic Medium Effect**: Added simultaneous `deinos_glitch.fsh` (`shader_id = 1`) glitch + chromatic medium segment `(51930, 53333, 1250, 1250, 900, 1)` at Beat `148..152` (followed by chromatic pulse `(53333, 63158, 700, 700, 0, 4)`), and bumped `tokonagi` `date` in `songlist` + `SongFileCache` so clients invalidate stale pre-Rednote cached `2.aff`.
  - **AFF Test 3: Overlap Notes (`tests/test_03_aff_syntax.py` & `CHART_FIX_DOCUMENTATION.md`)**:
    - Implemented `check_chart_overlaps` checking spatial `(t, x, y)` duplicate `arctap` notes (while preserving legitimate same-`t` multi-`(x, y)` sky doubles) and exact `(t, lane)` overlapping floor taps/holds (deduplicating tap+tap, keeping hold on tap+hold, keeping longest on hold+hold, and warning on taps/holds inside active holds).
    - Skips overlaps inside `timinggroup(noinput){...}` and verified with dedicated unit tests (`ArcaeaServerFork/tests/test_overlap_notes_unit.py`) plus repo-wide `celest-audit --fix`.

### `v1.10.9` — 2026-11-29
- **Tokonagi (`▓`) Pre-`isPlaying` BGA Sync/Hide Hook & `DeinosLayer` Designant ArcTap Fix**:
  - **Every-Frame BGA Gate & Drift Sync (`bga_sync` at `0x0D54B78` -> `CaveE` `0x0780B40` + `CaveF` `0x0A46D20`)**: Moved `bga_sync` hook earlier to `0x0D54B78` (before vanilla `0x0D54B88 -> 0x0D54BEC` bypassed `0x0D54CAC` whenever `vp->isPlaying() != 0`), hides `VideoPlayer` (`setVisible(false)`) and keeps it paused at `0.0s` while pre-chart/pre-audio (`LogicChart+0x2d == 0`, `LogicChart+0x2e == 0`, or `s9 < 0.0f`), reveals and starts playback when triggered, and runs `|vp->getPosition() - s8| >= 0.25s` drift correction with `1.0s` cooldown every active frame.
  - **`DeinosLayer` Designant ArcTap Alpha Fixes (`CaveF` `0x0A46D20`)**:
    - Hooked `DeinosLayer::onEnter` (`0x152D564`) where vanilla explicitly zeroed `[0x1bda8a0]` (`g_designantArcTapAlpha = 0.0f`) while setting `[0x1bdac40] = 1.0f` — now sets `1.0f` when `g_tokonagiActive != 0`.
    - Hooked `DeinosLayer::update` (`0x0D7E104`) to skip zeroing `[0x1bda8a0]` / `[0x1bdac40]` when `g_tokonagiActive != 0`, preserving `arctap designant` visibility on `tokonagi/2.aff`.

### `v1.10.8` — 2026-11-29
- **Tokonagi (`▓`) Trigger-Locked BGA Sync (`CaveE` at `0x0780B40`) & `side: 4` Designant ArcTap Visibility Fix**:
  - **Audio-Trigger-Locked BGA Playback (`bga_sync` at `0x0D54CAC` -> `CaveE` `0x0780B40..0x0780C80`)**: Moved `bga_sync` out of full `CaveD` into `CaveE`, gated playback strictly on `LogicChart+0x2d != 0` (`isChartRunning`) and `LogicChart+0x2e != 0` (`isAudioTriggered`) plus `s9 >= 0.0f` so BGA stays paused and rewound to `0.0s` while `GameScene` loads and during pre-audio count-in, seeks immediately on start if `s8 >= 0.15s`, and compares actual `VideoPlayer::getPosition()` against target `s8` with `0.25s` drift threshold and `1.0s` seek cooldown.
  - **`side: 4` Designant ArcTap Visibility Fix (`0x0F98468` & `designant_update_guard` at `0x19A8A68` -> `CaveD`)**:
    - Replaced `movi d8, #0` at `DesignantLayer::onEnter` (`0x0F98468`) with `NOP` so `ArcTapMesh` (`[0x1bda8a0]`) and `ArcNode` (`[0x1bdac40]`) designant alpha globals initialize to `1.0f` for all song sides (`0..4`) instead of `0.0f` on `"side": 4`.
    - Hooked `DesignantLayer::update` (`0x19A8A68`) with `designant_update_guard` in `CaveD` to skip `designant` song's hardcoded timestamp fade (`78000..190000ms`) whenever `side >= 4` or `g_tokonagiActive != 0`, restoring `arctap designant` rendering on `tokonagi/2.aff` (FTR).

### `v1.10.7` — 2026-11-29
- **Remove `sakutorei` (*Sakuyahime*), Update `rei` & `mirrorparticledispersion` Metadata/Charts**:
  - **Removed Song (`sakutorei` / *Sakuyahime*)**: Deleted song directory `database/songs/sakutorei/`, removed songlist entry, removed `unlocks` rules (`ratingClass` 0–2), and cleaned `chapter1_tokonagi.json` Step 67 (`restrict_ids`).
  - **Chart & Metadata Updates (`rei` & `mirrorparticledispersion`)**: Included visual chart fixes (`rei/3.aff`, `mirrorparticledispersion/3.aff`), preserved `rei` updated title (`靈`) and anomaly `track` (`"tempestissimo"`), and bumped `date` / `difficulties[3].date` (`1795911100`) for automatic client cache refresh.

### `v1.10.6` — 2026-11-29
- **Tokonagi (`▓`) 1920x1440 (`4:3`) Zero-B-Frame BGA, Freeze-Proof Playback/Resume Sync & FTR `date` Cache Refresh**:
  - **Standard `4:3` `1920x1440` BGA (`video_1080.mp4` / `video_720.mp4`)**: Re-encoded `video_1080.mp4` at `1920x1440` (`4:3`) and `video_720.mp4` at `960x720` (`4:3`) using center crop (`flags=lanczos`), `+67ms` `tpad` alignment, `-bf 0` (zero B-frames so `pts == dts == 0.000000`), `30fps`, `0.5s` (`-g 15`) IDR keyframes, and `+faststart`.
  - **4:3 Aspect-Fill Scaling (`bga_fullscreen` at `0x1121ed8` -> Cave A)**: Updated target aspect ratio constant to `4/3` (`0x3FAAAAAB`) so native `4:3` tablets/Waydroid fill cleanly without letterboxing and widescreen screens vertical-cover smoothly.
  - **Freeze-Proof BGA Sync (`bga_sync` at `0x0d54cac` -> Cave D)**: Fixed `v1.10.5` early start at `-3.0s` (`fcmp s9, #0.0; b.lt 0x0d54d28`) and frozen playback loop (replaced bare `b 0x0d54d24` which left `g_videoPaused == 1` on Android with `blr x8` `seekTo(s8)` followed immediately by `b 0x0d54cc4` `VideoPlayer::resume/startVideo`).
  - **Forced Client Cache Refresh (`tokonagi` in [songlist](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/songs/songlist))**: Bumped top-level `date` and `difficulties[2..3].date` (`1795909950`) so existing clients automatically re-download `2.aff` (with 433 `designant` red traces/arctaps) and the `1920x1440` BGA.

### `v1.10.5` — 2026-11-29
- **Tokonagi (`▓`) Fullscreen 4:3 BGA, Exact Video/Audio Sync, Beat-Locked Shader Timeline & DJC Red Notes Restoration**:
  - **Aspect-Fill 4:3 iPad BGA (`bga_fullscreen` at `0x1121ed8` -> Cave A)**: Stretches BGA container bounds using `16:9` cover scaling so `1920x1440` (`4:3`) and ultrawide screens fill cleanly with zero black letterbox bars.
  - **Symmetric BGA Sync Hook (`bga_sync` at `0x0d54cac` -> Cave D, `.bss` `0x1bfe608`)**: Removes the native `+2.0f` overshoot jump, monitors `|video_time - target_time| >= 0.25s` symmetrically with a `0.75s` seek cooldown, and seeks directly to the exact target timestamp `s8`.
  - **Synced Re-encoded BGA (`video_1080.mp4` / `video_720.mp4`)**: +67ms alignment (`tpad=start_duration=0.067`), `start_time=0.000000`, `30fps`, `0.5s` (`-g 15`) IDR keyframes, `CRF 22/23`, `+faststart`.
  - **Beat-Locked Shader Timeline (`171 BPM`)**: Re-aligned all `deinos_glitch` & `deinos_chromatic` segments to exact beat/chart drops and lowered climax CA to `1.35` (`s8`) for sky note legibility.
  - **DJC (`tokonagi/2.aff`, FTR 11.2) Designant Red Traces**: Preserved `designant` token on `[arctap(...)]` trace arcs in [fix_charts.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/fix_charts.py) and restored all 433 red traces/arctaps from original DJC chart source.

### `v1.10.4` — 2026-11-29
- **Tokonagi (`▓`) Anomaly, Chapter 1 World Map (`chapter1_tokonagi`), Pack/Copyright/BG Fixes, `search_artist` Origin Tags, 34-Song Audio Mastering & 2 Jacket Enhancements**:
  - **Native Client `patch_tokonagi_anomaly` ([patch_arcaea.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/patch_arcaea.py))**:
    - Added 4 ARM64 code caves (`0xde8c40`, `0x4f2e00`, `0x780f28`, `0x4e5e80`) + `.bss` flags (`0x1bfe600`, `0x1bfe604`, expanded `PT_LOAD[3]` `p_memsz` to `0x1bfe610`) enabling:
      - Auto-triggering the opening cutscene (`video.mp4` + `video_audio.ogg`) and `SpecialSceneVideoChallenge` difficulty selector immediately after claiming `tokonagi` (`world_song`) in World Mode.
      - Re-triggering the anomaly from `SongSelect` (`22.0s` selector delay) and loading in-game Video BGA (`video_1080.mp4` / `video_720.mp4` at exact `0.0s` sync) with **any partner whose skill is locked/sealed** (`is_skill_sealed != 0`).
      - Native whole-screen post-processing shader timeline (`deinos_glitch` + `deinos_chromatic`, 19 keyframes `23859..144800 ms`).
  - **World Mode Map & Tokonagi Assets**:
    - Added `ArcaeaServerFork/database/map/chapter1_tokonagi.json` (`70` steps, `1,680` total capture, Step 69 all 9 AF charts at FTR `2`, Step 70 `world_song: tokonagi`), marked `tokonagi` `world_unlock: true`, synced `video.mp4`, `video_audio.ogg`, `video_720.mp4`, and `video_1080.mp4` via `additional_files` & `SongFileCache`.
  - **Waydroid Login Fix (`execute_import_v1_10_3.py` & live/local DB)**:
    - Removed orphaned `purchase_item` rows referencing nonexistent `anima` purchase (`501|-2: 'Purchase anima does not exist.'`).
  - **Pack, Copyright & Background Fixes ([execute_v1_10_4_fixes.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/execute_v1_10_4_fixes.py))**:
    - Moved `996`, `ark`, and `distortedheavens` from `phigros` → `single` (cleared `© Pigeon Games`).
    - Moved `rebellion` (*CHUNITHM* original) from `paraboot` → `single` (`© SEGA`).
    - Moved `lonelydeparture`, `walpurugisnachT`, `zenithalize`, and `nyarlathotepsdreamland` from `single` → `lanota` (`© Noxy Games Inc.`).
    - Fixed `synthesis_ext` `source_copyright` from `© lowiro` → `© tn-shi`.
    - Moved `thecoloroftaintedsorrow` → `d4dj` (`©bushiroad ©DONUTS Co. Ltd.`), `emma` → `taiko` (`© Bandai Namco Entertainment Inc.`), and `unravelling` → `deemo` (`© Rayark Inc.`).
    - Updated `cirnomede` (*Beloved Tomboyish Girl (Mede's Frenchcore Remix)*) background to `touhou_conflict` / `touhou_light`.
  - **Origin Game Enrichment (`search_artist`)**:
    - Enriched `search_artist` (`en`, `ja`, `ko`) across `270` songs in `songlist` with verified origin game/series keywords (*Arcaea*, *CHUNITHM*, *maimai*, *O.N.G.E.K.I.*, *WACCA*, *SOUND VOLTEX*, *beatmania IIDX*, *jubeat*, *Phigros*, *Rotaeno*, *Taiko no Tatsujin*, *KALPA*, *Paradigm: Reboot*, *D4DJ*, *DEEMO*, *DEEMO II*, *Cytus*, *CYTUS II*, *Lanota*, *Project SEKAI*, *Geometry Dash*, *TAKUMI³*, *Orzmic*, *vivid/stasis*, *Milthm*, *Rizline*, *Liminality*, *Touhou Project*, *Blue Archive*, *Arknights*, *Honkai: Star Rail*, *Love Live*, *BanG Dream!*, *Hololive*, *BMS/BOF*, etc.).
  - **34-Song Zero-Latency Audio Mastering & 2 Jacket Enhancements**:
    - Boosted RMS loudness cleanly with zero-latency limiting across all 34 requested songs (lifting `ki` / *Inori* to `-8.8 dB` and `odin` to `-8.6 dB` boss level, quiet tracks like `hibiki` `-17.3 -> -9.9 dB`, `ljusastjarnan` `-17.6 -> -10.1 dB`, `nevergonnagiveyouup` `-16.3 -> -10.0 dB`, `ethersecond` `-15.3 -> -9.3 dB`) and regenerated smooth `curve=hsin` `preview.ogg` files.
    - Regenerated canonical 4-size RGB JPEG jackets (`768/512/384/256`) for `selenadia` (Swin2SR x2 `512->1024` from RGBA cover) and `superreactorx` (`860px` Lanczos).
  - Passed `celest-audit --fix` (**8/8 `[PASSED]`**) and rebuilt & signed `arcelest_1.10.4_release.apk` (`2004.39 MB`, `500` server songs / `1,684` charts / `720` rated).

### `v1.10.3` — 2026-11-28
- **8 Collaboration Packs, First-Debut Song Reorganization, 6 Jacket Enhancements, `lostrequiem` Merge & Batch 9 `500`-Song Completion**:
  - **Added 8 Collaboration Packs (`33` Packs total including `base`)**:
    - Registered `beatmania` (*beatmania IIDX*, `4` songs), `d4dj` (*D4DJ*, `5` songs), `gd` (*Geometry Dash*, `2` songs), `proseka` (*Project SEKAI*, `12` songs), `takumi3` (*TAKUMI³*, `2` songs), and `deemo` (*DEEMO*, `4` songs) using new `select_*.png` (`252x503`) & `1080_select_*.png` (`378x754`) banners, plus `lanota` (*Lanota*, `6` songs) and `cytusii` (*CYTUS II*, `5` songs) extracted from vanilla `arcaea_7.1.0c.apk`; registered all 8 packs in `packlist`, `core/download.py` (`DYNAMIC_PRICE_PACKS`), and `tools/patch_arcaea.py`.
  - **True First-Debut Pack Moves & `source_copyright` Corrections (`54` songs moved)**:
    - Verified original debut games across `single`, `kurumi`, `yue`, and `virtualsingers`: moved *KALPA* (`anotherme`, `arscantate`), *Paradigm: Reboot* (`n00`, `kakuriyo` — kept *CHUNITHM* `shironiwa` in `kurumi` as `© SEGA`), *Rotaeno* (`suito`, `straysoularound`, `converge`, `galacticwarzone`, `starcape`), *Phigros* (`exoplanetarymirage`, `petrichor`, `distortedheavens` — kept BOFU `lyrith`/`athaza` in `single`), *beatmania IIDX* (`solareclipse`, `outbreak`, `misogi`, `angelsladder`), *SOUND VOLTEX* (`i`), *Taiko no Tatsujin* (`kaitan` w/ `© Bandai Namco Entertainment Inc.`), *D4DJ* (`lyricalstrike`, `rinka`, `traumerei`, `hajimaribeat`, `maihime`), *Geometry Dash* (`electrodynamix`, `deadlocked`), *TAKUMI³* (`rendajoceky`, `omg`), *DEEMO* (`marigold`, `fable`, `reunion`, `anima`), *Lanota* (`vengeanceofthev`, `astaroth`, `solarorbit`, `calami7ous`, `thanatos`), *Cytus II* (`hydra`, `sigmachuni`, `instinct`, `rebirth`, `lamentation`), *Project SEKAI* (`ogyarinizer`, `daijobudesuka`, `inandesu`, `neo`, `darlingdance`, `jouou`, `whatsuppop`, `ourlife`, `amara`, `tondemowonderz`, `morejumpmore`, `seimeiseisyndrome`), and *Virtual Singers* (`sixtrillionyears`, retaining `shoushitsu`); corrected `source_copyright` on `op1`/`opfer` (`© SEGA`), `apocalypseray` (`© Konami Amusement`), and `amethyst` (`© Dream Engine Games`).
  - **6 Jacket Enhancements**: Regenerated canonical 4-size RGB JPEG jackets (`1080_base.jpg`, `base.jpg`, `1080_base_256.jpg`, `base_256.jpg`) from updated user covers for `qliphothgear` (`900px`), `stellardream` (Swin2SR x2 `512->1024`), `theendlessfortraveler` (`RGBA 1024x575` center-crop + Swin2SR x2 `575->1150`), `ultimateforce` (`1080px`, also synced `2*.jpg`), `xevel` (`1080px`), and `futureeve` (converted `base.png 740px` and removed stray PNG).
  - **`lostrequiem` Unified Entry**: Merged duplicate `lostrequiembyd` into `lostrequiem` (`ratingClass: 3`, `12+ / 12.9`, `bpm: "100-240"`, `bpm_base: 200`, `audioOverride: true` via `3.ogg` & `3_preview.ogg`, `"77 Chemist"`), migrating `user_item` ownership cleanly and deleting `lostrequiembyd`.
  - **Constant & Difficulty Adjustments**: Updated `oiiaoiia` (`9.0` → `8.5` / Lv. `8`, `85` Memories), `1nception` (`10.8` → `10.9` / Lv. `10+`, `109` Memories), `abyssalduality` BYD (`11.7` rating display `11+` → `11`), and `millionpp` BYD (`12.8` → `12.9`, `1290` Memories) with `recalculate_ratings.py` recalculation.
  - **Final 3 Batch 9 Songs (`500` Songs Total / `1,684` Charts / `720` Rated)**:
    - Imported `adastraperaspera` (*Ad astra per aspera*, `single`, `10+ / 10.8`, `touhou_conflict`), `energizingflame` (*Energizing Flame*, `single`, `10 / 10.5`, `maimai_conflict`, `© SEGA`), and `horizonblue` (*Horizon Blue*, `lanota`, `10 / 10.6`, `lanota-conflict`, `© Noxy Games Inc.`, Swin2SR x4 `409->1636` jacket) with normalized Vorbis audio & smooth-loop `hsin` previews.
  - Passed `celest-audit --fix` (**8/8 `[PASSED]`**), rebuilt & signed `arcelest_1.10.3_release.apk` (`2003.51 MB`, `501` APK songs incl. offline `infinityheaven`), synced live VPS assets & DB safely in-place (`arcaea_database.db.bak_v1103_pre`), and updated release docs.

### `v1.10.2` — 2026-11-28
- **Boss Audio Mastering (`cyberneticvampire`, `observatory`), `braveroad` FTR Reuse & Smooth-Loop Preview Overhaul**:
  - **Boss Audio Enhancement**: Mastered `cyberneticvampire/base.ogg` (`-12.7 LUFS` → boss-grade LUFS) and `observatory/base.ogg` (`-7.5 LUFS` → boss-grade LUFS) with zero-latency (`0.00 ms` lag) low-end punch, presence EQ, dynamic compression, and soft-clip saturation; updated `cyberneticvampire` preview to the climax drop (`95863 ms`) and `observatory` preview to an exact 16-bar phrase (`117846–137538 ms`).
  - **`braveroad` ETR Reuse**: Removed `jacketOverride` (`4*.jpg`) and reused FTR's `preview.ogg` as `4_preview.ogg` on `braveroad` ETR (`4`).
  - **Global Smooth-Loop Preview Fix**: Eliminated abrupt `< 18s` / exact `15s` preview cuts and missing fade-in/fade-out loops across server previews & `audioOverride` `{rc}_preview.ogg` files by snapping endpoints to BPM musical bar boundaries (`19.0–24.8s`) with `0.45s` fade-in + `2.5s` fade-out (`curve=hsin`); updated `patch_arcaea.py` & `execute_import_batch8.py` defaults cleanly.

### `v1.10.1` — 2026-11-28
- **Batch 9 Additions, `Paradigm: Reboot` Pack (`paraboot`), Official `ΟΔΥΣΣΕΙΑ` Merge & `source_copyright` Sync (`498` Songs / `25` Packs)**:
  - **Added Pack `paraboot` (*Paradigm: Reboot*, `6` songs / `600` Memories)**: Built custom pack banners (`select_paraboot.png` & `1080_select_paraboot.png`) bundled into `patch_arcaea.py` + added `paraboot` to `DYNAMIC_PRICE_PACKS`, imported merged **`observatory`** (かめりあ — `0: 6.5` [Pooh5821], `2: 11.8` [Knight, custom BG `observatory.jpg`, `track: dark_vs`], `4: 10.7` [Pluncks, `track: dark_nijuusei`]) using Knight's audio/jacket/artwork, and migrated the `5` Wiki-verified *Paradigm: Reboot* originals from `single`: `cyberneticvampire`, `trainnozero1`, `abyssgazer`, `rebellion`, and `noxsilva`.
  - **Expanded `rizline` (`1` → `2` songs / `200` Memories)**: Imported **`neversaygoodbye`** (*Never Say Goodbye* by 黒魔, `2: 10.7+` FTR, `bg: nijuusei2_light`, `bg_inverse: nijuusei2_conflict`, `© Pigeon Games`).
  - **Expanded `phigros` (`19` → `20` songs) & `rotaeno` (`15` → `16` songs)**: Moved verified Wiki originals `pixelrebelz` → `phigros` and `aclock` → `rotaeno`, cleaning stale single purchases from SQLite.
  - **Official `odysseia` `[0, 1, 2]` Merge & Audit Exemption**: Merged official charts (`PST 4.0`, `PRS 7.8+`, `FTR 9.5`) verbatim from `lowiro.odysseia.arcpkg` alongside preserved fanmade `3.aff` (`BYD 10.6`), updated `unlocks` (`40/78/95`), and exempted `odysseia: {0, 1, 2}` in `OFFICIAL_CHART_DIFFS` (`tests/context.py`) and `OFFICIAL_RAW_SONGS` (`tools/fix_charts.py`).
  - **`source_copyright` Enrichment**: Added/corrected copyright notices across `paraboot` (`© TunerGames`, fixing `rebellion` from `© SEGA`), `phigros`/`rizline` (`© Pigeon Games`), `milthm` (`© Morizero`), `vstasis` (`© Hajime`), `orzmic` (`© Big_True / Orzmic`), `rotaeno` (`© Dream Engine Games`), `sdvx` (`© Konami Amusement`), `taiko` (`© Bandai Namco Entertainment Inc.`), `kalpa` (`© QueseraGames`), official `lowiro` entries (`© lowiro`), and verified `single` game tracks (including *TAKUMI³* originals `omg` & `rendajoceky` as `© THIQXIS`).
  - Passed `celest-audit --fix` (`8/8 [PASSED]`), synced `SongFileCache` & SQLite (`chart`, `purchase`, `purchase_item`, `item`), rebuilt `arcelest_1.10.1_release.apk`, migrated live VPS, and removed `arcelest_1.10.0_release.apk*`.

### `v1.10.0` — 2026-11-28
- **Batch 9 Import (`1chart9`), New Packs (`milthm`, `rizline`), & Pack Banner Enhancements (`496` Songs / `24` Packs)**:
  - Added collaboration packs **`milthm`** (*Milthm*, `3` songs: `rei` `11.9` BYD, `sakutorei` *Sakuyahime* `12.8` BYD, `hypermemories` `11.3` ETR) and **`rizline`** (*Rizline*, `braveroad` moved from `kurumi` + new ETR `11.2` via `audioOverride` + `jacketOverride`).
  - Overwrote enhanced pack banners for `sdvx`, `orzmic`, and `vstasis`, and bundled new `milthm` and `rizline` banners (`select_*.png` & `1080_select_*.png`) in `patch_arcaea.py`.
  - Expanded **`vstasis`** (`1` → `6` songs): imported `supernova` (`12.3` BYD), `unravelingstasis` (`11.6` FTR, exclusive BG `vividstasis_yuri`), merged `thrinospygmalion` (`10.6` FTR + `11.6` BYD, custom BG `vivid_thrinos`, `track: "arcana"`), `heptagramme` (`10.6` FTR, custom BG `heptagramme`, `track: "rei"`), and `evenattheend` (`9.9` FTR, BG `vivid_light`, `+8.2 dB` audio normalization).
  - Expanded **`phigros`** (`18` → `19`): blended `spasmodic` (`10.8` FTR + migrated `spasmodichaocoremix` `10.5` to BYD `3.aff` with `audioOverride`/`jacketOverride`/`title_localized`) and imported `bangingstrike` (`11.6` FTR, `single2_conflict`/`single2_light`).
  - Expanded **`rotaeno`** (`14` → `15`: `triadofdryad` `10.3`) and **`virtualsingers`** (`19` → `21`: `tetorisu` `10.3`, `gimme` `10.1` with corrected artist `八王子P × Giga feat. 初音ミク & 鏡音リン`).
  - Expanded **`single`** & updated multi-diff entries: imported `metamorphose` (`10.7` ETR from clean `(1)` archive), `chariot` (`10.0` BYD, custom BG `chariot` from `chariot.webp`, `track: "tempestissimo"`), `odysseia` (`10.6` BYD), `unmeiron` (`11.7` BYD, `side: 4`, `konzetsu-a`/`konzetsu-b`, `track: "dark_vs"`), `lingeringsouls` (`12.5` BYD using `3.aff` `100.00` BPM, `eclipse_conflict`/`eclipse_light`), `nameofoath` (`10.4` FTR), `abyssalduality` (`11.7` Inscribed BYD `ratingClassAlias: 1` `legacy11: true`, `side: 3`, `track: "pentiment"`), `hydra` (`10.6` FTR, `cytus_conflict`/`cytus_light`); blended `altersist` (`176s` Cut Ver. `10.4` FTR + `462s` Album Ver. `10.7` BYD via `audioOverride`); updated `ultimateforce` (existing `Adr` `11.8` moved to ETR `4.aff`, `Rended-Ash` `11.6` installed at FTR `2.aff`).
  - Fixed all `.aff` ArcCreate extensions (`thrinospygmalion` `174M` BPM clamp, `angley` × 10 `0.1°`, `0ms+AT` extensions across `thrinos`/`heptagramme`/`hypermemories`, stripped `.lua`/`.sc.json`/non-native SC, Swin2SR x2/x4 jackets & BGs, normalized loudnesses, and generated 15–25s `preview.ogg` for all songs), passed `celest-audit --fix`, synced SQLite (`chart`, `purchase`, `purchase_item`, `item`), rebuilt `arcelest_1.10.0_release.apk`, and deployed to VPS.

### `v1.9.6` — 2026-11-28
- **New Collaboration Packs (`sdvx`, `orzmic`, `vstasis`) & `hate` → `phigros` Reorganization (`475` Songs / `22` Packs)**:
  - Registered `sdvx` (*SOUND VOLTEX*, `25` songs), `orzmic` (*Orzmic*, `4` songs), and `vstasis` (*vivid/stasis*, `1` initial original `surtrswish` pending `1chart9` expansion in `v1.10`) in `database/songs/packlist` (`"section": "collab"`), `core/download.py` (`DYNAMIC_PRICE_PACKS`), and `tools/update_purchase_prices.py` (`cnt × 100` Memories).
  - Moved `21` wiki-verified SOUND VOLTEX originals from `single` (`triplesix`, `illnesslilin`, `mayhem`, `memoria`, `mixxion`, `blinfmin`, `vvelcome`, `xeroa`, `akasha`, `failnaught`, `finarcdear`, `gloryoffighters`, `guinevere`, `heavensrain`, `xhronoxapsule`, `apocalypseray`, `avalanx`, `bayonex`, `calamitytempest`, `oniichanhitech`, `outerheaven`) plus `4` SOUND VOLTEX originals from `kurumi` (`lachrymare`, `flugel`, `reetenshi`, `suddendeath`) → `sdvx` (`2,500` Memories); `kurumi` updated to `33` songs (`3,300` Memories).
  - Moved `4` wiki-verified Orzmic originals from `single` (`eligos`, `splatterdoll`, `queenofwhite`, `vorpalize`) → `orzmic` (`400` Memories), preserving `emanantglass` (`avys` + `zenith` unlock chain) and `kurumi/collapse` (Laur feat. 藍月なくる, not CS4W).
  - Moved `surtrswish` → `vstasis` (`100` Memories) and `hate` (Phigros Ch. 9 original) → `phigros` (`18` songs / `1,800` Memories).
  - Downscaled `select_orzmic.png` (`504×1006` → `252×503` + `378×754`), generated `1080_select_sdvx.png` and `1080_select_vstasis.png` (`378×754` via Swin2SR x2 + Lanczos alpha), bundled all 6 banner PNGs in `patch_arcaea.py`, synced SQLite (`item`, `purchase`, `purchase_item`) on both local and live VPS databases, cleaned caches/previous `v1.9.5` APK, and rebuilt `arcelest_1.9.6_release.apk`.

### `v1.9.5` (Hotfix Server) — 2026-11-28
- **Somniomancer Full Chart Restoration (Server OTA / `remote_dl` Hotfix — No APK Rebuild Required)**:
  - Restored `somioncernullset` (`2.aff` and `3.aff`, all `50` timinggroups / `10,078` lines) directly from its original [SomniomancerNullSet/3.aff](file:///home/luhung/Documents/Chart/somioncernullset/SomniomancerNullSet/3.aff) source via `fix_charts.py --songs somioncernullset`, preserving all ending visual animations & beatline timings, and bumped `"date"` + synced `SongFileCache` on VPS so `remote_dl` clients re-download the updated `.aff` directly from server.

### `v1.9.5` — 2026-11-28
- **Updated Level 12 `ratingPlus` Rule (`12.7` → `12+`)**:
  - Updated repository `ratingPlus` rule across `AGENTS.md`, `ArcaeaServerFork/AGENTS.md`, `CHART_FIX_DOCUMENTATION.md`, and `execute_import_batch6.py`: Lv. 11 keeps `.8+` for `+`, while Lv. 12+ (`rating >= 12`) uses `.7+` (`12.7` → `12+`, `12.6` → `12`).
- **Chart Constant, Track, Background, BPM & Performance Adjustments**:
  - `calamitytempest`: Lowered FTR (`2.aff`) constant from `12.6` to **`12.4`** (`12`, `unlocks` credit `124`, purchase `1240`).
  - `vvelcome`: Lowered BYD (`3.aff`) constant from `12.8` to **`12.7`** (`12+`, `ratingPlus: true`, purchase `1270`).
  - `midvinter`: Lowered BYD (`3.aff`) constant from `12.4` to **`12.3`** (`12`, purchase `1230`).
  - `exitium`: Raised FTR (`2.aff`) constant from `11.0` to **`11.1`** (`11`, `unlocks` credit `111`), and switched `bg` from `single_conflict`/`single_light` to **`wacca_boss`**.
  - `entrancetothechaos`: Lowered ETR (`4.aff`) constant from `11.5` to **`11.4`** (`11`, `unlocks` credit `114`, purchase `114`).
  - `bayonex`: Lowered BYD (`3.aff`) constant from `12.5` (`12`) to **`11.6`** (**`11`**, `ratingPlus: false`, purchase `116`), and set `track` → **`"tempestissimo"`**.
  - `melodiniq`: Lowered BYD (`3.aff`) constant from `11.9` to **`11.8`** (`11+`, purchase `118`).
  - `apocalypseray`: Lowered BYD (`3.aff`) constant from `11.8` (`11+`) to **`11.7`** (**`11`**, `ratingPlus: false`, purchase `117`), and set `track` → **`"pentiment"`**.
  - `hate`: Raised BYD (`3.aff`) constant from `11.9` (`11+`) to **`12.0`** (**`12`**, `ratingPlus: false`, purchase `1200`), and set `track` → **`"tempestissimo"`**.
  - `rtx20000`: Updated `"bpm_base"` from `156.25` to **`312.5`**, and upscaled all `21` `timing(..., 156.25, ...)` entries in FTR (`2.aff`) to **`312.50`**.
  - `somioncernullset`: Reduced ending render overhead in `3.aff` (and synced `2.aff`, `10,076` → `5,741` lines) by removing permanently hidden decorative groups (`TG#45` `867` traces, `TG#49` `36` traces) and simplifying `TG#46` from `3,534` stacked Bezier `b` traces across 16 cycles down to a single linear `s` frame (`226` traces).

### `v1.9.4` — 2026-11-28
- **ARM64 Patch 45 — Global Unlock for `ArcTap` Angles (`anglex`/`angley`) & `0ms color=3` Trace Blocks**:
  - Unlocked `[LogicChart + 0x110]` guards in `libcocos2dcpp.so` at `0x0862E90` (`ArcTap` `anglex`/`angley`), `0x0863008` (`0ms` `color == 3` horizontal trace bar conversion), and `0x0863098` (`0ms` `color == 3` trace `anglex`/`angley` rotation) by patching their `cbz` instructions to `NOP` (`1f2003d5`) without enabling global random arc color shuffling (`0x861A18`), restoring missing AF gimmicks on `hivemindrmx`, `mismal`, and fanmade angled charts.
- **Native `0.1°` `anglex`/`angley` Scale Fix (`× 10`) & Non-Destructive Official Chart Restoration**:
  - Fixed [fix_charts.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/fix_charts.py) (`normalize_timinggroup_header`) after verifying `LogicChart::loadChart` (`0x862e94..0x862ebc`, `0x86309c..0x8630c4`) divides `anglex`/`angley` integers by `10.0`: ArcCreate float degrees (`anglex=180.00`, `angley=-2.50`, `angley=-0.10`, `angley=-357.50`) now scale `× 10` to native `0.1°` integers (`anglex1800`, `angley-25`, `angley-1`, `angley-3575`).
  - Fixed `finalize_group_events` so duplicate-timestamp `timing()` beatline resets (`hivemindrmx`, `overdead`) are never deleted and missing `timing(0,...)` entries are never injected into non-root `timinggroup`s (`mismal` `TG#53`–`#54`).
  - Added `preserve_official_arccreate_aff()` (`fix_charts.py --official`) to re-import all `9` official April Fools charts (`hivemindrmx`, `ifirmx`, `ignotusafterburn`, `lfdyrmx`, `mismal`, `overdead`, `redandblueandgreen`, `singularityvvvip`, `unknownrmx`) and `deinosphainein` (`0.aff`–`3.aff`) verbatim with only native `timinggroup(...)` header adaptation, restoring `45` custom `.wav` triggers in `ifirmx/2.aff` and `unknownfx_wav` in `unknownrmx/2.aff`.
  - Restored full `× 10`-scaled `anglex`/`angley` timinggroups from source charts for `finalphasedelayedit`, `heir`, `walpurugisnachT`, `pasyattocheese`, and `thecoloroftaintedsorrow`.
- **Official Original Chart `celest-audit` Exemption (`OFFICIAL_CHART_DIFFS`)**:
  - Updated [tests/context.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tests/context.py), [test_03_aff_syntax.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tests/test_03_aff_syntax.py), [test_04_prohibited_elements.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tests/test_04_prohibited_elements.py), [test_05_arc_hold_normalization.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tests/test_05_arc_hold_normalization.py), `AGENTS.md`, `CLAUDE.md`, and `CHART_FIX_DOCUMENTATION.md` to exempt official original charts (`is_official_chart()`) from mutative `.aff` normalization/audits.

### `v1.9.3` — 2026-11-27
- **Native Custom Sky Note Width (`arctap(t, width)`) Support (ARM64 Patch 44)**:
  - Restored upsized/downsized Sky Note gimmicks by patching `libcocos2dcpp.so` (`0x780CD0..0x780EB4` cave + `parseArc` `0x10F5C50`/`0x10F612C`/`0x10F62F8`/`0x10F6398`/`0x10F6678`, `~ArcEvent` `0x0DB7B9C`/`0x15D61E4`, and `LogicChart::loadChart` `0x0862E70`) to parse optional float width arguments in `arctap(t, width)` and scale `LogicArcTapNote + 0xB0` dynamically during gameplay.
- **Full Chart Gimmick Restoration (11-Arg Arc Smoothness, `arctap(t, width)`, and Native `0.00` BPM Stops)**:
  - Fixed [fix_charts.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/fix_charts.py) (alongside [test_03_aff_syntax.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tests/test_03_aff_syntax.py), [test_04_prohibited_elements.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tests/test_04_prohibited_elements.py), and [test_05_arc_hold_normalization.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tests/test_05_arc_hold_normalization.py)) to preserve `arctap(t, width)`, preserve native 11th `arc(..., smoothness)` float arguments without corrupting `is_trace`, and retain native `bpm == 0.00` stop gimmicks for `t > 0` (clamping zero BPM strictly at `t <= 0`).
  - Re-sanitized from raw sources all `9` April Fools (`1official/AF`) charts, all `7` affected Batch 6/8 `arctap(t, width)` charts (`chuten`, `hiasobi`, `somioncernullset`, `heir`, `finalphasedelayedit`, `nightparadeofonehundreddemons`, `prey`), and all `9` extra `11-arg` arc smoothness charts (`tokonagi`, `deinosphainein`, `hakujitsumukirisame`, `moodswing`, `chronosvisionia`, `fightagainstthepast`, `reverseclock`, `soraviii`, `usousodoki`), plus restored `0.01 -> 0.00` BPM stops from original sources/git across `176+` songs (`topia/3.aff` included) and bumped `"date"` in `songlist` for automatic `remote_dl` refresh.

### `v1.9.2` — 2026-11-27
- **April Fools Official Special Import (`1official/AF` → `set: "base"`, Unrated / No CC)**:
  - Imported all `9` official April Fools charts into `set: "base"` (`purchase: ""`, `rating: 0`, `constant: 0` unranked `-10` in SQLite `chart` table so `Future ?` renders cleanly without affecting Best 50 / Recent 30 PTT; `475` total songs / `1,593` charts) via [execute_import_af.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/execute_import_af.py): `hivemindrmx` (*HIVEMIND INTERLINKED*), `ifirmx` (*0xe0e1ccull*, with 6 custom `.wav` hitsounds), `ignotusafterburn` (*Ignotus Afterburn*), `lfdyrmx` (*Live Faster Die Younger*), `mismal` (*Mistempered Malignance*), `overdead` (*overdead.*), `redandblueandgreen` (*Red and Blue and Green*), `singularityvvvip` (*Singularity VVVIP*), and `unknownrmx` (*UNUSED LEVELS*, with `unknownfx.wav`).
  - Normalized all `2.aff` charts via [fix_charts.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/fix_charts.py) (converting ArcCreate float `anglex=`/`angley=` attributes, stripping non-native `noconnection`, preserving `color=0..3`, zero-BPM stops `0.01`, camera & custom `.wav` triggers), paired vanilla `_conflict`/`_light` BGs, generated 4 JPEG RGB jacket variants + dummy `[0, 1]` `.aff` charts, sliced 20s `preview.ogg` clips, applied boss loudness normalization (`-9.5 dBFS` with peak limiter), and injected all missing April Fools Unicode symbols into APK L2 fonts.
- **Difficulty, Constant & Track Override Adjustments**:
  - `tokonagi`: Migrated Eternal (`4.aff`, `11.2` by `DJC`) to Future (`2.aff`), removed slot `4`, moved unlock rule `(tokonagi, 4)` → `(tokonagi, 2)` (`credit: 112`).
  - `midvinter`: Lowered Beyond (`3.aff`) constant from `12.8` (`12+`) down to `12.4` (`12`, `ratingPlus: false`) and updated single purchase price (`1240` Memories).
  - `calamitytempest`: Raised Future (`2.aff`) constant from `12.5` to `12.6` (`12`, `ratingPlus: false`), updated unlock credit (`126`) + single purchase price (`1260` Memories), and switched `track` → `"tempestissimo"`.
  - `lostrequiem` & `lostrequiembyd`: Set `track` → `"tempestissimo"`.
  - `sigmachuni` (*Σ*): Set `track` → `"pentiment"`.

### `v1.9.1` — 2026-11-27
- **Counter Clockwise Chart Parser Fix (ARM64 Patch 43)**:
  - Fixed fatal `expected RPAREN, got INT:-90 instead` crash on `Counter Clockwise` charts using negative angle timinggroup modifiers (`timinggroup(anglex-90)`, `angley-90`, `noinput_anglex-30_angley90`, `noinput_anglex56_angley-90`) in `finalphasedelayedit` and `heir`.
  - Installed **Patch 43** (`0x138D3D4 -> 0xA46D08`) in `libcocos2dcpp.so` (`Parser::nextToken` identifier continuation loop) to accept `'-'` inside AFF identifiers so negative timinggroup angles parse natively as single identifier tokens.
- **Per-Song Side & Track Overrides (`songlist` + `patch_arcaea.py` Cave)**:
  - `avenoir`: `side: 4`, `track: "arcana"` (`img/track_arcana.png`)
  - `heavenlywhispers`: `side: 3`, `track: "darklephon"` (`img/track_darklephon.png`)
  - `mirrorparticledispersion`: `side: 4` (native Konzetsu / `side: 4` track `img/track_darklephon.png`, matching `deinosphainein`; `track_konzetsu.png` does not exist in vanilla 7.1.0c assets)
  - `finalphasedelayedit`: `side: 4`, `track: "dark_vs"` (`img/track_dark_vs.png`)
  - `theplatinumtrophy`: `track: "tempestissimo"` (`img/track_tempestissimo.png`)
  - `hakujitsumukirisame`: `track: "rei"` (`img/track_rei.png`)
  - `tokonagi`: `side: 4`, `track: "tempestissimo"` (`img/track_tempestissimo.png`)
  - `sacredruin`: `track: "pentiment"` (`img/track_pentiment.png`)
- **Pack Section Reclassification (`packlist`)**:
  - Moved `liminality` to `"collab"`, and `dismalengram` + `splatteredvirtue` to `"sidestory"`.
- **FTR (`ratingClass: 2`) Clear Unlock Chains (`unlocks`)**:
  - Added clear prerequisite chains (`type: 2`) for 14 FTR charts across 6 Batch 8 packs (`splatteredvirtue`, `counterclockwise`, `rediscoveredpath`, `dismalengram`, `liminality`, `kiko1year`).

### `v1.9.0` — 2026-11-27
- **Batch 8 (`1batch8`) Import & Curated Pack Expansion (`466` Songs / `1,567` Charts)**:
  - Imported `59` unique Batch 8 songs across `single` (`+8`) and `8` new custom packs via [execute_import_batch8.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/execute_import_batch8.py): `maleficentkismet` (`10`), `taiko` (`10`), `kiko1year` (`6`), `splatteredvirtue` (`5`), `counterclockwise` (`5`), `rediscoveredpath` (`5`), `dismalengram` (`5`), and `liminality` (`5`), stripping all `Amorta` `Entry.aff` Story Logs and `*.sc.json` files.
  - Applied special Batch 8 merges, slot shifts & user-confirmed constant calibrations: merged `tokonagi.askira` + `▓/` into `tokonagi` (`side: 4` Lephon, custom `tokonagi` BG, `3.aff` BYD `12.8` by Askira∞ + `4.aff` ETR `11.2` by DJC), shifted `kousokusoryushi` (`1.aff`→`2.aff` FTR `11.5`, `2.aff`→`3.aff` BYD `12.5`), imported `nevergod` bonus `3.aff` as ETR `10.6`, preserved `turquoisetachometer` FTR `9.4` + ETR `10.5`, set `alterstrife` FTR `11.5`, `angledust` FTR `11.7`, `fallensymphony` BYD `12.4`, `theplatinumtrophy` FTR `11.6`, `soraviii` FTR `10.4`, `cristears` FTR `9.3`, `suhouteni` (`side: 0`, `vs_light`/`vs_conflict`), `bewithu` BYD (`jacketOverride` + `audioOverride`), and `prometheus` BYD (`jacketOverride`).
  - Normalized native `anglex`/`angley` attributes and `flick()` handling in [fix_charts.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/fix_charts.py) and [test_03_aff_syntax.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tests/test_03_aff_syntax.py) so `counterclockwise` camera/angle gimmicks parse cleanly without errors.
- **Pack Overhaul, Swin2SR Banners/Jackets, Custom 1080p BGs & Audio Enhancement**:
  - Re-activated `rotaeno` (`14` songs) & `virtualsingers` (`19` songs, `limitedSaleEndTime` removed) and launched `phigros` (`17` true originals/explicit moves incl. `rrhar`, `merikurilostinthesnowstorm`, `jinglebell`) and `kalpa` (`4` originals: `opheliaphantasm`, `dontneveraround`, `avataar`, `mistilteinn`), moving `54` existing songs out of `single`/`yue`/`kurumi` and extending dynamic `cnt * 100` Memories pack pricing in [download.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/core/download.py) and [purchase.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/core/purchase.py).
  - Cropped `select_phigros.png` (`256×503` → `252×503`), generated `1080_select_<pack>.png` (`378×754`) banners via `swin2SR_classical_x2`, upscaled `6` low-res jackets (`< 450px`) via halo-free `swin2SR_realworld_x4`, exported `1920×1440` RGB custom BGs (`tokonagi`, `amorta_*`, `machi_*_arccreate`, `dismalengram_*`, `counterclockwise`, etc.) + vanilla BG substitutions (`single2_*` for Rediscovered Path, `aegleseeker_grey`/`aegleseeker`, `wacca_*`), boosted `32` quiet/boss audio tracks with `alimiter`, and rebuilt `arcelest_1.9.0_release.apk` with all packs & banners bundled.

### `v1.8.5` — 2026-11-27
- **Official Arcaea Wiki Chart Constant Alignment (`halcyon`, `vector`, `trrricksters`, `dualdoom`, `aegleseeker`)**:
  - Synchronized decimal chart constants, `rating` / `ratingPlus` flags, `unlocks` fragment credits, and SQLite `chart` table (`×10`) with official Arcaea Wiki / vanilla `7.1.0c` values across all unmodified official difficulties while preserving custom fanmade difficulty additions:
    - `halcyon`: PST `5.0` → **`5.5`**, PRS `8.0` → **`8.2`**, FTR `10.0` → **`10.5`** (BYD `11.4` custom preserved).
    - `vector`: FTR `9.0` → **`9.4`** (PST `3.0`, PRS `7.0`, BYD `10.3` custom preserved).
    - `trrricksters`: PST `4.0` → **`4.5`**, PRS `7.0` → **`7.5`**, FTR `10.0` → **`10.1`** (ETR `10.7` `10+` custom preserved).
    - `dualdoom`: PST `3.0` → **`3.5`**, PRS `6.0` → **`6.5`**, FTR `10.3` (`10`) → **`8.9` (`8+`)** (`ratingPlus: true`; ETR `10.3` & BYD `11.4` custom preserved).
    - `aegleseeker`: PST `5.0` → **`5.5`** (PRS `9.1`, FTR `11.2`, BYD `11.4` custom preserved).
  - Synced updated `songlist`, `unlocks`, `chart` constants, `SongFileCache`, and recalculated player ratings/PTT on both local and live VPS databases.

### `v1.8.4` — 2026-11-27
- **No-Sharpen HD Jacket Overhaul, AI Super-Resolution (`swin2SR`) & Client Asset Restoration (`34` Songs)**:
  - Fixed `athaza` crop framing (`left=363`) so the full `"ATHAZA"` / `"LeaF"` title and character art fit cleanly without clipping the trailing `"A"`.
  - Converted and regenerated pure `RGB JPEG` variants (`LANCZOS` without `UnsharpMask`) for `malkuth`, `hainuwele`, `surtrswish`, and all `11` user-replaced masters (`sage`, `folern`, `luminescence`, `maholova`, `omg`, `weleavetheworldtogether`, `amenohoakarinomikoto`, `adam`, `scatteredrose`, `neo`, `monitoring`), applying `swin2SR-realworld-sr-x4` on `< 740px` sources and soft square padding on `omg`.
  - Re-rendered `13` target jackets (`ultimateforce` native `1080×1080`, `magicalpanicadventure` native `1000×1000`, and `swin2SR` 4× → `LANCZOS` downscale for `makear`, `anu`, `stardustray`, `squadphvntom`, `apocalypserebellion`, `crackpotevangelist`, `angelsladder`, `angelikvice`, `ravenemperor`, `hibiki`, `kagami`) for dense, halo-free pixels.
  - Restored original vanilla client `1080_base.jpg` / `1080_base_256.jpg` directly from `arcaea_7.1.0c.apk` (`assets/songs/dl_<id>/`) for `halcyon`, `vector`, `tsukinimurakumo`, `jump`, `dualdoom`, and `trrricksters` (PST/PRS/FTR).
- **VPS Production Sync, Nginx Reverse Proxy & `web_nuxt` Profile Editing**:
  - Deployed Nginx SSL + HTTP/2 + Keep-Alive + `X-Accel-Redirect` sidecar (`celest-arcaea-nginx`) on VPS port `8765`, synced full `v1.8.3`–`v1.8.4` song assets (`407` songs / `408` charts) & store catalog tables without touching player accounts/scores.
  - Added Admin `Edit Profile` modal & `/api/admin/server/players/update-profile` in `web_nuxt` to edit `user.name` and mock account (`@celest.local`) `rating_ptt`.

### `v1.8.3` — 2026-11-27
- **Difficulty, Rating & Localization Fixes (`dame`, `avantgarde`, `nocturneop9no2`, `snowmagic`, `halcyon`)**:
  - Normalized `dame` (`"ダメッッッッッ！！！！！ feat. 初音ミク"`) from broken NFD (`タ + \u3099`) to precomposed NFC across `songlist` (`title_localized` + `search_title`) and SQLite `chart.name` so `L2` bitmap fonts render `"メ"` cleanly instead of truncating on combining dakuten.
  - Migrated `avantgarde` chart (`2.aff`) to Beyond (`3.aff`) (`rating: 10`, `ratingPlus: true`, `constant: 10.8`), added minimal dummy `2.aff`, synced `unlocks` (`ratingClass: 2` credit `1`, no `ratingClass: 3`), and updated SQLite `chart` (`rating_ftr: -10, rating_byn: 108`).
  - Adjusted `nocturneop9no2` FTR (`ratingClass: 2`) to `4+` (`constant: 4.9`, `rating: 4`, `ratingPlus: true`), synced `unlocks` (`49`), and SQLite `chart` / `purchase` (`49`).
  - Downgraded `snowmagic` FTR constant from `9.8` (`9+`) to **`9.5` (`9`)**, syncing `unlocks` (`95`) and SQLite `chart` / `purchase` (`95`).
  - Restored `halcyon` vanilla Arcaea base jackets (`0`, `1`, `2`), removed the `rc=3` `bg: "yugamu"` override so both base and Beyond (`Halcyon (MRM REMIX)`) use `bg: "rei"` / `bg_inverse: "yugamu"`, and upgraded BYD `3.jpg` variants cleanly from iTunes `1400×1400`.
- **11-Track Clarity & Loudness Audio Remaster**:
  - Remastered `base.ogg` and re-sliced `preview.ogg` with balanced EQ clarity and anti-clipping `alimiter=level=disabled`:
    - Normal tier (`~-8.1 to -9.6 dB`): `folern`, `failnaught`, `chuten`, `deadlocked`, `electrodynamix`, `squadphvntom`.
    - Boss tier (`~-8.5 to -9.9 dB`): `bayonex`, `destruction321`, `eligos`, `astaroth`, `malkuth`.
- **42-Song Clean HD Jacket Overhaul & Anti-Halo Re-Render**:
  - Upgraded Group 1 (`11` songs: `distortedheavens`, `alfheim`, `monitoring`, `sigmachuni`, `xeno`, `reblossia`, `chuten`, `kaleidosc0pe`, `kakuriyo`, `theendlessfortraveler`, `jannedaruku`) from verified `1024–2048px` masters.
  - Replaced Group 3 confirmed cross-game covers (`quaoar` Rotaeno, `athaza`/`eltaw`/`tsukiyomininaru`/`dontneveraround` Phigros, `eligos` Orzmic `1920×1080`) and cleanly re-rendered Group 2 (`7` local masters) + `zenithalize`/`astaroth`.
  - Upgraded Group 4 (`16` songs) from authentic lossless masters (`lowiro.trrricksters.arcpkg` `768×768`, `sdvx.in` `608×608` lossless PNGs for `failnaught`/`guinevere`/`bayonex`, `sdvx.in/chunithm` `300–400px` lossless PNGs for `swiftswing`/`makear`/`squadphvntom`/`malkuth`/`anu`/`hainuwele`/`qliphothgear`, `647×647` clean YouTube crop for `crackpotevangelist`) with gentle zero-halo Lanczos scaling, eliminating prior over-sharpening artifacts.

### `v1.8.2` — 2026-11-27
- **Difficulty Tier Migrations (`midvinter` & `parvorbital`)**:
  - Migrated `midvinter` (`4.aff`, `9.7` `9+` by `Adro`) from Eternal (`4`) to Future (`2.aff`) while preserving Beyond (`3.aff`, `12.8`).
  - Migrated `parvorbital` (`4.aff`, `10.7` `10+` by `Foahh`) from Eternal (`4`) to Future (`2.aff`) while preserving Beyond (`3.aff`, `11.5` by `MitakeCocoa`).
  - Updated `songlist`, `unlocks` (`ratingClass: 2` credits `97` / `107`), `arcaea_database.db` (`chart`), and `execute_import_batch7.py`.
- **`eligos` Audio Clarity & Loudness Remaster**:
  - Re-mastered `eligos/base.ogg` from original `lam.eligos.arcpkg` with subtle mud trim (`150 Hz` `-1.5 dB`), presence clarity boost (`2.2 kHz` `+1.8 dB`, `5.5 kHz` high-shelf `+3.0 dB`), `+3.5 dB` gain, and anti-clipping limiter (`0.93`), raising overall loudness from `-12.1 dB` (`-9.0 LUFS`) → **`-10.0 dB` (`-6.6 LUFS`)**, and re-sliced `eligos/preview.ogg`.
- **`reblossia` & `konzetsu` Metadata Updates**:
  - Updated `reblossia` to **`side: 1`** (Conflict) and **`track: "dark_vs"`**.
  - Moved `konzetsu` (*Divine Oblivion*) pack `"section"` from `"variety"` to **`"mainstory"`** in `packlist` and `patch_arcaea.py`.
- **`outerheaven` Per-Difficulty `jacketOverride` (`0.jpg`, `1.jpg`, `2.jpg`)**:
  - Generated 4-resolution RGB JPEGs (`*.jpg`, `*_256.jpg`, `1080_*.jpg`, `1080_*_256.jpg`) for `0` (`OUTERHEAVEN_ADV.jpg`), `1` (`OUTERHEAVEN_EXH.jpg`), and `2` / `base` (`base.jpg`), enabled `"jacketOverride": true` across difficulties `0, 1, 2`, and expanded `patch_arcaea.py` `allowed_jackets` to bundle `0*/1*/2*.jpg` into `dl_outerheaven/`.

### `v1.8.1` — 2026-11-27
- **`synthesis_ext` (`Synthesis.`) Expansion to FTR + BYD (`audioOverride`) & Exclusive Blender Background**:
  - Restored `2.aff` as **FTR `10` (`10.5`, `S2erp5ent`)** paired with **`basecut.ogg`** (`164.02s`, boosted/limited cleanly) and `preview.ogg` (`49333..60000 ms`).
  - Migrated `5.aff` (`11.0`, `<color=#DDDDFF>S2erp5ent`) from ETR `4.aff` to **BYD `3.aff`** with native **`audioOverride: true`**, full-length **`3.ogg`** (`236.02s`, boosted/limited cleanly), and `3_preview.ogg` (`174667..185333 ms`), removing `4.aff`.
  - Converted `arccreate-blender_rei_conflict.png` (`2290×1720`) to `1920×1440` RGB JPEG **`synthesis_ext.jpg`** with **`bg_inverse: "rei"`** (`side: 1`).
  - Synchronized `unlocks` (`ratingClass: 2` credit `105`, stripped `4` and prohibited `3`), SQLite `chart` (`rating_ftr: 105`, `rating_byn: 110`, `rating_etr: -10`), and `SongFileCache`. All 8 integrity suites passed.

### `v1.8.0` — 2026-11-27
- **Batch 7 (`1batch7`) + Official Chart Pack Expansion (`407` Songs / `1,363` Charts)**:
  - Imported `211` new songs across `single` (`+184`) and `kurumi` (`+27` unique charts -> `38` songs total, `3,800` Memories pack price) via `execute_import_batch7.py`, plus merged official packages (`halcyon` + MRM REMIX BYD `11.4`, `trrricksters` + ETR `10.7`, `vector` + BYD `10.3`) and `synthesis_ext` (`Synthesis.` ETR `11.0`).
  - Merged `12` server collision charts (`anemonecrown`, `millionpp`, `blinfmin`, `bloody`, `lyrith`, `tsunagite`, `blanoir`, `miu3`, `amara`, `eltaw`, `i`, `ravenemperor`) and `16` internal multi-charter songs (`anu`, `cryptarithm`, `disorder`, `energytrixxx`, `exitium`, `fft`, `malkuth`, `marenol`, `mukurojunohakamori`, `parvorbital`, `rtx20000`, `satellite`, `sense`, `shukuseishinpan`, `solips`, `soundchimera`) with FFT waveform `AudioOffset` alignment and native BYD (`3.aff`/`3.ogg`) `audioOverride` support.
  - Applied special chart fixes: `flugel` BPM x2 scaling (`120 -> 240`, `60 -> 120`, `90 -> 180`), `ka` `-1.aff` removal + `single_glitch.jpg` 1080p background, `lagtrain` Player 1/2 split (`2.aff`/`3.aff`), `midvinter` BYD `12.8` & ETR `9.7`, `symphonyofthenight` (`3.ogg`/`3.jpg` BYD), `aragami` BYD `11.5`, `oniichanhitech` BYD `9.3`, `nyarlathotepsdreamland` FTR `11.3`, and updated `fix_charts.py` to preserve native arc colors `0..3` (`>= 4` -> `2` green).
- **Audio Gain, Previews, HD Jackets & SDVX Backgrounds**:
  - Detected and sliced `20s` drop/chorus `preview.ogg` windows for `55+` short/missing-preview songs and official merges; applied anti-clipping `alimiter` loudness boost to `24` quiet high-rating (`>= 10.7`) / boss tracks.
  - Replaced `terabyteconnection` WEBP jacket with 4x center-cropped JPEG RGB variants, installed uncropped `satellite` HD cover, white-padded `oiiaoiia`, fetched/upscaled HD covers and `1920x1440` custom backgrounds (named after `song_id`), and bundled `sdvx_conflict.jpg` (`triplesix`, `zenith`, `reetenshi`, `lachrymare`, `kaitan`) via `extra_bgs`.
  - Synchronized `unlocks` (`1,281` entries, zero `ratingClass: 3`), SQLite `chart`/`item`/`purchase`/`purchase_item`, and `SongFileCache`. All 8 integrity suites (`celest-audit --fix` & `--check`) passed cleanly.

### `v1.7.9` — 2026-11-26
- **Constant & Pricing Adjustments (`eltaw`, `blanoir`, `heavensrain`)**:
  - **`eltaw` (FTR `2`)**: Updated constant from `10.3` → **`10.4`** (`rating: 10`, `ratingPlus: false`), synced `unlocks` credit (`104` Fragments) and `purchase` price (`104` Memories).
  - **`blanoir` (FTR `2`)**: Updated constant from `10.6` → **`10.5`** (`rating: 10`, `ratingPlus: false`), synced `unlocks` credit (`105` Fragments) and `purchase` price (`105` Memories).
  - **`heavensrain` (FTR `2`)**: Updated constant from `11.6` → **`11.7`** (`rating: 11`, `ratingPlus: false`), synced `unlocks` credit (`117` Fragments; `purchase` remains `1200` Memories based on ETR `12.0`).
  - Synchronized `chart` table and recalculated user PTT on both local and live VPS databases.

### `v1.7.8` — 2026-11-26
- **Mass Constant Rebalance & Chart Designer Formatting (`23` Songs)**:
  - Updated chart constants and `ratingPlus` flags across `vengeanceofthev` (FTR `11.6`), `secretillumination` (FTR `10.5`), `deicide` (FTR `10.9`), `retribution` (FTR `11.0`), `tvsshark` (FTR `10.8`), `deceiver` (FTR `10.8`), `blanoir` (FTR `10.6`), `1nception` (FTR `10.8`), `eltaw` (FTR `10.3`), `abyssgazer` (BYD `11.7` / `11`), `lyricalstrike` (ETR `10.6`), `dualdoom` (ETR `10.3`), `journeywithyou` (ETR `9.9`), `kakuriyo` (FTR `10.5`), `terabyteconnection` (FTR `11.6`), `anemonecrown` (FTR `11.1`), `c0pyf0x` (BYD `11.9`), `blinfmin` (BYD `11.8`), `i` (FTR `10.9`), and `amara` (ETR `11.7`).
  - Formatted `ki` (Inori) `chartDesigner` with a clean newline split (`Tefrish vs Telamation vs\nTracol vs Terfish vs Roatamax`).
- **Difficulty Migrations & Chart Bugfixes (`amara`, `mopemope`, `angelhalo`, `terabyteconnection`)**:
  - **`amara`**: Migrated FTR (`2.aff`) to ETR (`4.aff`, `11.7`) with dummy placeholder `2.aff`, preserving `unlocks` conditions (`ratingClass: 4`, `type: 5, rating: 1100`, `credit: 117`).
  - **`mopemope`**: Migrated FTR `9+` (`2.aff`) to BYD `10` (`3.aff`, `10.0`), replaced `2.aff` with placeholder, removed `ratingClass: 3` from `unlocks`, and added `camera(99951,0.00,0.00,0.00,0.00,0.00,0.00,reset,1);` to restore normal camera view after the `t=99950` shake sequence.
  - **`angelhalo`**: Switched to Conflict (`side: 1`, `bg: "wacca_boss"`), kept chart in ETR (`4.aff`), removed incompatible `audioOverride` (`4.ogg` unsupported natively by `libcocos2dcpp.so`), and synced `4.aff` to `AudioOffset:-865` matching `base.ogg` waveform alignment (`-864.69 ms`).
  - **`terabyteconnection`**: Switched to Lephon Dark (`side: 4`) with `anima_conflict` / `anima_light`, and removed 11 stray post-audio main-group trace arcs (`t=204964..205681 ms`) past the `168,010 ms` song duration so the chart ends properly with the music.
- **Background Inversion & Brightness Refinements**:
  - Darkened upper diamond glare on custom backgrounds `noxsilva.jpg` (obsidian v1), `frozenette.jpg`, and `freedomdive.jpg`, and softly dimmed `blinfmin.jpg` & `straysoularound.jpg`.
  - Replaced `eltaw` `base_conflict`/`base_light` with `single_conflict`/`single_light`, set `sigma` to `single2_light`/`single2_conflict`, and completed missing `bg_inverse` pairs + `side` alignment across `maholova`, `luminositydyw`, `arscantate`, `deceiver`, `masqueraderhapsodyrequest`, `vorpalize`, `phony`, `triplesix`, `blooddrunkern4giremix`, and `cirnomede`.
- **Full Memories & Fragment Pricing Synchronization**:
  - Synchronized all `623` `unlocks` fragment prices (`round(constant * 10)`) and all `purchase` Memories prices across both local and live VPS databases without modifying existing player unlocks.

### `v1.7.7` — 2026-11-23
- **Divine Oblivion (`konzetsu`) Pack Carousel Integration & Deinos EN Search Indexing**:
  - Moved pack `konzetsu` (*Divine Oblivion*) from `"section": "mainstory2"` to `"section": "variety"` in `packlist` and `patch_arcaea.py`, placing it directly in the primary song carousel with its native pack banner `1080_select_konzetsu.png`.
  - Added English search titles (`"DEINOS PHAINEIN"`, `"deinos phainein"`, `"deinosphainein"`, `"deinos"`, `"phainein"`) and artists to `deinosphainein` in `songlist`.
- **Chart & Jacket Refinements (`finorza`, `dollmadness`, `blackswan`)**:
  - **`finorza` (FTR)**: Updated `2.aff` timing events and audio offset (`AudioOffset:1250`), normalized zero BPMs to `0.01` (`celest-audit --fix`).
  - **`dollmadness`**: Replaced jacket artwork with high-res 1080p source (`base.png`) and regenerated full 4-variant RGB JPEG set (`1080_base.jpg`, `base.jpg`, `1080_base_256.jpg`, `base_256.jpg`).
  - **`blackswan`**: Updated `base.jpg` artwork and regenerated full 4-variant set.
  - Bumped `date` timestamps (`1795413469`) for `finorza`, `blackswan`, and `dollmadness` in `songlist`.

### `v1.7.6` — 2026-11-20
- **Batch 1–5 Extreme BPM Restoration & Non-Opening `groupalpha` → `hidegroup` Conversion (`70` Songs)**:
  - Restored **`17,467`** over-clamped `timing()` lines across `70` Batch 1–5 songs (including `merikurilostinthesnowstorm/2.aff`, `terabyteconnection/2.aff`, `tsunagite/2.aff`, `veil/2.aff`/`3.aff`, `arcaeamashup`, `artemibility`, `somioncernullset`, `lostrequiem`, `mixxion`, `xaleidoscopix`, `aegleseeker`, etc.) back to original BPMs within `[-16000000.00, 16000000.00]` while keeping segment-level Scudo OOM protection (`12` dense segments kept at `±10000.00`).
  - Converted **`197`** non-opening `groupalpha` visibility cues (mid-chart hides/toggles, excluding opening fade-ins/blinks) to native `scenecontrol(...,hidegroup,0.00,1/0);` across `amara/2.aff`, `lostrequiem/2.aff`, `memoria/2.aff`, `mixxion/3.aff`, `mopemope/2.aff`, `pasyattocheese/2.aff`, `petrichor/3.aff`, `solarorbit/4.aff`, `technopolis2085/3.aff`, and `waccaultradreammegamix/2.aff`.
  - Updated `songlist` `"date"` timestamps (`1795169000`) for all `70` affected songs and synced both local and VPS caches.

### `v1.7.5` — 2026-11-20
- **`dualdoom` FTR Constant Update (`songlist` & DB)**:
  - Updated `dualdoom` FTR (`ratingClass: 2`) from `8+` (`8.7`) to `10` (`10.3`, `ratingPlus: false`) in `songlist` and synced SQLite `chart.rating_ftr = 103` + recalculated user ratings on local and VPS databases.

### `v1.7.4` — 2026-11-20
- **`merikurilostinthesnowstorm/3.aff` & `deinosphainein` Chart Sync**:
  - Cleaned duplicate `scenecontrol(217429,enwidencamera,2.00,0);` in `merikurilostinthesnowstorm/3.aff` (keeping single `enwidencamera` reset before `enwidenlanes` returns to 4-lane at `217431 ms`).
  - Updated `date` timestamps (`1795167100`) in `songlist` for `merikurilostinthesnowstorm` and `deinosphainein` to trigger client chart re-download.

### `v1.7.3` — 2026-11-20
- **Aegleseeker + Lagrange Post-Clear Crash Fix & `deinosphainein` Songlist Cleanup**:
  - **Native Crash Guard (`patch_arcaea.py`)**: Guarded `0x1386298` in `SpecialSceneAegleseekerChallenge::performSpecialSongFinish` (`0x1386140`) via code cave `0xA46FE0` so `Chart->unlock == nullptr` (when `aegleseeker` has no `unlocks` entries) skips `0xf361fc` instead of dereferencing `NULL + 0x28` (`SIGSEGV`).
  - **`deinosphainein` Songlist Cleanup (`ArcaeaServerFork/database/songs/songlist`)**: Removed missing `additional_files` video declarations and `hidden_until_unlocked`/`hidden_until` locks, and restored chart constants (`7.5 / 9.6 / 10.9 / 12.0`). `ArcaeaServerFork/database/songs/deinosphainein/` remains ready to auto-serve `video.mp4`, `video_audio.ogg`, `video_720.mp4`, and `video_1080.mp4` once placed on disk.

### `v1.7.2` — 2026-11-20
- **Batch 6 Visual TimingGroup Fixes, Official `deinosphainein` (`Inscribed`) Integration & User Constant Sync**:
  - **Batch 6 Visual Fixes (`hiasobi`, `chuten`)**:
    - `hiasobi/2.aff` & `hiasobi/3.aff`: Converted `TG#10` (originally `autoplay` + `groupalpha=0`, 12 solid arcs at `128507..128955`) to `timinggroup(noinput){` with `scenecontrol(0,hidegroup,0.00,1);` to eliminate 12 false `LOST` hits, and converted `TG#1..TG#8` opening `groupalpha` frames (`3162..3358 ms`) to native `hidegroup`.
    - `chuten/2.aff`: Restored hidden `groupalpha` timing groups (`TG#6`, `TG#7`, `TG#9`) using native `hidegroup` so early red/green/fake notes stay hidden until their cues, and converted `TG#10` (`groupalpha=0`) to `timinggroup(noinput){` + `scenecontrol(0,hidegroup,0.00,1);`.
  - **Official `deinosphainein` (`DEINOS PHAINEIN`) & Global `Inscribed` UI Unlock (`patch_arcaea.py`, `songlist`, `unlocks`, `user.py`)**:
    - Imported `deinosphainein` from `songs_official` using vanilla `7.1.0c` `songlist` metadata (`set: "konzetsu"`, `side: 4`, `bg: "deinosphainein"`, `byd_local_unlock: true`, `ratingClassAlias: 1`, `legacy11: true`, constants `7.5 / 9.6 / 10.9 / 12.0`).
    - Included vanilla `konzetsu` (*Divine Oblivion*) pack and its native pack banners (`1080_select_konzetsu.png`, `1080_select_konzetsu_alt.png`) in `patch_arcaea.py`, and granted `konzetsu` pack ownership in `user.py` and `user_item`.
    - Patched `hasUnlockedInscribed()` at `0x18ce648` (`mov w0, #1; ret`) in `libcocos2dcpp.so` so `Inscribed` (`ratingClassAlias == 1`, `legacy11: true`) difficulty labels and ratings render everywhere instead of `"???"` / `"?"`.
  - **User Constant Updates (`reendofadream` FTR `11.5`, `ray` ETR `9.3`)**: Preserved updated constants in `songlist`, synced `unlocks`, and recalculated SQLite `chart` table and user ratings.

### `v1.7.1` — 2026-11-20
- **Anomaly Polish & Chart BPM Restoration (`patch_arcaea.py`, `fix_charts.py`, `epilogue`, `abyssgazer`, `42flux`)**:
  - **42flux Anomaly Visual Cleanup**: Disabled hardcoded injection of 20 Ether Strike fake hold notes at `0xdccbcc` (`NOP` over `bl #0xd0f53c`) so holds no longer collide with `42flux` [FTR] streams before shutter transition, and replaced `assets/img/bg/1080/etherstrike_o.png` with an `asmodeus.jpg` crystal silhouette overlay using the starburst alpha mask.
  - **Fix `fix_charts.py` Segment Overlap Guard & Restore High BPMs**: Updated `has_dense_long_note` in `fix_charts.py` to compute hold/arc overlap only inside the active timing segment `(min(t2, next_t) - max(t1, t_val))` instead of full note duration, preventing false clamping of 1 ms scroll-teleport BPMs down to `10000.00`.
  - Restored original 1 ms extreme BPMs (`999999.00` / `1860000.00`) in `epilogue/2.aff`, `abyssgazer/2.aff`, `abyssgazer/3.aff`, and `42flux/0.aff`, and bumped `songlist` `"date"` timestamps for automatic `remote_dl` chart refresh.

### `v1.7.0` — 2026-11-20
- **Native Anomaly Feature (`libcocos2dcpp.so` / `patch_arcaea.py`, `songlist`, `unlocks`)**:
  - Added a custom Fracture Ray-style anomaly unlock sequence for **`asmodeus`** (pack `wanderlust`) triggered exclusively by playing **`42flux` [FTR] (`ratingClass == 2`)**:
    - **Hidden Before Unlock**: Added `"hidden_until": "song"` across `asmodeus` difficulties `0, 1, 2` in `songlist` and replaced fragment/chart conditions with `{"type": 101, "min": 0, "max": 0}` in `unlocks`.
    - **Any Partner & Gauge >= 70%**: Bypassed Hikari Zero (`character_id == 14`) & sealed-skill restrictions in `SpecialSceneFractureRayTrigger::init` (`0x83320c`), and locked the trigger threshold in `performSpecialSongUpdate` (`0xdccb14`/`0xdccb4c`) to `70.0%` Recollection Rate regardless of partner or level.
    - **Direct Unlock (No `min`/`max` Progress Bar) & Shutter Reuse**: Redirected `TriggerFactory`, `InnerLambda`, `AnomalyUnlock`, and `UnlockCondition101` hints via code cave `0x780c80` to launch/unlock `asmodeus` [FTR] immediately upon anomaly completion or track lost, reusing `img/shutter_r_tempestissimo.png` / `img/shutter_l_tempestissimo.png` at `0xc6abfc`.

### `v1.6.0` — 2026-11-19
- **Batch 6 Song Import (`11` New Songs + `1` Merged ETR + New `Emanant Glass` Pack)**:
  - **New Singles (`7`)**: `maholova` (FTR 9+ / `9.8`), `hiasobi` (FTR 10 No-Cam / `10.3` + BYD 10 Camera / `10.3`), `ark` (FTR 10 / `10.4`), `chuten` (FTR 10+ / `10.9`, `side: 3`), `dualdoom` (Official `lowiro.dualdoom` PST 3 / PRS 6 / FTR 8+ / ETR 10 merged with Batch 6 BYD 11 / `11.4` + `jacketOverride`), `kakuriyo` (FTR 10 / `10.3`), `luminositydyw` (ETR 9+ / `9.8`).
  - **New Pack (`emanantglass` — 4 Songs, `400` Memories)**: `hoshifuri` (FTR 9+ / `9.7`), `leadlight` (FTR 10 / `10.5`), `avys` (FTR 10+ / `10.7`), `zenith` (FTR 11 / `11.2`), bundled with `select_emanantglass.png` and `1080_select_emanantglass.png`.
  - **Merged Song**: Added `angelhalo` Eternal (`4.aff`, ETR 10+ / `10.9`) with `audioOverride: true` (`4.ogg`, `4_preview.ogg`) and `jacketOverride: true`.
- **Metadata & Unlocks**:
  - Added full `category`, `source_copyright`, `search_title`, and `search_artist` localization for all Batch 6 songs.
  - Synchronized `unlocks` fragment pricing (`round(constant * 10)`), correcting `ray` `rc=4` (`97` → `96`), `tsukinimurakumo` `rc=2` (`85` → `87`), `angelhalo` `rc=4` (`109`), and all new Batch 6 songs.

### `v1.5.6` — 2026-11-19
- **Charts & Metadata (`deicide/3.aff`, `songlist`)**:
  - Restored `deicide/3.aff` (Beyond) back to the optimized `1f1d916` release (`357,187` bytes, keyframe/idle/triplet reductions with `hidegroup()` culling) after native Android performance comparison against the full 1.31 MB chart.
  - Bumped `deicide` `"date"` timestamp in `songlist` (`1795071456`) so connected clients automatically re-fetch the optimized chart via `remote_dl`.

### `v1.5.5` — 2026-11-19
- **Metadata (`songlist` & `chart` DB)**:
  - Updated `tsukinimurakumo` Future (`ratingClass: 2`) constant to `8.7` (`8+`, aligned with `3.0 | 6.0 | 8.7 | 10.0` fanmade reference) and synced `chart.rating_ftr = 87`.
  - Lowered `ray` Eternal (`ratingClass: 4`) constant from `9.7` to `9.6` (`9`, keeping `ratingPlus: false`) and synced `chart.rating_etr = 96`.
  - Synced `jedagjedugepilepsy` Beyond (`ratingClass: 3`) constant (`rating_byn = 79`) in `arcaea_database.db` `chart` table.
  - Aligned `ratingPlus` across all remaining out-of-spec charts (`rating < 11` threshold `>= .7`; `rating >= 11` threshold `>= .8`):
    - `aclock` [FTR]: `8.8` → `8+` (`ratingPlus: true`)
    - `rinka` [PRS]: `9.6` → `9` (`ratingPlus: false`)
    - `koishitemacaronage` [FTR]: `9.8` → `9+` (`ratingPlus: true`)
    - `superreactorx` [FTR]: `10.6` → `10` (`ratingPlus: false`)
    - `zirnitra` [FTR]: `11.7` → `11` (`ratingPlus: false`)
    - `abyssgazer` [BYD]: `11.8` → `11+` (`ratingPlus: true`)
- **Documentation**:
  - Documented `ratingPlus` constant threshold rules in `CHART_FIX_DOCUMENTATION.md` Section 1.3 and `AGENTS.md`.

### `v1.5.4` — 2026-11-19
- **Metadata (`songlist`)**:
  - Fixed `jedagjedugepilepsy` Beyond (`ratingClass: 3`) display rating from `0` to `9` (matching `constant: 9.6`) so the song is no longer hidden in Song Select and Search.
  - Restored `rabbitintheblackroom` root BPM to `"270"` (`bpm_base: 270`) and added per-difficulty override `"bpm": "220"`, `"bpm_base": 220` for Beyond VIP (`ratingClass: 3`).
  - Fixed `artemibility` display BPM (`"175"` → `"200"`, matching `bpm_base: 200`) and `kai_` display BPM (`"164"` → `"193"`, matching `bpm_base: 193`).
  - Updated BPM range display strings to match original charter metadata: `worldsendloneliness` (`"100-205"`), `asmodeus` (`"74-200"`), `worldsendblackbox` (`"205-266"`), `betrayalalice` (`"188-189"`).
- **Charts (`songs/`)**:
  - Restored `deicide/3.aff` to full 370 `timinggroup`s / 20,733 arcs with full `hidegroup()` culling (1,111 events) from commit `7828a5e9`, sanitized cleanly (`0.00` → `0.01`, extreme BPM clamped to `[-16000000.00, 16000000.00]`) for native Android performance testing.
- **Process / Docs**:
  - Formalized mandatory app version bump policy in `RELEASE_CHANGELOG.md`, `AGENTS.md`, `ArcaeaServerFork/AGENTS.md`, and `CLAUDE.md`.

### `v1.5.3` — 2026-11-18
- **Songs / Assets**: Enhanced audio loudness on 29 songs (including `zirnitra`, `deicide`, `finorza`, etc.), upgraded HD jackets (`stardustray`, `noxsilva`), updated `finorza` side (`4`), and tightened potential restrictions on high-constant charts in `unlocks`.
- **Metadata**: Aligned `songlist` batch `"version"` fields (`1.0`–`1.5`) matching import history across all 184 songs.

### `v1.4.0` — 2026-11-17
- **APK / Manifest (`patch_arcaea.py`)**: Configured side-by-side package ID `moe.cel.arc` and launcher app name `Arcelest`, plus extended lanes / camera / partner hooks in `libcocos2dcpp.so`.

