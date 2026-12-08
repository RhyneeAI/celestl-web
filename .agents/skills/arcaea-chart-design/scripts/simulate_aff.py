#!/usr/bin/env python3
"""Simulate and audit Arcaea .aff charts against difficulty rulesets and audio onsets."""

from __future__ import annotations

import argparse
import bisect
import math
import os
import re
import subprocess
import tempfile
import wave
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

import numpy as np

TAP_RE = re.compile(r"^\((\d+),(-?\d+)\);$")
HOLD_RE = re.compile(r"^hold\((\d+),(\d+),(-?\d+)\);$")
TIMING_RE = re.compile(r"^timing\((\d+),([+-]?\d+(?:\.\d+)?),([+-]?\d+(?:\.\d+)?)\);$")
SCENE_RE = re.compile(r"^scenecontrol\((\d+),([a-zA-Z0-9_]+)(?:,(.*))?\);$")
TG_START_RE = re.compile(r"^timinggroup\(([^)]*)\)\{$")
ARC_RE = re.compile(
    r"^arc\((\d+),(\d+),([+-]?\d+(?:\.\d+)?),([+-]?\d+(?:\.\d+)?),"
    r"([a-z]+),([+-]?\d+(?:\.\d+)?),([+-]?\d+(?:\.\d+)?),"
    r"(\d+),([^,]+),(true|false)(?:,([+-]?\d+(?:\.\d+)?))?\)"
    r"(?:\[(.*)\])?;$"
)
ARCTAP_RE = re.compile(r"arctap\((\d+)(?:,([+-]?\d+(?:\.\d+)?))?\)")

DIFF_X_LIMITS_4K: Dict[str, Tuple[float, float, float, float]] = {
    # (hard_min, hard_max, typical_min, typical_max)
    "pst": (0.00, 1.00, 0.00, 1.00),
    "prs": (0.00, 1.00, 0.00, 1.00),
    "ftr": (0.00, 1.00, 0.00, 1.00),
    "etr": (-0.25, 1.25, -0.13, 1.13),
    "byd": (-0.50, 1.50, -0.25, 1.25),
    "ins": (-0.50, 1.50, -0.25, 1.25),
}

COMMON_SNAPS = (1, 2, 3, 4, 6, 8, 12, 16, 24, 32)


@dataclass
class ChartData:
    audio_offset: int = 0
    timings: List[Tuple[int, float, float]] = field(default_factory=list)
    enwiden_events: List[Tuple[int, int]] = field(default_factory=list)  # (t_ms, state 0|1)
    taps: List[Tuple[int, int]] = field(default_factory=list)
    holds: List[Tuple[int, int, int]] = field(default_factory=list)
    arcs: List[Tuple[int, int, float, float, str, float, float, int, bool, List[Tuple[int, float, float]]]] = field(
        default_factory=list
    )
    all_note_timestamps: List[int] = field(default_factory=list)


def _eval_ease(ease: str, s: float) -> Tuple[float, float]:
    """Return (fx, fy) easing factors in [0, 1] for s in [0, 1]."""
    s = max(0.0, min(1.0, s))
    sin_part = math.sin(s * math.pi * 0.5)
    cos_part = 1.0 - math.cos(s * math.pi * 0.5)
    if ease == "s":
        return s, s
    if ease == "b":
        b = 3.0 * s * s - 2.0 * s * s * s
        return b, b
    if ease == "si":
        return sin_part, s
    if ease == "so":
        return cos_part, s
    if ease == "sisi":
        return sin_part, sin_part
    if ease == "soso":
        return cos_part, cos_part
    if ease == "siso":
        return sin_part, cos_part
    if ease == "sosi":
        return cos_part, sin_part
    return s, s


def eval_arc_xy(t1: int, t2: int, x1: float, x2: float, y1: float, y2: float, ease: str, t_ms: int) -> Tuple[float, float]:
    """Evaluate arc (x, y) position at timestamp t_ms."""
    if t2 <= t1:
        return x1, y1
    s = (t_ms - t1) / (t2 - t1)
    fx, fy = _eval_ease(ease, s)
    return x1 + (x2 - x1) * fx, y1 + (y2 - y1) * fy


def lane_to_x(lane: int, is6k: bool) -> float:
    """Convert floor lane index (1..4 or 0..5) to approximate normalized sky X."""
    if is6k:
        return -0.375 + lane * 0.35
    return (lane - 1) / 3.0


