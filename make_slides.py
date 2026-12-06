#!/usr/bin/env python3
"""Split a long vertical screenshot into 15 A4-sized slides (PDF)."""
from PIL import Image

SRC = "/tmp/arena-coding-uploads/Screenshot_2026-12-07-02-51-14-69.jpg.jpeg"
OUT = "/home/user/ss-into-pdf-/screenshot_slides_a4.pdf"
N_SLIDES = 15
DPI = 150
# A4 portrait at given DPI
PAGE_W, PAGE_H = round(210 * DPI / 25.4), round(297 * DPI / 25.4)

img = Image.open(SRC).convert("RGB")
W, H = img.size
print(f"Source: {W}x{H}")

# Segment boundaries (equal parts; last one absorbs the remainder)
bounds = [round(i * H / N_SLIDES) for i in range(N_SLIDES + 1)]
bounds[-1] = H

pages = []
for i in range(N_SLIDES):
    seg = img.crop((0, bounds[i], W, bounds[i + 1]))
    seg_w, seg_h = seg.size
    # Fit segment inside A4 preserving aspect ratio (no crop, no distortion)
    scale = min(PAGE_W / seg_w, PAGE_H / seg_h)
    new_w, new_h = round(seg_w * scale), round(seg_h * scale)
    resized = seg.resize((new_w, new_h), Image.LANCZOS)
    page = Image.new("RGB", (PAGE_W, PAGE_H), (255, 255, 255))
    page.paste(resized, ((PAGE_W - new_w) // 2, (PAGE_H - new_h) // 2))
    pages.append(page)
    print(f"Slide {i+1:2d}: rows {bounds[i]:5d}-{bounds[i+1]:5d} "
          f"({seg_w}x{seg_h} -> {new_w}x{new_h})")

pages[0].save(
    OUT, "PDF", resolution=DPI, save_all=True,
    append_images=pages[1:],
)
print(f"Saved: {OUT}")
