---
name: arcaea-chart-design
description: >-
  Author, validate, and simulate Arcaea `.aff` charts across Past (PST), Present (PRS),
  Future (FTR), Eternal (ETR), and Beyond/Inscribed (BYD/INS) difficulties using the
  user's difficulty constraints, 4K/6K bounds, audio onset analysis, and native AffParser rules.
  Use when designing a new chart, down-charting/up-charting a difficulty, checking playability
  or difficulty compliance, or simulating `.aff` note layouts before ArcCreate/Waydroid playtesting.
---

# Arcaea Chart Design & Simulation Skill

Follow this workflow when authoring, adapting, or auditing `.aff` charts for Arcaea / ArcCreate / Celestl.

## 1. Core Difficulty & Coordinate Ruleset

### Playfield & Lane Bounds
| Mode | Active Condition | Floor Lanes | Sky `(X, Y)` Bounds |
| :--- | :--- | :--- | :--- |
| **4K (Standard)** | Default / `enwidenlanes(..., 0)` | `1` – `4` | `(-0.50, 0.00)` to `(1.50, 1.00)` |
| **6K (Enwiden)** | `scenecontrol(t, enwidenlanes, dur, 1);` | `0` – `5` | `(-0.75, 0.13)` to `(1.25, 1.61)` |

### Difficulty Progression Matrix
| Rule | `PST` (0) | `PRS` (1) | `FTR` (2) | `ETR` (4) | `BYD` / `INS` (3) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Arc / ArcTap `X` (4K)** | `[0.00, 1.00]` | `[0.00, 1.00]` | `[0.00, 1.00]` | `[-0.25, 1.25]` *(mostly `[-0.13, 1.13]`)* | `[-0.50, 1.50]` *(mostly `[-0.25, 1.25]`)* |
| **Arc `Y` Behavior** | **Locked at `Y = 1.00` only** | Free `0.00` – `1.00` | Free `0.00` – `1.00` | Free `0.00` – `1.00` | Free `0.00` – `1.00` |
| **Notes Allowed** | Tap, Hold, simple Arc | + ArcTap, normal arcs *(avoid dense fast multi-arc spikes like Rinka BYD)* | Full variety | Upgraded FTR + expanded `X` | Everything |
| **Simultaneous Stack / Overlap** | Avoid overlap | **No** ArcTap/Tap at same `t` as active playable Arc | **No** ArcTap/Tap at same `t` as active playable Arc | Active-Arc/ArcTap overlap restrictions relaxed vs FTR | **All overlaps allowed** (including Hold lane `1` + Arc at `X=0.25, Y=0.00`) |
| **Max Subdivision** | Rarely finer than **`n/8`** | Typically max **`n/8`** | Up to **`n/24`** | Up to **`n/24`** (or higher as needed) | Unrestricted |
| **Floor Spam Limit** | Max **5** consecutive hits on `1/4`; `2/4`–`4/4` free | Relaxed to **8–12** consecutive hits | Unrestricted *(watch ergonomics)* | Unrestricted | Unrestricted |
| **BPM & Timing Gimmicks** | **No BPM gimmicks**; clean song-tempo BPM transitions (`slower`/`higher`) OK | Mild tempo changes only; no major distortion | **BPM gimmicks allowed** | **BPM gimmicks allowed** | Full timing, BPM, visibility (`noinput`), & camera gimmicks |

## 2. Native Engine (`AffParser`) Constraints
All generated `.aff` files MUST satisfy Celestl's `AffParser` invariants (details in [CHART_FIX_DOCUMENTATION.md](file:///home/luhung/Documents/project/Celestl/CHART_FIX_DOCUMENTATION.md)):
1. Header: `AudioOffset:<int>`, optional `TimingPointDensityFactor:<float>`, followed by `-` on its own line.
2. Only use the 8 native commands (`()`, `hold()`, `arc()`, `camera()`, `timing()`, `scenecontrol()`, `timinggroup()`, `flick()`), each ending with `;`.
3. Every float parameter (`bpm`, `beats`, `p3`, `x1..y2`, `arctap(t, width)`, `camera` values) MUST include a decimal point (`%.2f` / `%.3f`, never bare integers like `120`).
4. Only use the 9 native `scenecontrol` commands (`trackdisplay`, `trackshow`, `trackhide`, `redline`, `arcahvdistort`, `arcahvdebris`, `hidegroup`, `enwidencamera`, `enwidenlanes`); normalize boolean params to `0`/`1` and `trackdisplay` to `0..255`.
5. No negative note timestamps (`t < 0`), no scientific notation in BPM (`[-16000000.00, 16000000.00]` safe range, `0.00` forbidden at `t <= 0`), and native `timinggroup` attributes joined by `_` with `anglex`/`angley` scaled `x10` (`0.1°` integers).
6. Pure `0ms` trace/active arcs are allowed; never leave a `0ms` arc containing `[arctap(...)]` (must be `>= 1ms`), and never leave `hold` `<= 1ms`.

## 3. Charting & Simulation Workflow

1. **Inspect Audio First (if audio is supplied)**:
   Run the simulator with `--audio <base.ogg>` to extract section RMS energy, BPM estimate, and strong beat/onset timestamps:
   ```bash
   /home/luhung/.venvs/arcaea-server/bin/python .agents/skills/arcaea-chart-design/scripts/simulate_aff.py --audio <base.ogg> --bpm <bpm>
   ```
2. **Draft `.aff` Mathematically on BPM Grid**:
   - Compute exact timestamps via `t_ms = offset + round(beat * 60000.0 / bpm)` using `timing()` anchors.
   - Respect difficulty rules in Section 1 strictly (especially `PST` `Y=1.00`, `<= 5` `1/4` spam, `PRS/FTR` active-arc overlap guard, and `X` limits per difficulty).
   - Keep `noinput` decorative groups visually distinct from playable `timinggroup()`.
3. **Simulate & Audit Ruleset Compliance**:
   Run the difficulty rule simulator on every drafted `.aff` file:
   ```bash
   /home/luhung/.venvs/arcaea-server/bin/python .agents/skills/arcaea-chart-design/scripts/simulate_aff.py <chart.aff> --diff <pst|prs|ftr|etr|byd|ins>
   ```
   Review every reported `[VIOLATION]`, `[WARNING]`, NPS profile, subdivision histogram, and active-arc overlap event.
4. **Render Top-Down Visual Preview (Optional Inspection)**:
   Generate PNG measure strips for visual shape inspection before opening ArcCreate or Waydroid:
   ```bash
   /home/luhung/.venvs/arcaea-server/bin/python .agents/skills/arcaea-chart-design/scripts/render_aff_preview.py <chart.aff> --start <ms> --end <ms> --out <preview.png>
   ```
5. **Engine Integrity Audit**:
   Before testing in-game or packaging:
   ```bash
   celest-audit --fix --song <song_id>
   ```