def parse_aff(aff_path: str) -> ChartData:
    """Parse playable notes, timing sections, and enwidenlanes states from a .aff file."""
    data = ChartData()
    in_body = False
    scope_stack: List[bool] = [False]

    with open(aff_path, "r", encoding="utf-8", errors="replace") as f:
        for raw_line in f:
            line = raw_line.strip()
            if not in_body:
                if line.startswith("AudioOffset:"):
                    try:
                        data.audio_offset = int(line.split(":", 1)[1].strip())
                    except ValueError:
                        pass
                elif line == "-":
                    in_body = True
                continue

            if not line:
                continue

            m_tg = TG_START_RE.match(line)
            if m_tg:
                attrs = {tok.strip() for tok in m_tg.group(1).split("_") if tok.strip()}
                scope_stack.append(scope_stack[-1] or ("noinput" in attrs))
                continue
            if line == "};":
                if len(scope_stack) > 1:
                    scope_stack.pop()
                continue

            m_tim = TIMING_RE.match(line)
            if m_tim and len(scope_stack) == 1:
                data.timings.append((int(m_tim.group(1)), float(m_tim.group(2)), float(m_tim.group(3))))
                continue

            m_sc = SCENE_RE.match(line)
            if m_sc:
                t_ms = int(m_sc.group(1))
                if m_sc.group(2) == "enwidenlanes" and m_sc.group(3):
                    parts = [p.strip() for p in m_sc.group(3).split(",")]
                    if len(parts) >= 2:
                        try:
                            data.enwiden_events.append((t_ms, 1 if int(float(parts[1])) else 0))
                        except ValueError:
                            pass
                continue

            if scope_stack[-1]:
                continue

            m_tap = TAP_RE.match(line)
            if m_tap:
                t_ms, lane = int(m_tap.group(1)), int(m_tap.group(2))
                data.taps.append((t_ms, lane))
                data.all_note_timestamps.append(t_ms)
                continue

            m_hold = HOLD_RE.match(line)
            if m_hold:
                t1, t2, lane = int(m_hold.group(1)), int(m_hold.group(2)), int(m_hold.group(3))
                data.holds.append((t1, t2, lane))
                data.all_note_timestamps.append(t1)
                continue

            m_arc = ARC_RE.match(line)
            if m_arc:
                t1, t2 = int(m_arc.group(1)), int(m_arc.group(2))
                x1, x2 = float(m_arc.group(3)), float(m_arc.group(4))
                ease = m_arc.group(5)
                y1, y2 = float(m_arc.group(6)), float(m_arc.group(7))
                color = int(m_arc.group(8))
                is_trace = m_arc.group(10) == "true"
                arctap_body = m_arc.group(12) or ""
                arctaps = []
                for at in ARCTAP_RE.finditer(arctap_body):
                    ta = int(at.group(1))
                    ax, ay = eval_arc_xy(t1, t2, x1, x2, y1, y2, ease, ta)
                    arctaps.append((ta, ax, ay))
                    data.all_note_timestamps.append(ta)
                data.arcs.append((t1, t2, x1, x2, ease, y1, y2, color, is_trace, arctaps))
                if not is_trace:
                    data.all_note_timestamps.append(t1)

    data.timings.sort(key=lambda x: x[0])
    data.enwiden_events.sort(key=lambda x: x[0])
    return data


def is_6k_at(enwiden_events: List[Tuple[int, int]], t_ms: int) -> bool:
    """Return True if 6K enwidenlanes mode is active at timestamp t_ms."""
    active = False
    for ev_t, state in enwiden_events:
        if ev_t <= t_ms:
            active = state == 1
        else:
            break
    return active


def bpm_at(timings: List[Tuple[int, float, float]], t_ms: int) -> Tuple[int, float]:
    """Return (anchor_t_ms, bpm) active at timestamp t_ms."""
    if not timings:
        return (0, 120.0)
    idx = max(0, bisect.bisect_right([x[0] for x in timings], t_ms) - 1)
    return timings[idx][0], timings[idx][1]


def classify_snap(dt_ms: int, bpm: float) -> Tuple[int, float]:
    """Return closest standard divisor N (4/4 measure / N) and timing error in ms."""
    if bpm <= 0.0 or dt_ms <= 0:
        return (0, 0.0)
    measure_ms = (60000.0 / abs(bpm)) * 4.0
    best_div = 0
    best_err = 9999.0
    for div in COMMON_SNAPS:
        unit_ms = measure_ms / div
        k = round(dt_ms / unit_ms)
        if k == 0:
            continue
        err = abs(dt_ms - k * unit_ms)
        if err < best_err:
            best_err = err
            best_div = div
    return best_div, best_err


