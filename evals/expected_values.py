"""Analytic expected values for evals/full-eval.md (no Solid Edge needed).

    .venv\\Scripts\\python evals\\expected_values.py

Prints every checkpoint value quoted in the eval prompt. When a dimension in the prompt changes, change it here
too and paste the new numbers into the prompt. Volumes in mm3, lengths in mm, masses in kg.
"""
from __future__ import annotations

import math

PI = math.pi
M6_TAP = 4.917  # the tap drill se_hole reports for an ISO M6 (the minor diameter the hole is cut at)


def cyl(d, h):
    return PI * (d / 2) ** 2 * h


def countersink(d, D, angle, t):
    h = (D - d) / 2 / math.tan(math.radians(angle / 2))
    R, r = D / 2, d / 2
    return cyl(d, t) + PI * h / 3 * (R * R + R * r + r * r) - cyl(d, h)


def drill_point(d, depth, angle):
    return cyl(d, depth) + PI * (d / 2) ** 2 * (d / 2 / math.tan(math.radians(angle / 2))) / 3


def end_chamfer(R, s):
    """Material a setback-s 45 degree chamfer removes from the rim of a cylinder end of radius R."""
    r = R - s
    return PI * R * R * s - PI * s / 3 * (R * R + R * r + r * r)


def show(title, rows):
    print(f"\n== {title}")
    for label, value in rows:
        print(f"  {label:<58} {value:>14.3f}" if isinstance(value, float) else f"  {label:<58} {value!s:>14}")


# ---------------------------------------------------------------- A: base.par
T = 15.0
a1 = 200 * 120 * T
rounds = (4 - PI) * 10 ** 2 * T
cbore = cyl(9, T) + cyl(15, 8) - cyl(9, 8)
m6 = cyl(M6_TAP, T)
csk = countersink(5.5, 11, 90, T)
blind = drill_point(8, 10, 118)
slot_area = 30 * 10 + PI * 5 ** 2
slot = slot_area * T
a2 = a1 - rounds
a4 = a2 - 4 * cbore
a6 = a4 - 2 * m6
a7 = a6 - csk
a8 = a7 - blind
a9 = a8 - slot
plate_area = 200 * 120 - (4 - PI) * 100
through_area = 4 * cyl(9, 1) + 2 * cyl(M6_TAP, 1) + cyl(5.5, 1) + slot_area
show(f"A base.par (M6 tap drill {M6_TAP}, as se_hole reports it)", [
    ("A1 plate 200 x 120 x 15", a1),
    ("A2 after R10 rounds on the 4 vertical edges", a2),
    ("   one counterbored hole removes", cbore),
    ("A4 after the 2 x 2 counterbore pattern", a4),
    ("   one M6 hole removes (pi/4 * tap^2 * 15)", m6),
    ("A6 after M6 + mirrored M6", a6),
    ("   countersink removes", csk),
    ("A7 after the countersink", a7),
    ("   blind d8 x 10 + 118 deg point removes", blind),
    ("A8 after the blind hole", a8),
    ("   slot removes", slot),
    ("A9 after the slot = V_A (final)", a9),
    ("A11a thickness 15 -> 20 adds", 5 * (plate_area - through_area)),
    ("A11c pocket 20 x 10 x 5 removes", 1000.0),
    ("A11e pocket redrawn as circle r5 x 5 removes", PI * 25 * 5),
    ("A11g pattern 3 x 2 (spacing 80) removes 2 more holes", 2 * cbore),
    ("A11i base_width 200 -> 210 adds", 10 * 120 * T),
    ("mass, Aluminum 6061-T6 at 2712 kg/m3 (use the reported density)", a9 * 1e-9 * 2712),
])

# ---------------------------------------------------------------- B: shaft.par
b1 = cyl(12, 180) + (cyl(20, 12) - cyl(12, 12))
groove = PI * (6 ** 2 - 5 ** 2) * 1.2
chamfers = 2 * end_chamfer(6, 1)
thread = 0.75 * 1 * 2 * PI * 5.625 * 3
show("B shaft.par", [
    ("B1 revolved shaft d12 x 180 with d20 x 12 collar", b1),
    ("B2 retaining-ring groove removes", groove),
    ("B3 two 1 mm end chamfers remove", chamfers),
    ("B4 helical groove removes (tolerance 1.5)", thread),
    ("V_B (final)", b1 - groove - chamfers - thread),
])

