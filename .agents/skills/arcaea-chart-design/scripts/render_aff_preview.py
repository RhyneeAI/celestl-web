#!/usr/bin/env python3
"""Render a 2D top-down + sky X/Y visual preview PNG of an Arcaea .aff slice."""

from __future__ import annotations

import argparse
from PIL import Image, ImageDraw
from simulate_aff import parse_aff


def render_preview(aff_path: str, start_ms: int, end_ms: int, out_path: str) -> None:
    """Render floor lanes and sky arcs across [start_ms, end_ms] into a wide strip PNG."""
    data = parse_aff(aff_path)
    span_ms = max(1000, end_ms - start_ms)
    width = max(1200, min(4000, int(span_ms * 0.18)))
    height = 460
    floor_top, floor_bot = 250, 410
    sky_top, sky_bot = 50, 220

    img = Image.new("RGB", (width, height), (18, 20, 28))
    draw = ImageDraw.Draw(img)

    def t_to_x(t_ms: int) -> float:
        return 60.0 + ((t_ms - start_ms) / span_ms) * (width - 120.0)

    def lane_to_y(lane: int) -> float:
        return floor_top + (lane - 0.5) * ((floor_bot - floor_top) / 4.5)

    def arc_x_to_y(ax: float) -> float:
        # Map sky X (-0.5..1.5) vertically inside sky band
        norm = (ax - (-0.5)) / 2.0
        return sky_bot - norm * (sky_bot - sky_top)

    # Floor lane grid
    for ln in range(1, 5):
        y = lane_to_y(ln)
        draw.line([(60, y), (width - 60, y)], fill=(50, 56, 72), width=1)
        draw.text((20, y - 6), f"L{ln}", fill=(160, 170, 190))

    # Sky baseline X=0 and X=1 markers
    for ax, lbl in ((0.0, "X=0"), (1.0, "X=1")):
        y = arc_x_to_y(ax)
        draw.line([(60, y), (width - 60, y)], fill=(45, 52, 70), width=1)
        draw.text((20, y - 6), lbl, fill=(130, 160, 200))

    # Draw holds
    for t1, t2, lane in data.holds:
        if t2 < start_ms or t1 > end_ms:
            continue
        x1, x2 = max(60.0, t_to_x(t1)), min(width - 60.0, t_to_x(t2))
        y = lane_to_y(lane)
        draw.rectangle([x1, y - 8, x2, y + 8], fill=(95, 160, 230), outline=(180, 220, 255))

    # Draw taps
    for t_ms, lane in data.taps:
        if start_ms <= t_ms <= end_ms:
            x, y = t_to_x(t_ms), lane_to_y(lane)
            draw.rectangle([x - 3, y - 10, x + 3, y + 10], fill=(120, 220, 255))

    # Draw arcs and arctaps
    arc_colors = {0: (70, 175, 255), 1: (255, 95, 130), 2: (100, 235, 140)}
    for t1, t2, x1, x2, ease, y1, y2, color, is_trace, arctaps in data.arcs:
        if t2 < start_ms or t1 > end_ms:
            continue
        px1, px2 = t_to_x(t1), t_to_x(t2)
        py1, py2 = arc_x_to_y(x1), arc_x_to_y(x2)
        col = (140, 145, 165) if is_trace else arc_colors.get(color, (220, 220, 220))
        draw.line([(px1, py1), (px2, py2)], fill=col, width=2 if is_trace else 5)
        for ta, ax, _ay in arctaps:
            if start_ms <= ta <= end_ms:
                tx, ty = t_to_x(ta), arc_x_to_y(ax)
                draw.rectangle([tx - 4, ty - 7, tx + 4, ty + 7], fill=(235, 240, 255), outline=(80, 190, 255))

    draw.text((60, 14), f"{aff_path}  [{start_ms} ms .. {end_ms} ms]", fill=(230, 235, 245))
    img.save(out_path)
    print(f"Saved preview: {out_path} ({width}x{height})")


def main() -> None:
    p = argparse.ArgumentParser(description="Render 2D visual preview PNG of an Arcaea .aff slice")
    p.add_argument("aff", help="Path to .aff chart file")
    p.add_argument("--start", type=int, default=0, help="Start ms")
    p.add_argument("--end", type=int, default=20000, help="End ms")
    p.add_argument("--out", default="/tmp/aff_preview.png", help="Output PNG path")
    args = p.parse_args()
    render_preview(args.aff, args.start, args.end, args.out)


if __name__ == "__main__":
    main()