def audit_difficulty_rules(data: ChartData, diff: str) -> Dict[str, object]:
    """Audit parsed .aff events against difficulty rules and playability ergonomics."""
    diff = diff.lower()
    violations: List[str] = []
    warnings: List[str] = []
    x_min_4k, x_max_4k, typ_x_min, typ_x_max = DIFF_X_LIMITS_4K[diff]

    # 1. Lane bounds
    for t_ms, lane in data.taps:
        is6k = is_6k_at(data.enwiden_events, t_ms)
        min_l, max_l = (0, 5) if is6k else (1, 4)
        if not (min_l <= lane <= max_l):
            violations.append(f"Tap lane out of bounds at t={t_ms}: lane={lane} (expected {min_l}..{max_l})")

    for t1, t2, lane in data.holds:
        is6k = is_6k_at(data.enwiden_events, t1)
        min_l, max_l = (0, 5) if is6k else (1, 4)
        if not (min_l <= lane <= max_l):
            violations.append(f"Hold lane out of bounds at t={t1}: lane={lane} (expected {min_l}..{max_l})")

    # 2. Playable Arc & ArcTap X/Y bounds
    typical_x_outs = 0
    pst_arctaps = 0
    pst_non_y1_arcs = 0
    playable_y_out = 0
    trace_out = 0
    x_viol_samples: List[str] = []
    x_viol_count = 0
    playable_arcs = []

    for t1, t2, x1, x2, ease, y1, y2, color, is_trace, arctaps in data.arcs:
        is6k = is_6k_at(data.enwiden_events, t1)
        xb_min, xb_max = (-0.75, 1.25) if is6k else (x_min_4k, x_max_4k)
        yb_min, yb_max = (0.13, 1.61) if is6k else (0.00, 1.00)

        for label, xv, yv in (("start", x1, y1), ("end", x2, y2)):
            if is_trace:
                if xv < -0.75 or xv > 1.50 or yv < -0.50 or yv > 1.75:
                    trace_out += 1
                continue
            if xv < xb_min - 1e-4 or xv > xb_max + 1e-4:
                x_viol_count += 1
                if len(x_viol_samples) < 6:
                    x_viol_samples.append(f"t={t1} ({label} X={xv:.2f} outside [{xb_min:.2f},{xb_max:.2f}])")
            if yv < yb_min - 1e-4 or yv > yb_max + 1e-4:
                playable_y_out += 1
            if not is6k and (xv < typ_x_min - 1e-4 or xv > typ_x_max + 1e-4):
                typical_x_outs += 1

        if not is_trace:
            playable_arcs.append((t1, t2, x1, x2, ease, y1, y2))
            if diff == "pst" and (abs(y1 - 1.0) > 1e-3 or abs(y2 - 1.0) > 1e-3):
                pst_non_y1_arcs += 1
        elif arctaps:
            for ta, ax, ay in arctaps:
                is6k_a = is_6k_at(data.enwiden_events, ta)
                ax_min, ax_max = (-0.75, 1.25) if is6k_a else (x_min_4k, x_max_4k)
                if ax < ax_min - 1e-4 or ax > ax_max + 1e-4:
                    x_viol_count += 1
                    if len(x_viol_samples) < 6:
                        x_viol_samples.append(f"t={ta} (arctap X={ax:.2f} outside [{ax_min:.2f},{ax_max:.2f}])")

        if diff == "pst" and arctaps:
            pst_arctaps += len(arctaps)

    if x_viol_count:
        violations.append(f"[{diff.upper()}] {x_viol_count} playable arc/arctap X out-of-bounds: {', '.join(x_viol_samples)}")
    if pst_non_y1_arcs:
        violations.append(f"[PST] {pst_non_y1_arcs} playable arc(s) leave Y=1.00 (PST requires Y=1.00 fixed)")
    if pst_arctaps:
        violations.append(f"[PST] {pst_arctaps} ArcTap(s) found (PST allows only Arc, Hold, Floor Tap)")
    if playable_y_out:
        warnings.append(f"[{diff.upper()}] {playable_y_out} playable arc endpoint(s) outside standard Y range")
    if typical_x_outs and diff in ("etr", "byd", "ins"):
        warnings.append(f"[{diff.upper()}] {typical_x_outs} playable arc endpoints exceed typical [{typ_x_min:.2f}, {typ_x_max:.2f}]")

    # 3. BPM gimmicks
    if len(data.timings) > 1:
        bpms = [b for _, b, _ in data.timings]
        if diff in ("pst", "prs") and any(b <= 0.0 or b >= 600.0 for b in bpms):
            violations.append(f"[{diff.upper()}] BPM gimmick detected ({len(data.timings)} timings) — reserved for FTR+")

    # 4. Active-arc vs Tap/ArcTap collision check (PRS/FTR)
    if diff in ("pst", "prs", "ftr"):
        same_hand_hits = []
        off_hand_hits = 0
        all_points: List[Tuple[int, float, str]] = [
            (t_ms, lane_to_x(ln, is_6k_at(data.enwiden_events, t_ms)), f"tap(L{ln})")
            for t_ms, ln in data.taps
        ]
        for _, _, _, _, _, _, _, _, _, ats in data.arcs:
            for ta, ax, ay in ats:
                all_points.append((ta, ax, f"arctap(X={ax:.2f})"))

        for pt_t, pt_x, desc in all_points:
            for a_t1, a_t2, ax1, ax2, a_ease, ay1, ay2 in playable_arcs:
                if a_t1 + 2 < pt_t < a_t2 - 2 or (a_t1 == a_t2 and abs(pt_t - a_t1) <= 1):
                    arc_x, _ = eval_arc_xy(a_t1, a_t2, ax1, ax2, ay1, ay2, a_ease, pt_t)
                    if abs(pt_x - arc_x) <= 0.35:
                        same_hand_hits.append(f"{desc}@t={pt_t} vs arc[{a_t1}..{a_t2}]@X={arc_x:.2f}")
                    else:
                        off_hand_hits += 1
                    break
        if same_hand_hits:
            violations.append(
                f"[{diff.upper()}] {len(same_hand_hits)} same-side note/active-arc collision(s): {', '.join(same_hand_hits[:4])}"
            )
        if off_hand_hits:
            warnings.append(
                f"[{diff.upper()}] {off_hand_hits} note(s) overlap active playable arc on opposite hand (verify playability)"
            )

    # 5. Low-Y Arc + Hold overlap (BYD/INS signature)
    hold_low_arc = 0
    for h_t1, h_t2, _ in data.holds:
        for a_t1, a_t2, _, _, _, ay1, ay2 in playable_arcs:
            if min(ay1, ay2) <= 0.15 and max(h_t1, a_t1) + 2 < min(h_t2, a_t2):
                hold_low_arc += 1
    if hold_low_arc and diff not in ("byd", "ins"):
        violations.append(f"[{diff.upper()}] {hold_low_arc} low-arc (Y<=0.15) + Hold overlap(s) (reserved for BYD/INS)")

    # 6. Consecutive floor chains & beat subdivisions
    floor_ts = sorted([t for t, _ in data.taps])
    max_quarter_spam = 0
    cur_quarter_run = 1
    snap_counts: Dict[int, int] = {}
    fine_subdiv_hits = 0

    for i in range(1, len(floor_ts)):
        dt = floor_ts[i] - floor_ts[i - 1]
        if dt <= 0:
            continue
        _, cur_bpm = bpm_at(data.timings, floor_ts[i - 1])
        div, err = classify_snap(dt, cur_bpm)
        if div > 0 and err <= 6.0:
            snap_counts[div] = snap_counts.get(div, 0) + 1
            if div in (4, 8, 12, 16, 24, 32) and dt <= (60000.0 / abs(cur_bpm)) + 8.0:
                cur_quarter_run += 1
                max_quarter_spam = max(max_quarter_spam, cur_quarter_run)
            else:
                cur_quarter_run = 1

            if diff in ("pst", "prs") and div > 8:
                fine_subdiv_hits += 1
            elif diff in ("ftr", "etr") and div > 24:
                fine_subdiv_hits += 1

    if diff == "pst" and max_quarter_spam > 5:
        violations.append(f"[PST] Floor stream of {max_quarter_spam} consecutive >=1/4 hits exceeds PST limit (<=5)")
    elif diff == "prs" and max_quarter_spam > 12:
        violations.append(f"[PRS] Floor stream of {max_quarter_spam} consecutive hits exceeds PRS limit (8-12)")
    if fine_subdiv_hits:
        limit_lbl = "n/8" if diff in ("pst", "prs") else "n/24"
        warnings.append(f"[{diff.upper()}] {fine_subdiv_hits} interval(s) finer than {limit_lbl} detected")

    max_t = max(data.all_note_timestamps) if data.all_note_timestamps else 0
    min_t = min(data.all_note_timestamps) if data.all_note_timestamps else 0
    span_s = max(1.0, (max_t - min_t) / 1000.0)
    total_arctaps = sum(len(x[9]) for x in data.arcs)

    return {
        "diff": diff.upper(),
        "span_s": span_s,
        "taps": len(data.taps),
        "holds": len(data.holds),
        "playable_arcs": len(playable_arcs),
        "arctaps": total_arctaps,
        "avg_nps": (len(data.taps) + len(data.holds) + total_arctaps) / span_s,
        "max_quarter_spam": max_quarter_spam,
        "snap_counts": dict(sorted(snap_counts.items())),
        "violations": violations,
        "warnings": warnings,
    }


