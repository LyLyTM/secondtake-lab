"""Print the seven census tables for secondtake-lab (exact Fractions)."""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from secondtake_lab import (  # noqa: E402
    ANSCOMBE_RATIO,
    CELLS_ONLY_RATIO,
    COARSE_RATIO,
    X265_RATIO,
    bits_per_pixel,
    boundary_all_pass_probability,
    conditions_passed_bounds,
    few_cells_bounds,
    held_out_fraction,
    median_joint_pass_bounds,
    quantization_mse,
    rate_gap_bits,
    ratio_of_ratios,
    recordings_per_lab,
    saving_fraction,
    size_fraction,
    stored_gb_per_tb,
)

STORES = [
    ("coarse-step (all 10 conditions)", COARSE_RATIO),
    ("Anscombe (9 analysis conditions)", ANSCOMBE_RATIO),
    ("x265 (failed 5 of 10)", X265_RATIO),
    ("cells-only (failed CaImAn re-find)", CELLS_ONLY_RATIO),
]


def pct(fr):
    return f"{float(fr) * 100:.2f}%"


print("== 1. Store sizes ==")
for name, r in STORES:
    print(f"{name:38s} ratio={r}  size={size_fraction(r)} ({pct(size_fraction(r))})"
          f"  saving={pct(saving_fraction(r))}  per TB={float(stored_gb_per_tb(r)):.1f} GB")

print("\n== 2. Ratio of ratios ==")
for a_name, a in STORES:
    for b_name, b in STORES:
        if a > b:
            print(f"{a_name} vs {b_name}: {ratio_of_ratios(a, b)}"
                  f" = {float(ratio_of_ratios(a, b)):.3f}x smaller")

print("\n== 3. Conditions passed (bounds from abstract) ==")
for name, (lo, hi) in conditions_passed_bounds().items():
    print(f"{name:20s} {lo}..{hi} of 10")

print("\n== 4. Corpus census ==")
print(f"48 recordings / 12 labs = {recordings_per_lab()} per lab (mean)")
print(f"held-out 40/48 = {held_out_fraction()} ({pct(held_out_fraction())});"
      f" remaining 8 recordings")
lo, hi = few_cells_bounds()
print(f"'most held-out hold few cells' -> {lo}..{hi} of 40 few-cell,"
      f" at most {40 - lo} dense")

print("\n== 5. Median caveat (toy bound) ==")
lo, hi = median_joint_pass_bounds()
print(f"per-condition medians pass => recordings passing ALL 10: {lo}..{hi} of 40")
print(f"boundary toy all-pass probability: {boundary_all_pass_probability()}"
      f" = {pct(boundary_all_pass_probability())}")

print("\n== 6. Toy rate/quantization ==")
for name, r in STORES:
    print(f"{name:38s} {bits_per_pixel(r)} bit/px at 16-bit raw"
          f" = {float(bits_per_pixel(r)):.3f}")
print(f"rate gap coarse vs Anscombe: {rate_gap_bits(COARSE_RATIO, ANSCOMBE_RATIO):.3f} bit/sample")
print(f"rate gap cells-only vs coarse: {rate_gap_bits(CELLS_ONLY_RATIO, COARSE_RATIO):.3f} bit/sample")
for step in (1, 2, 4, 8, 16):
    print(f"quantization step {step:2d}: MSE={quantization_mse(step)}"
          f" max err={Fraction(step, 2)}")

print("\n== 7. Lossless claim census ==")
print("matched JPEG XL (best of 8) size: size ratio ~1, tolerance unstated")
print("wrote faster than JPEG XL fastest setting: speed ratio > 1, value unstated")
print("no absolute sizes, speeds, or per-recording results in abstract")
