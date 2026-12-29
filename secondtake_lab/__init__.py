"""Secondtake census: exact arithmetic on the numbers in arXiv:2612.45252's abstract.

Only the abstract was read. Nothing here reimplements the codecs, Suite2p,
CaImAn, or the simulated second recording; toy models are labelled as toys.
"""
from fractions import Fraction
import math

RECORDINGS = 48
LABS = 12
HELD_OUT = 40
CONDITIONS = 10
COARSE_RATIO = Fraction(20)        # coarse-step store, all 10 conditions
ANSCOMBE_RATIO = Fraction(45, 10)  # Anscombe codec, 9 analysis conditions
X265_RATIO = Fraction(20)          # x265, failed 5 of 10 conditions
CELLS_ONLY_RATIO = Fraction(75)    # cells-only store, failed CaImAn re-find
X265_FAILED = 5
LOSSLESS_COMPRESSORS = 8           # JPEG XL best of 8; lossless codec matched it


def size_fraction(ratio):
    """Stored size as a fraction of raw for a compression ratio."""
    return Fraction(1, 1) / Fraction(ratio)


def saving_fraction(ratio):
    """Fraction of raw bytes removed."""
    return 1 - size_fraction(ratio)


def stored_gb_per_tb(ratio):
    """GB stored per 1 TB (1000 GB) of raw recordings."""
    return Fraction(1000) * size_fraction(ratio)


def ratio_of_ratios(a, b):
    """How many times smaller store `a` is than store `b`."""
    return Fraction(a) / Fraction(b)


def bits_per_pixel(ratio, raw_bits=16):
    """Toy: average bits/pixel if raw pixels are `raw_bits` wide."""
    return Fraction(raw_bits) / Fraction(ratio)


def rate_gap_bits(a, b):
    """Toy (high-rate quantization): bits/sample separating two ratios.

    Halving a quantization step costs ~1 bit/sample, so a size ratio of
    a/b corresponds to log2(a/b) bits/sample.
    """
    return math.log2(float(Fraction(a) / Fraction(b)))


def conditions_passed_bounds():
    """(min, max) conditions passed per store, from the abstract alone.

    Coarse-step met all ten. Anscombe "met the nine conditions on the
    analysis" -- the tenth condition's status is unstated, so 9..10.
    x265 failed five, so exactly 5. Cells-only failed at least the CaImAn
    re-find condition, so 0..9.
    """
    return {
        "coarse_step_20x": (10, 10),
        "anscombe_4.5x": (9, 10),
        "x265_20x": (CONDITIONS - X265_FAILED, CONDITIONS - X265_FAILED),
        "cells_only_75x": (0, CONDITIONS - 1),
    }


def held_out_fraction():
    return Fraction(HELD_OUT, RECORDINGS)


def recordings_per_lab():
    return Fraction(RECORDINGS, LABS)


def median_joint_pass_bounds(n=HELD_OUT, conditions=CONDITIONS):
    """Toy bound: per-condition medians pass, joint per-recording passes?

    If each condition's median recording passes, at most n/2 recordings
    fail any single condition. In the worst arrangement those failures
    cover every recording (conditions * n/2 >= n), so the number of
    recordings passing ALL conditions can be as low as 0; at best n.
    The abstract's "holds for the median recording, not for each one"
    therefore certifies no individual recording.
    """
    worst_failures = conditions * (n // 2)
    return (max(0, n - worst_failures), n)


def few_cells_bounds(n=HELD_OUT):
    """'Most held-out recordings hold few cells' -> strictly more than half."""
    return (n // 2 + 1, n)


def boundary_all_pass_probability(conditions=CONDITIONS):
    """Toy: a store exactly at the second-recording noise floor passes each
    condition with probability ~1/2 if the threshold is one simulated
    second recording; independent conditions give (1/2)^conditions.
    Real conditions are correlated, so this is a floor illustration only.
    """
    return Fraction(1, 2 ** conditions)


def quantization_mse(step):
    """Toy: uniform-quantization error variance for step `step` (step^2/12),
    max absolute error step/2."""
    step = Fraction(step)
    return step * step / 12


def cells_pixel_share_bound(ratio=CELLS_ONLY_RATIO):
    """Toy: if only cell pixels are kept (noise redrawn for free), a 75x
    store implies cell pixels are at most 1/75 of all pixels before any
    further compression of the kept pixels."""
    return size_fraction(ratio)