def analyze_audio(audio_path: str, target_bpm: Optional[float]) -> None:
    """Decode audio via ffmpeg to mono PCM WAV and print energy map + onset/beat alignment."""
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
        wav_path = tf.name
    try:
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-i", audio_path, "-ac", "1", "-ar", "22050", wav_path],
            check=True,
        )
        with wave.open(wav_path, "rb") as w:
            sr = w.getframerate()
            raw = w.readframes(w.getnframes())
    finally:
        if os.path.exists(wav_path):
            os.remove(wav_path)

    samples = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    dur_s = len(samples) / sr
    hop, win = 256, 1024
    n_frames = max(1, (len(samples) - win) // hop)
    frames = np.lib.stride_tricks.sliding_window_view(samples[: n_frames * hop + win], win)[::hop]
    spec = np.abs(np.fft.rfft(frames * np.hanning(win).astype(np.float32), axis=1))
    flux = np.maximum(0.0, np.diff(spec, axis=0, prepend=spec[:1])).sum(axis=1)

    local_mean = np.convolve(flux, np.ones(15) / 15.0, mode="same") + 1.5 * np.std(flux) * 0.25
    peaks: List[int] = []
    min_gap = int(0.08 * sr / hop)
    for i in range(1, len(flux) - 1):
        if flux[i] > flux[i - 1] and flux[i] >= flux[i + 1] and flux[i] > local_mean[i]:
            if not peaks or (i - peaks[-1]) >= min_gap:
                peaks.append(i)
    onset_ms = [int(round(p * hop * 1000.0 / sr)) for p in peaks]

    print(f"[Audio] Duration: {dur_s:.2f}s | Detected strong onsets: {len(onset_ms)}")
    if target_bpm and target_bpm > 0:
        beat_ms = 60000.0 / target_bpm
        best_off, best_hits = 0, -1
        onset_arr = np.array(onset_ms, dtype=np.float32)
        for cand in range(0, int(round(beat_ms)), 2):
            dist = np.abs(((onset_arr - cand + beat_ms * 0.25) % (beat_ms * 0.5)) - beat_ms * 0.25)
            hits = int(np.sum(dist <= 22.0))
            if hits > best_hits:
                best_hits, best_off = hits, cand
        print(f"[Audio] Suggested AudioOffset @ {target_bpm:.2f} BPM: {best_off} ms ({best_hits}/{len(onset_ms)} 1/8-aligned onsets)")

    print("[Audio] 10s Energy Profile:")
    seg_len = 10 * sr
    for start_idx in range(0, len(samples), seg_len):
        seg = samples[start_idx : start_idx + seg_len]
        if len(seg) < sr:
            continue
        db = 20.0 * math.log10(float(np.sqrt(np.mean(seg ** 2) + 1e-12)))
        bars = "#" * max(1, min(30, int((db + 35.0) * 0.9)))
        t_s = start_idx // sr
        print(f"  {t_s:3d}-{t_s+10:3d}s: {db:6.1f} dB | {bars}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Simulate and audit Arcaea .aff difficulty rules")
    parser.add_argument("aff", nargs="?", help="Path to .aff chart file")
    parser.add_argument("--diff", choices=["pst", "prs", "ftr", "etr", "byd", "ins"], default="ftr")
    parser.add_argument("--audio", help="Optional .ogg/.wav path for onset/energy analysis")
    parser.add_argument("--bpm", type=float, help="Known BPM for AudioOffset alignment estimation")
    args = parser.parse_args()

    if args.audio:
        analyze_audio(args.audio, args.bpm)
    if args.aff:
        data = parse_aff(args.aff)
        rep = audit_difficulty_rules(data, args.diff)
        print(
            f"[{rep['diff']}] Span={rep['span_s']:.1f}s | Tap={rep['taps']} Hold={rep['holds']} "
            f"Arc={rep['playable_arcs']} ArcTap={rep['arctaps']} | Avg={rep['avg_nps']:.2f}/s | MaxStream={rep['max_quarter_spam']}"
        )
        print(f"  Snaps (1/N): {rep['snap_counts']}")
        for v in rep["violations"]:
            print(f"  [VIOLATION] {v}")
        for w in rep["warnings"]:
            print(f"  [WARNING]   {w}")
        if not rep["violations"]:
            print("  [OK] Zero difficulty ruleset violations.")


if __name__ == "__main__":
    main()