# ---------------------------------------------------------------- C: gear.par
c1 = PI * (30 ** 2 - 6 ** 2) * 10
light = cyl(6, 10)
hub = PI * (10 ** 2 - 6 ** 2) * 8
show("C gear.par", [
    ("C1 disk d60 x 10 with d12 bore", c1),
    ("C2 one d6 lightening hole removes", light),
    ("C3 after circular pattern of 6", c1 - 6 * light),
    ("C4 pattern count 8", c1 - 8 * light),
    ("C5 hub ring r6..r10 x 8 adds", hub),
    ("V_C (final)", c1 - 6 * light + hub),
    ("mass at 7850 kg/m3", (c1 - 6 * light + hub) * 1e-9 * 7850),
])

# ---------------------------------------------------------------- D: bracket.par
d1 = 60 * 40 * 8
d2 = d1 + 8 * 40 * 50
rib = 0.5 * 12 * 12 * 5
bore = cyl(16, 8)
feet = 2 * cyl(6.6, 8)
show("D bracket.par", [
    ("D1 foot 60 x 40 x 8", float(d1)),
    ("D2 with wall 8 x 40 x 50", float(d2)),
    ("D3 rib adds", rib),
    ("D4 d16 bore through the wall removes", bore),
    ("D5 two d6.6 foot holes remove", feet),
    ("V_D (final)", d2 + rib - bore - feet),
])

# ---------------------------------------------------------------- E: cover.par
tan5, cos5 = math.tan(math.radians(5)), math.cos(math.radians(5))
e1 = 80 * 28 * 25
wedge = 0.5 * 25 * 25 * tan5 * 28
e2 = e1 - wedge
# shell 2 mm, open bottom: cavity from z = 0 to 23, x from -38 to the +x wall offset 2 mm along its normal
cavity = 24 * ((40 - 2 / cos5 + 38) * 23 - tan5 * 23 ** 2 / 2)
handle_len = 10 + PI / 2 * 5 + 15 + PI / 2 * 5 + 10
show("E cover.par", [
    ("E1 box 80 x 28 x 25", float(e1)),
    ("   5 deg draft on the +x face removes", wedge),
    ("E2 after the draft", e2),
    ("E3 after the 2 mm shell, open bottom (tolerance 5)", e2 - cavity),
    ("E4 loft boss adds between", f"{PI * 25 * 12:.1f}..{16 * 16 * 12:.1f}"),
    ("   handle path length", handle_len),
    ("E5 handle sweep r2 adds (tolerance 5)", PI * 4 * handle_len),
    ("   top face +x edge after the draft, x =", 40 - 25 * tan5),
])

# ---------------------------------------------------------------- F, G, H: spring, pin, bushing
spring = PI * 1.5 ** 2 * 2 * PI * 8 * 5
pin = cyl(8, 20) + cyl(13, 7)
bushing = PI * (8 ** 2 - 6 ** 2) * 10
show("F spring.par / G pin.par / H bushing.par", [
    ("F coil: section r1.5 at radius 8, 5 turns (tolerance 1)", spring),
    ("G pin d8 x 20 + head d13 x 7", pin),
    ("H bushing: r8 tube, wall 2, length 10", bushing),
])

# ---------------------------------------------------------------- S: clamp.par (synchronous)
s_box = 30 * 20 * 10
show("S clamp.par (synchronous)", [
    ("S1 block 40 x 20 x 10", 40 * 20 * 10.0),
    ("S2 blk_width 30", float(s_box)),
    ("S3 blk_height 24", 30 * 24 * 10.0),
    ("S4 top face +5", 30 * 20 * 15.0),
    ("S5 through cut r4 removes", PI * 16 * 10),
    ("   radius +1 (r5) removes in total", PI * 25 * 10),
    ("S6 R3 rounds on the 4 vertical edges remove", (4 - PI) * 9 * 10),
    ("S7 +x face rotated 10 deg about its bottom edge changes by +-", 0.5 * 10 ** 2 * math.tan(math.radians(10)) * 20),
    ("S8 d5 through hole removes", cyl(5, 10)),
    ("S9 ordered boss 10 x 10 x 2 adds", 200.0),
    ("V_S (final)", s_box - cyl(5, 10) + 200),
])

# ---------------------------------------------------------------- assembly
show("Assembly rig.asm", [
    ("deliberate interference: spare pin through the base", cyl(8, 15)),
    ("   its centre", "(40, 100, 7.5)"),
    ("tangent pin axis height (base top 15 + gap 2 + r 4)", 21.0),
    ("gear to base clearance", 10.0),
    ("gear to bracket 1 clearance (over the foot)", 2.0),
    ("inner wall face to inner wall face", 144.0),
    ("cover back face to base back face", 4.0),
])
